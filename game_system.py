from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault


cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()


escape_puzzles = [
    cipher_terminal,
    logic_console,
    final_vault
]




def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.solved:
            return puzzle
    return None




def view_progress():
    print("===== PUZZLE PROGRESS =====")
    found_unsolved = False


    for index, puzzle in enumerate(escape_puzzles, start=1):
        if puzzle.solved:
            status = "SOLVED"
        elif not found_unsolved:
            found_unsolved = True
            if puzzle.attempts >= 3:
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"
        else:
            status = "LOCKED"


        print(f"{index}. {puzzle.name} - {status}")
    print()




def view_attempts():
    print("===== INCORRECT ATTEMPTS =====")
    total_attempts = 0


    for puzzle in escape_puzzles:
        print(f"{puzzle.name}: {puzzle.attempts}")
        total_attempts += puzzle.attempts


    print("----------------------------")
    print(f"Total Incorrect Attempts: {total_attempts}\n")




def run_puzzle(puzzle):
    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")
    is_correct = puzzle.check_answer(user_answer)


    if is_correct:
        print(f"Access Granted! {puzzle.name} solved!\n")
    else:
        print("Incorrect answer!")
        max_tries = getattr(puzzle, "max_attempts", 3)
        remaining = max(0, max_tries - puzzle.attempts)
        print(f"Incorrect attempts: {puzzle.attempts} | Remaining attempts: {remaining}")


        if puzzle.attempts == 3:
            print("SECURITY WARNING: Maximum incorrect attempts (3) reached! Puzzle is SECURITY LOCKED.")
        print()


    return is_correct




def solve_current_puzzle():
    current_puzzle = get_current_puzzle()


    if current_puzzle is None:
        print("CONGRATULATIONS! All puzzles are solved. You have escaped the room!\n")
        return


    max_tries = getattr(current_puzzle, "max_attempts", 3)
    if current_puzzle.attempts >= max_tries:
        print(f"SECURITY WARNING: {current_puzzle.name} is SECURITY LOCKED due to too many incorrect attempts!\n")
        return


    solved = run_puzzle(current_puzzle)


    if solved:
        next_puzzle = get_current_puzzle()
        if next_puzzle is not None:
            print(f"Next puzzle is now AVAILABLE: {next_puzzle.name}\n")
        else:
            print("CONGRATULATIONS! All puzzles are solved. You have escaped the room!\n")
    else:
        print("Returning to the main menu...\n")


