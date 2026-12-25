# Restrict the assistant window list to their own windows

## Why

Issue #13 asks for the window list to match an assistant's responsibilities. REG-QUEUE-2 §6.2
limits visibility of bookings to windows hosted by that assistant; §6.3 grants the teacher all
windows and bookings. Today `listWindows` returns every overlapping window to every role, even
though `getDaySchedule` already restricts assistants. For this issue we accept the interpretation
of §6.2 that the assistant's `listWindows` result itself is restricted to their hosted windows.

## What Changes

- Apply the host restriction on the backend, before rendering slots. An assistant without matching
  windows receives a successful empty array. Date overlap, order and cancelled-window behavior stay
  as they are.
- Teachers and students continue to see the full list for the requested period. Existing student
  privacy, slot fields and availability computations remain unchanged.
- Document the restriction in the OpenAPI operation. This intentionally narrows the returned set
  for assistants but preserves all schemas, status codes and other permission checks.

## Impact

- `windows` specification, `GET /api/windows`, `Service.list_windows`, scenario tests.
- No UI-only filtering, database schema, reglament, attendance, booking or cross-course changes.
