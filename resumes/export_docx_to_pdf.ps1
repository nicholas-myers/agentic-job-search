param(
  [Parameter(Mandatory = $true)][string]$DocxPath,
  [Parameter(Mandatory = $true)][string]$PdfPath
)

$ErrorActionPreference = "Stop"
$docx = (Resolve-Path $DocxPath).Path
$pdf = $PdfPath
if (-not [System.IO.Path]::IsPathRooted($pdf)) {
  $pdf = Join-Path (Get-Location) $pdf
}

$word = $null
$doc = $null
try {
  $word = New-Object -ComObject Word.Application
  $word.Visible = $false
  $word.DisplayAlerts = 0
  $doc = $word.Documents.Open($docx)
  $wdFormatPDF = 17
  $doc.SaveAs([ref]$pdf, [ref]$wdFormatPDF)
  $doc.Close($false)
  Write-Output "Wrote $pdf"
}
finally {
  if ($doc -ne $null) {
    try { $doc.Close($false) } catch {}
  }
  if ($word -ne $null) {
    $word.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
  }
}
