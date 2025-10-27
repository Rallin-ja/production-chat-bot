# TODO: Fix All Project Problems

## Step 1: Configuration Fixes
- [x] Create .env file for backend URL and other configs
- [x] Update backend/app.py to load from .env
- [x] Update frontend files to use dynamic BACKEND_URL (e.g., from window.location or config)

## Step 2: Path and Data Persistence Fixes
- [x] Improve path handling in backend/app.py (use absolute paths or config)
- [x] Add better error handling for Excel operations (backup, logging)
- [ ] Consider switching to SQLite for logging (optional, but better)

## Step 3: Error Handling and Validation
- [x] Add try-except blocks in API routes
- [x] Add input validation in backend and frontend
- [x] Add logging for errors

## Step 4: Dependencies and Environment
- [x] Add python-dotenv to requirements.txt
- [x] Suggest virtual environment setup in README

## Step 5: Security and CORS
- [x] Update CORS to allow multiple origins or use env var
- [ ] Add basic rate limiting (optional)

## Step 6: Testing and Documentation
- [x] Create README.md with setup instructions
- [ ] Add basic tests (optional, but suggest)

## Step 7: Code Quality
- [ ] Refactor duplicated code
- [x] Add comments and docstrings

## Step 8: Deployment
- [x] Remove debug mode, add production config
- [ ] Add Dockerfile or deployment notes

## Step 9: Testing Fixes
- [ ] Run backend and frontend, test API endpoints
- [ ] Check Excel file creation and logging
