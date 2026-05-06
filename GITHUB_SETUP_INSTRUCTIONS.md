# Push Calculator Project to GitHub - MANUAL INSTRUCTIONS

## Prerequisites

Before running the push script, you MUST have Git installed. Follow these steps:

### 1. Install Git

**Option A: Using Chocolatey (if installed)**
```powershell
choco install git -y
```

**Option B: Download from Git Website**
- Visit: https://git-scm.com/download/win
- Download and run the installer
- Use default settings
- Restart your computer

**Option C: Using Microsoft Store**
- Open Microsoft Store
- Search for "Git"
- Install "Git for Windows"

### 2. Verify Git Installation

Open PowerShell and run:
```powershell
git --version
```

You should see something like: `git version 2.54.0.windows.1`

### 3. Run the Push Script

Once Git is installed, run the PowerShell script:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
cd 'C:\Users\Yashwant\Documents\BiglyBT Downloads\Black Myth - Wukong [FitGirl HV Repack]\MD5\VS CODE'
& .\push-to-github.ps1
```

### 4. GitHub Authentication

When Git prompts for credentials:
- Username: `Yashwant15`
- Password: Use a **Personal Access Token** (NOT your password)
  
**To create a Personal Access Token:**
1. Go to https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Give it a name like "Calculator Push"
4. Select scopes: `repo` (full control of private repositories)
5. Click "Generate token"
6. Copy the token and paste it when Git asks for your password

### Project Details

- **Repository**: My-first-project
- **URL**: https://github.com/Yashwant15/My-first-project
- **Files to push**:
  - calculator.py
  - calculator_server.py
  - def calculator().txt
  - README.md
  - push-to-github.ps1
  - push-to-github.bat

### Troubleshooting

If you get errors:
- Make sure Git is installed and in your PATH
- Use a Personal Access Token instead of your GitHub password
- Make sure the repository exists on GitHub at: https://github.com/Yashwant15/My-first-project

Good luck! Your calculator project will be live on GitHub.
