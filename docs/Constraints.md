# Constraints.md — SocialPulse AI

## Technology Constraints

### Allowed Technologies
- Frontend: Next.js (React), Tailwind CSS (or similar) for styling, a charting
  library (e.g. Recharts/Chart.js) for the dashboard
- Backend: Python (Flask or FastAPI — final pick made at implementation start,
  recorded in Decisions.md)
- NLP libraries: pretrained/off-the-shelf only (e.g. VADER, TextBlob,
  HuggingFace `transformers` pipelines, scikit-learn for TF-IDF)
- Database: MongoDB (Atlas)
- Deployment: Vercel (frontend), Render or equivalent (backend)
- LLM API: Claude API or OpenAI API (final pick recorded in Decisions.md)

### Technologies That Should Not Be Introduced Unnecessarily
- No additional frontend frameworks/state-management libraries (Redux, etc.)
  unless a specific, justified need arises
- No custom-trained ML models — pretrained models only, per Decisions.md
- No microservices split beyond frontend/backend — keep it to two services
- No authentication/user-account system unless explicitly requested
- No message queues, caching layers, or other infra not needed at this scale

## Architecture Constraints
- Frontend and backend must remain independently deployable and independently
  runnable in local development
- Frontend must not contain business/scoring logic — that stays in the backend
- Backend must not be silently restructured (e.g. into microservices) without
  a recorded decision in Decisions.md

## Code Constraints
- Keep code simple and readable — this must be explainable in a viva by the
  developer in their own words
- Avoid unnecessary abstraction (no premature design patterns, no
  over-generalized "framework-within-the-framework" code)
- Follow consistent naming conventions across frontend/backend
- Do not duplicate logic between frontend and backend
- Do not introduce new dependencies without explaining why in the relevant
  Decisions.md entry or session note

## AI Constraints
The AI (Claude, assisting this project) must:
- Explain its plan before major implementation steps
- Ask before making major architectural changes
- Never silently change the tech stack decided in Decisions.md
- Never delete important functionality without explicit permission
- Never modify unrelated files during a focused change
- Never add dependencies without explaining why
- Never claim something works without it actually being run/verified
- Never fabricate test results
- Never hide errors from the developer
- Never make large, unrelated refactors
- Make one logical change at a time
- Never invent "completed work" in Handover.md/Feature.md that hasn't
  actually been done

## Scope Constraints

### In Scope (MVP)
- Static/curated sample dataset (no live scraping)
- Sentiment analysis on sample comments (pretrained model)
- Topic extraction on sample captions/comments
- Rule-based authenticity/engagement scoring
- Dashboard UI displaying scores, charts, and breakdowns
- LLM-generated plain-English insight report
- Deployment to Vercel (frontend) + a backend host

### Out of Scope
- Live scraping or official platform API integration (Instagram/YouTube/TikTok)
- User authentication / multi-user accounts
- Real-time monitoring or alerting
- Custom-trained ML/fraud-detection models
- Influencer network/social graph analysis
- Payment/subscription features
- Production-grade error handling, logging infrastructure, or horizontal scaling
- Mobile app version

This scope reflects the project's actual priority: a well-documented,
demonstrable, explainable college submission — not a production system.
