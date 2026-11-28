$word = New-Object -ComObject Word.Application
$word.Visible = $false
$docPath = "C:\Users\shrey\CivicLens\scratch\repaired.docx"
$doc = $word.Documents.Open($docPath)

Write-Output "=== FINDING CHAPTER HEADINGS & FIGURES PAGE NUMBERS ==="
for ($i = 1; $i -le $doc.Paragraphs.Count; $i++) {
    $p = $doc.Paragraphs.Item($i)
    $txt = $p.Range.Text.Trim()
    
    $isTarget = $false
    if ($txt -match "^CHAPTER \d" -or $txt -match "^Annexure Snapshot" -or $txt -match "^Figure \d" -or $txt -match "^Figure A-" -or $txt -match "^Listing" -or $txt -match "^A-\d") {
        $isTarget = $true
    }
    if ($txt -match "CERTIFICATE" -or $txt -match "DECLARATION" -or $txt -match "ACKNOWLEDGEMENT" -or $txt -match "ABSTRACT" -or $txt -match "LIST OF" -or $txt -match "C O N T E N T S") {
        $isTarget = $true
    }
    
    if ($isTarget) {
        $page = $p.Range.Information([Microsoft.Office.Interop.Word.WdInformation]::wdActiveEndPageNumber)
        $secNum = $p.Range.Information([Microsoft.Office.Interop.Word.WdInformation]::wdActiveEndSectionNumber)
        if ($txt.Length -gt 60) { $txt = $txt.Substring(0, 60) }
        Write-Output "Page $page (Sec $secNum): $txt"
    }
}

$doc.Close(0)
$word.Quit()
