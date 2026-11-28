$word = New-Object -ComObject Word.Application
$word.Visible = $false

$f1 = "C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795883656982_399c5b8a.docx"
$f2 = "C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795884196971_967b2690.docx"
$testOut = "C:\Users\shrey\CivicLens\scratch\test_word_merged.docx"

$doc1 = $word.Documents.Open($f1)
$doc2 = $word.Documents.Open($f2)

# Copy f2 content
$doc2.Content.Copy()

# In doc1, find the paragraph starting with "CERTIFICATE OF THE INSTITUTE"
$certPara = $null
for ($i = 1; $i -le $doc1.Paragraphs.Count; $i++) {
    $p = $doc1.Paragraphs.Item($i)
    if ($p.Range.Text.Trim() -eq "CERTIFICATE OF THE INSTITUTE") {
        $certPara = $p
        break
    }
}

if ($certPara -ne $null) {
    Write-Output "Found CERTIFICATE OF THE INSTITUTE at paragraph index $($certPara.Range.Start)"
    # Select from start of doc1 up to start of certPara
    $rngOldCover = $doc1.Range(0, $certPara.Range.Start)
    $rngOldCover.Paste()
    Write-Output "Cover pasted successfully!"
} else {
    Write-Output "Could not find CERTIFICATE OF THE INSTITUTE"
}

$doc2.Close(0)
$doc1.SaveAs2($testOut)
$doc1.Close(0)
$word.Quit()
Write-Output "Done! Output saved to $testOut"
