## ADDED Requirements

### Requirement: Window list visibility by role
The system SHALL restrict `listWindows` for an assistant to windows hosted by the authenticated assistant (REG-QUEUE-2 §6.2, interpretation accepted for issue #13). The teacher SHALL receive all matching windows (REG-QUEUE-2 §6.3); the student SHALL receive all matching windows with the existing booking privacy rules (REG-QUEUE-2 §6.1). Period overlap, ordering, window and slot schema, `bookable`, `mine`, `taken` and permission checks for other operations remain unchanged.

#### Scenario: An assistant sees their own windows only
- **GIVEN** a period with windows hosted by Ivan, another assistant and a teacher
- **WHEN** Ivan calls `listWindows` for the period
- **THEN** the response is `200` and contains only Ivan's matching windows in the original order, with the original window and slot fields

#### Scenario: An assistant has no matching windows
- **GIVEN** the requested period contains windows hosted by other users, but no window hosted by Ivan overlaps it
- **WHEN** Ivan calls `listWindows`
- **THEN** the response is `200` with an empty array

#### Scenario: A teacher sees all matching windows
- **GIVEN** teacher-hosted and assistant-hosted windows in a period
- **WHEN** a teacher calls `listWindows`
- **THEN** the response is `200` with all matching windows

#### Scenario: A student sees all matching windows without other booking identifiers
- **GIVEN** teacher-hosted and assistant-hosted windows with another student's booking
- **WHEN** a student calls `listWindows`
- **THEN** the response is `200` with all matching windows and the other student's booking ID is not disclosed

#### Scenario: An assistant cannot mark attendance in another host's window
- **GIVEN** a booking in a window hosted by the teacher and an assistant who is not the host
- **WHEN** the assistant tries to mark its attendance
- **THEN** the response is `403 FORBIDDEN` as before
