$word = New-Object -ComObject Word.Application
$word.Visible = $false
$doc = $word.Documents.Add()
$sec = $doc.Sections.Item(1)
$pn = $sec.Footers.Item(1).PageNumbers
Write-Output "PageNumbers type: $($pn.GetType().FullName)"
Write-Output "RestartNumberingAtSection: $($pn.RestartNumberingAtSection)"
$doc.Close(0)
$word.Quit()
