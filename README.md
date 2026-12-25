# VaaniLab

VaaniLab is a small, reproducible workbench for evaluating Indian-language TTS previews. It turns a listening session into structured ratings, reproducibility metadata, and a compact feedback report.

The included corpus focuses on Tamil and Tamil-English code-mixing. It covers names, numbers, punctuation, delivery intent, and listening comfort.

## What is included

- A versioned evaluation corpus in `data/test_cases.jsonl`
- A FastAPI service for cases, ratings, and reports
- Pydantic validation for rating payloads
- JSONL storage for local rating records
- A Markdown report with dimension means, issue counts, and coverage
- A `case-count` CLI command for a quick corpus check

The repository records human evaluations. It does not contain a model call or private preview credentials. Add an authorised preview client only after checking the private tester documentation.

## Quick start

Run these commands from the repository root.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn vaanilab.main:app --reload
```

Open [the local API docs](http://127.0.0.1:8000/docs).

Check the corpus without starting the server.

```bash
python -m vaanilab case-count
```

## API

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/health` | Check service status and version |
| `GET` | `/cases` | List evaluation cases |
| `GET` | `/cases/{case_id}` | Retrieve one case |
| `POST` | `/ratings` | Save one validated listening evaluation |
| `GET` | `/ratings` | List saved ratings |
| `GET` | `/ratings/{run_id}` | Retrieve one rating by run ID |
| `GET` | `/report` | Return the JSON evaluation summary |
| `GET` | `/report/markdown` | Export the summary as Markdown |

Ratings are stored locally in `results/ratings.jsonl`. The `results/` directory is ignored by Git so local recordings and reports stay out of commits.

## Rating rubric

Score each dimension from 1 to 5.

- **Intelligibility** — how easily a listener understands the utterance
- **Pronunciation** — accuracy of words, names, acronyms, and numbers
- **Naturalness** — fluency and lack of mechanical delivery
- **Prosodic fit** — emphasis, pauses, rhythm, and intonation for the intended use
- **Listening comfort** — whether the audio is comfortable to hear
- **Text fidelity** — omissions, insertions, or substitutions against the input

Record the affected span and an issue tag for every defect. Treat small-team aggregates as exploratory findings, not a statistically representative MOS.

## Issue tags

`mispronunciation` · `code_mix` · `proper_noun` · `number_format` · `acronym` · `pause` · `intonation` · `emotion_mismatch` · `unnatural_rhythm` · `audio_artifact` · `truncation` · `latency` · `text_omission` · `text_insertion` · `other`

## Evaluation workflow

1. Freeze the versioned text set before a run.
2. Generate audio through the authorised preview integration.
3. Record the voice label, settings, latency, audio path, and run ID.
4. Have a fluent or native reviewer score the output.
5. Add the exact affected span and issue tag for each defect.
6. Export the report and separate observed defects from hypotheses.

Use public or fictional text. Do not upload private customer recordings.

## Development

```bash
pytest
```

See `docs/evaluation-protocol.md` for the full procedure and `docs/release-checklist.md` before sharing a build. Keep `.env`, API keys, private model identifiers, preview links, and unreleased voice descriptions out of source control.
