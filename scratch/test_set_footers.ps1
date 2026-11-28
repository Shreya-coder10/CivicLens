$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {
    $doc = $word.Documents.Open("C:\Users\shrey\CivicLens\scratch\repaired.docx")
    Write-Output "Sections count: $($doc.Sections.Count)"
    
    # Configure each section
    for ($i = 1; $i -le $doc.Sections.Count; $i++) {
        $sec = $doc.Sections.Item($i)
        
        $sec.Footers.Item(1).LinkToPrevious = $false
        $sec.Footers.Item(1).Range.Text = ""
        $sec.Footers.Item(1).PageNumbers.RestartNumberingAtSection = $false
        
        # Check if content section
        $isContent = ($i -eq 2) -or ($i -in @(4, 6, 8, 10, 12, 14))
        
        if ($isContent) {
            $sec.Footers.Item(1).PageNumbers.Add(1, $true) | Out-Null
            Write-Output "Section $($i) - Numbered"
        } else {
            Write-Output "Section $($i) - Unnumbered"
        }
    }
    
    $doc.Repaginate()
    Write-Output "Repaginated! Total Pages: $($doc.ComputeStatistics(2))"
    $doc.SaveAs2("C:\Users\shrey\CivicLens\scratch\test_footers_set.docx")
    $doc.Close(0)
    Write-Output "Saved test_footers_set.docx successfully!"
} finally {
    $word.Quit()
}
