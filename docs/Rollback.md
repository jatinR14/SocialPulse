# Rollback.md — SocialPulse AI

**Core principle: a rollback is only possible if Git is actually being used.**
This project must be a Git repository from the very first commit, before any
implementation begins.

## Before Changes
- Ensure working directory is clean (`git status` shows no uncommitted changes)
  before starting a new feature/session
- Create a commit at the start of each work session representing the last
  known-good state
- Note the commit hash for that session's starting point in the daily log

## Small Changes
- To revert the most recent uncommitted change: `git checkout -- <file>`
- To revert the most recent commit (keep changes staged): `git reset --soft HEAD~1`
- To completely discard the most recent commit: `git reset --hard HEAD~1`
  (only if certain nothing valuable will be lost)

## Large Changes
- Identify the last known-good commit hash (check Handover.md / daily log for
  reference points)
- Revert with: `git reset --hard <commit-hash>` (discards everything after) or
  `git revert <commit-hash>` (safer — creates a new commit undoing changes,
  preserves history)
- After reverting, re-run the relevant section of Test-Checklist.md to confirm
  the app is back to a working state
- Check whether any files outside version control (e.g. `.env` secrets, local
  MongoDB data) also need manual restoration

## Database Changes
- MongoDB is schema-flexible, so there are no formal "migrations" in the
  relational sense, but:
  - Before any bulk data change (e.g. re-seeding), export current collections
    as a backup: `mongodump` (or Atlas's built-in backup/export tools)
  - To restore: `mongorestore` from the backup
  - Seed script should be idempotent (safe to re-run) where possible
- Since this is a demo dataset, worst case is simply re-running the seed
  script from the original `data/*.json` files

## Dependency Changes
- Frontend: revert `package.json`/`package-lock.json` via Git, then
  `npm install` to restore previous dependency state
- Backend: revert `requirements.txt` via Git, then
  `pip install -r requirements.txt` to restore previous dependency state
- Never manually edit lockfiles by hand — always regenerate via the package
  manager

## Emergency Recovery
If the application stops working after an AI-generated change and the cause
isn't immediately obvious:
1. Stop — do not keep making further changes on top of a broken state
2. Run `git diff` against the last known-good commit to see exactly what changed
3. If the cause is unclear within a few minutes, revert to the last known-good
   commit (`git reset --hard <hash>`) rather than debugging under time pressure
4. Re-verify using Test-Checklist.md before resuming new work
5. Log what broke and why in Bug.md, so the same mistake isn't repeated

## Note
Never assume a rollback is possible without Git. Before implementation begins,
confirm: `git init` has been run, an initial commit exists, and (recommended)
the repo is pushed to a remote (GitHub) as an off-machine backup.
