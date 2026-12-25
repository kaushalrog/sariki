# Contributing

1. Create a branch for one focused change.
2. Keep evaluation cases stable; add new cases with unique IDs.
3. Do not commit `.env`, API keys, private preview links, unreleased model names or private voice descriptions.
4. Run `pytest` before opening a pull request.
5. For every reported defect, include a reproduction recipe and an affected text span.
6. Label synthetic test text as unvalidated until a fluent/native reviewer checks it.
