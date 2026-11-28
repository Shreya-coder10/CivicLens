$word = New-Object -ComObject Word.Application
$word.Visible = $false
$docPath = "C:\Users\shrey\CivicLens\scratch\test_full_pipeline.docx"
$doc = $word.Documents.Open($docPath)

Write-Output "Scanning headings and targets..."
$targets = @(
    "CHAPTER 1",
    "CHAPTER 2",
    "CHAPTER 3",
    "CHAPTER 4",
    "CHAPTER 5",
    "CHAPTER 6"
)

for ($i = 1; $i -le $doc.Paragraphs.Count; $i++) {
    $p = $doc.Paragraphs.Item($i)
    $txt = $p.Range.Text.Trim()
    foreach ($t in $targets) {
        if ($txt.StartsWith($t)) {
            $sub = $txt.Substring(0, [Math]::Min(50, $txt.Length))
            Write-Output "Found target '$($t)' at para $($i) - '$sub'"
        }
    }
}

$doc.Close(0)
$word.Quit()
