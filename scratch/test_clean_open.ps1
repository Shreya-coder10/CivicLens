$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {
    $doc = $word.Documents.Open("C:\Users\shrey\CivicLens\scratch\repaired.docx")
    $p = $doc.ComputeStatistics(2)
    Write-Output "Clean open SUCCEEDED! Pages: $p"
    $doc.Close(0)
} catch {
    Write-Output "Open failed: $($_.Exception.Message)"
}
$word.Quit()
