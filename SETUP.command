#!/bin/bash
cd "$(dirname "$0")"
if command -v python3 >/dev/null 2>&1; then
  python3 tools/setup_wizard.py
else
  echo "Khong tim thay Python 3. Khuyen dung Python 3.12. Da kiem tren Windows voi Python 3.11 va 3.12. Cai Python 3.12 tu https://www.python.org/downloads/ roi chay lai."
  echo "Python 3 was not found. We recommend Python 3.12. Tested on Windows with Python 3.11 and 3.12. Install Python 3.12 from https://www.python.org/downloads/ and run this again."
  echo "macOS chua duoc xac nhan ho tro chinh thuc. Official macOS support has not been confirmed."
fi
echo
read -n 1 -s -r -p "Nhan phim bat ky de dong / Press any key to close..."
