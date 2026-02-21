from functions.get_file_content import get_file_content


def print_output(test_case, test_no):
    print(f"Test {test_no} -----------------------------")
    dir, file = test_case
    output = get_file_content(dir, file)
    print(f"NUM CHARS: {len(output)}")
    print(output[:])
    print()
    print()

for i, test_case in enumerate([("calculator", "main.py"), ("calculator", "pkg/calculator.py"),
                                ("calculator", "/bin/cat"), ("calculator", "pkg/does_not_exist.py")]):
    print_output(test_case, i)




