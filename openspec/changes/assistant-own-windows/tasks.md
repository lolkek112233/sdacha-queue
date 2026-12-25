## 1. Specification and contract
- [x] 1.1 Specify assistant visibility and explicitly interpret REG-QUEUE-2 §6.2 for issue #13.
- [x] 1.2 Document the behavior in the listWindows contract and regenerate clients.

## 2. Backend
- [x] 2.1 Write and run scenario tests for role scope, empty lists, shape, date bounds and attendance permissions before changing the implementation.
- [x] 2.2 Restrict the query to the assistant's host ID; leave all other roles, serialization and permission checks unchanged.
- [x] 2.3 Run the scenario and full backend suites and lint checks.

## 3. Verification
- [x] 3.1 Validate traceability, OpenSpec, contract and frontend checks.
