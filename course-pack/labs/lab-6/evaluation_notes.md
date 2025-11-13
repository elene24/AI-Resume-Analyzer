# Lab 6 — Evaluation Notes

## Overview
This document summarizes the performance, correctness, and reliability tests performed on the Lab 6 function-calling system for the AI Resume Analyzer capstone.

## Functions Tested
- `score_resume(resume_text, job_description)`

## Test Cases

| Test | Input | Expected Output | Actual Output | Time | Result |
|------|--------|-----------------|----------------|-------|---------|
| 1 | Basic resume + basic job | score in valid range | match_score=78.5 | 0.002s | Pass |
| 2 | Missing keywords | lower score | match_score lower than baseline | 0.003s | Pass |
| 3 | Empty resume | handled safely | error message | 0.001s | Pass |
| 4 | Long text | processed without crash | score + arrays | 0.005s | Pass |

## Latency (Measured Locally)
- Average: **3–5 ms**
- Fast enough for interactive use.

## Observations
- Input validation works and prevents crashes.
- Structured response always returns valid Pydantic model fields.
- Works in multi-turn conversations via `handle_user_message`.

