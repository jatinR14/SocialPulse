# Decisions.md — SocialPulse AI

This file logs every important technical decision, why it was made, and what
alternatives were considered. Purpose: so the developer can explain every
choice confidently in viva, and so the AI does not silently re-decide things
already settled.

---

## Decision: Frontend Framework

Date: Documentation phase (pre-implementation)
Status: Decided
Decision: Use Next.js (React) for the frontend.
Context: Needed a frontend framework that deploys easily to Vercel and supports
a dashboard-style UI with charts/reports.
Options Considered:
- Next.js (React)
- Plain React (Vite)
Chosen Option: Next.js
Why We Chose It: Best out-of-the-box fit for Vercel deployment; file-based
routing simplifies a small dashboard app; can also host lightweight API routes
if needed later.
Trade-offs: Slightly more framework overhead than plain Vite+React for a small
project, but negligible at this scale.
Consequences: Deployment pipeline assumes Vercel + Next.js conventions.
AI Model/Version: Claude (Anthropic)
Related Files: Architecture.md

---

## Decision: Backend / API Layer

Date: Documentation phase (pre-implementation)
Status: Decided
Decision: Use a separate Python backend (Flask or FastAPI) for NLP processing,
rather than Next.js API routes.
Context: Core value of the project is NLP (sentiment analysis, topic
extraction, authenticity scoring). Python has the strongest, easiest-to-use
libraries for this (NLTK/VADER, HuggingFace, scikit-learn, etc.).
Options Considered:
- Next.js API routes only (JavaScript-based NLP — weaker library ecosystem)
- Separate Python backend (Flask/FastAPI)
Chosen Option: Separate Python backend
Why We Chose It: Python has far more mature, well-documented NLP tooling.
Keeping NLP logic in Python also makes the code easier to explain in viva,
since most college NLP/ML coursework is Python-based.
Trade-offs: Requires running two separate services (frontend + backend)
instead of one unified Next.js app; adds a CORS/API-integration step.
Consequences: Backend needs separate hosting (see next decision).
AI Model/Version: Claude (Anthropic)
Related Files: Architecture.md, Flow.md

---

## Decision: Database

Date: Documentation phase (pre-implementation)
Status: Decided
Decision: Use MongoDB (MongoDB Atlas free tier).
Context: Needed to store influencer profiles, posts, comments, computed scores,
and topics — data with variable/nested structure per influencer.
Options Considered:
- Supabase (Postgres, relational)
- MongoDB (document-based)
- Self-hosted/managed PostgreSQL
Chosen Option: MongoDB
Why We Chose It: The data is naturally document-shaped — each influencer has a
variable number of posts, each post has a variable number of comments, and
each comment carries its own computed sentiment/topic fields. Modeling this
relationally would require multiple joined tables for what is conceptually one
nested object. MongoDB also has a generous free tier (Atlas) and integrates
easily with a Python backend via `pymongo`. Secondary reason: developer wants
MongoDB experience for their skillset/resume.
Trade-offs: Less rigid schema enforcement than a relational DB; must be
disciplined about data structure consistency in application code.
Consequences: Backend will use `pymongo` (or `motor` for async) to read/write
data. No SQL migrations needed.
AI Model/Version: Claude (Anthropic)
Related Files: Architecture.md, Flow.md

---

## Decision: Data Sourcing Strategy (No Live Scraping)

Date: Documentation phase (pre-implementation)
Status: Decided
Decision: Use a static/curated sample dataset of influencer posts and comments
instead of live API scraping from Instagram/YouTube/TikTok.
Context: Live platform APIs are heavily restricted for non-partnered
developers, and building real scraping infrastructure is out of scope given
project priority and timeline.
Options Considered:
- Live scraping / official platform APIs
- Static, manually curated or realistic sample dataset
Chosen Option: Static/curated sample dataset
Why We Chose It: Avoids API access approval delays, rate limits, and ToS risk.
Fully sufficient for demonstrating the analytics pipeline and dashboard in a
viva setting. Honest and defensible when asked directly by the professor.
Trade-offs: The app will not work on arbitrary real-world influencer accounts
— it is a demo over a fixed dataset.
Consequences: Data ingestion step loads sample JSON into MongoDB once, rather
than continuous live syncing.
AI Model/Version: Claude (Anthropic)
Related Files: Architecture.md, Flow.md, Constraints.md

---

## Decision: Authenticity Scoring Method

Date: Documentation phase (pre-implementation)
Status: Decided
Decision: Use a transparent, weighted-formula approach for the authenticity
score instead of a custom-trained ML model.
Context: A defensible, explainable score is more valuable for viva than a
black-box model with unclear training data/accuracy.
Options Considered:
- Custom-trained ML classifier (needs labeled fraud data we don't have)
- Transparent weighted formula on available signals (engagement ratio, comment
  repetition %, follower growth pattern, etc.)
Chosen Option: Weighted formula
Why We Chose It: Fully explainable — the developer can walk through exactly
how the score is computed, which is critical for a college viva. Avoids
needing a labeled training dataset that does not exist.
Trade-offs: Less sophisticated than commercial tools' real ML models; formula
weights are a judgment call, not learned.
Consequences: Formula and weights will be documented in Feature.md once
implemented.
AI Model/Version: Claude (Anthropic)
Related Files: Feature.md

---

## Decision: LLM-Generated Insight Report

Date: Documentation phase (pre-implementation)
Status: Decided
Decision: Generate the plain-English insight report by calling an LLM API
(Claude or GPT) with the computed stats inserted into a structured prompt.
Context: This is the most demo-impressive, lowest-effort feature — turns raw
numbers into a readable business summary.
Options Considered:
- Template-based text generation (no LLM)
- LLM API call with structured prompt
Chosen Option: LLM API call
Why We Chose It: Produces significantly more natural, varied, and impressive
output for minimal implementation effort compared to hand-written templates.
Trade-offs: Adds an external API dependency and potential cost/rate limits;
must clearly label output as AI-generated.
Consequences: Backend will need an API key (stored as environment variable,
never hardcoded/committed).
AI Model/Version: Claude (Anthropic)
Related Files: Architecture.md, Flow.md

---

## Decision: Frontend Language — TypeScript

Date: Implementation phase, Step 2
Status: Decided
Decision: Use TypeScript instead of plain JavaScript for the Next.js frontend.
Context: Needed to pick before writing any frontend code.
Options Considered: JavaScript, TypeScript
Chosen Option: TypeScript
Why We Chose It: Catches type errors early, and shows stronger engineering
practice for viva/report purposes.
Trade-offs: Slightly more setup/verbosity than plain JS.
Consequences: All frontend files use `.tsx`/`.ts` extensions; `tsconfig.json`
added to project.
AI Model/Version: Claude (Anthropic)
Related Files: Architecture.md, frontend/tsconfig.json

---

## Decision: Backend Framework — FastAPI

Date: Implementation phase, Step 3
Status: Decided
Decision: Use FastAPI instead of Flask for the Python backend.
Context: Needed to pick before writing any backend code.
Options Considered: Flask, FastAPI
Chosen Option: FastAPI
Why We Chose It: Modern async support, automatic interactive API docs
(Swagger UI at `/docs`), and built-in request/response validation — useful
both for development speed and for demonstrating the API cleanly in a viva.
Trade-offs: Slightly less ubiquitous in basic tutorials than Flask, but the
difference is minor at this project's scale.
Consequences: Backend uses FastAPI's `APIRouter` pattern; run via `uvicorn`
instead of Flask's built-in server.
AI Model/Version: Claude (Anthropic)
Related Files: Architecture.md, backend/main.py

---

## Open Decisions (Not Yet Finalized)

### Open Decision: Backend Hosting Provider
Status: Undecided — recommended default is **Render** (free tier), alternative:
Railway or Fly.io. Reason for recommendation: Vercel's serverless functions
are not well-suited to heavier Python NLP dependencies (package size, cold
starts). Needs developer confirmation before deployment phase.

### Open Decision: Which LLM API for Insight Reports
Status: Undecided — Claude API vs OpenAI API. Needs developer confirmation
(likely based on whichever API key/credits are available).

### Open Decision: Exact Authenticity Score Formula/Weights
Status: To be defined during Feature implementation of that specific feature.

### Open Decision: Sample Dataset Size & Content
Status: To be defined — how many sample influencers, how many posts/comments
each, real vs. synthetic data.

*(To be updated during development.)*
