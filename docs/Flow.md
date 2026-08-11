# Flow.md — SocialPulse AI

*(This describes the PLANNED flow. It will be corrected/updated once real
implementation confirms actual behavior.)*

## User Flow
1. User opens the deployed app (Vercel URL)
2. Sees a dashboard listing sample influencers with quick-glance stats
3. Clicks into one influencer
4. Sees full profile: authenticity score, sentiment breakdown chart, top
   topics, and an AI-generated insight report
5. (Optional/future) User can filter/sort influencer list

## Application Flow (Request → Response)

```
User clicks influencer in dashboard
        |
        v
Frontend sends GET /api/influencer/:id
        |
        v
Backend receives request
        |
        v
Backend fetches influencer + posts + comments from MongoDB
        |
        v
Backend runs (if not already cached):
   - authenticity score formula
   - sentiment analysis on comments
   - topic extraction on captions/comments
        |
        v
Backend sends computed stats to LLM API with a structured prompt
        |
        v
LLM API returns generated insight report text
        |
        v
Backend assembles full JSON response
        |
        v
Backend returns JSON to frontend
        |
        v
Frontend renders: score, chart, topics, report text
```

## Data Flow
- **Raw data**: sample JSON dataset → seeded into MongoDB once (seed script)
- **Computed data**: score/sentiment/topics computed on request (or cached in
  a `reports`/`computed` collection to avoid recomputation — TBD during
  implementation)
- **Generated data**: LLM report text, generated per request or cached

## Request/Response Flow (Example: Get Influencer Profile)
- Request: `GET /api/influencer/:id`
- Validation: backend checks `:id` exists in MongoDB; if not, returns 404
- Processing: runs scoring/sentiment/topic pipeline (or reads cached result)
- Response: JSON object containing:
  ```
  {
    "influencer": { ...profile fields... },
    "authenticity_score": <number>,
    "score_breakdown": { ... },
    "sentiment": { "positive": %, "neutral": %, "negative": % },
    "topics": [ "topic1", "topic2", ... ],
    "insight_report": "<LLM generated text>"
  }
  ```

## Important Function/Module Interactions
*(To be updated during development with actual function/module names once
backend code exists.)*

Planned backend service modules:
- `data_service` — fetch data from MongoDB
- `scoring_service` — compute authenticity score
- `sentiment_service` — run sentiment analysis
- `topic_service` — extract topics
- `report_service` — call LLM API and format report

## External API Flow
```
report_service
     |
     | POST request with prompt (includes computed stats)
     v
LLM API (Claude/OpenAI)
     |
     | returns generated text
     v
report_service formats and returns to main response
```
- API key stored in backend environment variable, never in frontend or
  committed to version control
- Failure handling: if LLM API call fails/times out, backend should return a
  graceful fallback (e.g. "Report generation unavailable" rather than crashing)

## Database Flow
```
Seed script (run once, manually)
     |
     v
data/*.json  --->  MongoDB collections (influencers, posts, comments)
     |
     v
Backend reads from these collections on each API request
     |
     v
(Optional) Backend writes computed results back to a `reports`/`computed`
collection to cache and avoid recomputing on every request
```

## AI/ML Flow (NLP Pipeline)
```
comments (text) 
     |
     v
Pretrained sentiment model (e.g. VADER/TextBlob/HuggingFace pipeline)
     |
     v
Sentiment scores per comment --> aggregated distribution

captions + comments (text)
     |
     v
TF-IDF / keyword frequency extraction
     |
     v
Top N topics/keywords

engagement metrics (likes, comments, followers, growth pattern)
     |
     v
Weighted formula
     |
     v
Authenticity score (0-100) + breakdown of contributing factors
```

## Error Flow
```
Any step fails (DB unreachable, LLM API timeout, missing data)
     |
     v
Backend catches error, logs it (console, not hidden)
     |
     v
Backend returns a clear error response (proper HTTP status + message)
     |
     v
Frontend displays a user-friendly error state (not a blank/crashed page)
```

*(To be updated during development as real error cases are encountered.)*
