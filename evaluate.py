def evaluate_grade(marks):
  
    if marks >= 90:
        return 'A+'
    elif marks >= 80:
        return 'A'
    elif marks >= 70:
        return 'B'
    elif marks >= 60:
        return 'C'
    elif marks >= 50:
        return 'D'
    else:
        return 'F'


def main():
   
    print("=" * 40)
    print("Grade Evaluation System")
    print("=" * 40)
    
    try:
        marks = float(input("\nEnter marks (0-100): "))
        
        
        if marks < 0 or marks > 100:
            print("Error: Marks must be between 0 and 100")
            return
        
        grade = evaluate_grade(marks)
        
        print(f"\nMarks: {marks}")
        print(f"Grade: {grade}")
        
    except ValueError:
        print("Error: Please enter a valid number")


if __name__ == "__main__":
    main()
