# SocialPulse AI — Influencer Intelligence Platform

## Project Description
SocialPulse AI is a demo-level web application that analyzes influencer
social-media content (captions and comments) using NLP and generates an
"Influencer Intelligence Profile" — an authenticity score, sentiment
breakdown, key content topics, and an AI-generated plain-English insight
report — to help evaluate whether an influencer is a genuine, suitable choice
for a brand campaign.

Built as a subject project (TWSMA, Semester 7).

## Problem Statement
Follower count and engagement rate alone don't reveal whether an influencer's
audience and engagement are genuine, or what their content actually connects
with. Existing commercial tools (HypeAuditor, Modash, Upfluence, etc.) mostly
score audience authenticity numerically but rarely analyze the actual text of
captions and comments. SocialPulse AI fills that gap by combining engagement
authenticity scoring with NLP-based sentiment and topic analysis, summarized
into an AI-generated report.

## Goals
- Demonstrate a working, explainable NLP-driven analytics pipeline
- Produce a clean, demo-able dashboard
- Keep every technical decision documented and defensible for viva
- Deliver within the developer's actual time budget (this is a
  lower-priority project relative to the developer's major and personal
  projects — scope is intentionally kept lean; see `docs/Constraints.md`)

## Planned Features
1. Sample influencer dataset (curated, static — no live scraping)
2. Authenticity/engagement scoring (transparent weighted formula)
3. Comment sentiment analysis (pretrained NLP model)
4. Topic extraction from captions/comments
5. Dashboard UI (influencer list + individual profile view)
6. LLM-generated plain-English insight report
7. Deployment (Vercel for frontend, separate host for backend)

## Planned Tech Stack
- **Frontend**: Next.js (React), deployed on Vercel
- **Backend**: Python (Flask or FastAPI)
- **Database**: MongoDB (Atlas free tier)
- **NLP**: Pretrained models only (e.g. VADER/TextBlob/HuggingFace sentiment
  pipeline, TF-IDF-based topic extraction)
- **LLM API**: Claude or OpenAI API (final choice pending) for insight report generation
- **Backend hosting**: Render (recommended default, pending confirmation)

## High-Level Architecture
```
User → Next.js Frontend (Vercel) → Python Backend (Flask/FastAPI)
                                          |         |
                                          v         v
                                     MongoDB    LLM API
```
See `docs/Architecture.md` for full detail.

## Planned Setup Instructions
*(Not yet applicable — no project structure exists on disk yet. This section
will be filled in with real, verified commands once the frontend/backend
scaffolding is actually created.)*

## Development Status
**Documentation phase.** No application code has been written yet. See
`docs/Handover.md` for the current live status.

## Documentation Links
- [docs/Handover.md](docs/Handover.md) — current project status
- [docs/Decisions.md](docs/Decisions.md) — decision log with reasoning
- [docs/Architecture.md](docs/Architecture.md) — system architecture
- [docs/Constraints.md](docs/Constraints.md) — scope and development boundaries
- [docs/Test-Checklist.md](docs/Test-Checklist.md) — testing/verification tracking
- [docs/Flow.md](docs/Flow.md) — application/data flow
- [docs/Rollback.md](docs/Rollback.md) — rollback and recovery strategy
- [docs/Feature.md](docs/Feature.md) — feature tracking
- [docs/Bug.md](docs/Bug.md) — bug tracking
