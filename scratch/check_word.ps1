try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    Write-Output "Word COM is AVAILABLE! Version: $($word.Version)"
    $word.Quit()
} catch {
    Write-Output "Word COM not available: $($_.Exception.Message)"
}
