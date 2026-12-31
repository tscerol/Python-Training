
def add_task(todo):
    response = input("What would you like to add: ")

    return todo.append(response)

def show_tasks(todo):
    for i, v in enumerate(todo, start=1):
        print(i, v)

def remove_task(todo):
    response = int(input("Put the number of the task you'd like to remove")) - 1
    show_tasks(todo)
    todo.pop(response)
    return todo

def move_task(todo):
    show_tasks(todo)
    first = int(input("What number would you like to move?")) - 1
    second = int(input("Where would you like to move it?")) - 1

    todo[first], todo[second] = todo[second], todo[first]
    return todo
def menu():
    todo = []
    response = ''

    while response != '6':
        
        print('1. Add task')
        print('2. Show all tasks')
        print('3. Remove tasks.')
        print('4. Move tasks up or down')
        print('5. Clear tasks.')
        print('6. Quit.')

        response = input("Enter the number of what you'd like to do: ")

        if response == '1':
            add_task(todo)
            print(todo)
        elif response == '2':
            show_tasks(todo)
        elif response == '3':
            remove_task(todo)
            show_tasks(todo)
        elif response == '4':
            move_task(todo)
            show_tasks(todo)
        elif response == '5':
            todo.clear()
            show_tasks(todo)
menu()
