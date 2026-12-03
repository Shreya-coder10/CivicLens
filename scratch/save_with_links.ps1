$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $src = "C:\Users\shrey\CivicLens\scratch\report_with_links.docx"
    $doc = $word.Documents.Open($src)
    $doc.Repaginate()
    $pages = $doc.ComputeStatistics(2)
    Write-Output "Verified clean open in Word! Total Physical Pages: $pages"
    $dsts = @(
        "C:\Users\shrey\CivicLens\CivicLens_BCA_Project_Report.docx",
        "C:\Users\shrey\CivicLens\public\CivicLens_BCA_Project_Report.docx",
        "C:\Users\shrey\Downloads\CivicLens_BCA_Project_Report.docx",
        "C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\CivicLens_BCA_Project_Report.docx"
    )
    foreach ($d in $dsts) {
        $doc.SaveAs2($d)
        Write-Output "Saved: $d ($((Get-Item $d).Length) bytes)"
    }
    $doc.Close(0)
} finally {
    $word.Quit()
}
