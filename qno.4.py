'''4. Write a program to simulate a basic stack and queue using a list. Provide options to
push, pop (stack), enqueue, and dequeue (queue)'''
def simulate_stack_queue():
    stack = []
    queue = []

    while True:
        print("\n--- Stack and Queue Simulation ---")
        print("1. Stack Push")
        print("2. Stack Pop")
        print("3. Queue Enqueue")
        print("4. Queue Dequeue")
        print("5. Display Stack")
        print("6. Display Queue")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            item = input("Enter item to push onto stack: ")
            stack.append(item)
            print(f"'{item}' pushed onto stack.")
        elif choice == '2':
            if stack:
                popped_item = stack.pop()
                print(f"'{popped_item}' popped from stack.")
            else:
                print("Stack is empty.")
        elif choice == '3':
            item = input("Enter item to enqueue into queue: ")
            queue.append(item)
            print(f"'{item}' enqueued into queue.")
        elif choice == '4':
            if queue:
                dequeued_item = queue.pop(0)  # pop(0) removes from the beginning
                print(f"'{dequeued_item}' dequeued from queue.")
            else:
                print("Queue is empty.")
        elif choice == '5':
            print("Current Stack:", stack)
        elif choice == '6':
            print("Current Queue:", queue)
        elif choice == '7':
            print("Exiting simulation.")
            break
        else:
            print("Invalid choice. Please try again.")


simulate_stack_queue()




















