# Karan Hooda — Team 2

## 1. My Part

I added the missing reports table definition to the repository’s database schema and wrote automated tests for report storage and validation. Nhan had already implemented the Supabase report insert, so my contribution completed the repository schema and added verification of the existing report submission behavior. This work supports my PR5 responsibility for persistent report storage.

**Issue:** [#168 — Complete report persistence schema and verification](https://github.com/rn727/arcanalyzer/issues/168)

## 2. My Code

- [PR #169 — Complete reports schema and add persistence tests](https://github.com/rn727/arcanalyzer/pull/169) — approved by Sidharth and merged into main.
- [Database schema](../../supabase/schema.sql)
- [Automated persistence tests](../../server/tests/test_report_persistence.py)

Nhan’s [PR #159](https://github.com/rn727/arcanalyzer/pull/159) implemented the original Supabase insert. My work added the missing schema definition and tests without replacing his implementation.

## 3. My Tests

The acceptance criteria come from the [PR5 team report](../PR5/PR5_team_report.md).

| Test | PR5 acceptance criterion | Verification |
|---|---|---|
| [test_repository_schema_defines_reports_table](../../server/tests/test_report_persistence.py) | AC2: Reports remain available after a backend restart. | Checks a prerequisite: the repository schema defines the reports table. It does not prove live persistence. |
| [test_valid_report_is_saved_to_reports_table](../../server/tests/test_report_persistence.py) | AC1: Users can submit a report for an existing review. | Verifies HTTP 200 and an executed database insert containing the expected report fields. |
| [test_blank_report_is_not_saved](../../server/tests/test_report_persistence.py) | AC4: Invalid reports are rejected and are not saved. | Verifies HTTP 422 and no database write for whitespace-only details. |
| [test_invalid_review_is_not_saved](../../server/tests/test_report_persistence.py) | AC4: Invalid reports are rejected and are not saved. | Verifies HTTP 404 and no database write for review indexes -1 and 99. |

The invalid-review test runs twice, giving five test cases.

**Command run from `server`:**

```bash
uv run python -m pytest tests/test_report_persistence.py -v
```

**Before:** 1 failed, 4 passed. The schema test failed because `public.reports` was missing from the repository schema. The other tests already passed against the existing backend implementation.

![Before tests](screenshots/karan_hooda_test_before.png)

**After:** 5 passed, with one dependency deprecation warning. Adding the reports table definition resolved the failing schema check.

![After tests](screenshots/karan_hooda_test_after.png)

The API tests use a mocked Supabase client. They verify the backend’s write requests and validation behavior, but do not establish whether the live database retains reports across a backend restart.

## 4. Full Suite

I ran the entire backend test suite on my working branch before merging:

```bash
uv run python -m pytest tests -v
```

**Result:** All 16 backend test cases passed. No backend automated test failures were observed.

## 5. My Risk

**Risk ID:** KH-R1

**Risk:** Submitted reports may be lost when the backend restarts.

**Trigger result:** Report loss was not observed, but the live restart check was blocked before report submission. Supabase returned “permission denied for table arcs,” preventing verification of persistence.

**Actions taken:** The team implemented Supabase report storage. I added the missing reports table definition to the repository schema, tested valid report writes and rejection of invalid reports, and ran the complete backend test suite.

**Final status:** Closed

## 6. AI Disclosure

I used ChatGPT to help review the repository and assignment and help to draft and organize all the information.