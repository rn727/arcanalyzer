# Karan Hooda

## Risk 1

**ID:** KH-R1

**Risk (CTC):** Given that the current backend stores submitted reports only in an in-memory list, then there is concern that submitted reports will be lost whenever the backend restarts.

**Category:** Technical

**Probability (P):** 0.8

**Impact:** 2 - Critical

**Cost:** 2 days

**Exposure:** 1.6 days

---

## Risk 2

**ID:** KH-R2

**Risk (CTC):** Given that the moderator report view will require the frontend and backend to work together, then there is concern that differences in the expected API format will prevent submitted reports from displaying correctly.

**Category:** Technical

**Probability (P):** 0.5

**Impact:** 3 - Marginal

**Cost:** 1.5 days

**Exposure:** 0.75 days

---

## RMMM for KH-R1

**Owner:** Karan Hooda

**Response:** Mitigate

**Mitigation:** Store submitted reports in persistent backend storage instead of only keeping them in memory. Test the storage system to make sure reports are saved correctly.

**Monitoring:** Check whether reports remain available after restarting the backend and watch for any storage errors.

**Trigger:** Previously submitted reports disappear after a backend restart or fail to save correctly.

**Management:** If reports are lost, investigate and fix the storage problem, then test it again before releasing the feature.

**Status:** Open

---