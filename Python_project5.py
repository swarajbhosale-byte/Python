# Assignment 5: Conditionals (if / elif / else)
#
# In assignment 4 you collected tester_name, test_cases_executed,
# pass_percentage, and automation_ready_input using input().
# Now you'll use conditionals to make decisions based on values like these.
#
# Reminder: input() always returns a string - cast with int()/float() where
# the TODOs below need a number.

# TODO 1:
# Ask the user to enter the pass percentage (input + float()).
# Store it in pass_percentage, then use if/elif/else to print a message:
#   - 90 or above       -> "Excellent pass rate!"
#   - 70 up to 89.99    -> "Good pass rate, but room for improvement."
#   - below 70          -> "Pass rate needs attention."


pass_percentage = float(input("Enter the pass percentage: "))

if pass_percentage >= 90:
    print("Excellent pass rate!")

elif pass_percentage >= 70:
    print("Good pass rate, but room for improvement.")

else:
    print("Pass rate needs attention.")



# TODO 2:
# Ask "Is automation ready? (yes/no): " using input().
# Store the raw answer in automation_ready_input.
# Convert it to a real boolean named automation_ready:
#   - True if the user typed "yes" (case-insensitive)
#   - False otherwise
# Print automation_ready and print(type(automation_ready)) to confirm it's
# an actual bool now, not just a string.


automation_ready_input = input("Is automation ready? (yes/no): ")

automation_ready = automation_ready_input.lower() == "yes"

print(automation_ready)
print(type(automation_ready))


# TODO 3:
# Ask the user to enter the number of test cases executed (input + int()).
# Store it in test_cases_executed, then use if/elif/else to print:
#   - 0           -> "No tests were executed."
#   - 1 to 4      -> "Only a few tests were executed - consider adding more."
#   - 5 or more   -> "Good test coverage."


test_cases_executed = int(input("Enter the number of test cases executed: "))

if test_cases_executed == 0:
    print("No tests were executed.")

elif test_cases_executed <= 4:
    print("Only a few tests were executed - consider adding more.")

else:
    print("Good test coverage.")


# TODO 4:
# Combine conditions using `and` / `or`.
# If pass_percentage >= 90 AND automation_ready is True, print:
#   "This suite is ready for CI integration!"
# Otherwise print:
#   "Not ready for CI yet."


if pass_percentage >= 90 and automation_ready:
    print("This suite is ready for CI integration!")

else:
    print("Not ready for CI yet.")


# TODO 5 (bonus):
# Ask the user to enter a test case priority as a number:
#   1 = High, 2 = Medium, 3 = Low
# Convert it to an int, then use if/elif/else to print the matching label
# ("High priority", "Medium priority", "Low priority").
# If the number isn't 1, 2, or 3, print "Invalid priority entered."


test_case_priority = int(input("Enter test case priority (1 = High, 2 = Medium, 3 = Low): "))

if test_case_priority == 1:
    print("High priority")

elif test_case_priority == 2:
    print("Medium priority")

elif test_case_priority == 3:
    print("Low priority")

else:
    print("Invalid priority entered.")



# Review (Swati): All 5 TODOs are done and correct. I ran the file with
# several inputs (92 / YES / 3 / 1, 90 / no / 0 / 7, 89.99 / yes / 4 / 2)
# and every branch printed the right message. Well done.
#
# What you got right:
# - TODO 1: ranges are checked highest first (>= 90, then >= 70, then
#   else), so no extra "and < 90" was needed. The 90 and 89.99 boundaries
#   both land in the correct branch.
# - TODO 2: automation_ready_input.lower() == "yes" builds a real bool in
#   one line, and "YES" / "Yes" / "yes" all work.
# - TODO 3: == 0 first, then <= 4, then else covers 0, 1-4 and 5+ exactly.
# - TODO 4: "and automation_ready" without "== True". Clean.
# - TODO 5: cast to int() before comparing, plus an else for bad numbers.
#
# One thing to think about (no change needed now): if the user types text
# like "abc" for a number, float()/int() crashes with a ValueError. As a
# tester, always ask "what happens with invalid input?". You'll learn how to
# handle this with try / except in assignment 9.
