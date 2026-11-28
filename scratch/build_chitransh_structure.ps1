$ErrorActionPreference = "Stop"

$srcDoc = "C:\Users\shrey\CivicLens\CivicLens_BCA_Project_Report.docx"
$workDoc = "C:\Users\shrey\CivicLens\scratch\chitransh_struct_step1.docx"
Copy-Item $srcDoc $workDoc -Force

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    $doc = $word.Documents.Open($workDoc)
    Write-Output "Opened doc. Initial Sections: $($doc.Sections.Count)"

    # In the current doc, sections are:
    # 1: Cover
    # 2: Front Matter
    # 3: Ch1 Divider, 4: Ch1 Body
    # 5: Ch2 Divider, 6: Ch2 Body
    # 7: Ch3 Divider, 8: Ch3 Body
    # 9: Ch4 Divider, 10: Ch4 Body
    # 11: Ch5 Divider, 12: Ch5 Body
    # 13: Ch6 Divider, 14: Ch6 Body
    # 15: Two blank sheets at end

    # Insert a blank page (Section Break Next Page) at the very start of each Chapter Divider section (3, 5, 7, 9, 11, 13)
    # Process backwards so section indices don't shift!
    $dividerSections = @(13, 11, 9, 7, 5, 3)
    foreach ($sIdx in $dividerSections) {
        $sec = $doc.Sections.Item($sIdx)
        $startPos = $sec.Range.Start
        $rng = $doc.Range($startPos, $startPos)
        $rng.InsertBreak(2) # 2 = wdSectionBreakNextPage
        Write-Output "Inserted blank page section before original Section $sIdx"
    }

    Write-Output "Total Sections after inserting 6 blank pages: $($doc.Sections.Count)"
    # Now sections are:
    # 1: Cover
    # 2: Front Matter
    # 3: Blank before Ch1, 4: Ch1 Divider, 5: Ch1 Body
    # 6: Blank before Ch2, 7: Ch2 Divider, 8: Ch2 Body
    # 9: Blank before Ch3, 10: Ch3 Divider, 11: Ch3 Body
    # 12: Blank before Ch4, 13: Ch4 Divider, 14: Ch4 Body
    # 15: Blank before Ch5, 16: Ch5 Divider, 17: Ch5 Body
    # 18: Blank before Ch6, 19: Ch6 Divider, 20: Ch6 Body
    # 21: Two blank sheets at end

    $blankSections = @(1, 3, 6, 9, 12, 15, 18, 21)
    $dividerSecIndices = @(4, 7, 10, 13, 16, 19)
    $bodySecIndices = @(2, 5, 8, 11, 14, 17, 20)

    # Helper to set Times New Roman 11pt centered page number
    function Set-NumberedFooter($sec, $restart, $startNum) {
        $ftr = $sec.Footers.Item(1)
        $ftr.LinkToPrevious = $false
        $ftr.Range.Text = ""
        $ftr.PageNumbers.RestartNumberingAtSection = $restart
        if ($restart) {
            $ftr.PageNumbers.StartingNumber = $startNum
        }
        $pn = $ftr.PageNumbers.Add(1, $true) # 1 = wdAlignPageNumberCenter
        $ftr.Range.Font.Name = "Times New Roman"
        $ftr.Range.Font.Size = 11
    }

    function Set-EmptyFooter($sec) {
        $ftr = $sec.Footers.Item(1)
        $ftr.LinkToPrevious = $false
        $ftr.Range.Text = ""
        $ftr.PageNumbers.RestartNumberingAtSection = $false
    }

    # Initial pass: set all empty or numbered
    foreach ($s in 1..$doc.Sections.Count) {
        $sec = $doc.Sections.Item($s)
        if ($s -in $blankSections) {
            Set-EmptyFooter $sec
        } elseif ($s -eq 2) {
            # Front Matter starts at page 2 (Cover is page 1 unnumbered)
            Set-NumberedFooter $sec $true 2
        } else {
            Set-NumberedFooter $sec $false 0
        }
    }

    $doc.Repaginate()

    # Now sequentially compute ending page of each numbered block and set StartingNumber on next Chapter Divider
    # Block 0: Front Matter = Sec 2
    $sec2 = $doc.Sections.Item(2)
    $lastParaSec2 = $sec2.Range.Paragraphs.Item($sec2.Range.Paragraphs.Count)
    $lastPg = $lastParaSec2.Range.Information(3)
    Write-Output "Section 2 (Front Matter) ends on Page $lastPg"

    $chNum = 1
    foreach ($divIdx in $dividerSecIndices) {
        $bodyIdx = $divIdx + 1
        $divSec = $doc.Sections.Item($divIdx)
        $bodySec = $doc.Sections.Item($bodyIdx)

        $nextStart = $lastPg + 1
        $divSec.Footers.Item(1).PageNumbers.RestartNumberingAtSection = $true
        $divSec.Footers.Item(1).PageNumbers.StartingNumber = $nextStart
        $bodySec.Footers.Item(1).PageNumbers.RestartNumberingAtSection = $false

        $doc.Repaginate()

        $divPg = $divSec.Range.Paragraphs.Item(1).Range.Information(3)
        $bodyStartPg = $bodySec.Range.Paragraphs.Item(1).Range.Information(3)
        $lastParaBody = $bodySec.Range.Paragraphs.Item($bodySec.Range.Paragraphs.Count)
        $bodyEndPg = $lastParaBody.Range.Information(3)

        Write-Output "Chapter $chNum`: Divider=Page $divPg, Body=Page $bodyStartPg..$bodyEndPg"
        $lastPg = $bodyEndPg
        $chNum++
    }

    $doc.SaveAs2($workDoc)
    $doc.Close(0)
    Write-Output "Stage 1 saved cleanly to $workDoc"
} finally {
    $word.Quit()
}
