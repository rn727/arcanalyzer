# Nhan Nguyen

## Risk 1: Live deployment does not include the completed feature

**ID:** NN-R1

**Risk (CTC):** Given that the Moderator Report Management feature changes both the client and server, then there is concern that the deployed site will not include the working feature even though it passes local tests.

**Category:** Technical

**Probability (P):** 0.5

**Impact:** 2 - Critical

**Cost:** 2 days

**Exposure:** 1.0 days

---

## Risk 2: Team API responsibilities are unclear

**ID:** NN-R2

**Risk (CTC):** Given that four teammates will modify related frontend and backend files, then there is concern that unclear ownership of the report API will cause conflicting changes or delay integration.

**Category:** Project

**Probability (P):** 0.6

**Impact:** 3 - Marginal

**Cost:** 1.5 days

**Exposure:** 0.9 days

## RMMM for NN-R1

**Owner:** Nhan Nguyen

**Response:** Mitigate

**Mitigation:** Before merging, run the frontend tests, backend tests, frontend build, and a manual test of submitting and retrieving a report. Verify that the deployed commit matches the tested commit.

**Monitoring trigger:** The deployed site is running an older commit, the report request fails, or the report does not appear in the moderator view.

**Management:** Stop the release, notify the team, identify the incorrect deployment or configuration, and redeploy the verified commit.

**Status:** Watching