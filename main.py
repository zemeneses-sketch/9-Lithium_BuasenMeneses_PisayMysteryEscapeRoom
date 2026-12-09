from game_system import view_progress, solve_current_puzzle, view_attempts




def main():
    while True:
        print("====================================")
        print("|     PISAY MYSTERY ESCAPE ROOM    |")
        print("====================================")
        print("| 1. View Puzzle Progress          |")
        print("| 2. Solve Current Puzzle          |")
        print("| 3. View Incorrect Attempts       |")
        print("| 4. Exit Game                     |")
        print("====================================")


        choice = input("Enter your choice: ").strip()
        print()


        while choice not in ["1", "2", "3", "4"]:
            print("Invalid choice. Please select a valid option.")
            choice = input("Enter your choice: ").strip()
            print()


        if choice == "1":
            view_progress()
        elif choice == "2":
            solve_current_puzzle()
        elif choice == "3":
            view_attempts()
        elif choice == "4":
            print("Thank you for playing Pisay Mystery Escape Room!")
            break




if __name__ == "__main__":
    main()
