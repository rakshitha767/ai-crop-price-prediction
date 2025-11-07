1️⃣ Create a GitHub Repository

Go to GitHub
 and log in.

Click the + icon (top-right) → New repository.

Give it a name, e.g., ai-crop-price-prediction.

Add a description (optional).

Choose Public (or Private if you want).

Do not initialize with README, .gitignore, or license (we’ll add them locally).

Click Create repository.

2️⃣ Initialize Git Locally

Open your terminal or PowerShell in your project folder (C:\BATCH16-1\ai-crop-price-prediction) and run:

git init
git add .
git commit -m "Initial commit: AI Crop Price Prediction app"


git init → Initializes a Git repository.

git add . → Adds all files to staging.

git commit -m "..." → Commits the files with a message.

3️⃣ Connect to GitHub Repository

Copy the repository URL from GitHub (HTTPS recommended, e.g., https://github.com/<username>/ai-crop-price-prediction.git), then run:

git branch -M main
git remote add origin https://github.com/<username>/ai-crop-price-prediction.git
git push -u origin main


git branch -M main → Ensures the branch is named main.

git remote add origin ... → Links your local repo to GitHub.

git push -u origin main → Pushes your code to GitHub.

✅ After this, your project will be on GitHub, ready to be shared or deployed to Render.

If you want, I can give a full command list including optional README, .gitignore, and setup for Python projects so it’s fully ready. Do you want me to do that?