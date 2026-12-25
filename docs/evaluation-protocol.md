# Evaluation protocol (v0.1)

## Research-informed boundary

Do not claim to create a new Indian-language TTS leaderboard or a comprehensive benchmark. Existing work already includes multilingual leaderboards, large-scale Indian-language human preference evaluation and cross-language audio benchmarking. VaaniLab's contribution is a lightweight, release-specific defect-triage workflow for beta testers.

## Test matrix

Start with the seed cases and grow to 30–40 cases after native-speaker review. Cover:

1. Native-script Tamil and short/long utterances.
2. Tamil-English code-mixing and mixed-script transitions.
3. Local place names, proper nouns and domain-specific out-of-vocabulary terms.
4. Numbers, dates, times, currency, IDs and units.
5. Acronyms and abbreviations.
6. Punctuation, pauses and sentence boundaries.
7. Delivery intent: question, instruction, reassurance, neutral announcement and warning.
8. Long-form continuity and audio truncation.

Use public or fictional test entities. Do not use private customer data or real personal identifiers.

## Experimental procedure

1. Read the private tester guide and record the supported language codes, speaker IDs, input limits and allowed controls locally.
2. Freeze a versioned text set. Do not silently edit test text mid-run.
3. For each case, record the exact input, language, chosen voice label, allowed settings, timestamp, request/run ID, latency and output file checksum.
4. Repeat selected cases at least twice to check stability. Keep repeats distinguishable.
5. Have at least two fluent/native reviewers rate a subset independently where possible. Reviewers should not see each other's scores before submitting.
6. Record the exact affected word/span and a reproducible issue tag for every defect.
7. Send Sarvam concise examples: expected behavior, actual behavior, reproduction settings, frequency, impact and attached clip only through channels permitted by the tester instructions.

## Rating dimensions (1–5)

- Intelligibility: listener can understand the utterance.
- Pronunciation: words, names, acronyms and numbers are spoken correctly.
- Naturalness: speech sounds fluent rather than mechanical.
- Prosodic fit: emphasis, pauses, rhythm and intonation match the intended use.
- Listening comfort: comfortable to hear without harshness or fatigue.
- Text fidelity: no important omissions, additions or substitutions.

Anchors: 1 = unusable/serious failure; 2 = major issue; 3 = understandable but noticeable issue; 4 = good with minor issue; 5 = excellent for the intended use. Add a note for any score of 1 or 2.

## Objective checks

Track API success/failure, latency, output duration, empty/corrupt audio, clipping/silence and truncation. An ASR transcript comparison can be a secondary proxy for intelligibility, but it is not ground truth and must not replace native human listening. Do not use an English-only predicted MOS model as a Tamil quality score.

## Reporting

The generated report is a descriptive snapshot of recorded rows and should be reviewed alongside the raw ratings.

Report sample count, reviewer language level, number of unique cases, repeats, voice labels and settings coverage. Call the aggregate a team evaluation summary, not a statistically representative MOS or population benchmark. Separate observed defects from hypotheses.
