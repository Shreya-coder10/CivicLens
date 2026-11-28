$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {
    $doc = $word.Documents.Open("C:\Users\shrey\CivicLens\scratch\test_footers_set.docx")
    $doc.Repaginate()
    
    $figMap = [ordered]@{}
    $topicMap = [ordered]@{}
    
    $idx = 0
    foreach ($p in $doc.Paragraphs) {
        $idx++
        $txt = $p.Range.Text.Trim()
        
        # Check figures
        if ($txt -match "Figure\s+1\.1" -or $txt -match "Bottlenecks & Information Breakdown") { if (-not $figMap["1.1"]) { $figMap["1.1"] = $p.Range.Information(3) } }
        if ($txt -match "Figure\s+1\.2" -or $txt -match "Landing Page & Architectural Hero") { if (-not $figMap["1.2"]) { $figMap["1.2"] = $p.Range.Information(3) } }
        if ($txt -match "Figure\s+2\.1" -or $txt -match "Agile Scrum 4-Sprint") { if (-not $figMap["2.1"]) { $figMap["2.1"] = $p.Range.Information(3) } }
        if ($txt -match "Figure\s+2\.2" -or $txt -match "Technology Ecosystem & Platform Architecture") { if (-not $figMap["2.2"]) { $figMap["2.2"] = $p.Range.Information(3) } }
        if ($txt -match "Figure\s+3\.1" -or $txt -match "Entity Relationship Diagram \(ERD\)") { if (-not $figMap["3.1"]) { $figMap["3.1"] = $p.Range.Information(3) } }
        if ($txt -match "Figure\s+3\.2" -or $txt -match "Level 0 Context Data Flow Diagram") { if (-not $figMap["3.2"]) { $figMap["3.2"] = $p.Range.Information(3) } }
        if ($txt -match "Figure\s+3\.3" -or $txt -match "Level 1 Detailed Data Flow Diagram") { if (-not $figMap["3.3"]) { $figMap["3.3"] = $p.Range.Information(3) } }
        if ($txt -match "Figure\s+3\.4" -or $txt -match "Level 2 DFD") { if (-not $figMap["3.4"]) { $figMap["3.4"] = $p.Range.Information(3) } }
        if ($txt -match "Figure\s+3\.5" -or $txt -match "AI-Assisted Citizen Complaint Form") { if (-not $figMap["3.5"]) { $figMap["3.5"] = $p.Range.Information(3) } }
        if ($txt -match "Figure\s+3\.6" -or $txt -match "Public Community Issue Map Powered") { if (-not $figMap["3.6"]) { $figMap["3.6"] = $p.Range.Information(3) } }
        if ($txt -match "Figure\s+3\.7" -or $txt -match "Municipal Administrator Live Triage Queue") { if (-not $figMap["3.7"]) { $figMap["3.7"] = $p.Range.Information(3) } }
        if ($txt -match "Figure\s+4\.1" -or $txt -match "Multi-Tiered Software Testing Strategy") { if (-not $figMap["4.1"]) { $figMap["4.1"] = $p.Range.Information(3) } }
        if ($txt -match "Figure\s+4\.2" -or $txt -match "Dual NextAuth & HMAC-SHA256 JWT") { if (-not $figMap["4.2"]) { $figMap["4.2"] = $p.Range.Information(3) } }
        if ($txt -match "A-1 Menu Flow Diagram") { if (-not $figMap["A-1"]) { $figMap["A-1"] = $p.Range.Information(3) } }
        if ($txt -match "A-2 Software Structure Chart" -or $txt -match "A-2 Structure Chart") { if (-not $figMap["A-2"]) { $figMap["A-2"] = $p.Range.Information(3) } }
        if ($txt -match "A-3 AI Categorization" -or $txt -match "A-3 Decision Table/Tree") { if (-not $figMap["A-3"]) { $figMap["A-3"] = $p.Range.Information(3) } }
        
        # Check topics in body
        if ($idx -gt 100) {
            $prefixList = @(
                "CHAPTER 1: PROBLEM FORMULATION", "1.1 Introduction about the Company", "1.2 Introduction about the Problem",
                "1.3 Present State of the Art", "1.4 Need of Computerization", "1.5 Proposed Software / Project", "1.6 Importance of the work",
                "CHAPTER 2: SYSTEM ANALYSIS", "2.1 Feasibility Study", "2.1.1 Technical Feasibility", "2.1.2 Economic Feasibility",
                "2.1.3 Operational Feasibility", "2.1.4 Other Feasibility Dimensions", "2.2 Analysis Methodology", "2.3 Choice of the Platforms",
                "2.3.1 S/W used", "2.3.2 H/W used",
                "CHAPTER 3: SYSTEM DESIGN", "3.1 Design Methodology", "3.2 Database Design", "3.2.1 ERD", "3.2.2 DFD",
                "3.3 Input Design", "3.4 Output Design", "3.5 Code Design and Development",
                "CHAPTER 4: TESTING AND IMPLEMENTATION", "4.1 Testing Methodology", "4.1.1 Unit Testing", "4.1.2 Module Testing",
                "4.1.3 Integration Testing", "4.1.4 System Testing", "4.1.5 White Box / Black Box Testing", "4.1.6 Acceptance Testing",
                "4.2 Test Data & Test Cases", "4.3 Test Reports and Debugging", "4.4 Implementation Manual", "4.5 Implementation",
                "4.6 Users' Training", "4.7 Post Implementation Maintenance",
                "CHAPTER 5: CONCLUSION AND REFERENCES", "5.1 Conclusion", "5.2 System Specifications", "5.2.1 H/W Requirement",
                "5.2.2 S/W Requirement", "5.3 Limitations of the System", "5.4 Future Scope for Modification", "5.5 References/Bibliography",
                "CHAPTER 6: ANNEXURES", "A-1 Menu Flow Diagram", "A-2 Structure Chart", "A-3 Decision Table/Tree", "A-4 Data Dictionary",
                "A-5 Test Reports", "A-6 Sample Inputs", "A-7 Sample Outputs", "A-8 Coding"
            )
            
            foreach ($pfx in $prefixList) {
                if ($txt.StartsWith($pfx) -and -not $topicMap.Contains($pfx)) {
                    $topicMap[$pfx] = $p.Range.Information(3)
                }
            }
        }
    }
    
    Write-Output "FIGURES COUNT: $($figMap.Count)"
    foreach ($k in $figMap.Keys) {
        Write-Output "Fig $k -> Page $($figMap[$k])"
    }
    
    Write-Output "TOPICS COUNT: $($topicMap.Count)"
    foreach ($k in $topicMap.Keys) {
        Write-Output "Topic '$k' -> Page $($topicMap[$k])"
    }
    
    $doc.Close(0)
} finally {
    $word.Quit()
}
