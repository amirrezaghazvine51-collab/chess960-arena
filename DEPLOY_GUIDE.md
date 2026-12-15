# Publish Chess960 Arena for free

## 1) Extract the project
Download `Chess960AI_deploy.zip` and extract it to a normal folder, for example:
`C:\Users\OMEN\Chess960AI_deploy`

Make sure `render.yaml` and `requirements.txt` are directly inside that folder.

## 2) Put the project on GitHub
1. Sign in at https://github.com.
2. Create a new repository named `chess960-arena`.
3. Choose **Private** (recommended).
4. Do not initialize it with another README or .gitignore.
5. Upload the extracted project files (the contents of the folder, not the ZIP file) and commit them.

You can also use GitHub Desktop to publish the extracted folder as a private repository.

## 3) Deploy on Render
1. Sign in at https://render.com and connect your GitHub account.
2. Choose **New +** → **Blueprint**.
3. Select the `chess960-arena` repository.
4. Render reads `render.yaml`. Confirm the service uses the **Free** plan.
5. Apply and wait for the build and deploy to complete.
6. Open the public `https://chess960-arena.onrender.com` URL shown in your Render dashboard (the exact subdomain may differ if the name is taken).

## 4) Verify it
Open the public site, then check:
- `/api/health` returns `{"status":"online", ...}`.
- Start a random Chess960 game.
- Test a human move and an AI response at Level 2 or 3 first.

## Free-hosting notes
Render Free web services sleep after 15 minutes without inbound traffic and can take about a minute to wake up. The app's active games are in memory, so a restart/redeploy clears them. The hosted AI runs on Render CPU, not the NVIDIA GPU in the local PC. Level 5 may take longer on the free CPU.
