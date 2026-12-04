from dataclasses import dataclass
from drafter import *


@dataclass
class Calculation:
    """Save the information from one beam calculation."""
    beam_length: float
    load_magnitude: float
    load_position: float
    left_reaction: float
    right_reaction: float


@dataclass
class State:
    """Keep the current beam inputs and saved calculations."""
    beam_length: float
    load_magnitude: float
    load_position: float
    calculation_history: list
    calculation_count: int
    error_message: str


set_website_title("BridgeCalc")
set_site_information(
    author="Kaitlynn Zimmerman",
    description=(
        "A simple calculator for a simply supported beam "
        "with one point load."
    ),
    sources="Introductory statics equations and Drafter documentation.",
    planning="See the BridgeCalc project planning document in the repository.",
    links=[]
)


def calculate_reactions(
    beam_length: float,
    load_magnitude: float,
    load_position: float
) -> tuple:
    """Return the left and right support reactions in newtons."""
    left = load_magnitude * (beam_length - load_position) / beam_length
    right = load_magnitude * load_position / beam_length
    return round(left, 2), round(right, 2)


@route
def index(state: State) -> Page:
    """Show the BridgeCalc home page."""
    return Page(state, [
        Header("BridgeCalc"),
        "Calculate support reactions for a simply supported beam.",
        LineBreak(),
        LineBreak(),
        Button("Calculator", calculator_page),
        LineBreak(),
        Button("Calculation History", history_page),
        LineBreak(),
        Button("Help", help_page),
        LineBreak(),
        Button("About", about_page)
    ])

@route
def calculator_page(state: State) -> Page:
    """Show the beam input form with each input on its own line."""
    content = [
        Header("Bridge Load Calculator"),
        "Enter all lengths in meters and forces in newtons.",
        LineBreak(),
        LineBreak()
    ]
    if state.error_message:
        content.extend([
            "Error: " + state.error_message,
            LineBreak(),
            LineBreak()
        ])

    content.extend([
        "Beam length (meters)",
        LineBreak(),
        TextBox("beam_length", str(state.beam_length)),
        LineBreak(),
        LineBreak(),
        "Applied load (newtons)",
        LineBreak(),
        TextBox("load_magnitude", str(state.load_magnitude)),
        LineBreak(),
        LineBreak(),
        "Load position from left support (meters)",
        LineBreak(),
        TextBox("load_position", str(state.load_position)),
        LineBreak(),
        LineBreak(),
        Button("Calculate Reactions", calculate),
        LineBreak(),
        Button("Home", index)
    ])
    return Page(state, content)

@route
def calculate(
    state: State,
    beam_length: str,
    load_magnitude: str,
    load_position: str
) -> Page:
    """Check the form values, calculate reactions, and save the result."""
    state.error_message = ""

    try:
        length_value = float(beam_length)
        load_value = float(load_magnitude)
        position_value = float(load_position)
    except ValueError:
        state.error_message = "Enter a valid number in all three boxes."
        return calculator_page(state)

    state.beam_length = length_value
    state.load_magnitude = load_value
    state.load_position = position_value

    if length_value <= 0:
        state.error_message = "Beam length must be greater than zero."
    if load_value <= 0:
        state.error_message += " Applied load must be greater than zero."
    if position_value < 0 or position_value > length_value:
        state.error_message += (
            " Load position must be between zero and beam length."
        )

    if state.error_message:
        return calculator_page(state)

    left, right = calculate_reactions(
        length_value, load_value, position_value
    )
    saved_calculation = Calculation(
        length_value, load_value, position_value, left, right
    )
    state.calculation_history.append(saved_calculation)
    state.calculation_count += 1
    return results_page(state)


@route
def results_page(state: State) -> Page:
    """Show each input and support reaction on its own line."""
    if not state.calculation_history:
        return Page(state, [
            Header("Calculation Results"),
            "No results yet.",
            LineBreak(),
            Button("Calculator", calculator_page),
            LineBreak(),
            Button("Home", index)
        ])

    latest = state.calculation_history[-1]
    return Page(state, [
        Header("Calculation Results"),
        "Beam length: " + str(latest.beam_length) + " meters",
        LineBreak(),
        "Applied load: " + str(latest.load_magnitude) + " newtons",
        LineBreak(),
        "Load position: " + str(latest.load_position) + " meters",
        LineBreak(),
        LineBreak(),
        "Left support reaction: " + str(latest.left_reaction) + " newtons",
        LineBreak(),
        "Right support reaction: " + str(latest.right_reaction) + " newtons",
        LineBreak(),
        "Total reactions: " + str(
            latest.left_reaction + latest.right_reaction
        ) + " newtons",
        LineBreak(),
        LineBreak(),
        Button("Calculate Again", calculator_page),
        LineBreak(),
        Button("History", history_page),
        LineBreak(),
        Button("Home", index)
    ])

@route
def history_page(state: State) -> Page:
    """List saved calculations with each value on a separate line."""
    content = [
        Header("Calculation History"),
        "Number of calculations: " + str(state.calculation_count),
        LineBreak(),
        LineBreak()
    ]

    if not state.calculation_history:
        content.append("There are no saved calculations.")
    else:
        for index_number, item in enumerate(state.calculation_history, 1):
            content.extend([
                "Calculation " + str(index_number),
                LineBreak(),
                "Beam: " + str(item.beam_length) + " m",
                LineBreak(),
                "Load: " + str(item.load_magnitude) + " N",
                LineBreak(),
                "Load position: " + str(item.load_position) + " m",
                LineBreak(),
                "Left reaction: " + str(item.left_reaction) + " N",
                LineBreak(),
                "Right reaction: " + str(item.right_reaction) + " N",
                LineBreak(),
                LineBreak()
            ])

    content.extend([
        Button("Clear History", clear_history),
        LineBreak(),
        Button("Calculator", calculator_page),
        LineBreak(),
        Button("Home", index)
    ])
    return Page(state, content)

@route
def clear_history(state: State) -> Page:
    """Delete all saved calculations."""
    state.calculation_history.clear()
    state.calculation_count = 0
    state.error_message = ""
    return history_page(state)


@route
def help_page(state: State) -> Page:
    """Explain the calculator inputs and equations with spacing."""
    return Page(state, [
        Header("Help"),
        "P is the applied load, L is the beam length, and x is "
        "the distance from the left support to the load.",
        LineBreak(),
        LineBreak(),
        "Left reaction = P * (L - x) / L",
        LineBreak(),
        "Right reaction = P * x / L",
        LineBreak(),
        LineBreak(),
        "The load must be on or between the two supports.",
        LineBreak(),
        LineBreak(),
        Button("Calculator", calculator_page),
        LineBreak(),
        Button("Home", index)
    ])

@route
def about_page(state: State) -> Page:
    """Describe the purpose and limits of BridgeCalc."""
    return Page(state, [
        Header("About BridgeCalc"),
        "This educational project demonstrates how one point load "
        "is shared by the two supports of a simply supported beam.",
        LineBreak(),
        LineBreak(),
        "It is not a complete bridge analysis or a professional "
        "engineering design tool.",
        LineBreak(),
        LineBreak(),
        Button("Home", index),
        LineBreak(),
        Button("Calculator", calculator_page)
    ])

def test_calculate_reactions() -> None:
    """Test the reaction equations with a known example."""
    left, right = calculate_reactions(10.0, 5000.0, 4.0)
    assert left == 3000.0
    assert right == 2000.0


test_calculate_reactions()

start_server(State(
    beam_length=10.0,
    load_magnitude=5000.0,
    load_position=4.0,
    calculation_history=[],
    calculation_count=0,
    error_message=""
))
