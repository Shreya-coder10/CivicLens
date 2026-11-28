$ErrorActionPreference = "Stop"

$workDoc = "C:\Users\shrey\CivicLens\scratch\chitransh_struct_step1.docx"
$outTemp = "C:\Users\shrey\CivicLens\scratch\chitransh_final_temp.docx"

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

try {
    $doc = $word.Documents.Open($workDoc)
    $doc.Repaginate()

    $dividerSecIndices = @(4, 7, 10, 13, 16, 19)

    # 1. Fix StartingNumber sequentially using Information(1) = wdActiveEndAdjustedPageNumber (printed page number)
    $sec2 = $doc.Sections.Item(2)
    $lastParaSec2 = $sec2.Range.Paragraphs.Item($sec2.Range.Paragraphs.Count)
    $lastPg = $lastParaSec2.Range.Information(1)
    Write-Output "Section 2 (Front Matter) ends on Printed Page $lastPg"

    $chDivPages = @{}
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

        $divPg = $divSec.Range.Paragraphs.Item(1).Range.Information(1)
        $bodyStartPg = $bodySec.Range.Paragraphs.Item(1).Range.Information(1)
        $lastParaBody = $bodySec.Range.Paragraphs.Item($bodySec.Range.Paragraphs.Count)
        $bodyEndPg = $lastParaBody.Range.Information(1)

        $chDivPages[$chNum] = $divPg
        Write-Output "Chapter $chNum`: Divider=Printed Page $divPg, Body=Printed Page $bodyStartPg..$bodyEndPg"
        $lastPg = $bodyEndPg
        $chNum++
    }

    # 2. Scan all body paragraphs (outside tables) for exact Printed Page Numbers (Information(1))
    $figMap = @{}
    $tblMap = @{}
    $topicMap = @{}

    # Map CHAPTER X: ... to the Chapter Divider page (matching RepoMedia reference PDF)
    $topicMap["CHAPTER 1: PROBLEM FORMULATION"] = $chDivPages[1]
    $topicMap["CHAPTER 2: SYSTEM ANALYSIS"] = $chDivPages[2]
    $topicMap["CHAPTER 3: SYSTEM DESIGN"] = $chDivPages[3]
    $topicMap["CHAPTER 4: TESTING AND IMPLEMENTATION"] = $chDivPages[4]
    $topicMap["CHAPTER 5: CONCLUSION AND REFERENCES"] = $chDivPages[5]
    $topicMap["CHAPTER 6: ANNEXURES"] = $chDivPages[6]

    $prefixList = @(
        "1.1 Introduction about the Company", "1.2 Introduction about the Problem",
        "1.3 Present State of the Art", "1.4 Need of Computerization", "1.5 Proposed Software / Project", "1.6 Importance of the work",
        "2.1 Feasibility Study", "2.1.1 Technical Feasibility", "2.1.2 Economic Feasibility",
        "2.1.3 Operational Feasibility", "2.1.4 Other Feasibility Dimensions", "2.2 Analysis Methodology", "2.3 Choice of the Platforms",
        "2.3.1 S/W used", "2.3.2 H/W used",
        "3.1 Design Methodology", "3.2 Database Design", "3.2.1 ERD", "3.2.2 DFD",
        "3.3 Input Design", "3.4 Output Design", "3.5 Code Design and Development",
        "4.1 Testing Methodology", "4.1.1 Unit Testing", "4.1.2 Module Testing",
        "4.1.3 Integration Testing", "4.1.4 System Testing", "4.1.5 White Box / Black Box Testing", "4.1.6 Acceptance Testing",
        "4.2 Test Data & Test Cases", "4.3 Test Reports and Debugging", "4.4 Implementation Manual", "4.5 Implementation",
        "4.6 Users' Training", "4.7 Post Implementation Maintenance",
        "5.1 Conclusion", "5.2 System Specifications", "5.2.1 H/W Requirement",
        "5.2.2 S/W Requirement", "5.3 Limitations of the System", "5.4 Future Scope for Modification", "5.5 References/Bibliography (as per format)",
        "A-1 Menu Flow Diagram", "A-2 Structure Chart", "A-3 Decision Table/Tree", "A-4 Data Dictionary",
        "A-5 Test Reports", "A-6 Sample Inputs", "A-7 Sample Outputs", "A-8 Coding (Optional)"
    )

    foreach ($p in $doc.Paragraphs) {
        if ($p.Range.Tables.Count -eq 0) {
            $txt = $p.Range.Text.Trim()
            $pg = $p.Range.Information(1) # PRINTED page number!

            # Match topics in body (only in Chapter Body sections: 5, 8, 11, 14, 17, 20)
            $secNum = $p.Range.Information(2) # wdActiveEndSectionNumber
            if ($secNum -in @(5, 8, 11, 14, 17, 20)) {
                foreach ($pfx in $prefixList) {
                    $pfxShort = $pfx -replace " \(as per format\)", "" -replace " \(Optional\)", ""
                    if ($txt.StartsWith($pfxShort) -and -not $topicMap.ContainsKey($pfx)) {
                        $topicMap[$pfx] = $pg
                    }
                }

                # Match Figures
                if ($txt -match "Figure\s+1\.1" -or $txt -match "Bottlenecks & Information Breakdown") { if (-not $figMap["1.1"]) { $figMap["1.1"] = $pg } }
                if ($txt -match "Figure\s+1\.2" -or $txt -match "Landing Page & Architectural Hero") { if (-not $figMap["1.2"]) { $figMap["1.2"] = $pg } }
                if ($txt -match "Figure\s+2\.1" -or $txt -match "Agile Scrum 4-Sprint") { if (-not $figMap["2.1"]) { $figMap["2.1"] = $pg } }
                if ($txt -match "Figure\s+2\.2" -or $txt -match "Technology Ecosystem & Platform Architecture") { if (-not $figMap["2.2"]) { $figMap["2.2"] = $pg } }
                if ($txt -match "Figure\s+3\.1" -or $txt -match "Entity Relationship Diagram \(ERD\)") { if (-not $figMap["3.1"]) { $figMap["3.1"] = $pg } }
                if ($txt -match "Figure\s+3\.2" -or $txt -match "Level 0 Context Data Flow Diagram") { if (-not $figMap["3.2"]) { $figMap["3.2"] = $pg } }
                if ($txt -match "Figure\s+3\.3" -or $txt -match "Level 1 Detailed Data Flow Diagram") { if (-not $figMap["3.3"]) { $figMap["3.3"] = $pg } }
                if ($txt -match "Figure\s+3\.4" -or $txt -match "Level 2 DFD") { if (-not $figMap["3.4"]) { $figMap["3.4"] = $pg } }
                if ($txt -match "Figure\s+3\.5" -or $txt -match "AI-Assisted Complaint Submission Form") { if (-not $figMap["3.5"]) { $figMap["3.5"] = $pg } }
                if ($txt -match "Figure\s+3\.6" -or $txt -match "Public Community Vector Map") { if (-not $figMap["3.6"]) { $figMap["3.6"] = $pg } }
                if ($txt -match "Figure\s+3\.7" -or $txt -match "Municipal Administrator Live Triage") { if (-not $figMap["3.7"]) { $figMap["3.7"] = $pg } }
                if ($txt -match "Figure\s+4\.1" -or $txt -match "Multi-Tiered Software Testing Strategy") { if (-not $figMap["4.1"]) { $figMap["4.1"] = $pg } }
                if ($txt -match "Figure\s+4\.2" -or $txt -match "Dual NextAuth & HMAC-SHA256 JWT") { if (-not $figMap["4.2"]) { $figMap["4.2"] = $pg } }
                if ($txt -match "A-1 Menu Flow Diagram") { if (-not $figMap["A-1"]) { $figMap["A-1"] = $pg } }
                if ($txt -match "A-2 Structure Chart") { if (-not $figMap["A-2"]) { $figMap["A-2"] = $pg } }
                if ($txt -match "A-3 Decision Table/Tree") { if (-not $figMap["A-3"]) { $figMap["A-3"] = $pg } }

                # Match Tables captions
                if ($txt -match "Table\s+1\.1") { if (-not $tblMap["1.1"]) { $tblMap["1.1"] = $pg } }
                if ($txt -match "Table\s+2\.1") { if (-not $tblMap["2.1"]) { $tblMap["2.1"] = $pg } }
                if ($txt -match "Table\s+2\.2") { if (-not $tblMap["2.2"]) { $tblMap["2.2"] = $pg } }
                if ($txt -match "Table\s+2\.3") { if (-not $tblMap["2.3"]) { $tblMap["2.3"] = $pg } }
                if ($txt -match "Table\s+3\.1") { if (-not $tblMap["3.1"]) { $tblMap["3.1"] = $pg } }
                if ($txt -match "Table\s+3\.2") { if (-not $tblMap["3.2"]) { $tblMap["3.2"] = $pg } }
                if ($txt -match "Table\s+3\.3") { if (-not $tblMap["3.3"]) { $tblMap["3.3"] = $pg } }
                if ($txt -match "Table\s+4\.1") { if (-not $tblMap["4.1"]) { $tblMap["4.1"] = $pg } }
                if ($txt -match "Table\s+4\.2") { if (-not $tblMap["4.2"]) { $tblMap["4.2"] = $pg } }
            }
        }
    }

    # Fill any figure fallbacks from their section pages if caption wasn't verbatim
    if (-not $figMap["1.1"]) { $figMap["1.1"] = $topicMap["1.2 Introduction about the Problem"] }
    if (-not $figMap["2.1"]) { $figMap["2.1"] = $topicMap["2.2 Analysis Methodology"] }
    if (-not $figMap["2.2"]) { $figMap["2.2"] = $topicMap["2.3 Choice of the Platforms"] }
    if (-not $figMap["3.1"]) { $figMap["3.1"] = $topicMap["3.2.1 ERD"] }
    if (-not $figMap["3.2"]) { $figMap["3.2"] = $topicMap["3.2.2 DFD"] }
    if (-not $figMap["3.3"]) { $figMap["3.3"] = $topicMap["3.2.2 DFD"] }
    if (-not $figMap["4.1"]) { $figMap["4.1"] = $topicMap["4.1 Testing Methodology"] }
    if (-not $figMap["4.2"]) { $figMap["4.2"] = $topicMap["4.1.4 System Testing"] }

    # Fill table fallbacks from their body sections
    if (-not $tblMap["1.1"]) { $tblMap["1.1"] = $topicMap["1.3 Present State of the Art"] }
    if (-not $tblMap["2.1"]) { $tblMap["2.1"] = $topicMap["2.1.2 Economic Feasibility"] }
    if (-not $tblMap["2.2"]) { $tblMap["2.2"] = $topicMap["2.3.1 S/W used"] }
    if (-not $tblMap["2.3"]) { $tblMap["2.3"] = $topicMap["2.3.2 H/W used"] }
    if (-not $tblMap["3.1"]) { $tblMap["3.1"] = $topicMap["3.2 Database Design"] }
    if (-not $tblMap["3.2"]) { $tblMap["3.2"] = $topicMap["3.3 Input Design"] }
    if (-not $tblMap["3.3"]) { $tblMap["3.3"] = $topicMap["3.4 Output Design"] }
    if (-not $tblMap["4.1"]) { $tblMap["4.1"] = $topicMap["4.2 Test Data & Test Cases"] }
    if (-not $tblMap["4.2"]) { $tblMap["4.2"] = $topicMap["4.3 Test Reports and Debugging"] }
    $tblMap["A-1"] = $topicMap["A-3 Decision Table/Tree"]
    $tblMap["A-2"] = $topicMap["A-4 Data Dictionary"]
    $tblMap["A-3"] = $topicMap["A-4 Data Dictionary"]
    $tblMap["A-4"] = $topicMap["A-4 Data Dictionary"]
    $tblMap["A-5"] = $topicMap["A-4 Data Dictionary"]

    # 3. Update List of Figures (Table 2 in 1-based Word COM), List of Tables (Table 3), and Contents (Table 5)
    foreach ($tbl in $doc.Tables) {
        $h = $tbl.Cell(1, 1).Range.Text.Trim() -replace "`r","" -replace "`a",""
        if ($h -eq "Figure No.") {
            Write-Output "Updating List of Figures..."
            for ($r = 2; $r -le $tbl.Rows.Count; $r++) {
                $k = $tbl.Cell($r, 1).Range.Text.Trim() -replace "`r","" -replace "`a",""
                if ($figMap.ContainsKey($k)) {
                    $tbl.Cell($r, 3).Range.Text = [string]$figMap[$k]
                    Write-Output "  Fig $k -> $($figMap[$k])"
                }
            }
        }
        elseif ($h -eq "Table No.") {
            Write-Output "Updating List of Tables..."
            for ($r = 2; $r -le $tbl.Rows.Count; $r++) {
                $k = $tbl.Cell($r, 1).Range.Text.Trim() -replace "`r","" -replace "`a",""
                if ($tblMap.ContainsKey($k)) {
                    $tbl.Cell($r, 3).Range.Text = [string]$tblMap[$k]
                    Write-Output "  Table $k -> $($tblMap[$k])"
                }
            }
        }
        elseif ($h -eq "Topic Description") {
            Write-Output "Updating Table of Contents..."
            for ($r = 2; $r -le $tbl.Rows.Count; $r++) {
                $topic = $tbl.Cell($r, 1).Range.Text.Trim() -replace "`r","" -replace "`a",""
                foreach ($k in $topicMap.Keys) {
                    if ($topic -eq $k -or $topic.StartsWith($k) -or $k.StartsWith($topic)) {
                        $tbl.Cell($r, 2).Range.Text = [string]$topicMap[$k]
                        Write-Output "  Topic '$topic' -> $($topicMap[$k])"
                        break
                    }
                }
            }
        }
    }

    $doc.Repaginate()
    $totalPhys = $doc.ComputeStatistics(2)
    Write-Output "Final Physical Pages: $totalPhys"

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
