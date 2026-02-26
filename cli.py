class ActionHistoryStack:
    def __init__(self, capacity):
        self.capacity = capacity
        self.history_array = []

    def push(self, value):
        if len(self.history_array) >= self.capacity:
            self.history_array.pop(0) # Remove oldest if full to make room
        self.history_array.append(value)

    def pop(self):
        return self.history_array.pop() if self.history_array else None

    def peek(self):
        return self.history_array[-1] if self.history_array else "No history"

    def is_empty(self):
        return len(self.history_array) == 0

# --- Calculator Logic ---
session_history_stack = ActionHistoryStack(10) # Stores last 10 calculations

def calculate(a, b, op):
    if op == '+': res = a + b
    elif op == '-': res = a - b
    elif op == '*': res = a * b
    elif op == '/': res = a / b if b != 0 else "Error (Div by 0)"
    else: return None
    
    # Format the step as a string and push to stack
    entry = f"{a} {op} {b} = {res}"
    session_history_stack.push(entry)
    return res

while True:
    print(f"\n[ Last Action: {session_history_stack.peek()} ]")
    print("1. Calculate  2. View Full History  3. Undo Last  4. Exit")
    choice = input("Choice: ")

    if choice == '1':
        try:
            num1 = float(input("First number: "))
            op = input("Operator (+, -, *, /): ")
            num2 = float(input("Second number: "))
            print(f"Result: {calculate(num1, num2, op)}")
        except ValueError:
            print("❌ Invalid input!")

    elif choice == '2':
        print("\nCALCULATION LOG (Stack View)")
        if session_history_stack.is_empty():
            print("Empty")
        else:
            # We iterate through the internal array to show history
            for i, entry in enumerate(session_history_stack.history_array):
                print(f"Step {i+1}: {entry}")

    elif choice == '3':
        removed = session_history_stack.pop()
        print(f"Deleted from history: {removed}" if removed else "Nothing to undo")

    elif choice == '4':
        break