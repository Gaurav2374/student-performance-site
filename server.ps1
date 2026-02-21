$port = 8000
$folder = (Get-Location).Path

$listener = New-Object System.Net.HttpListener
$listener.Prefixes.Add("http://localhost:$port/")
$listener.Start()

Write-Host "Server running at http://localhost:$port/"
Write-Host "Serving files from: $folder"
Write-Host "Press Ctrl+C to stop."

while ($listener.IsListening) {
    $context = $listener.GetContext()
    $request = $context.Request
    $response = $context.Response
    
    $filePath = Join-Path $folder ($request.Url.LocalPath.TrimStart('/'))
    
    if ($request.Url.LocalPath -eq '/' -or $request.Url.LocalPath -eq '') {
        $filePath = Join-Path $folder 'index.html'
    }
    
    if (Test-Path $filePath -PathType Leaf) {
        $file = Get-Item $filePath
        $response.ContentType = if ($filePath -like '*.html') { 'text/html' } `
                                 elseif ($filePath -like '*.js') { 'application/javascript' } `
                                 elseif ($filePath -like '*.css') { 'text/css' } `
                                 else { 'application/octet-stream' }
        
        $content = [System.IO.File]::ReadAllBytes($filePath)
        $response.ContentLength64 = $content.Length
        $response.OutputStream.Write($content, 0, $content.Length)
    } else {
        $response.StatusCode = 404
        $response.ContentType = 'text/html'
        $notFound = '<h1>404 Not Found</h1>'
        $buffer = [System.Text.Encoding]::UTF8.GetBytes($notFound)
        $response.ContentLength64 = $buffer.Length
        $response.OutputStream.Write($buffer, 0, $buffer.Length)
    }
    
    $response.OutputStream.Close()
}
