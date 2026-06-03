from functions.get_file_content import get_file_content

def run_tests():
    print("--- Running File Content Retrieval Tests ---\n")
    
    # 1. Test massive file truncation
    print("Testing lorem.txt truncation:")
    result_lorem = get_file_content("calculator", "lorem.txt")
    print(f"  lorem.txt length: {len(result_lorem)}")
    print(f"  lorem.txt truncated: {'truncated' in result_lorem}\n")
    
    # 2. Test reading valid file in root
    print('get_file_content("calculator", "main.py"):')
    print("------------------------------------------")
    print(get_file_content("calculator", "main.py"))
    print("------------------------------------------\n")
    
    # 3. Test reading valid file in nested package
    print('get_file_content("calculator", "pkg/calculator.py"):')
    print("------------------------------------------")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print("------------------------------------------\n")
    
    # 4. Test directory breakout security guardrail
    print('get_file_content("calculator", "/bin/cat"):')
    result_escape = get_file_content("calculator", "/bin/cat")
    print(f"  Result: {result_escape}\n")
    
    # 5. Test non-existent file handling
    print('get_file_content("calculator", "pkg/does_not_exist.py"):')
    result_missing = get_file_content("calculator", "pkg/does_not_exist.py")
    print(f"  Result: {result_missing}")

if __name__ == "__main__":
    run_tests()