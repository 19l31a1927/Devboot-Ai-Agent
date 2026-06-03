from functions.write_file import write_file

def run_tests():
    print("--- Running File Write Operation Tests ---\n")
    
    # 1. Overwrite existing file within the root directory
    print('Case 1: Overwriting "lorem.txt"')
    res1 = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(f"-> {res1}\n")
    
    # 2. Create a brand new file inside a nested path structure
    print('Case 2: Writing to "pkg/morelorem.txt" (auto-creates parents if missing)')
    res2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(f"-> {res2}\n")
    
    # 3. System escape target directory restriction
    print('Case 3: Attempting directory escape to "/tmp/temp.txt"')
    res3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(f"-> {res3}\n")

if __name__ == "__main__":
    run_tests()