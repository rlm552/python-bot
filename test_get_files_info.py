from functions.get_files_info import get_files_info


print("Running Test 1 -------------------------")
get_files_info("calculator", ".")
print()
print()
print("Running Test 2 -------------------------")
print()
print()

get_files_info("calculator", "pkg")
print("Running Test 3 -------------------------")
print()
print()

get_files_info("calculator", "/bin")
print("Running Test 4-------------------------")
print()
print()

get_files_info("calculator", "../")
