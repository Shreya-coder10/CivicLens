$word = New-Object -ComObject Word.Application
$word.Visible = $false
$docPath = "C:\Users\shrey\CivicLens\scratch\test_fixed_order.docx"

try {
    # OpenAndRepair is parameter 16 in Word.Documents.Open
    # Parameters: FileName, ConfirmConversions, ReadOnly, AddToRecentFiles, PasswordDocument, PasswordTemplate, Revert, WritePasswordDocument, WritePasswordTemplate, Format, Encoding, Visible, OpenAndRepair, DocumentDirection, NoEncodingDialog, XMLTransform
    $doc = $word.Documents.Open($docPath, $false, $false, $false, [Type]::Missing, [Type]::Missing, $false, [Type]::Missing, [Type]::Missing, [Type]::Missing, [Type]::Missing, $false, $true)
    Write-Output "Word opened with Repair! Pages: $($doc.ComputeStatistics(2))"
    $doc.Close(0)
} catch {
    Write-Output "Word Repair failed: $($_.Exception.Message)"
}

$word.Quit()
