$drive = $args[0]
Start-Process -FilePath 'python' -ArgumentList "-m src.cli monitor" -WorkingDirectory 'C:\path\to\secure-usb-project' -WindowStyle Hidden