# drafter-deployment-template-v1
Your first Drafter website!
AI Conversations
Here is a script that should take about 3–4 minutes. It follows your updated BridgeCalc code and covers the website, the project requirements, and the important parts of the code.

Before recording: Open your actual deployed website in your browser, not the localhost version. Replace the URL placeholder below with your deployed link.
BridgeCalc Final Project Video Script
Estimated time: 3–4 minutes
1. Introduction (about 20 seconds)
"Hi, this is my final project, BridgeCalc. BridgeCalc is a website that calculates the support reactions for a simply supported beam with one point load. The user enters the beam length, the applied load, and the position of the load. The website then calculates how much force is supported by each end of the beam."
2. Explore the website (about 1 minute)
[Show the home page.]

"When you first open the website, you arrive at the home page. From here, you can navigate to the calculator, calculation history, help page, and about page."

[Click Calculator.]

"On the calculator page, there are three input boxes. The first is for beam length in meters, the second is for the applied load in newtons, and the third is for the load's position from the left support."

[Enter 10 for beam length, 5000 for applied load, and 4 for load position. Click Calculate Reactions.]

"Here is an example using a 10-meter beam, a 5,000-newton load, and a load positioned 4 meters from the left support."

[Show the results.]

"The results show that the left support reaction is 3,000 newtons and the right support reaction is 2,000 newtons. The page also displays the original measurements and the total reactions, so users can easily understand the results."

[Click History.]

"The calculation history page saves previous calculations so users can look back at their results. There is also a button to clear the history."

[Show Help and About.]

"The Help page explains the variables and formulas used in the calculations. The About page explains the purpose of the website and what it is designed to do."
3. Explain the code and project requirements (about 1 minute 30 seconds)
[Open your code and show the dataclasses.]

"My code uses two dataclasses. The first is Calculation, which stores the beam length, load magnitude, load position, and the two support reactions. The second is State, which stores the current inputs, calculation history, calculation count, and any error message."

"This meets the requirement for a State dataclass with at least four fields, including a list of instances of another class."

[Show the route functions.]

"My website has eight routes: the home page, calculator page, calculate function, results page, history page, clear history function, help page, and about page. It displays six main pages, which meets the requirement of at least five pages."

[Show the TextBox inputs.]

"The calculator has three input fields, which meets the requirement for at least three inputs."

[Show the calculate function.]

"I also use multiple if statements to check that the beam length and load are greater than zero and that the load position is within the beam. This prevents invalid measurements from being used."

[Show the history loop.]

"In the history page, I use a for loop to go through the calculation history and display each saved calculation. The routes also update multiple State fields, including the measurements, history list, calculation count, and error message."
4. Explain the calculations and testing (about 30 seconds)
[Show calculate_reactions and the test function.]

"The main calculation is handled by a helper function called calculate_reactions. It uses the beam length, load magnitude, and load position to calculate the left and right support reactions."

"I also included a test function using a 10-meter beam, a 5,000-newton load, and a 4-meter load position. The expected answers are 3,000 and 2,000 newtons."
5. Conclusion (about 15 seconds)
"Overall, BridgeCalc meets the final project requirements by using multiple routes, pages, dataclasses, input fields, conditional statements, and a loop. It also has a practical purpose and gives users a simple way to calculate and review beam support reactions. Thank you for watching!"
