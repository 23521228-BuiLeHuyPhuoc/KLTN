# Mở bản Word của khóa luận bằng Word, cập nhật mục lục và hai danh mục, lưu lại, rồi xuất PDF cạnh tệp docx.
# Dùng sau scripts/dung_khoa_luan_word.py. Cần Microsoft Word.
#   powershell -ExecutionPolicy Bypass -File scripts/cap_nhat_word.ps1 [-Tep luan_van/khoa_luan_ban_thao.docx]
param([string]$Tep = "luan_van/khoa_luan_ban_thao.docx")

$duong = (Resolve-Path $Tep).Path
$pdf = [System.IO.Path]::ChangeExtension($duong, ".pdf")
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $doc = $word.Documents.Open($duong, $false, $false)
    foreach ($t in $doc.TablesOfContents) { $t.Update() }
    $doc.Repaginate()
    foreach ($t in $doc.TablesOfContents) { $t.UpdatePageNumbers() }
    $doc.Fields.Update() | Out-Null
    $doc.Save()
    $doc.ExportAsFixedFormat($pdf, 17)
    $trang = $doc.ComputeStatistics(2)
    $mucluc = $doc.TablesOfContents.Count
    "Số trang: $trang; số trường mục lục/danh mục: $mucluc"
    $doc.Close(0)
    "Đã lưu $duong và $pdf"
}
finally {
    if ($word.Documents.Count -eq 0) { $word.Quit() }
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
}
