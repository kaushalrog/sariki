# VaaniLab

**A reproducible voice-quality test workbench for Indian-language TTS previews.**

VaaniLab helps a small product team turn voice-output listening into structured, reproducible product feedback. The first evaluation pack focuses on Tamil and Tamil-English code-mixing, with attention to names, domain vocabulary, numbers, punctuation, delivery intent and listening comfort.

> Beta confidentiality: the public repository intentionally does not contain unreleased model names, private documentation URLs, API keys, or private speaker descriptions. Configure the preview model identifier locally through `SARVAM_TTS_MODEL` after following the private tester guide. Do not publish private preview links or identifiers.

## Why this is not another TTS leaderboard

Existing multilingual leaderboards and Indian-language speech benchmarks already cover broad model comparisons. VaaniLab targets a narrower workflow: **capture a specific failure, reproduce it with its exact input/configuration, annotate the affected word or phrase, and export actionable feedback for the product team.**

## Day-1 scope

- Versioned evaluation cases (`data/test_cases.jsonl`).
- A consistent human-rating schema.
- Local API for browsing cases, recording ratings, and exporting a report.
- Reproducibility metadata: run ID, voice label, settings, latency, audio path, and issue tags.
- No fabricated model calls: the preview API adapter is intentionally a separate next step and must follow the private tester guide exactly.

## Quick start

Run commands from the repository root so the bundled data and results paths resolve consistently.


```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn vaanilab.main:app --reload
```

Open `http://127.0.0.1:8000/docs`.

To quickly verify the local corpus, run `python -m vaanilab case-count`.

## API

- `GET /health` — service health.
- `GET /cases` — evaluation corpus.
- `GET /cases/{case_id}` — retrieve one stable evaluation case.
- `POST /ratings` — save one listening evaluation.
- `GET /ratings` — recorded rating rows for local review.
- `GET /ratings/{run_id}` — retrieve one reproducibility record.
- `GET /report` — summary by evaluation dimension and issue tag.
- `GET /report/markdown` — export a Markdown feedback report.

Reports also include unique case count, voice-label coverage, settings keys and the share of ratings carrying issue tags.

The API currently records human evaluations. Connect the private TTS preview client only after confirming the exact SDK, endpoint, request fields, speaker identifiers and limits in the private tester documentation.

## Human evaluation rubric

Rate each dimension from 1 (poor) to 5 (excellent):

1. **Intelligibility** — can a native listener understand the utterance?
2. **Pronunciation** — are words, names, acronyms and numbers spoken correctly?
3. **Naturalness** — does the speech sound fluent rather than mechanical?
4. **Prosodic fit** — do emphasis, pauses, rhythm and intonation fit the intended use?
5. **Listening comfort** — is it comfortable to listen to without fatigue or harshness?
6. **Text fidelity** — are there omissions, insertions or substitutions relative to the input?

Do not present a small team's ratings as statistically representative MOS. Report sample size, reviewer language competence and the rubric. Add a blind pairwise preference test only when you have genuinely comparable outputs.

## Issue tags

`mispronunciation`, `code_mix`, `proper_noun`, `number_format`, `acronym`, `pause`, `intonation`, `emotion_mismatch`, `unnatural_rhythm`, `audio_artifact`, `truncation`, `latency`, `text_omission`, `text_insertion`, `other`.

## Confidentiality and safety

- Keep `.env` out of Git.
- Keep API keys and private preview identifiers out of source, screenshots, public logs and social posts.
- Use synthetic or public test text; do not upload private customer recordings.
- Do not publish private model names, preview documentation links, speaker descriptions or unreleased voice samples without written permission.
- Publicly describe the integration only as **“Sarvam's latest TTS preview”** as instructed in the tester email.

## Team workflow

- **Member 1 (you):** preview API adapter, experiment design, run metadata, issue triage and final product feedback.
- **Member 2:** UI for selecting cases, playing outputs, blind listening and submitting ratings.
- **Member 3:** Tamil test corpus, native-speaker review, reproducibility tests, analytics and report export.

Agree on the rubric and case schema before parallel work. Each case needs a stable ID. Each generated output needs a unique run ID. Every reported defect must include a reproduction recipe.

## Hackathon deliverable

A working demo that loads a curated test pack, generates audio through the authorised private preview client, records human ratings and exports a reproducible defect report. The demo must distinguish observed results from hypotheses and must not claim a comprehensive benchmark from a small sample.
