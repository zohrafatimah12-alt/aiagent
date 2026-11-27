
from functions.run_python_file import run_python_file


def main():
    print('--- Run calculator without arguments ---')
    print(run_python_file("calculator", "main.py"))

    print('\n--- Run calculator with "3 + 5" ---')
    print(run_python_file("calculator", "main.py", ["3 + 5"]))

    print("\n--- Run calculator tests ---")
    print(run_python_file("calculator", "tests.py"))

    print("\n--- Try to execute outside working directory ---")
    print(run_python_file("calculator", "../main.py"))

    print("\n--- Try nonexistent file ---")
    print(run_python_file("calculator", "nonexistent.py"))

    print("\n--- Try non-Python file ---")
    print(run_python_file("calculator", "lorem.txt"))


if __name__ == "__main__":
    main()
