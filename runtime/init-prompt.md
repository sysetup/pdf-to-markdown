# Example user interaction prompt

> Non-normative example. This file is not included in the deterministic build of `master-prompt.md`.
> It is intended as an example message a user/operator may send to the LLM agent through a chat, CLI, IDE, web UI, or similar interface after the agent has received the canonical master prompt and the current phase manifest.
> Replace `P#` with the intended phase identifier.

Go ahead with P#. The status of the entire phase must be `SUCCESS`; you must ensure that this is the case. You can only mark `SUCCESS` if the phase gates actually pass after repair and verification. Perform bounded local repairs needed to make the phase pass; if a non-repairable gate appears, stop and report the blocker instead of falsifying status.
