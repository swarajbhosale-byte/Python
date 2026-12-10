# Assignment 8: Dictionaries (key: value pairs)
#
# In assignment 7 you wrote functions that worked on a list of results like
# ["pass", "fail", "pass"]. But a list can't tell you WHICH test failed.
# A dictionary stores pairs of key: value, so you can look a value up by
# its name - like a test case name and its result.
#
# Quick reference:
#   test_run = {"tester": "Swaraj", "build": "v1.2"}   # create
#   print(test_run["tester"])                           # read   -> Swaraj
#   test_run["total"] = 5                               # add / update
#   print("build" in test_run)                          # check  -> True
#   print(test_run.get("device", "unknown"))            # safe read -> unknown
#   for key, value in test_run.items():                 # loop over pairs
#       print(key, value)
#
# Keys are unique: assigning to an existing key replaces its value.


# TODO 1:
# Create a dictionary called test_run with these keys and values:
#   "tester" -> "Swaraj"
#   "build"  -> "v1.2"
#   "device" -> "Miko 3"
# Print the tester and the build by looking them up with their keys, e.g.:
#   Tester: Swaraj, Build: v1.2


# TODO 2:
# The build was updated. Change "build" to "v1.3", and add a new key
# "environment" with the value "staging". Print the whole dictionary.
# Expected:
#   {'tester': 'Swaraj', 'build': 'v1.3', 'device': 'Miko 3', 'environment': 'staging'}


# TODO 3:
# Create a dictionary called results that maps each test case to its result:
#   "login_test"    -> "pass"
#   "logout_test"   -> "fail"
#   "signup_test"   -> "pass"
#   "search_test"   -> "pass"
#   "checkout_test" -> "fail"
# Loop over results.items() and print each line like:
#   login_test -> PASS
# Add "  <-- needs investigation" after any test that failed
# (same idea as assignment 6).


# TODO 4:
# Write a function called get_failed_tests(results) that takes the results
# dictionary and RETURNS a list of the names of the failed tests.
# Call it and print the list.
# Expected:
#   Failed tests: ['logout_test', 'checkout_test']


# TODO 5:
# Look up results that might not exist.
#   - Use "in" to check whether "payment_test" is in results. Print
#     "payment_test was run" or "payment_test was not run".
#   - Then print results.get("payment_test", "not run").
# Try results["payment_test"] on its own too, see what error you get,
# then delete or comment out that line so the file still runs.


# TODO 6 (bonus):
# Write a function called build_summary(results) that RETURNS a dictionary
# counting each result, e.g. {"pass": 3, "fail": 2}.
# Start with an empty dictionary and, for each result:
#   - if it is already a key, add 1 to it
#   - otherwise set it to 1
# Print the summary. Then add "payment_test": "blocked" to results, call it
# again and print it. Your function should handle "blocked" without any
# changes.
# Expected:
#   {'pass': 3, 'fail': 2}
#   {'pass': 3, 'fail': 2, 'blocked': 1}
#
# Reminder: keep this file to runnable Python only. If you want to share
# your terminal output, paste it inside comments (# ...).
