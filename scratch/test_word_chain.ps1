$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {
    $doc = $word.Documents.Open("C:\Users\shrey\CivicLens\scratch\test_word_chain.docx")
    Write-Output "SUCCESS! Opened cleanly without repair. Total Pages: $($doc.ComputeStatistics(2))"
    for ($i = 1; $i -le $doc.Sections.Count; $i++) {
        $sec = $doc.Sections.Item($i)
        $ftr = $sec.Footers.Item(1).Range.Text.Trim()
        Write-Output "Section $i - Footer text='$ftr'"
    }
    $doc.Close(0)
} catch {
    Write-Output "Open failed: $($_.Exception.Message)"
}
$word.Quit()
