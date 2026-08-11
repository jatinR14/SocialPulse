# Test-Checklist.md — SocialPulse AI

**IMPORTANT:** No test in this document may be marked "Passed" until it has
actually been executed and verified. All statuses below start as "Not Run."

## Environment Checks
| Check | Required | Status |
|---|---|---|
| Node.js installed | v18+ | Not Run |
| npm/yarn installed | latest | Not Run |
| Python installed | 3.10+ | Not Run |
| pip installed | latest | Not Run |
| MongoDB Atlas cluster created & connection string obtained | — | Not Run |
| LLM API key obtained (Claude or OpenAI) | — | Not Run |

## Build Checks
| Check | How | Expected Result | Status |
|---|---|---|---|
| Frontend dependencies install | `npm install` in `/frontend` | No errors, `node_modules` created | Not Run |
| Backend dependencies install | `pip install -r requirements.txt` in `/backend` | No errors | Not Run |
| Frontend builds | `npm run build` | Build completes without errors | Not Run |

## Run Checks
| Check | How | Expected Result | Status |
|---|---|---|---|
| Backend starts locally | `python app.py` (or `uvicorn main:app --reload`) | Server runs on expected port, no crash | Not Run |
| Frontend starts locally | `npm run dev` | App accessible at localhost, no crash | Not Run |
| Frontend can reach backend | Load dashboard page | Data loads without network/CORS errors | Not Run |

## Functional Tests

| Test ID | Feature | Steps | Expected Result | Status |
|---|---|---|---|---|
| FT-01 | Sample data seeding | Run seed script against MongoDB | Influencer/post/comment collections populated | Not Run |
| FT-02 | Authenticity score calculation | Request score for a sample influencer | Numeric score returned with breakdown of contributing factors | Not Run |
| FT-03 | Sentiment analysis | Request sentiment for a sample influencer's comments | Sentiment distribution (positive/negative/neutral %) returned | Not Run |
| FT-04 | Topic extraction | Request topics for a sample influencer | List of top topics/keywords returned | Not Run |
| FT-05 | LLM insight report generation | Request report for a sample influencer | Readable, coherent summary text returned, clearly AI-generated | Not Run |
| FT-06 | Dashboard renders influencer list | Load homepage | All sample influencers listed with basic stats | Not Run |
| FT-07 | Dashboard renders individual profile | Click into one influencer | Score, sentiment chart, topics, and report all visible | Not Run |

## API Tests
*(To be filled in with exact endpoints once backend routes are implemented.)*

| Endpoint | Method | Input | Expected Response | Error Cases | Status |
|---|---|---|---|---|---|
| `/api/influencers` | GET | none | List of influencer summaries | 500 if DB unreachable | Not Run |
| `/api/influencer/:id` | GET | influencer ID | Full profile with scores/sentiment/topics/report | 404 if ID not found | Not Run |

*(To be updated during development as real endpoints are finalized.)*

## UI Tests
| Page | Action | Expected Result | Status |
|---|---|---|---|
| Dashboard/home | Load page | Influencer cards visible with name + quick score | Not Run |
| Profile page | Load page | All sections (score, sentiment chart, topics, report) render without layout breakage | Not Run |
| Profile page | View on smaller screen width | Layout remains usable (basic responsiveness) | Not Run |

## Edge Cases
| Case | Expected Behavior | Status |
|---|---|---|
| Influencer with zero comments | Sentiment section shows "no data" gracefully, no crash | Not Run |
| Influencer with very short captions | Topic extraction handles gracefully, no crash | Not Run |
| LLM API failure/timeout | Frontend shows fallback message, does not crash whole page | Not Run |
| MongoDB temporarily unreachable | Backend returns clear error, frontend shows error state | Not Run |

## Error Handling
| Scenario | Expected Behavior | Status |
|---|---|---|
| Invalid influencer ID in URL | Backend returns 404, frontend shows "not found" message | Not Run |
| Backend down | Frontend shows connection error, not a blank/broken page | Not Run |

## Regression Tests
*(To be populated once first features are implemented — every time a new
feature is added, previously working features must be re-verified here.)*

## Final Definition of Done
A feature/task is only "Done" when:
1. Code is implemented
2. Code has actually been run and manually verified (not assumed)
3. Corresponding test(s) above are marked "Passed" with real verification
4. Relevant documentation (Decisions.md, Handover.md, Feature.md) is updated
5. No known regressions introduced
