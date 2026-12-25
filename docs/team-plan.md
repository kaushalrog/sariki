# Three-person execution plan

## Ownership

### Member 1 — Project lead / preview integration
- Read the private tester guide; implement the authorised TTS client using its exact SDK and request contract.
- Keep the unreleased model identifier and API key in local environment variables only.
- Build generation/run metadata, latency capture, retry/error handling and feedback triage.

### Member 2 — Product UI
- Build case browser and scenario filters.
- Build audio playback and a blind-listening mode (randomise A/B labels; do not reveal voice labels until rating is submitted).
- Build a compact rating form with the shared rubric and exact-span notes.

### Member 3 — Corpus / evaluation / release
- Expand the seed corpus to 30–40 reviewed prompts.
- Arrange at least two fluent/native reviewers for a subset; track reviewer language competence.
- Add regression tests, issue-tag analytics, report export and deployment checklist.

## Dates

- **Dec 25:** public repository, problem statement, protocol, case schema, baseline API setup, first real preview generation if the private guide is accessible.
- **Dec 26:** API adapter and single-case generation; record request metadata and playable output.
- **Dec 27:** batch evaluation and rating UI; 30–40 reviewed test prompts.
- **Dec 28:** repeatability checks, voice/persona comparisons where permitted, defect clustering and feedback report.
- **Dec 29:** polish demo, verify reproducibility, submit concise evidence-backed feedback, final README and submission.

The official FAQ says the hackathon ends at 12 AM IST on Dec 30, so Dec 29 is the last full build day.

## Corpus review reminder

New prompts should remain synthetic until a fluent or native reviewer confirms the wording and expected pronunciation.

## Day-1 acceptance criteria

- [ ] Public repository exists and has a useful README.
- [ ] Test case schema and evaluation rubric are committed.
- [ ] `.env` is ignored by Git.
- [ ] API adapter uses the private tester guide; no guessed endpoint or model identifier.
- [ ] At least one genuine preview generation is captured, or the exact blocker is documented honestly.
- [ ] One evaluation can be saved and included in a report.
