---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it (and its spec, if any) from the issue tracker and claim it as the tracker doc says before starting. If the reference is ambiguous, ask.

Before you change behaviour, call the Skill tool with "tdd".

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Once done, call the Skill tool with "matt-code-review" to review all changes made in this session, committed or not. The fixed point is the commit the session started from. Fix the issues it raises.

Then commit your work to the current branch.
