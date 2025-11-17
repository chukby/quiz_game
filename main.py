def main():
    print("\n" + "="*50)
    print("  WELCOME TO THE QUIZ GAME!".center(50))
    print("="*50 + "\n")
    
    score = 0
    questions = [
        {"question": "Who was buried in Andrew Jackson's grave?",
         "options": ["Donald Trump", "Andrew Jackson", "John Tyler", "Joe Biden"],
         "answer": "Andrew Jackson"
        },
        {"question": "What colour was George Washington's Great white horse?",
         "options": ["Black", "Brown", "White", "Green"],
         "answer": "White"
        },
        {"question": "What data type is used to store items as a sequence that can maintain order?",
         "options": ["List", "Set", "Dictionary", "Tuple"],
         "answer": "List"
        },
    ]

    for index, question in enumerate(questions, 1):
        print(f"Question {index}/{len(questions)}: {question['question']}")
        print("-" * 50)
        
        for i, option in enumerate(question['options']):
            letter = chr(65 + i)
            print(f"  {letter}. {option}")
        
        while True:
            user_answer = input("\nYour answer (A/B/C/D): ").strip().upper()
            if user_answer in ['A', 'B', 'C', 'D']:
                break
            print("Invalid input! Please enter A, B, C, or D.")
        
        answer_index = ord(user_answer) - 65
        if question['options'][answer_index] == question['answer']:
            print("✓ Correct!\n")
            score += 5        
        else:
            print(f"✗ Wrong! The correct answer was: {question['answer']}\n")

    print("="*50)
    percentage = (score / (len(questions) * 5)) * 100
    print(f"Your final score: {score}/{len(questions) * 5} ({percentage:.1f}%)")
    print("="*50 + "\n")
    
    if percentage == 100:
        print("🎉 Perfect score! Outstanding!")
    elif percentage >= 80:
        print("🌟 Great job!")
    elif percentage >= 60:
        print("👍 Good effort!")
    else:
        print("📚 Keep practicing!")




if __name__ == "__main__":
    main()