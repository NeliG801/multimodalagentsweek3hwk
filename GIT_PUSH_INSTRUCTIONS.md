# Push to GitHub

Your changes are **committed** locally. To push to GitHub:

1. **Create a new repository** on GitHub (if you don’t have one yet):
   - Go to https://github.com/new
   - Name it e.g. `AI-Internship` or `AI-Internship-main`
   - Do **not** initialize with a README (you already have one)

2. **Add the remote and push** from the project root (`AI-Internship-main`):

   ```bash
   cd c:\Users\DELL\Documents\development\AI-Internship-main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git push -u origin master
   ```

   Replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with your GitHub username and repo name.

3. If your default branch is `main` instead of `master`:

   ```bash
   git branch -M main
   git push -u origin main
   ```

**Latest commit:** `Add Critic Agent to week-3, tests, and documentation` (31 files, including week-3 Critic Agent, tests, and docs.)
