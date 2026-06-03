from functions.run_python_file import run_python_file

def run_tests():
    print("--- Running Python Process Execution Tests ---\n")
    
    # 1. Test running main.py without arguments (Usage details)
    print('Case 1: Running "main.py" without args')
    print("------------------------------------------")
    print(run_python_file("calculator", "main.py"))
    print("------------------------------------------\n")
    
    # 2. Test running main.py with an expression argument
    print('Case 2: Running "main.py" with ["3 + 5"]')
    print("------------------------------------------")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print("------------------------------------------\n")
    
    # 3. Test running the test suite file
    print('Case 3: Running "tests.py"')
    print("------------------------------------------")
    print(run_python_file("calculator", "tests.py"))
    print("------------------------------------------\n")
    
    # 4. Security Check: Path breakout attempt
    print('Case 4: Attempting directory escape via "../main.py"')
    print(f"-> {run_python_file('calculator', '../main.py')}\n")
    
    # 5. Integrity Check: File does not exist
    print('Case 5: Executing missing file "nonexistent.py"')
    print(f"-> {run_python_file('calculator', 'nonexistent.py')}\n")
    
    # 6. Integrity Check: File exists but isn't a python extension
    print('Case 6: Executing non-python script file "lorem.txt"')
    print(f"-> {run_python_file('calculator', 'lorem.txt')}")

if __name__ == "__main__":
    run_tests()