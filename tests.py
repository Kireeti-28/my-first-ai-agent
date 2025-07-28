from functions.get_files_info import get_files_info

def test_current_directory():
    result = get_files_info("calculator", ".")
    print("Result for current directory:")
    print(result)

def test_pkg_directory():
    result = get_files_info("calculator", "pkg")
    print("Result for 'pkg' directory:")
    print(result)

def test_nonexistent_directory():
    result = get_files_info("calculator", "/bin")
    print("Result for '/bin' directory:")
    print(result)

def test_outside_working_directory():
    result = get_files_info("calculator", "../")
    print("Result for '../' directory")
    print(result)

if __name__ == "__main__":
    test_current_directory()
    test_pkg_directory()
    test_nonexistent_directory()
    test_outside_working_directory()