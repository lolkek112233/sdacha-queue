## 1. Specification and contract
- [x] 1.1 Specify assistant visibility and explicitly interpret REG-QUEUE-2 §6.2 for issue #13.
- [ ] 1.2 Document the behavior in the listWindows contract and regenerate clients.

## 2. Backend
- [ ] 2.1 Write and run scenario tests for role scope, empty lists, shape, date bounds and attendance permissions before changing the implementation.
- [ ] 2.2 Restrict the query to the assistant's host ID; leave all other roles, serialization and permission checks unchanged.
- [ ] 2.3 Run the scenario and full backend suites and lint checks.

## 3. Verification
- [ ] 3.1 Validate traceability, OpenSpec, contract and frontend checks.
