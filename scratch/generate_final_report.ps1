$ErrorActionPreference = "Stop"

Write-Output "Starting Complete Report Generation with Word COM..."

$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0

$f1 = "C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795883656982_399c5b8a.docx"
$f2 = "C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795884196971_967b2690.docx"
$finalDocx = "C:\Users\shrey\CivicLens\CivicLens_BCA_Project_Report.docx"

$doc1 = $word.Documents.Open($f1)
$doc2 = $word.Documents.Open($f2)

# --- 1. REPLACE COVER PAGE ---
Write-Output "Step 1: Pasting Cover from Cover_STP.docx..."
$doc2.Content.Copy()
$certPara = $null
for ($i = 1; $i -le $doc1.Paragraphs.Count; $i++) {
    $p = $doc1.Paragraphs.Item($i)
    if ($p.Range.Text.Trim() -eq "CERTIFICATE OF THE INSTITUTE") {
        $certPara = $p
        break
    }
}

if ($certPara -eq $null) {
    throw "CERTIFICATE OF THE INSTITUTE not found"
}

$rngCover = $doc1.Range(0, $certPara.Range.Start)
$rngCover.Paste()
$doc2.Close(0)
Write-Output "Cover replaced."

# Find CERTIFICATE OF THE INSTITUTE again after paste
$certPara = $null
for ($i = 1; $i -le $doc1.Paragraphs.Count; $i++) {
    $p = $doc1.Paragraphs.Item($i)
    if ($p.Range.Text.Trim() -eq "CERTIFICATE OF THE INSTITUTE") {
        $certPara = $p
        break
    }
}

# Insert Section Break (Next Page) right before CERTIFICATE OF THE INSTITUTE
$rngBreak = $doc1.Range($certPara.Range.Start, $certPara.Range.Start)
$rngBreak.InsertBreak(2) # 2 = wdSectionBreakNextPage
Write-Output "Section break after cover inserted."

# Now Section 1 is Cover. Section 2 is Front Matter.
$sec1 = $doc1.Sections.Item(1)
$sec1.Footers.Item(1).LinkToPrevious = $false
$sec1.Footers.Item(1).Range.Text = ""

$sec2 = $doc1.Sections.Item(2)
$sec2.Footers.Item(1).LinkToPrevious = $false
$sec2.Footers.Item(1).Range.Text = ""
$sec2.Footers.Item(1).PageNumbers.RestartNumberingAtSection = $false
$sec2.Footers.Item(1).PageNumbers.Add(1, $true) | Out-Null
Write-Output "Section 2 footer configured."

# --- 2. INSERT BLANK PAGE BEFORE EACH CHAPTER ---
$chapterPrefixes = @(
    "CHAPTER 1 PROBLEM FORMULATION",
    "CHAPTER 2 SYSTEM ANALYSIS",
    "CHAPTER 3 SYSTEM DESIGN",
    "CHAPTER 4 TESTING AND IMPLEMENTATION",
    "CHAPTER 5 CONCLUSION AND REFERENCES",
    "CHAPTER 6 ANNEXURES"
)

Write-Output "Step 2: Inserting blank pages before chapters..."

foreach ($chTitle in $chapterPrefixes) {
    $targetP = $null
    for ($i = $doc1.Paragraphs.Count; $i -ge 1; $i--) {
        $p = $doc1.Paragraphs.Item($i)
        $t = $p.Range.Text.Trim()
        $tClean = $t -replace "`r", " " -replace "`n", " "
        while ($tClean -match "  ") { $tClean = $tClean -replace "  ", " " }
        if ($tClean.StartsWith($chTitle)) {
            $targetP = $p
            break
        }
    }
    
    if ($targetP -ne $null) {
        Write-Output "Found '$chTitle' at start position $($targetP.Range.Start)"
        
        $pos = $targetP.Range.Start
        $rng1 = $doc1.Range($pos, $pos)
        $rng1.InsertBreak(2) # Section Break Next Page
        
        $pos2 = $targetP.Range.Start
        $rng2 = $doc1.Range($pos2, $pos2)
        $rng2.InsertBreak(2) # Section Break Next Page
    } else {
        Write-Output "WARNING: Could not locate '$chTitle'!"
    }
}

Write-Output "Configuring footers for all sections..."
for ($s = 1; $s -le $doc1.Sections.Count; $s++) {
    $sec = $doc1.Sections.Item($s)
    $txt = $sec.Range.Text.Trim()
    
    if ($s -eq 1) {
        # Cover page: unnumbered
        $sec.Footers.Item(1).LinkToPrevious = $false
        $sec.Footers.Item(1).Range.Text = ""
        Write-Output "Section $s (Cover): Empty footer"
    } elseif ($txt.Length -le 10 -or $txt -eq "") {
        # Blank page section: unnumbered
        $sec.Footers.Item(1).LinkToPrevious = $false
        $sec.Footers.Item(1).Range.Text = ""
        $sec.Footers.Item(1).PageNumbers.RestartNumberingAtSection = $false
        Write-Output "Section $s (Blank page): Empty footer, continuous numbering"
    } else {
        # Content section: numbered centrally at bottom
        $sec.Footers.Item(1).LinkToPrevious = $false
        $sec.Footers.Item(1).Range.Text = ""
        $sec.Footers.Item(1).PageNumbers.RestartNumberingAtSection = $false
        $sec.Footers.Item(1).PageNumbers.Add(1, $true) | Out-Null
        $sub = $txt.Substring(0, [Math]::Min(30, $txt.Length)) -replace "`r", " " -replace "`n", " "
        Write-Output "Section $s (Content: '$sub'): Numbered footer, continuous numbering"
    }
}

# --- 3. ATTACH TWO WHITE BLANK SHEETS AT THE END ---
Write-Output "Step 3: Attaching Two White blank sheets at end..."
$endPos = $doc1.Content.End - 1
$rngEnd = $doc1.Range($endPos, $endPos)
$rngEnd.InsertBreak(2) # Section Break Next Page

$lastSec = $doc1.Sections.Item($doc1.Sections.Count)
$lastSec.Footers.Item(1).LinkToPrevious = $false
$lastSec.Footers.Item(1).Range.Text = ""

$endPos2 = $doc1.Content.End - 1
$rngEnd2 = $doc1.Range($endPos2, $endPos2)
$rngEnd2.InsertBreak(7) # 7 = wdPageBreak

Write-Output "Two white blank sheets attached."

# --- 4. REPAGINATE AND EXTRACT EXACT PAGE NUMBERS ---
Write-Output "Step 4: Repaginating document..."
$doc1.Repaginate()

Write-Output "Scanning exact page numbers..."
$pageMap = @{}
$figMap = @{}

for ($i = 1; $i -le $doc1.Paragraphs.Count; $i++) {
    $p = $doc1.Paragraphs.Item($i)
    $txt = $p.Range.Text.Trim()
    $pg = $p.Range.Information(3) # 3 = wdActiveEndPageNumber
    
    # Check for Figure captions
    if ($txt -match "Figure\s+1\.1" -or $txt -match "Bottlenecks & Information Breakdown") { $figMap["1.1"] = $pg }
    if ($txt -match "Figure\s+1\.2" -or $txt -match "Landing Page & Architectural Hero") { $figMap["1.2"] = $pg }
    if ($txt -match "Figure\s+2\.1" -or $txt -match "Agile Scrum 4-Sprint") { $figMap["2.1"] = $pg }
    if ($txt -match "Figure\s+2\.2" -or $txt -match "Technology Ecosystem & Platform Architecture") { $figMap["2.2"] = $pg }
    if ($txt -match "Figure\s+3\.1" -or $txt -match "Entity Relationship Diagram \(ERD\)") { $figMap["3.1"] = $pg }
    if ($txt -match "Figure\s+3\.2" -or $txt -match "Level 0 Context Data Flow Diagram") { $figMap["3.2"] = $pg }
    if ($txt -match "Figure\s+3\.3" -or $txt -match "Level 1 Detailed Data Flow Diagram") { $figMap["3.3"] = $pg }
    if ($txt -match "Figure\s+3\.4" -or $txt -match "Level 2 DFD") { $figMap["3.4"] = $pg }
    if ($txt -match "Figure\s+3\.5" -or $txt -match "AI-Assisted Citizen Complaint Form") { $figMap["3.5"] = $pg }
    if ($txt -match "Figure\s+3\.6" -or $txt -match "Public Community Issue Map Powered") { $figMap["3.6"] = $pg }
    if ($txt -match "Figure\s+3\.7" -or $txt -match "Municipal Administrator Live Triage Queue") { $figMap["3.7"] = $pg }
    if ($txt -match "Figure\s+4\.1" -or $txt -match "Multi-Tiered Software Testing Strategy") { $figMap["4.1"] = $pg }
    if ($txt -match "Figure\s+4\.2" -or $txt -match "Dual NextAuth & HMAC-SHA256 JWT") { $figMap["4.2"] = $pg }
    if ($txt -match "A-1 Menu Flow Diagram") { $figMap["A-1"] = $pg }
    if ($txt -match "A-2 Software Structure Chart" -or $txt -match "A-2 Structure Chart") { $figMap["A-2"] = $pg }
    if ($txt -match "A-3 AI Categorization" -or $txt -match "A-3 Decision Table/Tree") { $figMap["A-3"] = $pg }
    
    # Check for Chapters & Sections in body (ignore TOC, start after TOC paragraphs)
    if ($i -gt 250) {
        if ($txt.StartsWith("CHAPTER 1: PROBLEM FORMULATION")) { $pageMap["CHAPTER 1: PROBLEM FORMULATION"] = $pg }
        if ($txt.StartsWith("1.1 Introduction about the Company")) { $pageMap["1.1 Introduction about the Company"] = $pg }
        if ($txt.StartsWith("1.2 Introduction about the Problem")) { $pageMap["1.2 Introduction about the Problem"] = $pg }
        if ($txt.StartsWith("1.3 Present State of the Art")) { $pageMap["1.3 Present State of the Art"] = $pg }
        if ($txt.StartsWith("1.4 Need of Computerization")) { $pageMap["1.4 Need of Computerization"] = $pg }
        if ($txt.StartsWith("1.5 Proposed Software / Project")) { $pageMap["1.5 Proposed Software / Project"] = $pg }
        if ($txt.StartsWith("1.6 Importance of the work")) { $pageMap["1.6 Importance of the work"] = $pg }
        
        if ($txt.StartsWith("CHAPTER 2: SYSTEM ANALYSIS")) { $pageMap["CHAPTER 2: SYSTEM ANALYSIS"] = $pg }
        if ($txt.StartsWith("2.1 Feasibility Study")) { $pageMap["2.1 Feasibility Study"] = $pg }
        if ($txt.StartsWith("2.1.1 Technical Feasibility")) { $pageMap["2.1.1 Technical Feasibility"] = $pg }
        if ($txt.StartsWith("2.1.2 Economic Feasibility")) { $pageMap["2.1.2 Economic Feasibility"] = $pg }
        if ($txt.StartsWith("2.1.3 Operational Feasibility")) { $pageMap["2.1.3 Operational Feasibility"] = $pg }
        if ($txt.StartsWith("2.1.4 Other Feasibility Dimensions")) { $pageMap["2.1.4 Other Feasibility Dimensions"] = $pg }
        if ($txt.StartsWith("2.2 Analysis Methodology")) { $pageMap["2.2 Analysis Methodology"] = $pg }
        if ($txt.StartsWith("2.3 Choice of the Platforms")) { $pageMap["2.3 Choice of the Platforms"] = $pg }
        if ($txt.StartsWith("2.3.1 S/W used")) { $pageMap["2.3.1 S/W used"] = $pg }
        if ($txt.StartsWith("2.3.2 H/W used")) { $pageMap["2.3.2 H/W used"] = $pg }
        
        if ($txt.StartsWith("CHAPTER 3: SYSTEM DESIGN")) { $pageMap["CHAPTER 3: SYSTEM DESIGN"] = $pg }
        if ($txt.StartsWith("3.1 Design Methodology")) { $pageMap["3.1 Design Methodology"] = $pg }
        if ($txt.StartsWith("3.2 Database Design")) { $pageMap["3.2 Database Design"] = $pg }
        if ($txt.StartsWith("3.2.1 ERD")) { $pageMap["3.2.1 ERD"] = $pg }
        if ($txt.StartsWith("3.2.2 DFD")) { $pageMap["3.2.2 DFD"] = $pg }
        if ($txt.StartsWith("3.3 Input Design")) { $pageMap["3.3 Input Design"] = $pg }
        if ($txt.StartsWith("3.4 Output Design")) { $pageMap["3.4 Output Design"] = $pg }
        if ($txt.StartsWith("3.5 Code Design and Development")) { $pageMap["3.5 Code Design and Development"] = $pg }
        
        if ($txt.StartsWith("CHAPTER 4: TESTING AND IMPLEMENTATION")) { $pageMap["CHAPTER 4: TESTING AND IMPLEMENTATION"] = $pg }
        if ($txt.StartsWith("4.1 Testing Methodology")) { $pageMap["4.1 Testing Methodology"] = $pg }
        if ($txt.StartsWith("4.1.1 Unit Testing")) { $pageMap["4.1.1 Unit Testing"] = $pg }
        if ($txt.StartsWith("4.1.2 Module Testing")) { $pageMap["4.1.2 Module Testing"] = $pg }
        if ($txt.StartsWith("4.1.3 Integration Testing")) { $pageMap["4.1.3 Integration Testing"] = $pg }
        if ($txt.StartsWith("4.1.4 System Testing")) { $pageMap["4.1.4 System Testing"] = $pg }
        if ($txt.StartsWith("4.1.5 White Box / Black Box Testing")) { $pageMap["4.1.5 White Box / Black Box Testing"] = $pg }
        if ($txt.StartsWith("4.1.6 Acceptance Testing")) { $pageMap["4.1.6 Acceptance Testing"] = $pg }
        if ($txt.StartsWith("4.2 Test Data & Test Cases")) { $pageMap["4.2 Test Data & Test Cases"] = $pg }
        if ($txt.StartsWith("4.3 Test Reports and Debugging")) { $pageMap["4.3 Test Reports and Debugging"] = $pg }
        if ($txt.StartsWith("4.4 Implementation Manual")) { $pageMap["4.4 Implementation Manual"] = $pg }
        if ($txt.StartsWith("4.5 Implementation")) { $pageMap["4.5 Implementation"] = $pg }
        if ($txt.StartsWith("4.6 Users' Training")) { $pageMap["4.6 Users' Training"] = $pg }
        if ($txt.StartsWith("4.7 Post Implementation Maintenance")) { $pageMap["4.7 Post Implementation Maintenance"] = $pg }
        
        if ($txt.StartsWith("CHAPTER 5: CONCLUSION AND REFERENCES")) { $pageMap["CHAPTER 5: CONCLUSION AND REFERENCES"] = $pg }
        if ($txt.StartsWith("5.1 Conclusion")) { $pageMap["5.1 Conclusion"] = $pg }
        if ($txt.StartsWith("5.2 System Specifications")) { $pageMap["5.2 System Specifications"] = $pg }
        if ($txt.StartsWith("5.2.1 H/W Requirement")) { $pageMap["5.2.1 H/W Requirement"] = $pg }
        if ($txt.StartsWith("5.2.2 S/W Requirement")) { $pageMap["5.2.2 S/W Requirement"] = $pg }
        if ($txt.StartsWith("5.3 Limitations of the System")) { $pageMap["5.3 Limitations of the System"] = $pg }
        if ($txt.StartsWith("5.4 Future Scope for Modification")) { $pageMap["5.4 Future Scope for Modification"] = $pg }
        if ($txt.StartsWith("5.5 References/Bibliography")) { $pageMap["5.5 References/Bibliography (as per format)"] = $pg }
        
        if ($txt.StartsWith("CHAPTER 6: ANNEXURES")) { $pageMap["CHAPTER 6: ANNEXURES"] = $pg }
        if ($txt.StartsWith("A-1 Menu Flow Diagram")) { $pageMap["A-1 Menu Flow Diagram"] = $pg }
        if ($txt.StartsWith("A-2 Structure Chart")) { $pageMap["A-2 Structure Chart"] = $pg }
        if ($txt.StartsWith("A-3 Decision Table/Tree")) { $pageMap["A-3 Decision Table/Tree"] = $pg }
        if ($txt.StartsWith("A-4 Data Dictionary")) { $pageMap["A-4 Data Dictionary"] = $pg }
        if ($txt.StartsWith("A-5 Test Reports")) { $pageMap["A-5 Test Reports"] = $pg }
        if ($txt.StartsWith("A-6 Sample Inputs")) { $pageMap["A-6 Sample Inputs"] = $pg }
        if ($txt.StartsWith("A-7 Sample Outputs")) { $pageMap["A-7 Sample Outputs"] = $pg }
        if ($txt.StartsWith("A-8 Coding (Optional)")) { $pageMap["A-8 Coding (Optional)"] = $pg }
    }
}

Write-Output "Found Figures Page Numbers:"
$figMap.GetEnumerator() | Sort-Object Name | ForEach-Object { Write-Output "  Fig $($_.Name) -> Page $($_.Value)" }

Write-Output "Found Chapters / Topics Page Numbers (Total: $($pageMap.Count)):"
$pageMap.GetEnumerator() | ForEach-Object { Write-Output "  Topic '$($_.Name)' -> Page $($_.Value)" }

# --- 5. UPDATE TABLES IN DOCUMENT ---
for ($t = 1; $t -le $doc1.Tables.Count; $t++) {
    $tbl = $doc1.Tables.Item($t)
    $headerTxt = $tbl.Cell(1, 1).Range.Text.Trim()
    
    if ($headerTxt -eq "Figure No.") {
        Write-Output "Updating List of Figures (Table $t)..."
        for ($r = 2; $r -le $tbl.Rows.Count; $r++) {
            $figNo = $tbl.Cell($r, 1).Range.Text.Trim()
            if ($figMap.ContainsKey($figNo)) {
                $actualPg = $figMap[$figNo]
                $tbl.Cell($r, 3).Range.Text = [string]$actualPg
                Write-Output "  Updated Figure $figNo -> Page $actualPg"
            }
        }
    }
    
    if ($headerTxt -eq "Topic Description") {
        Write-Output "Updating Table of Contents (Table $t)..."
        for ($r = 2; $r -le $tbl.Rows.Count; $r++) {
            $topic = $tbl.Cell($r, 1).Range.Text.Trim()
            $matched = $false
            foreach ($k in $pageMap.Keys) {
                if ($topic -eq $k -or $topic.StartsWith($k) -or $k.StartsWith($topic)) {
                    $actualPg = $pageMap[$k]
                    $tbl.Cell($r, 2).Range.Text = [string]$actualPg
                    Write-Output "  Updated Topic '$topic' -> Page $actualPg"
                    $matched = $true
                    break
                }
            }
            if (-not $matched) {
                Write-Output "  NOTE: Unmatched topic '$topic' in row $r"
            }
        }
    }
}

# --- 6. SAVE AND DISTRIBUTE ---
Write-Output "Saving document to $finalDocx..."
$doc1.SaveAs2($finalDocx)
$doc1.Close(0)
$word.Quit()
Write-Output "SUCCESS! Final document saved cleanly!"
