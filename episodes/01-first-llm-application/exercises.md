# Episode 01 — Exercises

1. Change the developer instruction to request two short sentences. Which part of your request should change? Inspect the payload in a test; don't log a live Authorization header.
2. Add a test with two assistant text parts and an unrelated output item. Expect the text parts joined in order.
3. Add a second fixture with an incomplete status and verify that the CLI reports failure, not an empty success.
4. Optional: run against the API with your own credentials and compare the live text to the fixed fixture. Record which behavior is tested by the fixture and which requires a live call.
