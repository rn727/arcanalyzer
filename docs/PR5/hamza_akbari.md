# Hamza Akbari

## Risk 1

**Risk:** The feature depends on the inherited backend and database configuration, there may be a risk that the feature won't be able to run on every teammate's device

**Category:** Technical  
**Probability:** 0.6  
**Impact:** 2 - Critical  
**Cost:** 2 days  
**Exposure:** 1.2 days  

### RMMM

- **Response:** Mitigate
- **Mitigation:** Test the feature from a clean setup and document the required elements such as environment variables, database settings, and startup steps.
- **Monitoring:** Look for any failures whether it's local setup, missing environment variables, or failed API/database requests during testing.
- **Management:** If the risk does manage to happen we must use a plethora of options including identifying the missing configuration, update the setup instructions, and use a temporary mock or test database if necessary.
- **Status:** Open
- **Owner:** Hamza Akbari

## Risk 2

**Risk:** The feature requires coordination between the frontend, backend, and testing work, there may be a risk that integration may be delayed or that team members may implement incompatible changes.

**Category:** Project  
**Probability:** 0.5  
**Impact:** 2 - Critical  
**Cost:** 3 days  
**Exposure:** 1.5 days  

### RMMM

- **Response:** Mitigate
- **Mitigation:** As a team we must agree on the API behavior and acceptance criteria before coding, assign each part to one person, and test the parts together early, in order not to cause confusion.
- **Monitoring:** We must be on alert for conflicting code changes, missed deadlines, or frontend and backend components not working together.
- **Management:** If the risk happens, communicate with the team, choose one agreed implementation and assign an owner to fix the integration.
- **Status:** Open
- **Owner:** Hamza Akbari

## AI Disclosure

I used ChatGPT to help organize the risks into a template, but was edited to my own liking