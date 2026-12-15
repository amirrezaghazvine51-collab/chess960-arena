# Chess960 Arena

A browser-playable Chess960 game with a FastAPI backend and a search-based AI opponent.

## Run locally on Windows

Open PowerShell in this folder:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn website.app:app --reload
```

Open http://127.0.0.1:8000

## Deploy free on Render

This repository includes `render.yaml`. Render uses it to configure:

- Python 3.12.10
- `pip install -r requirements.txt`
- `uvicorn website.app:app --host 0.0.0.0 --port $PORT`
- Health check at `/api/health`
- Free web-service plan

### Publish using GitHub

1. Create a **private** repository on GitHub.
2. Use GitHub Desktop to add this extracted project folder as a local repository.
3. Commit the files and publish the repository to GitHub.
4. In Render, choose **New → Blueprint** (or create a Web Service and connect the repository).
5. If using Blueprint, select the repository containing `render.yaml` and apply the configuration.
6. Wait for the deploy to finish. Render will show a public `https://...onrender.com` address.

Do not upload `.venv`, passwords, API keys, or personal data to GitHub.

## Current limitations

- Games are stored in server memory. A restart/redeploy clears active games.
- The free Render service sleeps after 15 minutes without traffic; the first visit after sleep can take about a minute.
- Free instances have limited CPU and RAM. Level 5 is the maximum search depth currently exposed, but its response time will depend on the cloud CPU.
- This project currently uses a CPU-based search engine. The local RTX 3060 is not available to the hosted service.
- This is a hobby/demo deployment. It does not yet have accounts, persistent game history, matchmaking, or abuse protection.

## Tests

```powershell
python -m unittest discover -s tests -v
```
