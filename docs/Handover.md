# Handover.md — SocialPulse AI

## Project Name
SocialPulse AI — Influencer Intelligence Platform

## Current Project Phase
**Phase 1: Foundational Scaffolding** (Implementation started)

## Project Objective
Build a demo-level web application that analyzes sample influencer social-media
data (captions, comments) using NLP/ML and produces an "Influencer Intelligence
Profile" — authenticity score, sentiment analysis, topic extraction, and an
AI-generated (LLM) insight report — for a college subject project (TWSMA, Sem 7).

This is a **college evaluation project**, not a production product. Priority is:
working, demo-able, well-documented, explainable in viva. Not: scalability,
live data pipelines, production reliability.

## What Has Been Decided
- Frontend: Next.js (React) with TypeScript
- Backend: Separate Python backend using FastAPI for NLP processing
- Database: MongoDB (Atlas free tier)
- Deployment: Frontend on Vercel. Backend hosting — see Open Decisions.
- Data strategy: Static/curated sample dataset (no live scraping/API integration for MVP)
- NLP approach: Pretrained models (sentiment via VADER/TextBlob/HuggingFace pipeline;
  topic extraction via TF-IDF/keyword-based approach)
- Authenticity score: Transparent weighted formula (not a trained custom ML model)
- Insight report: LLM API call (Claude/GPT) with computed stats fed into a prompt template

## What Has NOT Been Decided
- Exact Python backend hosting provider (Render vs Railway vs Fly.io) — recommended default: Render
- Exact list of sample influencers / dataset size for demo
- Exact weighting formula for the authenticity score
- Which LLM API will generate the insight report (Claude API vs OpenAI API) and how it's called from the backend
- UI/dashboard visual design details

## Current Architecture Status
Documented in Architecture.md. Not yet implemented. Some components marked
"DECISION REQUIRED."

## Current Implementation Status
Implementation has started. Completed so far:
- Step 1: Git initialized, base folder structure created (frontend/, backend/,
  data/, docs/), .gitignore in place
- Step 2: Next.js + TypeScript frontend shell written (package.json,
  tsconfig.json, next.config.mjs, app/layout.tsx, app/page.tsx,
  app/globals.css, .env.local.example)
- Step 3: FastAPI backend shell written (requirements.txt, main.py with CORS
  + health route wiring, routes/health.py, .env.example)

**IMPORTANT — verification status:** These files have been hand-written and
are structurally correct, but have **not yet been run** (`npm install`,
`npm run dev`, `pip install`, `uvicorn`) because the development sandbox used
to write them has no internet access to download packages. The developer
must run these locally and confirm they work — see Test-Checklist.md. Do not
treat Steps 2-3 as "done" until that local verification happens.

## Features Planned
See Feature.md for tracked breakdown. Summary:
1. Sample data ingestion (static JSON → MongoDB)
2. Fake-follower / engagement-authenticity scoring (formula-based)
3. Comment sentiment analysis (pretrained model)
4. Topic extraction from captions/comments
5. Dashboard UI showing scores, charts, sentiment breakdown
6. LLM-generated plain-English insight report
7. Deployment (Vercel + backend host)

## Features Completed
None yet.

## Features In Progress
None yet.

## Known Issues
None yet (no code exists).

## Known Risks
- Python NLP backend may not fit well within Vercel serverless constraints — mitigated by hosting backend separately (Render/Railway)
- Free-tier hosting (MongoDB Atlas, Render) may have cold-start delays during a live demo — should be tested before viva
- Scope creep risk: project is explicitly de-prioritized by the developer; must resist over-engineering
- LLM API costs/rate limits if report generation is called frequently during testing

## Things AI Must Avoid
- Do not silently introduce new frameworks/libraries not agreed in Decisions.md
- Do not fabricate test results or claim code was run when it wasn't
- Do not build "real" live scraping/API integrations — explicitly out of scope
- Do not over-engineer (no auth systems, no multi-user support, no microservices)
- Do not proceed to implementation without explicit approval after documentation review

## Immediate Next Step
Developer to run local verification of Steps 2-3 (npm install/dev, pip
install/uvicorn — see Test-Checklist.md). Once confirmed working, proceed to
Step 4: MongoDB Atlas connection setup.

## Last Updated
Initial creation — pre-implementation (documentation phase).

## AI Model/Version Used
Claude (Anthropic) — via claude.ai chat interface.
