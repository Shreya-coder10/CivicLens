$word = New-Object -ComObject Word.Application
$word.Visible = $false

$f1 = "C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795883656982_399c5b8a.docx"
$f2 = "C:\Users\shrey\.gemini\antigravity\brain\0d0b4597-70e1-4405-a953-6d64fc1e3d51\.user_uploaded\media_1795884196971_967b2690.docx"

try {
    $d1 = $word.Documents.Open($f1)
    Write-Output "f1 opened successfully! Pages: $($d1.ComputeStatistics(2))"
    $d1.Close(0)
} catch {
    Write-Output "f1 failed: $($_.Exception.Message)"
}

try {
    $d2 = $word.Documents.Open($f2)
    Write-Output "f2 opened successfully! Pages: $($d2.ComputeStatistics(2))"
    $d2.Close(0)
} catch {
    Write-Output "f2 failed: $($_.Exception.Message)"
}

$word.Quit()
