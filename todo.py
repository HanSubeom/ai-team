# todo.py - simple to-do list
tasks = []

while True:
    command = input("add / show / quit / done: ")

    if command == "add":
        task = input("New task: ")
        tasks.append(task)
        print("Added:", task)
    elif command == "show":
        for i, task in enumerate(tasks, start=1):
            print(i, task)
    elif command == "quit":
        print("Total tasks:", len(tasks))
        break
    elif command == "done":
        number = int(input("Task number: "))
        removed = tasks.pop(number - 1)
        print("Done:", removed)
    else:
        print("Unknown command")
