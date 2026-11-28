$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {
    $doc = $word.Documents.Open("C:\Users\shrey\CivicLens\scratch\chitransh_struct_step1.docx")
    $doc.Repaginate()

    Write-Output "=== SECTIONS CHECK (Printed=Info(1), Physical=Info(3)) ==="
    for ($s = 1; $s -le $doc.Sections.Count; $s++) {
        $sec = $doc.Sections.Item($s)
        $p1 = $sec.Range.Paragraphs.Item(1)
        $pLast = $sec.Range.Paragraphs.Item($sec.Range.Paragraphs.Count)
        $adj1 = $p1.Range.Information(1)
        $phys1 = $p1.Range.Information(3)
        $adjL = $pLast.Range.Information(1)
        $physL = $pLast.Range.Information(3)
        $ftrTxt = $sec.Footers.Item(1).Range.Text.Trim()
        $restart = $sec.Footers.Item(1).PageNumbers.RestartNumberingAtSection
        $startN = $sec.Footers.Item(1).PageNumbers.StartingNumber
        $firstTxt = $p1.Range.Text.Trim() -replace "`r"," " -replace "`n"," "
        if ($firstTxt.Length -gt 35) { $firstTxt = $firstTxt.Substring(0, 35) }
        Write-Output "Sec $($s.ToString('00')): Printed=$adj1..$adjL (Phys=$phys1..$physL) | Restart=$restart($startN) | Ftr='$ftrTxt' | '$firstTxt'"
    }
    $doc.Close(0)
} finally {
    $word.Quit()
}
