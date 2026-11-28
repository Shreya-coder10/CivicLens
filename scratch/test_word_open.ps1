$word = New-Object -ComObject Word.Application
$word.Visible = $false
$docPath = "C:\Users\shrey\CivicLens\scratch\test_fixed_order.docx"

try {
    $doc = $word.Documents.Open($docPath)
    $pageCount = $doc.ComputeStatistics(2)
    Write-Output "SUCCESS! Word opened test_fixed_order.docx! Total Pages: $pageCount"
    Write-Output "Total Sections: $($doc.Sections.Count)"
    $doc.Close(0)
} catch {
    Write-Output "Word failed: $($_.Exception.Message)"
}

$word.Quit()
