# Print one multiplication table chosen by the user
dan = int(input("Which table? (2-9): "))

if dan < 2 or dan > 9:
    print("Only 2-9")
else:
    for i in range(1, 10):
        print(f"{dan} x {i} = {dan * i}")

