$word = New-Object -ComObject Word.Application
$word.Visible = $false
$docPath = "C:\Users\shrey\CivicLens\scratch\test_fixed_order.docx"
$repairedPath = "C:\Users\shrey\CivicLens\scratch\repaired.docx"

$doc = $word.Documents.Open($docPath, $false, $false, $false, [Type]::Missing, [Type]::Missing, $false, [Type]::Missing, [Type]::Missing, [Type]::Missing, [Type]::Missing, $false, $true)
$doc.SaveAs2($repairedPath)
$doc.Close(0)
$word.Quit()
Write-Output "Repaired doc saved successfully!"
