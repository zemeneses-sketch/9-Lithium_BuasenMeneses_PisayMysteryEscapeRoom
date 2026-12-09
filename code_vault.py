from escape_puzzle import EscapePuzzle


class CodeVault(EscapePuzzle):
    def __init__(self):
        super().__init__("Final Security Lock", "5152")
        self.solved = False
        self.attempts = 0
        self.max_attempts = 4


    def display_puzzle(self):
        print("===== FINAL SECURITY LOCK =====")
        print("Combine the following clues:")
        print("1. Number of letters in the decoded message from Puzzle 1.")
        print("2. Original security code from Puzzle 2.")
        print("3. Number of puzzles before this vault.")
        print("Enter the final four-digit code.")


    def check_answer(self, user_answer):
        if self.solved or self.attempts >= self.max_attempts:
            return False


        yay_answer = str(user_answer).strip()


        if len(yay_answer) != 4 or not yay_answer.isdigit():
            self.attempts += 1
            return False


        if yay_answer == str(self.answer):
            self.solved = True
            return True
        else:
            self.attempts += 1
            return False

