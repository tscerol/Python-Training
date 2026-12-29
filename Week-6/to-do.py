

def add_task(todo):
    return todo.append(str(input('Type a task you would like to add and press Enter when you are done.')))

def show_task(todo):
    for i, v in enumerate(todo, start=1):
        print(f'{i}: {v}')
    print('\n')

def remove_task(todo):
    print('Enter the number of which task you would like to delete')
    show_task(todo)
    choice = int(input()) - 1
    if todo[choice]:
        todo.pop(choice)
        show_task(todo)
    else:
        print('That number is not within the todo list')

def update_list(todo):
    show_task()
    choice = int(input('Give the number of where you would like to insert your new-')



def menu():
    choice = ''
    t_list = []
    while choice != '6':

        print('1: Add a task.')
        print('2: Show all tasks.')
        print('3: Remove a task by number.')
        print('4: Move a task up or down.')
        print('5: Clear completed tasks.')
        print('6: Quit.')
        choice = (input('Please select one of the options above:'))
        if choice == '1':
            add_task(t_list)
            print(t_list)
        elif choice == '2':
            show_task(t_list)
        elif choice == '3':
            remove_task(t_list)
        elif choice == '4':
            update_list(t_list) 
        elif choice == '5':
            t_list.clear()
            show(t_list)
        elif choice == '6':
            print('Goodbye')
        else:
            print('That is not within the options')










menu()














