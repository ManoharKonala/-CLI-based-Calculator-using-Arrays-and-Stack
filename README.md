# Calculator Data Structures: Array and Stack Implementation

This project demonstrates how core Data Structures and Algorithms (DSA)—specifically **Arrays** and **Stacks**—are practically used within a Calculator application. It contains two distinct implementations to showcase different concepts.

## 1. Advanced RPN Calculator (`cccc.py`)
This script uses arrays and stacks to parse, organize, and evaluate complex mathematical expressions (e.g., `(5 + 3) * 2`).

### How it uses Data Structures:
*   **Token Array (`token_array`)**: The raw input string is parsed into a dynamic array of distinct string tokens (numbers, operators, parentheses) to make it machine-readable.
*   **Operator Stack (`operator_stack`)**: Utilizes the **Shunting-Yard algorithm** to hold operators `+ - * / ^ ( )` based on precedence. Higher precedence operators get popped off the stack before lower ones, enforcing proper order of operations (PEMDAS/BODMAS).
*   **RPN Output Array (`rpn_output_array`)**: The result of the Shunting-Yard algorithm, organizing tokens into Reverse Polish Notation (e.g. `5 3 + 2 *`).
*   **Operand Stack (`operand_stack`)**: Used during evaluation. It pushes numbers onto the stack. When it hits an operator in the `rpn_output_array`, it pops the last two numbers, applies the calculation, and pushes the result back onto the stack.
*   **Calculation History Stack (`calculation_history_stack`)**: A persistent stack storing the sequence of equations run by the user. It supports "undoing" the last action by popping the most recent equation off the history.

## 2. Basic History Calculator (`cli.py`)
This script demonstrates how to manually construct a custom `Stack` class built on top of an underlying `Array`.

### How it uses Data Structures:
*   **Custom `ActionHistoryStack` Class**: 
    *   **Internal Array (`history_array`)**: The stack uses a standard Python list (array) as its backbone storage mechanism.
    *   **Capacity Limit**: It implements a fixed capacity logic by popping from index `0` of the array when full, ensuring memory isn't wasted on very old calculations.
    *   **LIFO Principle (Last-In-First-Out)**: Implements standard stack methods like `push()`, `pop()`, and `peek()` entirely on top of the `history_array`.
*   **Interactive Menu**: The user can perform simple atomic calculations, which are instantly pushed onto the `ActionHistoryStack`. Users can pop items off the stack to "undo" them, or print the internal array to view the full log.

## Running the Examples
You can run either script directly in the terminal:
```bash
python cccc.py
python cli.py
```
