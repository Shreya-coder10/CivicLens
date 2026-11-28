$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {
    $src = "C:\Users\shrey\CivicLens\scratch\test_updated_tables.docx"
    $doc = $word.Documents.Open($src)
    $doc.Repaginate()
    
    $pages = $doc.ComputeStatistics(2)
    Write-Output "Final Verification: Document opened cleanly. Total Pages: $pages"
    
    $dsts = @(
        "C:\Users\shrey\CivicLens\CivicLens_BCA_Project_Report.docx",
        "C:\Users\shrey\CivicLens\public\CivicLens_BCA_Project_Report.docx",
        "C:\Users\shrey\Downloads\CivicLens_BCA_Project_Report.docx",
        "C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\CivicLens_BCA_Project_Report.docx"
    )
    
    foreach ($d in $dsts) {
        $doc.SaveAs2($d)
        $size = (Get-Item $d).Length
        Write-Output "Saved to $d (Size: $size bytes)"
    }
    
    $doc.Close(0)
    Write-Output "All files saved and closed cleanly!"
} finally {
    $word.Quit()
}
