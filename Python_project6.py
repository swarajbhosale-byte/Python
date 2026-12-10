# Assignment 6: Lists and loops (for / while)
#
# In assignment 5 you used if/elif/else to make decisions about a single
# value. Real test runs have many test cases, so now you'll store several
# values in a list and use loops to process them one by one.
#
# Quick reference:
#   test_names = ["login_test", "logout_test"]   # a list
#   test_names[0]          -> "login_test"       # first item (index starts at 0)
#   len(test_names)        -> 2                  # number of items
#   test_names.append("x") -> adds "x" to the end
#   for name in test_names:                      # loop over every item
#       print(name)

# TODO 1:
# Create a list called test_cases with these five test names:
#   "login_test", "logout_test", "signup_test", "search_test", "checkout_test"
# Print the whole list, then print the first and the last item
# (hint: the last item is at index -1), then print how many test cases
# there are using len().


# Step 1: Create a list containing five test case names
test_cases = ["login_test", "logout_test", "signup_test", "search_test", "checkout_test"]

# Step 2: Print the complete list
print("All test cases:", test_cases)

# Step 3: Print the first test case (index 0)
print("First test case:", test_cases[0])

# Step 4: Print the last test case (index -1)
print("Last test case:", test_cases[-1])

# Step 5: Count the total number of test cases
print("Total number of test cases:", len(test_cases))



# TODO 2:
# Use a for loop to print each test case on its own line, numbered from 1:
#   1. login_test
#   2. logout_test
#   ...
# (hint: keep a counter variable, or look up enumerate(test_cases, 1))


# Step 1: Create a list of test cases
test_cases = ["login_test", "logout_test", "signup_test", "search_test", "checkout_test"]

# Step 2: Create a counter variable
counter = 1

# Step 3: Use a for loop to print each test case with numbering
for name in test_cases:
    print(counter, ".", name)

    # Increase the counter by 1
    counter = counter + 1


# TODO 3:
# Create a second list called test_results with these values, in the same
# order as test_cases:
#   "pass", "fail", "pass", "pass", "fail"
# Loop over both lists together (use range(len(test_cases)) and an index,
# or look up zip()) and print a line for each test, e.g.:
#   login_test -> pass
# Use an if/else inside the loop so failed tests print with a warning:
#   logout_test -> FAIL  <-- needs investigation


# Step 1: Create the first list containing test case names
test_cases = ["login_test", "logout_test", "signup_test", "search_test", "checkout_test"]

# Step 2: Create the second list containing test results
test_results = ["pass", "fail", "pass", "pass", "fail"]

# Step 3: Loop through both lists using their indexes
for i in range(len(test_cases)):

    # Step 4: Check whether the test result is pass or fail
    if test_results[i] == "pass":

        print(test_cases[i], "->", "PASS")

    else:

        print(test_cases[i], "->", "FAIL  <-- needs investigation")



# TODO 4:
# Count how many tests passed and how many failed using a for loop and two
# counter variables (passed_count, failed_count). Then calculate the pass
# percentage as a float:
#   pass_percentage = passed_count / len(test_results) * 100
# Print a summary line using an f-string, e.g.:
#   "Passed: 3, Failed: 2, Pass percentage: 60.0%"


# Step 1: Create a list containing test results
test_results = ["pass", "fail", "pass", "pass", "fail"]

# Step 2: Create two counter variables
passed_count = 0
failed_count = 0

# Step 3: Use a for loop to check each test result
for result in test_results:

    if result == "pass":
        passed_count = passed_count + 1

    else:
        failed_count = failed_count + 1

# Step 4: Calculate the pass percentage
pass_percentage = passed_count / len(test_results) * 100

# Step 5: Print the final test execution summary
print(f"Passed: {passed_count}, Failed: {failed_count}, Pass percentage: {pass_percentage}%")


# TODO 5:
# Use a while loop to let the user add new test cases at runtime:
#   - Ask "Enter a new test case name (or 'done' to finish): "
#   - If they type "done" (case-insensitive), stop the loop
#   - Otherwise append the name to test_cases
# After the loop ends, print the updated list and its new length.


# Step 1: Create a list containing existing test cases
test_cases = ["login_test", "logout_test", "signup_test", "search_test", "checkout_test"]

# Step 2: Use a while loop to accept new test cases
while True:

    # Ask the user to enter a new test case name
    new_test = input("Enter a new test case name (or 'done' to finish): ")

    # Step 3: Check whether the user wants to stop
    if new_test.lower() == "done":
        break

    # Step 4: Add the new test case to the list
    test_cases.append(new_test)

# Step 5: Print the updated list
print("Updated test cases:", test_cases)

# Step 6: Print the new total number of test cases
print("Total test cases:", len(test_cases))


# TODO 6 (bonus):
# Build a new list called failed_tests that contains only the names of the
# tests whose result is "fail" (loop + if + append). Print it.
# If failed_tests is empty, print "All tests passed!" instead.
#
# Reminder from assignment 4: keep this file to runnable Python only. If you
# want to share your terminal output, paste it inside comments (# ...) or in
# a separate notes file.


# Step 1: Create a list of test case names
test_cases = ["login_test", "logout_test", "signup_test", "search_test", "checkout_test"]

# Step 2: Create a list of test results
test_results = ["pass", "fail", "pass", "pass", "fail"]

# Step 3: Create an empty list to store failed test cases
failed_tests = []

# Step 4: Loop through both lists using indexes
for i in range(len(test_cases)):

    # Step 5: Check whether the test result is fail
    if test_results[i] == "fail":

        # Add the failed test case name to the new list
        failed_tests.append(test_cases[i])

# Step 6: Check whether the failed_tests list is empty
if len(failed_tests) == 0:
    print("All tests passed!")

else:
    print("Failed test cases:", failed_tests)


# Review (Swati): All 6 TODOs are done and correct, and the output matches
# what was asked: list basics, numbered list, PASS/FAIL with warnings, the
# summary line (Passed: 3, Failed: 2, Pass percentage: 60.0%), the while
# loop that stops on "done"/"DONE", and the failed_tests bonus. Nice use of
# break in the while loop and of len(failed_tests) == 0 for the empty check.
#
# Small improvements:
# - TODO 2: print(counter, ".", name) puts spaces around the dot:
#   "1 . login_test". To get "1. login_test", use an f-string:
#   print(f"{counter}. {name}"), or try enumerate(test_cases, 1).
# - You re-create test_cases / test_results at the start of almost every
#   TODO. Since they're already defined above, you can just reuse them.
#   Less repetition means fewer places for a typo to sneak in.
# - TODO 5 (tester's mindset): if the user just presses Enter, an empty
#   name "" gets added to the list. Try adding a check like
#   "if new_test.strip() == '':" to skip empty names.
