# Hamza Akbari — Team 2

## 1. My Part

I added a backend `GET /reports` endpoint that retrieves submitted reports for the moderator view. The endpoint returned the reports from the database and returned an empty list when no reports exist.

**Issue:** [https://github.com/users/rn727/projects/3/views/1?pane=issue&itemId=328183258&issue=rn727%7Carcanalyzer%7C154]

## 2. My Code

- [https://github.com/rn727/arcanalyzer/pull/163]

## 3. My Tests

### Test 1

**Test:** `test_get_reports_returns_submitted_reports`  
**Acceptance criterion:** Moderators can retrieve submitted reports.

![Before test](screenshots/hamza_akbari_test_before.png)

![After test](screenshots/hamza_akbari_test_after.png)

### Test 2

**Test:** `test_get_reports_returns_empty_list_when_no_reports`  
**Acceptance criterion:** The endpoint returns an empty list when no reports exist.

![Before test](screenshots/hamza_akbari_test_before.png)

![After test](screenshots/hamza_akbari_test_after.png)

## 4. Full Suite

![Full test suite](screenshots/hamza_akbari_full_suite.png)

The full suite passed with 11 tests passing, no tests failed, one warning appeared.

## 5. My Risk

### HA-R2

**Trigger:** The trigger did not fire. The feature was completed without any conflicting changes or any missing integration deadlines.

**What I did:** I did the backend implementation, wrote tests, and verified the feature with the full test suite.

**Final status:** Closed

### HA-R1

**Trigger:** The trigger did not fire during implementation. The backend ran successfully with the required configuration.

**What I did:** I added `server/.env.example`, documented the Supabase schema, and verified the backend tests.

**Final status:** Watching

## 6. AI Disclosure

I used ChatGPT to help create a template but edited it to my own liking.