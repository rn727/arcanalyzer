# Nhan Nguyen — Team 2

## 1. My Part

I implemented the simple moderator report view for Issue #154. The view requests submitted reports from the backend and displays each report's arc, reported review, reason, and status.

Issue: https://github.com/rn727/arcanalyzer/issues/154

## 2. My Code

- Pull request: https://github.com/rn727/arcanalyzer/pull/165
- Moderator view: `client/src/ModeratorView.jsx`
- Application integration: `client/src/App.jsx`

## 3. My Tests

### Test 1 — Acceptance Criterion 3

The moderator view displays a submitted report with its review information, reason, and status.

Test file: `client/tests/ModeratorView.test.jsx`

![Tests before implementation](docs\FINAL\screenshots\nhan_nguyen_test_before.png)

![Tests after implementation](docs\FINAL\screenshots\nhan_nguyen_test_after.png)

### Test 2 — Acceptance Criterion 3

The moderator view displays multiple submitted reports separately.

Test file: `client/tests/ModeratorView.test.jsx`

## 4. Full Suite

![Full test suite](docs\FINAL\screenshots\nhan_nguyen_full_suite_test.png)

The full frontend and backend test suites were run after the pull request was merged. Remaining failures: NONE.

## 5. My Risk

Risk ID: NN-R1

The trigger did not fire after verifying that the moderator view was included in the merged version and that submitted reports could be displayed.

I tested the report view locally, merged the approved pull request, and ran the full test suite on main.

Final status: Closed

## 6. AI Disclosure

I used chatgpt to help figure how to integrate the moderation view ensuring everything connects correctly.