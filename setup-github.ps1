# ============================================================================
#  data-craft → GitHub (Private Repo)  ·  PowerShell setup script
#  Target: Windows PowerShell 5.1+ or PowerShell 7+
#  Run from inside the unzipped data-craft folder.
# ============================================================================

# Stop on any unhandled error
$ErrorActionPreference = "Stop"

# ----------------------------------------------------------------------------
# CONFIG — change these if you ever want to fork this script for another repo
# ----------------------------------------------------------------------------
$GITHUB_USER       = "yixiliu617"
$REPO_NAME         = "data-craft"
$REPO_DESCRIPTION  = "Beautiful, themed data displays with Claude. Four visual idioms, four voices, one skill."
$INITIAL_COMMIT_MSG = "Initial commit: data-craft v0.9 - four themes, four examples"
$DEFAULT_BRANCH    = "main"

# ----------------------------------------------------------------------------
# 0. Sanity checks
# ----------------------------------------------------------------------------
Write-Host ""
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host "  data-craft -> GitHub private repo setup"                        -ForegroundColor Cyan
Write-Host "================================================================" -ForegroundColor Cyan
Write-Host ""

# Are we in the right folder?
$expectedFiles = @("README.md", "SKILL.md", "LICENSE", "examples", "themes", "docs")
$missing = $expectedFiles | Where-Object { -not (Test-Path $_) }
if ($missing.Count -gt 0) {
    Write-Host "ERROR: this does not look like the data-craft folder." -ForegroundColor Red
    Write-Host "       Missing: $($missing -join ', ')" -ForegroundColor Red
    Write-Host ""
    Write-Host "       cd into the unzipped data-craft folder and run this script from there." -ForegroundColor Yellow
    exit 1
}
Write-Host "[OK] data-craft folder detected." -ForegroundColor Green

# Is git installed?
$gitVersion = git --version 2>$null
if (-not $gitVersion) {
    Write-Host "ERROR: git is not installed or not in PATH." -ForegroundColor Red
    Write-Host "       Install from https://git-scm.com/download/win" -ForegroundColor Yellow
    exit 1
}
Write-Host "[OK] $gitVersion" -ForegroundColor Green

# Is there already a .git folder?  If so, we don't want to clobber it.
if (Test-Path ".git") {
    Write-Host "WARNING: .git folder already exists in this directory." -ForegroundColor Yellow
    $response = Read-Host "          Continue anyway? Existing git history will be respected. (y/N)"
    if ($response -ne "y" -and $response -ne "Y") {
        Write-Host "Aborted." -ForegroundColor Yellow
        exit 0
    }
}

# Is the gh (GitHub CLI) available?  If yes we use the fast path.
$ghAvailable = $false
$ghVersion = gh --version 2>$null
if ($ghVersion) {
    $ghAvailable = $true
    Write-Host "[OK] GitHub CLI detected. Will use fast path." -ForegroundColor Green
} else {
    Write-Host "[INFO] GitHub CLI (gh) not detected. Will use manual path." -ForegroundColor Cyan
}

Write-Host ""

# ----------------------------------------------------------------------------
# 1. Initialize git and stage everything
# ----------------------------------------------------------------------------
if (-not (Test-Path ".git")) {
    Write-Host "[1/4] Initializing git repository..." -ForegroundColor Cyan
    git init | Out-Null
    git branch -M $DEFAULT_BRANCH
    Write-Host "      Done." -ForegroundColor Green
} else {
    Write-Host "[1/4] Git repository already initialized. Skipping." -ForegroundColor Cyan
}

# Stage and commit (only if there are changes)
Write-Host "[2/4] Staging files..." -ForegroundColor Cyan
git add . | Out-Null

# Check whether there is anything to commit
$status = git status --porcelain
if ($status) {
    git commit -m $INITIAL_COMMIT_MSG | Out-Null
    Write-Host "      Initial commit created." -ForegroundColor Green
} else {
    Write-Host "      Nothing to commit (working tree clean)." -ForegroundColor Yellow
}

# ----------------------------------------------------------------------------
# 2. Create the GitHub repo (fast path with gh, fallback to manual)
# ----------------------------------------------------------------------------
$remoteUrl = "https://github.com/$GITHUB_USER/$REPO_NAME.git"

# Has a remote already been added?
$existingRemote = git remote get-url origin 2>$null
if ($existingRemote) {
    Write-Host "[3/4] Remote 'origin' already configured: $existingRemote" -ForegroundColor Cyan
} else {
    if ($ghAvailable) {
        Write-Host "[3/4] Creating private repo on GitHub via gh CLI..." -ForegroundColor Cyan

        # Make sure the user is logged in to gh
        $authStatus = gh auth status 2>&1
        if ($LASTEXITCODE -ne 0) {
            Write-Host "      You are not logged in to GitHub CLI." -ForegroundColor Yellow
            Write-Host "      Running 'gh auth login' now..." -ForegroundColor Yellow
            gh auth login
            if ($LASTEXITCODE -ne 0) {
                Write-Host "ERROR: gh auth login failed. Aborting." -ForegroundColor Red
                exit 1
            }
        }

        # Create the repo as private. --source=. uses current dir, --remote=origin adds remote, --push pushes.
        # We split this: create first, push separately, so error messages are clearer.
        gh repo create "$GITHUB_USER/$REPO_NAME" `
            --private `
            --description $REPO_DESCRIPTION `
            --source=. `
            --remote=origin

        if ($LASTEXITCODE -ne 0) {
            Write-Host "ERROR: gh repo create failed." -ForegroundColor Red
            Write-Host "       The repo may already exist on GitHub." -ForegroundColor Yellow
            Write-Host "       If so, run this script again - it will detect the existing remote." -ForegroundColor Yellow
            exit 1
        }
        Write-Host "      Private repo created at https://github.com/$GITHUB_USER/$REPO_NAME" -ForegroundColor Green
    } else {
        # Manual fallback: open browser, prompt user to create the repo
        Write-Host "[3/4] Manual repo creation needed (no gh CLI)." -ForegroundColor Yellow
        Write-Host ""
        Write-Host "      Steps:" -ForegroundColor Cyan
        Write-Host "      1. Go to https://github.com/new" -ForegroundColor White
        Write-Host "      2. Repository name:  $REPO_NAME" -ForegroundColor White
        Write-Host "      3. Description:      $REPO_DESCRIPTION" -ForegroundColor White
        Write-Host "      4. Visibility:       PRIVATE (important - we don't want this public yet)" -ForegroundColor White
        Write-Host "      5. Do NOT initialize with README, .gitignore, or license (we have all three)" -ForegroundColor White
        Write-Host "      6. Click 'Create repository'" -ForegroundColor White
        Write-Host ""
        Start-Process "https://github.com/new"
        Read-Host "      Press ENTER when the empty repo has been created on github.com"

        git remote add origin $remoteUrl
        Write-Host "      Remote 'origin' added: $remoteUrl" -ForegroundColor Green
    }
}

# ----------------------------------------------------------------------------
# 3. Push to GitHub
# ----------------------------------------------------------------------------
Write-Host "[4/4] Pushing to GitHub..." -ForegroundColor Cyan
git push -u origin $DEFAULT_BRANCH

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "ERROR: git push failed." -ForegroundColor Red
    Write-Host "       Common causes:" -ForegroundColor Yellow
    Write-Host "       - Authentication failed: try 'gh auth login' or set up a Personal Access Token" -ForegroundColor Yellow
    Write-Host "       - The remote repo already has commits: try 'git pull --rebase origin $DEFAULT_BRANCH' first" -ForegroundColor Yellow
    Write-Host "       - Network/firewall issue" -ForegroundColor Yellow
    exit 1
}

# ----------------------------------------------------------------------------
# Done
# ----------------------------------------------------------------------------
Write-Host ""
Write-Host "================================================================" -ForegroundColor Green
Write-Host "  SUCCESS"                                                        -ForegroundColor Green
Write-Host "================================================================" -ForegroundColor Green
Write-Host ""
Write-Host "  Your private repo is live at:" -ForegroundColor Cyan
Write-Host "  https://github.com/$GITHUB_USER/$REPO_NAME" -ForegroundColor White
Write-Host ""
Write-Host "  Next steps:" -ForegroundColor Cyan
Write-Host "  - Browse the repo on GitHub and read it as a stranger would" -ForegroundColor White
Write-Host "  - When SKILL.md is ready, flip the repo to public via Settings -> General -> Danger Zone" -ForegroundColor White
Write-Host "  - Or via gh CLI:  gh repo edit $GITHUB_USER/$REPO_NAME --visibility public" -ForegroundColor White
Write-Host ""
