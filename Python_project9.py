# Assignment 9: Error handling (try / except) and assertions (assert)
#
# In assignment 8 you saw that results["payment_test"] crashes the program
# with a KeyError. In assignment 4, typing "ten" when input() expected a
# number would crash int() with a ValueError. Real test data is often
# messy, so we need a way to handle errors without stopping everything.
#
# Then we'll look at assert: the way a test checks that a result is
# correct. It's exactly how pytest decides whether a test passed or failed.
#
# Quick reference:
#   try:
#       count = int("ten")              # code that might fail
#   except ValueError:
#       print("Not a number")           # runs only if that error happens
#   finally:
#       print("Done")                   # always runs
#
#   assert 2 + 2 == 4, "Math is broken"    # passes silently
#   assert 2 + 2 == 5, "Math is broken"    # raises AssertionError: Math is broken
#
# Common errors: ValueError, ZeroDivisionError, KeyError, IndexError


# TODO 1:
# Each line below crashes on its own. Wrap each one in its own
# try / except that catches the right error and prints which error it was,
# e.g. "Caught ValueError".
#   int("ten")
#   10 / 0
#   ["login_test", "logout_test"][5]
#   {"login_test": "pass"}["payment_test"]


# TODO 2:
# In assignment 7 you used "if total == 0" to avoid dividing by zero.
# Write a new function safe_pass_percentage(passed, total) that does the
# same thing with try / except ZeroDivisionError instead: return 0.0 and
# print "No tests were run" when total is 0.
# Call it with (8, 10) and (0, 0) and print both results.


# TODO 3:
# Test counts often arrive as text, and some values are bad. Loop over:
#   raw_counts = ["12", "8", "N/A", "5", "ten"]
# Convert each value with int() and add it to a total. If a value can't be
# converted, print "Skipping bad value: N/A" (or whichever value it was)
# and continue. Print the total at the end.
# Expected last line:
#   Total: 25


# TODO 4:
# Write three asserts that should all PASS (nothing will be printed):
#   - status_code = 200 is equal to 200
#   - the text "Welcome" is in "Welcome back, Swaraj"
#   - a response time of 850 ms is under 1000 ms
# Then print "All checks passed".


# TODO 5:
# Now write an assert that FAILS on purpose, with a helpful message:
#   expected_title = "Dashboard"
#   actual_title = "Login"
#   assert actual_title == expected_title, f"Expected {expected_title} but got {actual_title}"
# Wrap it in try / except AssertionError as error: and print:
#   Test failed: Expected Dashboard but got Login
# (print the error variable to get the message)


# TODO 6 (bonus): a mini test runner
# Copy these three test functions into your file:
#
#   def test_login_title():
#       assert "Login" == "Login", "Title mismatch"
#
#   def test_cart_total():
#       assert 100 + 50 == 160, "Cart total should be 150"
#
#   def test_user_count():
#       users = ["swaraj", "aditya", "anita"]
#       assert len(users) == 3, "Expected 3 users"
#
# Put the functions in a list (names only, no brackets):
#   tests = [test_login_title, test_cart_total, test_user_count]
# Loop over the list. Call each test inside try / except AssertionError and
# print PASS or FAIL with the test's name (test.__name__ gives the name).
# Count passes and failures and print a summary at the end.
# Expected:
#   PASS: test_login_title
#   FAIL: test_cart_total -> Cart total should be 150
#   PASS: test_user_count
#   2 passed, 1 failed
#
# This is a tiny version of what pytest does for you automatically.
#
# Reminder: keep this file to runnable Python only. If you want to share
# your terminal output, paste it inside comments (# ...).
