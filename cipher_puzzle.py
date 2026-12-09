
from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle): #inherit from Escapepuzzle >-<
    def __init__(self):
        super().__init__("Cipher Terminal", "PISAY")

    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====")
        print(" \n Decode the encrypted message:")
        print("QJTBZ")
        print("\n Hint:")
        print("Move each letter one position backward in the alphabet! >-<")

    def check_answer(self, user_answer):

        if self.get_status() or self.is_locked_out():
            return False

        yay_answer = user_answer
        if self.is_correct(yay_answer):
            self.mark_solved
            return True
        else:
            self.record_attempt
            return False
