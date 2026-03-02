# ngrok_demo.ps1 — quick helper to run ngrok and display the public URL
# Usage: Open PowerShell in project root and run: .\scripts\ngrok_demo.ps1

$ngrok = Get-Command ngrok -ErrorAction SilentlyContinue
if (-not $ngrok) {
    Write-Host "ngrok not found in PATH. Download from https://ngrok.com/ and add to PATH, or run it manually."
    Write-Host "Once installed, run: ngrok http 8000"
    exit 1
}

Write-Host "Starting ngrok on port 8000..."
Start-Process ngrok -ArgumentList 'http 8000' -NoNewWindow
Start-Sleep -Seconds 2
Write-Host "After ngrok starts, open http://127.0.0.1:4040/status to see the public URL mappings."
Write-Host "Or run: ngrok http 8000"
