# Assignment 7: Functions (def, parameters, return)
#
# In assignment 6 you wrote loops to process a list of test cases and
# results. Some of that logic - like calculating a pass percentage - is
# something you'll want to reuse again and again. Functions let you give a
# block of code a name and call it whenever you need it.
#
# Quick reference:
#   def greet(name):                 # define a function with one parameter
#       return "Hello, " + name      # send a value back to the caller
#
#   message = greet("Swaraj")        # call it and store the returned value
#   print(message)                   # -> Hello, Swaraj
#
# print() vs return:
#   print() only shows a value on the screen.
#   return hands the value back so the caller can store it or use it further.
#   A function with no return statement gives back None.

# TODO 1:
# Write a function called print_banner() that takes no parameters and
# prints:
#   ==============================
#   Test Execution Report
#   ==============================
# Call it once.


# Step 1: Define a function with no parameters
def print_banner():

    # Step 2: Print the test execution report banner
    print("==============================")
    print("Test Execution Report")
    print("==============================")


# Step 3: Call the function
print_banner()



# TODO 2:
# Write a function called calculate_pass_percentage(passed, total) that
# RETURNS (not prints) the pass percentage as a float:
#   passed / total * 100
# If total is 0, return 0.0 instead (dividing by zero would crash).
# Call it with (8, 10) and with (0, 0), store each result in a variable,
# and print both.


# Step 1: Define a function with two parameters
def calculate_pass_percentage(passed, total):

    # Step 2: Check whether total is zero
    if total == 0:
        return 0.0

    else:
        # Step 3: Calculate and return the pass percentage
        return passed / total * 100


# Step 4: Call the function with (8, 10)
result1 = calculate_pass_percentage(8, 10)

# Step 5: Call the function with (0, 0)
result2 = calculate_pass_percentage(0, 0)


# Step 6: Print both results
print("Pass percentage:", result1)
print("Pass percentage:", result2)


# TODO 3:
# Write a function called get_status(pass_percentage) that RETURNS a string
# using the same rules as assignment 5:
#   - 90 or above -> "Excellent"
#   - 70 up to 89.99 -> "Good"
#   - below 70 -> "Needs attention"
# Call it with 95, 75 and 40 and print each result.


# Step 1: Define a function with one parameter
def get_status(pass_percentage):

    # Step 2: Check whether pass percentage is 90 or above
    if pass_percentage >= 90:
        return "Excellent"

    # Step 3: Check whether pass percentage is 70 or above
    elif pass_percentage >= 70:
        return "Good"

    # Step 4: If percentage is below 70
    else:
        return "Needs attention"


# Step 5: Call the function with different percentages
result1 = get_status(95)
result2 = get_status(75)
result3 = get_status(40)


# Step 6: Print all results
print("Status:", result1)
print("Status:", result2)
print("Status:", result3)



# TODO 4:
# Write a function called count_results(results) that takes a list like:
#   ["pass", "fail", "pass", "pass", "fail"]
# Loop over it, count the passes and fails, and RETURN both counts:
#   return passed_count, failed_count
# When calling it, unpack both values at once:
#   passed, failed = count_results(test_results)
# Print both counts.


# Step 1: Create a list containing test results
test_results = ["pass", "fail", "pass", "pass", "fail"]

# Step 2: Define a function that accepts a list
def count_results(results):

    # Step 3: Initialize two counter variables
    passed_count = 0
    failed_count = 0

    # Step 4: Loop through all the test results
    for result in results:

        # Step 5: Check whether the result is pass or fail
        if result == "pass":
            passed_count = passed_count + 1

        else:
            failed_count = failed_count + 1

    # Step 6: Return both counts
    return passed_count, failed_count


# Step 7: Call the function and unpack both returned values
passed, failed = count_results(test_results)

# Step 8: Print both counts
print("Passed tests:", passed)
print("Failed tests:", failed)



# TODO 5:
# Put it all together. Using the functions from TODOs 1-4:
#   - Create test_results = ["pass", "fail", "pass", "pass", "pass"]
#   - Call print_banner()
#   - Get passed/failed with count_results()
#   - Get the percentage with calculate_pass_percentage()
#   - Get the status with get_status()
#   - Print one summary line with an f-string, e.g.:
#     "Passed: 4, Failed: 1, Pass percentage: 80.0% -> Good"
# Notice how short this part becomes once the logic lives in functions.


# Step 1: Define a function to print the report banner
def print_banner():
    print("==============================")
    print("Test Execution Report")
    print("==============================")


# Step 2: Define a function to count passed and failed tests
def count_results(results):
    passed_count = 0
    failed_count = 0

    for result in results:
        if result == "pass":
            passed_count = passed_count + 1
        else:
            failed_count = failed_count + 1

    return passed_count, failed_count


# Step 3: Define a function to calculate pass percentage
def calculate_pass_percentage(passed, total):
    if total == 0:
        return 0.0
    else:
        return passed / total * 100


# Step 4: Define a function to get the test execution status
def get_status(pass_percentage):
    if pass_percentage >= 90:
        return "Excellent"
    elif pass_percentage >= 70:
        return "Good"
    else:
        return "Needs attention"


# Step 5: Create the test results list
test_results = ["pass", "fail", "pass", "pass", "pass"]


# Step 6: Call the banner function
print_banner()


# Step 7: Get the passed and failed test counts
passed, failed = count_results(test_results)


# Step 8: Calculate the pass percentage
percentage = calculate_pass_percentage(passed, len(test_results))


# Step 9: Get the execution status
status = get_status(percentage)


# Step 10: Print the final summary using an f-string
print(f"Passed: {passed}, Failed: {failed}, Pass percentage: {percentage}% -> {status}")


# TODO 6 (bonus):
# Write a function called log_result(test_name, result="pass") that prints:
#   "[PASS] login_test"   or   "[FAIL] logout_test"
# (hint: result.upper() gives "PASS"/"FAIL")
# The parameter result has a default value of "pass", so you can call it
# without it. Call it like this and check the output:
#   log_result("login_test")
#   log_result("logout_test", "fail")
#
# Reminder: keep this file to runnable Python only. If you want to share
# your terminal output, paste it inside comments (# ...) or in a separate
# notes file.


def log_result(test_name, result="pass"):
    print(f"[{result.upper()}] {test_name}")


log_result("login_test")
log_result("logout_test", "fail")


# Review (Swati): Excellent. All 6 TODOs are correct, including the bonus.
# Output checked: 80.0 and 0.0 for the pass percentage (the total == 0 guard
# works), Excellent / Good / Needs attention for 95 / 75 / 40, 3 passed and
# 2 failed, the summary "Passed: 4, Failed: 1, Pass percentage: 80.0% ->
# Good", and [PASS] login_test / [FAIL] logout_test for the default
# parameter. Every function uses return (not print) where asked, and you
# unpacked two return values with passed, failed = count_results(...).
#
# One improvement: in TODO 5 you defined print_banner, count_results,
# calculate_pass_percentage and get_status a second time. That isn't
# needed. Functions defined once (in TODOs 1-4) can be called anywhere
# below, and that reuse is the whole point of writing functions. TODO 5 could
# be just the test_results list plus the 5 calls and the print.
