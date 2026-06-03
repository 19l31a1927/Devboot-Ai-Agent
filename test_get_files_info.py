from functions.get_files_info import get_files_info

def run_tests():
    # 1. Test current directory
    print('get_files_info("calculator", "."):')
    print("Result for current directory:")
    res1 = get_files_info("calculator", ".")
    # Indent the output block slightly for clean formatting
    print("\n".join(f"  {line}" for line in res1.splitlines()))
    print()
    
    # 2. Test 'pkg' subdirectory
    print('get_files_info("calculator", "pkg"):')
    print("Result for 'pkg' directory:")
    res2 = get_files_info("calculator", "pkg")
    print("\n".join(f"  {line}" for line in res2.splitlines()))
    print()
    
    # 3. Test escaping via root /bin
    print('get_files_info("calculator", "/bin"):')
    print("Result for '/bin' directory:")
    res3 = get_files_info("calculator", "/bin")
    print(f"    {res3}")
    print()
    
    # 4. Test escaping via directory traversal
    print('get_files_info("calculator", "../"):')
    print("Result for '../' directory:")
    res4 = get_files_info("calculator", "../")
    print(f"    {res4}")

if __name__ == "__main__":
    run_tests()