$ErrorActionPreference = "Stop"

$backendDirectory = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $backendDirectory

$port = 5000
$listener = [System.Net.Sockets.TcpListener]::new([System.Net.IPAddress]::Loopback, $port)
try {
    $listener.Start()
    $listener.Stop()
} catch {
    throw "Port $port is already in use. Close the other server window, then run this script again."
}

$env:GK_HOST = "127.0.0.1"
$env:GK_PORT = "$port"
python app.py
