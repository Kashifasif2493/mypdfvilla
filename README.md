# MyPDFVilla
Flask PDF-tools site. Deploy: push to GitHub → Railway "Deploy from GitHub" (uses Dockerfile; LibreOffice + Tesseract Urdu included).
## Environment variables
BASE_URL (e.g. https://mypdfvilla.com, optional), MAX_UPLOAD_MB (50), RATE_LIMIT_PER_MIN (20), ADSENSE_CLIENT_ID (optional), SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, CONTACT_TO
## Custom domain
Railway → Settings → Domains → add mypdfvilla.com, then set BASE_URL.
## Tool status: see TEST_REPORT.md
Optional AI tools (Summarize/Translate/Chat): set ANTHROPIC_API_KEY (and optionally ANTHROPIC_MODEL).
Contact form env vars: SMTP_HOST=smtp.gmail.com, SMTP_PORT=587, SMTP_USER, SMTP_PASS (Gmail App Password), optional CONTACT_TO / CONTACT_EMAIL (default kashif.asif72@gmail.com).
