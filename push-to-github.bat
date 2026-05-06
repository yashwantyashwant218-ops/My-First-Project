@echo off
REM Yashwant's Calculator - GitHub Push Script
REM This script initializes git, commits, and pushes to GitHub

cd /d "C:\Users\Yashwant\Documents\BiglyBT Downloads\Black Myth - Wukong [FitGirl HV Repack]\MD5\VS CODE"

REM Configure Git
git config --global user.name "Yashwant"
git config --global user.email "yashwant@example.com"

REM Initialize repository
git init

REM Add all files
git add .

REM Create initial commit
git commit -m "Initial commit: Yashwant's Calculator project"

REM Add remote repository
git remote add origin https://github.com/Yashwant15/My-first-project.git

REM Push to main branch
git branch -M main
git push -u origin main

echo.
echo ========================================
echo Project pushed to GitHub successfully!
echo Repository: https://github.com/Yashwant15/My-first-project
echo ========================================
pause
