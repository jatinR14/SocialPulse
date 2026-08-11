# Architecture.md — SocialPulse AI

## System Overview
SocialPulse AI is a two-tier web application: a Next.js frontend (dashboard UI)
and a separate Python backend (NLP/scoring engine), backed by MongoDB for
storing sample influencer data and computed results. An external LLM API is
called to generate a plain-English insight report from computed statistics.

This is a demo-scale system operating on a static, curated dataset — not a
live, continuously-syncing production pipeline.

## Major Components / Modules

### Frontend (Next.js / React)
- Dashboard UI: list of sample influencers, individual profile view
- Displays: authenticity score, sentiment breakdown (charts), top topics,
  engagement stats, LLM-generated insight report
- Calls backend API to fetch computed data
- Deployed on Vercel

### Backend (Python — Flask or FastAPI)
- Exposes REST API endpoints consumed by the frontend
- Runs the analytics pipeline:
  - Loads influencer data from MongoDB
  - Computes authenticity score (weighted formula)
  - Runs sentiment analysis on comments (pretrained model)
  - Extracts topics from captions/comments (TF-IDF/keyword-based)
  - Calls external LLM API to generate insight report text
- DECISION REQUIRED: exact hosting provider (recommended: Render)

### Database (MongoDB — Atlas free tier)
- Stores: influencer profiles, posts, comments, precomputed scores/sentiment/topics
- Accessed only by the backend (frontend never talks to MongoDB directly)

### External APIs / Services
- LLM API (Claude or OpenAI — DECISION REQUIRED) for insight report generation
- No live social-media platform APIs used in MVP (static sample data instead)

### AI/ML Components
- Sentiment analysis: pretrained model (e.g. VADER, TextBlob, or a HuggingFace
  sentiment pipeline) — no custom training
- Topic extraction: TF-IDF / keyword frequency based approach — no custom
  training
- Authenticity scoring: rule-based weighted formula (not ML)
- Insight report generation: external LLM API call

### Authentication
Out of scope for MVP. This is a single-user demo application; no login system
planned. *(To be updated during development if this changes.)*

### Data Storage
MongoDB collections (exact schema to be finalized during implementation):
- `influencers` — profile-level data
- `posts` — captions, media references, per-post engagement
- `comments` — comment text, computed sentiment, per comment
- `reports` — cached LLM-generated insight reports (avoid recomputation)

*(To be updated during development.)*

## Data Flow (High Level)

```
User (browser)
      |
      v
Next.js Frontend (Vercel)
      |  HTTP request (e.g. GET /api/influencer/:id)
      v
Python Backend (Flask/FastAPI)
      |
      +--> MongoDB (fetch raw influencer/post/comment data)
      |
      +--> NLP pipeline (sentiment, topics, authenticity formula)
      |
      +--> LLM API (generate insight report text)
      |
      v
JSON response (scores + sentiment + topics + report)
      |
      v
Next.js Frontend renders dashboard
```

## Component Responsibilities
- **Frontend**: presentation only — renders data, no business logic/scoring
- **Backend**: all analytics logic, scoring, and LLM orchestration
- **Database**: persistent storage only, no logic
- **LLM API**: text generation only, given backend-computed stats as input

## Communication Between Components
- Frontend ↔ Backend: REST API over HTTPS, JSON payloads
- Backend ↔ MongoDB: `pymongo` driver
- Backend ↔ LLM API: HTTPS REST calls with API key from environment variable

## Deployment Architecture

```
                    +-------------------+
                    |     Vercel        |
                    |  (Next.js app)    |
                    +---------+---------+
                              |
                              | HTTPS (API calls)
                              v
                    +-------------------+
                    |  Render (or TBD)  |
                    | Python Backend    |
                    | (Flask/FastAPI)   |
                    +---------+---------+
                       |              |
                       v              v
              +----------------+  +----------------+
              | MongoDB Atlas  |  |   LLM API      |
              | (data storage) |  | (Claude/OpenAI)|
              +----------------+  +----------------+
```
DECISION REQUIRED: Backend hosting provider (recommended default: Render).

## High-Level Project Directory Structure

```
socialpulse-ai/
├── docs/                     # This documentation system
├── frontend/                 # Next.js application
│   ├── pages/ (or app/)
│   ├── components/
│   └── public/
├── backend/                  # Python Flask/FastAPI application
│   ├── app.py (or main.py)
│   ├── routes/
│   ├── services/             # scoring, sentiment, topics, llm_report
│   └── requirements.txt
├── data/                     # Sample/curated dataset (JSON) used for seeding MongoDB
└── README.md
```

*(Exact structure to be confirmed once implementation begins — marked here as
the current plan, not yet created on disk.)*
