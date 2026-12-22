---
name: diagram-figure
tags:
- diagram-design
runs: 2
max_turns: 40
timeout_seconds: 900
allowed_tools:
- Read
- Glob
- Grep
- Write
- Edit
- Bash
---

I need a figure for our design doc showing how a checkout works. The browser posts the order to the API. The API writes the order to Postgres and puts a job on a Redis queue. A worker takes the job, charges the card through Stripe, and marks the order paid in Postgres. Stripe also sends a webhook to the API when a charge is disputed. The point readers should take away is that the API never talks to Stripe during checkout; only the worker does.

Write it as a single `checkout.html` that opens in a browser. Do not ask questions; finish and summarize.
