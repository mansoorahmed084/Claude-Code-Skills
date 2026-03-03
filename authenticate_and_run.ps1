# PowerShell script to authenticate NotebookLM and run the workflow

Write-Host "Step 1: Authenticating with NotebookLM..." -ForegroundColor Cyan
Write-Host "A browser window will open. Please complete the Google login." -ForegroundColor Yellow
Write-Host ""

# Set encoding for Unicode support
$env:PYTHONIOENCODING = "utf-8"
$env:PYTHONUTF8 = "1"

# Run login (this will open browser)
notebooklm login

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "Authentication successful!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Step 2: Running YouTube to NotebookLM workflow..." -ForegroundColor Cyan
    Write-Host ""
    
    # Change to script directory
    Set-Location "C:\temp\AI\Claude Code Skills\YouTube to NotebookLM"
    
    # Run the integration script
    python yt_to_notebooklm.py "Claude Code Skills" `
        --count 10 `
        --notebook "Top Claude Code Skills Analysis" `
        --generate infographic `
        --orientation landscape `
        --detail detailed `
        --output "C:\temp\AI\claude-skills-infographic.png"
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host ""
        Write-Host "Workflow completed successfully!" -ForegroundColor Green
        Write-Host "Infographic saved to: C:\temp\AI\claude-skills-infographic.png" -ForegroundColor Green
    } else {
        Write-Host ""
        Write-Host "Error during workflow execution. Check the output above." -ForegroundColor Red
    }
} else {
    Write-Host ""
    Write-Host "Authentication failed or was cancelled." -ForegroundColor Red
    Write-Host "Please run 'notebooklm login' manually and try again." -ForegroundColor Yellow
}
