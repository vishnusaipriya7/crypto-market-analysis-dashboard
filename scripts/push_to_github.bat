@echo off
echo --- GitHub Upload Script ---
set /p repo_url="Enter your GitHub Repository URL (e.g., https://github.com/user/repo): "
git init
git add .
git commit -m "🚀 Initial Commit: Bitcoin Market Analytics & Risk Dashboard"
git branch -M main
git remote add origin %repo_url%
echo.
echo Attempting to push... You may be asked to log in to GitHub.
git push -u origin main
echo.
pause
