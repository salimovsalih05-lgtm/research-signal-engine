# Research Signal Engine

A small AI-native data project that collects signals from selected research and developer sources, normalizes them, tags them, and produces a short digest.

## Vision
Turn noisy research/tool/repo updates into a usable daily signal feed.

## v0.1 Goal
Build one reliable vertical slice:
- fetch from a few public sources
- normalize into one schema
- deduplicate items
- add lightweight AI summary/tags
- output a markdown digest

## Initial Sources
- arXiv
- GitHub Trending
- one hand-picked blog/source

## Initial Output
- Markdown digest
- stored normalized records

## Core Pipeline
fetch -> parse -> normalize -> dedupe -> summarize/tag -> save -> digest

## Why this project exists
This project is the first practical step toward building AI-native data systems at the intersection of:
- scraping
- research automation
- data engineering
- AI summarization

## Planned Structure
```text
src/
  collectors/
  pipeline/
  storage/
  summarizer/
  digest/

data/
  raw/
  processed/

docs/
```

## First milestone
Get 3 sources working end-to-end and generate one clean markdown digest.
