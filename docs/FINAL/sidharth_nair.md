# Sidharth Nair — Team 2

## 1. My Part

I implemented frontend error handling for failed report submissions for Issue #155. The frontend now checks whether the backend report request succeeds before displaying a success message. If the request fails, the user is shown an error message instead.

Issue: https://github.com/rn727/arcanalyzer/issues/155

## 2. My Code

- Pull request: https://github.com/rn727/arcanalyzer/pull/167
- Report submission handling: `client/src/Form.jsx`
- Report submission tests: `client/tests/Form.test.jsx`

## 3. My Tests

### Test 1 — Successful Report Submission

The frontend sends the report to the backend and displays a success message when the backend accepts the request.

Test file: `client/tests/Form.test.jsx`

### Test 2 — Failed Report Submission

The frontend displays `Failed to submit report. Please try again.` instead of a success message when the backend rejects the report request.

Test file: `client/tests/Form.test.jsx`

![Test before implementation](screenshots/sidharth_nair_test_before.png)

![Test after implementation](screenshots/sidharth_nair_test_after.png)

## 4. Full Suite

![Full test suite](screenshots/sidharth_nair_full_suite.png)

The full frontend and backend test suites were run after my change. The frontend passed 13 tests and the backend passed 11 tests with no test failures.

## 5. My Risk

Risk ID: SN-R1

The trigger did not fire after the fix because the frontend no longer displays a successful report submission message when the backend request fails.

I updated the report submission logic to check the backend response before displaying success and added a test that verifies failed report requests display an error instead.

Final status: Closed

## 6. AI Disclosure

I used ChatGPT to help review the existing code, plan the frontend error handling change, and review my tests.
