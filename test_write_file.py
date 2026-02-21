from functions.write_file import write_file

def print_output(test_case, test_no):
    print(f"Test {test_no} -----------------------------")
    dir, file, content  = test_case
    output = write_file(dir, file, content)
    print(output)
    print()
    print()

for i, test_case in enumerate([("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
                                ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
                                  ("calculator", "/tmp/temp.txt", "this should not be allowed")]):
    print_output(test_case, i)