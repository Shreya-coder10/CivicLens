$word = New-Object -ComObject Word.Application
$word.Visible = $false
$docPath = "C:\Users\shrey\CivicLens\CivicLens_BCA_Project_Report.docx"
$doc = $word.Documents.Open($docPath)

$pageCount = $doc.ComputeStatistics([Microsoft.Office.Interop.Word.WdStatistic]::wdStatisticPages)
Write-Output "Total Pages in Word: $pageCount"
Write-Output "Total Sections in Word: $($doc.Sections.Count)"

for ($i = 1; $i -le $doc.Sections.Count; $i++) {
    $sec = $doc.Sections.Item($i)
    $startPage = $sec.PageSetup.PageStartingNumber
    $restart = $sec.PageSetup.RestartNumberingAtSection
    $firstPara = $sec.Range.Paragraphs.Item(1).Range.Text.Trim()
    if ($firstPara.Length -gt 40) { $firstPara = $firstPara.Substring(0, 40) }
    Write-Output "Section $i - StartPage=$startPage, Restart=$restart, FirstPara='$firstPara'"
}

$doc.Close([Microsoft.Office.Interop.Word.WdSaveOptions]::wdDoNotSaveChanges)
$word.Quit()
