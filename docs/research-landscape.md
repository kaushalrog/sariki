# Research landscape and differentiation

This is a compact product-positioning review, not a systematic literature review.

## Existing evaluation work to respect

- Hugging Face's Open TTS Leaderboard (published 30 Sep 2026) evaluates intelligibility proxies (WER/CER), speed/latency and speaker similarity, while acknowledging that these do not fully capture naturalness, expressiveness or listener preference.
- AI4Bharat's SpeechArenaBench describes 120K+ pairwise preferences from 1,900+ native raters across 22 Indian states, including code-mixed text and multiple perceptual dimensions. A generic Indian-language TTS arena or benchmark would therefore be a weak novelty claim.
- Spashta Audio-Bench (Interspeech 2026) proposes a modular evaluation framework across Indian languages and shows that single-dataset/single-metric testing can hide cross-language and domain sensitivity.
- A 2025 Tamil TTS survey/evaluation proposes perceptual dimensions including expressiveness and listening fatigue alongside intelligibility and naturalness; it reports 30 evaluators and reliability analysis.
- An Interspeech 2024 study on Indian TTS out-of-vocabulary performance highlights poor coverage for domain-specific words and code-mixed vocabulary in Tamil and Hindi.

## VaaniLab's narrower product hypothesis

A beta tester needs to turn an individual listening failure into a compact, reproducible product report. A general leaderboard answers “which output do people prefer?” VaaniLab should answer “what failed in this exact utterance, under what voice/settings, how often can we reproduce it, and what evidence can the product team act on?”

The differentiated workflow is:

**curated local/domain test case → preview generation → human listening → span-level issue tag → reproducibility record → actionable feedback bundle → regression retest.**

This is a product hypothesis, not a claim that no similar bug-triage tool exists. Validate through a targeted search and feedback from the Sarvam team during the hackathon.
