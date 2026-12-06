questions = {"What do bees make?": "Honey",
             "What planet is known as the Red Planet?": "Mars",
             "What do you call frozen water?": "Ice",
             "Which animal is known as man's best friend?": "Dog",
             "What color do you get by mixing red and white?": "Pink",
             }
score = 0
total_questions = len(questions)
for question, correct_answer in questions.items():
    answer = input(question + " >>>")
    if answer.lower().strip() == correct_answer.lower():
        score += 1 
        print("Correct answer",)
    else:
        print(f"Wrong! The answer is {correct_answer}")
print(f" You scored {score} out of {total_questions}")
percentage = (score / total_questions)*100
if score == total_questions :
    print(f"You scored {percentage:.1f}%!👌")
elif percentage >= 50:
    print(f"You scored {percentage:.1f}% !")
else:
    print("You need to practice more!!😔\n " 
    f"You scored {percentage:.1f}% !")
