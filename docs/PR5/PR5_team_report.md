
# PR5 Team Report

**Team number:** 2

**Team members:** Karan Hooda, Nhan Nguyen, Sidharth Nair, Hamza Akbari

## 1. Feature Scope

**Feature name:** Moderator Report Management

**User story:** As a user, I want to report inappropriate reviews and have them reviewed by moderators, so that I can help keep the platform safe and trustworthy for everyone.

**Feature Issue:** [Issue #154](https://github.com/rn727/arcanalyzer/issues/154)

### Acceptance Criteria

1. Users can submit a report for an existing review.
2. Submitted reports are saved and remain available after restarting the backend.
3. Moderators can view submitted reports with the correct review information.
4. Invalid reports are rejected and are not saved.

### In Scope

- Allowing users to submit reports for reviews.
- Storing submitted reports in persistent storage.
- Creating a backend API to retrieve reports.
- Displaying submitted reports in a moderator view.
- Validating report submissions.

### Out of Scope

- Moderator account registration and authentication.
- Automatically deleting reported reviews.
- Banning or suspending users.
- Email or Discord notifications.
- Advanced moderation analytics.

## 2. Top Risks

### Risk 1: KH-R1 - Submitted reports may be lost after a backend restart

**Exposure:** 1.6

**Why it ranks highest:** This risk has the highest exposure because reports currently depend on backend storage, and losing submitted reports would prevent moderators from reviewing them.

### Risk 2: HA-R2 - Frontend, backend, and testing work may not integrate on time

**Exposure:** 1.5

**Why it ranks highest:** This risk has a high exposure because the feature requires several team members to complete related parts, and delays or conflicting changes could prevent the full feature from working by the deadline.

### Risk 3: HA-R1 - Backend and database configuration may differ between teammates

**Exposure:** 1.2

**Why it ranks highest:** This risk has a high exposure because configuration problems could prevent teammates from running or testing the feature. It is tied with SN-R1 at an exposure of 1.2. 

## 3. Change Control

Any proposed changes to the feature must first be documented in a GitHub Issue. The team will then estimate the additional work required and discuss whether the change should be approved. If the change is approved, the feature scope, risk register, and GitHub board will be updated accordingly, and if not, then it will remain outside the scope.

## 4. Board Snapshot

![Board Snapshot](screenshots/board.png)

## 5. Build Plan

| Team Member | Assigned Task | Deadline |
|---|---|---|
| Karan Hooda | Save submitted reports in persistent storage so they remain after a backend restart. | Dec 10 |
| Sidharth Nair | Add frontend error handling so a failed report submission does not show a success message. | Dec 10 |
| Nhan Nguyen | Create a simple moderator view that displays the submitted reports. | Dec 10 |
| Hamza Akbari | Add a backend endpoint that returns the submitted reports to the moderator view. | Dec 10 |
