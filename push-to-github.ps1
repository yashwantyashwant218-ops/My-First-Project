# Yashwant's Calculator - GitHub Push Script (PowerShell)
# This script initializes git, commits, and pushes to GitHub

# Add Git to PATH
$env:Path += ";C:\Program Files\Git\bin;C:\Program Files\Git\cmd"

# Change to project directory
Set-Location -LiteralPath 'C:\Users\Yashwant\Documents\BiglyBT Downloads\Black Myth - Wukong [FitGirl HV Repack]\MD5\VS CODE'

Write-Host "Configuring Git..." -ForegroundColor Green
git config --global user.name "Yashwant"
git config --global user.email "yashwant@example.com"

Write-Host "Initializing repository..." -ForegroundColor Green
git init

Write-Host "Adding files..." -ForegroundColor Green
git add .

Write-Host "Creating initial commit..." -ForegroundColor Green
git commit -m "Initial commit: Yashwant's Calculator project"

Write-Host "Adding remote repository..." -ForegroundColor Green
git remote add origin https://github.com/Yashwant15/My-first-project.git

Write-Host "Pushing to main branch..." -ForegroundColor Green
git branch -M main
git push -u origin main

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Project pushed to GitHub successfully!" -ForegroundColor Green
Write-Host "Repository: https://github.com/Yashwant15/My-first-project" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
