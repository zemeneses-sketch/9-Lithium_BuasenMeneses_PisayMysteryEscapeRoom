# Pisay Mystery Escape Room

## Project Description
Pisay Mystery Escape Room is a text-based Python Object-Oriented Programming (OOP) escape room game set in the computer laboratory of Philippine Science High School - Cordillera Administrative Region Campus. After a sudden system lockdown traps two students inside the laboratory, players must solve three sequential security challenges before running out of attempts:

1. Cipher Terminal – Decode an encrypted message using a Caesar shift cipher.
2. Logic Console – Solve a mathematical equation to recover the original security code.
3. Final Security Lock – Combine clues from the previous challenges to unlock the laboratory exit.

Each puzzle allows up to three incorrect attempts. Reaching three incorrect attempts permanently locks that puzzle for the current session.

## Object-Oriented Programming Concepts Demonstrated
- **Encapsulation:** Private attributes (`_answer`, `_solved`, `_attempts`) controlled via status, attempt, and validation methods in `EscapePuzzle`.
- **Inheritance:** `CipherPuzzle`, `LogicPuzzle`, and `CodeVault` inherit shared attributes and helpers from `EscapePuzzle`.
- **Method Overriding:** Each subclass customizes `display_puzzle()` and `check_answer()` for its specific challenge and input rules.
- **Polymorphism:** `run_puzzle(puzzle)` executes any puzzle object through its overridden methods without per-puzzle runner functions.
- **Abstraction:** `EscapePuzzle` uses `ABC` and `@abstractmethod` as a blueprint and is not instantiated directly.

## Project Structure
- `escape_puzzle.py` – Abstract parent class `EscapePuzzle`
- `cipher_puzzle.py` – `CipherPuzzle` subclass (`PISAY`)
- `logic_puzzle.py` – `LogicPuzzle` subclass (`15`)
- `code_vault.py` – `CodeVault` subclass (`5152`)
- `game_system.py` – Puzzle instances, game loop helpers, progress/attempt views, and `run_puzzle()`
- `main.py` – Main interactive menu entry point


## How to Run the Program
1. Ensure Python 3 is installed on your computer.
2. Clone or download this repository and open the PisayMysteryEscapeRoom folder in your terminal or Visual Studio Code.
3. Run the main program using python main.py
4. Follow the on-screen menu options (1 to view puzzle progress, 2 to solve the current puzzle, 3 to view incorrect attempts, or 4 to exit).

## Individual Contributions
### Developer A (Zhoe Azillanne E. Meneses):
* Set up the shared GitHub repository and branch workflow (feature-puzzle-classes).
* Implemented the abstract parent class EscapePuzzle in escape_puzzle.py.
* Developed CipherPuzzle (cipher_puzzle.py) and LogicPuzzle (logic_puzzle.py), including input normalization and ValueError exception handling.
* Participated in code reviews, merge conflict resolution, and Git recovery/rollback demonstrations.

### Developer B (Julian Jesse A. Buasen):
* Developed CodeVault (code_vault.py) with four-digit numeric validation (feature-escape-system).
* Implemented the polymorphic game system functions (run_puzzle(), get_current_puzzle(), view_progress(), view_attempts(), and solve_current_puzzle()) in game_system.py.
* Built the interactive main menu loop in main.py.
* Participated in code reviews, merge conflict resolution, and end-to-end program testing.
