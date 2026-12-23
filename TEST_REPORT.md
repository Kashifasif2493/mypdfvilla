# MyPDFVilla – Audit & Test Report (local container + live site fetch)

Method: all 44 tools were run through the real Flask app with generated sample files (text PDF, table+image PDF, Urdu PDF, scanned Urdu/English PDFs, encrypted/corrupt/empty PDFs, DOCX with table+image+Urdu, XLSX, PPTX, HTML). Each OUTPUT was opened and checked (page count, text, rotation, table cells, slide count, etc.), not just the HTTP status.

Totals: advertised 44 | tested 44 | PASS 41 | FAIL 0 | CONFIGURATION REQUIRED 3 (Translate, Chat, Summarize need ANTHROPIC_API_KEY on Railway)

| Tool | Status |
|---|---|
| merge-pdf | PASS |
| split-pdf | PASS |
| compress-pdf | PASS |
| rotate-pdf | PASS |
| organize-pdf | PASS |
| delete-pdf-pages | PASS |
| extract-pdf-pages | PASS |
| word-to-pdf | PASS |
| excel-to-pdf | PASS |
| powerpoint-to-pdf | PASS |
| jpg-to-pdf | PASS |
| html-to-pdf | PASS |
| pdf-to-word | PASS |
| pdf-to-excel | PASS |
| pdf-to-powerpoint | PASS |
| pdf-to-jpg | PASS |
| pdf-to-png | PASS |
| pdf-to-text | PASS |
| pdf-to-inpage | PASS |
| edit-pdf | PASS |
| sign-pdf | PASS |
| watermark-pdf | PASS |
| add-page-numbers | PASS |
| protect-pdf | PASS |
| unlock-pdf | PASS |
| ocr-pdf | PASS |
| repair-pdf | PASS |
| compare-pdf | PASS |
| pdf-to-pdfa | PASS |
| crop-pdf | PASS |
| flatten-pdf | PASS |
| add-images-to-pdf | PASS |
| remove-annotations | PASS |
| remove-metadata | PASS |
| grayscale-pdf | PASS |
| resize-pdf-pages | PASS |
| scan-to-pdf | PASS |
| redact-pdf | PASS |
| extract-images-from-pdf | PASS |
| extract-tables-from-pdf | PASS |
| translate-pdf | CONFIGURATION REQUIRED |
| rotate-pdf-pages | PASS |
| chat-with-pdf | CONFIGURATION REQUIRED |
| summarize-pdf | CONFIGURATION REQUIRED |

## Bugs found and fixed
1. Canonical/OG/sitemap/robots URLs used http:// behind Railway proxy -> now https (ProxyFix + https base; BASE_URL still overrides).
2. Office conversions downloaded as in0.pdf -> now converted.pdf.
3. AI tools looked fully available without an API key -> page now shows 'Temporarily unavailable', upload hidden, API returns 503. Invalid key/model/rate-limit give clear messages (tested with a fake key).
4. Invalid options (angle, DPI, margin, size, colour, compression level) returned a vague error -> clear validation messages.
5. Empty files and >20 files / multiple files to single-file tools are now rejected explicitly.
6. Contact form: validated email format, honeypot, length limits, SSL (465) and STARTTLS (587) support, default recipient kashif.asif72@gmail.com. Never shows fake success.
7. Email added: Contact page (mailto), footer, About, Privacy.
8. Dockerfile: urd.traineddata download now fails the build if it is missing/too small; gunicorn uses threads so one slow conversion does not block the site.
9. Tools that need LibreOffice/Ghostscript/Tesseract show a clear 'unavailable' state if missing on the server.

## Security checks passed
Wrong extensions rejected; fake .pdf/.docx (wrong signature) rejected; 51 MB upload -> 413 JSON; download path traversal -> 404; random 32-char job folders; auto-delete after 30 min; user filenames are never used on disk; rate limiting; 150 s processing limit.

## Still requires you (cannot be done from here)
- Contact form delivery: set SMTP_HOST, SMTP_PORT (587), SMTP_USER, SMTP_PASS (Gmail App Password) on Railway. Until then the form says it was NOT sent and shows the email address.
- AI tools: set ANTHROPIC_API_KEY on Railway.
- I cannot push to GitHub or POST to your live site from this environment; the live site was only fetched (GET). Upload the files, then re-check the live tools.

## Known limits (honest)
PDF to InPage gives TXT/RTF, not native .inp. PDF to PowerPoint makes image slides. Edit PDF adds text/images only. Sign PDF is a visual signature. PDF/A output is Ghostscript PDF/A-2 but not officially validated. Not tested: very large real-world files, real phones, live Railway memory limits.