# Sidharth Nair

## Risk 1

**ID:** SN-R1

**Risk (CTC):** Given that the frontend does not check whether a report request succeeds, then there is concern that users may be told their report was submitted even when the backend failed to save it.

**Category:** Technical

**Probability (P):** 0.6

**Impact:** 2 - Critical

**Cost:** 2 days

**Exposure:** 1.2 days

---

## Risk 2

**ID:** SN-R2

**Risk (CTC):** Given that moderator authentication is outside the current feature scope, then there is concern that report information could be viewed by users who are not moderators.

**Category:** Business

**Probability (P):** 0.4

**Impact:** 2 - Critical

**Cost:** 1.5 days

**Exposure:** 0.6 days

---

## RMMM for SN-R1

**Owner:** Sidharth Nair

**Response:** Mitigate

**Mitigation:** Check the backend response before showing the report success message. Show an error message if the report request fails.

**Monitoring:** Test report submissions while the backend is unavailable or returns an error.

**Trigger:** The frontend shows that a report was submitted even though the backend request failed.

**Management:** If this happens, keep the report form open, show an error message to the user, and allow the report to be submitted again.

**Status:** Open

---

## AI Disclosure

I used ChatGPT to help organize my risks into the correct formats.