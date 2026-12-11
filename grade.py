# Convert a score to a letter grade
score = int(input("Enter your score (0-100): "))

if score < 0 or score > 100:
    print("Invalid score")

elif score >= 90:
    grade = "A"
    print(f"Score: {score}, Grade: {grade}")
elif score >= 80:
    grade = "B"
    print(f"Score: {score}, Grade: {grade}")
elif score >= 70:
    grade = "C"
    print(f"Score: {score}, Grade: {grade}")
elif score >= 60:
    grade = "D"
    print(f"Score: {score}, Grade: {grade}")
else:
    grade = "F"
    print(f"Score: {score}, Grade: {grade}")