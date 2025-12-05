@echo off
echo === Fixing SSL certificates for Python environment ===

REM Activate your environment if needed:
REM call AI_Agent_Env\Scripts\activate

echo Reinstalling certifi...
pip install --force-reinstall certifi

echo Setting SSL environment variables...
set SSL_CERT_FILE=%VIRTUAL_ENV%\Lib\site-packages\certifi\cacert.pem
set REQUESTS_CA_BUNDLE=%VIRTUAL_ENV%\Lib\site-packages\certifi\cacert.pem

echo Checking SSL paths...
python - <<EOF
import ssl, certifi
print("SSL OK:", ssl.get_default_verify_paths())
print("CERT:", certifi.where())
EOF

echo === SSL Repair Complete ===
pause
