score = 0
total_questions = 5
print("Welcome to the Quiz App!")
print(f"You will be asked {total_questions} questions.")
# Question 1
q1 = input("1.What is the capital of India? ")
if q1.lower() == "new delhi":
    print("Correct!")
    score += 1

# Question 2
q2 = input("2.What is the largest planet in our solar system? ")
if q2.lower() == "jupiter":
    print("Correct!")
    score += 1

# Question 3
q3 = input("3.What is the chemical symbol for gold? ")
if q3.lower() == "au":
    print("Correct!")
    score += 1

# Question 4
q4 = input("4Who wrote the play 'Romeo and Juliet'? ")
if q4.lower() == "shakespeare":
    print("Correct!")
    score += 1

# Question 5
q5 = input("5.What is the smallest country in the world? ")
if q5.lower() == "vatican city":
    print("Correct!")
    score += 1

print(f"Your final score is {score} out of {total_questions}.")

#Result
print("Score:", score,"/" ,total_questions)
if score >= 3:
    print("Excellent! You pass the quiz.")
else:
    print("Better luck next time. You did not pass the quiz.")