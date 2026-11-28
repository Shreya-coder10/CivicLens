$word = New-Object -ComObject Word.Application
$word.Visible = $false

$f1 = "C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795883656982_399c5b8a.docx"
$f2 = "C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795884196971_967b2690.docx"
$testOut = "C:\Users\shrey\CivicLens\scratch\test_full_pipeline.docx"

$doc1 = $word.Documents.Open($f1)
$doc2 = $word.Documents.Open($f2)

# Step 1: Replace old cover page with f2 (Cover_STP)
$doc2.Content.Copy()
$certPara = $null
for ($i = 1; $i -le $doc1.Paragraphs.Count; $i++) {
    $p = $doc1.Paragraphs.Item($i)
    if ($p.Range.Text.Trim() -eq "CERTIFICATE OF THE INSTITUTE") {
        $certPara = $p
        break
    }
}

if ($certPara -ne $null) {
    $rngOldCover = $doc1.Range(0, $certPara.Range.Start)
    $rngOldCover.Paste()
    Write-Output "Cover pasted successfully!"
}

$doc2.Close(0)

# In doc1, after cover page, ensure a Section Break (Next Page) separates Cover from Certificate
# Find the paragraph before "CERTIFICATE OF THE INSTITUTE"
for ($i = 1; $i -le $doc1.Paragraphs.Count; $i++) {
    $p = $doc1.Paragraphs.Item($i)
    if ($p.Range.Text.Trim() -eq "CERTIFICATE OF THE INSTITUTE") {
        # The paragraph immediately preceding this should have a section break
        $prevP = $doc1.Paragraphs.Item($i - 1)
        # Insert section break next page before CERTIFICATE
        $rngBreak = $doc1.Range($p.Range.Start, $p.Range.Start)
        $rngBreak.InsertBreak(2) # 2 = wdSectionBreakNextPage
        break
    }
}

Write-Output "Section break inserted after cover!"
$doc1.SaveAs2($testOut)
$doc1.Close(0)
$word.Quit()
Write-Output "Stage 1 complete: Saved to $testOut"
