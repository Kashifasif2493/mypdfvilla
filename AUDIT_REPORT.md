# MyPDFVilla – Complete Audit Report
Date: 23 Dec 2026 · Site: https://mypdfvilla-production.up.railway.app · Repo: Kashifasif2493/mypdfvilla · Stack: Flask on Railway (Docker)

## 0. How this audit was done (and its limits)
- The **live site** was fetched (GET) and inspected: it is online, design intact, links and guides visible. 
- The **GitHub repo** was cloned and compared: it matches the project I delivered.
- **All tool tests were run on a copy of the same code in my own container** (LibreOffice, Tesseract with Urdu data, Ghostscript installed). Each output file was opened and its content checked.
- NOT possible from here: uploading files to the live site (POST), pushing to GitHub, reading Railway logs, real phone tests. These are listed under Remaining items.

## 1-5. Summary numbers
| Item | Result |
|---|---|
| Advertised tools | 44 |
| Tools tested | 44 |
| PASS | 41 |
| FAIL (after fixes) | 0 |
| CONFIGURATION REQUIRED | 3 (Translate PDF, Chat with PDF, Summarize PDF – need ANTHROPIC_API_KEY) |
| Extra checks (security/validation/SEO/contact) | 38 of 38 passed |

## 6. Individual results
| # | Tool | Test input | What was verified in the OUTPUT | Status |
|---|---|---|---|---|
| 1 | Merge PDF | 2 PDFs (4+4 pages) | Output has 8 pages | PASS |
| 2 | Split PDF | 4-page PDF, ranges 1-2;3-4 | ZIP with exactly 2 valid PDFs | PASS |
| 3 | Compress PDF | PDF with table + image, Medium | Output opens as valid PDF | PASS |
| 4 | Rotate PDF | 4-page PDF, 90°, page 1 | Page 1 rotation = 90 | PASS |
| 5 | Organize PDF Pages | order 3,1,2 | 3 pages, first page is original page 3 | PASS |
| 6 | Delete PDF Pages | delete page 2 | 3 pages remain | PASS |
| 7 | Extract PDF Pages | pages 1-2 | 2 pages | PASS |
| 8 | Word to PDF | DOCX with heading, English + Urdu text, table, image, page break | 2-page valid PDF containing the heading text | PASS |
| 9 | Excel to PDF | XLSX | Valid PDF | PASS |
| 10 | PowerPoint to PDF | PPTX | Valid PDF | PASS |
| 11 | JPG to PDF | JPG | 1-page valid PDF | PASS |
| 12 | HTML to PDF | HTML file | Valid PDF containing 'HTML test' | PASS |
| 13 | PDF to Word | table+image PDF; Urdu text PDF; scanned Urdu/English PDFs | DOCX opens; table (2 tables detected) and image kept; Urdu text correct; scanned pages rebuilt from OCR text | PASS |
| 14 | PDF to Excel | PDF with 3x3 table | XLSX sheet with 3 rows of data | PASS |
| 15 | PDF to PowerPoint | 2-page PDF | PPTX opens, 2 slides, picture on slide | PASS |
| 16 | PDF to JPG | 4 pages, 100 DPI | ZIP of 4 valid .jpg | PASS |
| 17 | PDF to PNG | 4 pages, 100 DPI | ZIP of .png files | PASS |
| 18 | PDF to Text | text PDF; Urdu PDF | Correct text; Urdu extracted | PASS |
| 19 | PDF to InPage | Urdu+English PDF; scanned Urdu PDF | TXT has Urdu+English; RTF valid with right-to-left paragraphs; scanned PDF works via OCR | PASS |
| 20 | Edit PDF | add text 'Edited' | Text present on page 1 | PASS |
| 21 | Sign PDF | PDF + PNG signature + typed name | Signature image present on last page | PASS |
| 22 | Watermark PDF | text DRAFT | Text present in output | PASS |
| 23 | Add Page Numbers | 4-page PDF | '4 / 4' on page 4 | PASS |
| 24 | Protect PDF | password | Output requires password | PASS |
| 25 | Unlock PDF | AES-256 PDF + correct password; wrong password | Unlocked 4-page PDF; wrong password gives clear error | PASS |
| 26 | OCR PDF | scanned English and Urdu PDFs | Searchable text produced (English and Urdu verified) | PASS |
| 27 | Repair PDF | PDF | Valid PDF; corrupt file gives clean error | PASS |
| 28 | Compare PDF | 2 PDFs | HTML diff report with table | PASS |
| 29 | PDF to PDF/A | PDF (Ghostscript) | Valid PDF containing PDF/A identification | PASS |
| 30 | Crop PDF | margin 30 | Page width reduced to 535 | PASS |
| 31 | Flatten PDF | PDF | Valid PDF | PASS |
| 32 | Add Images to PDF | PDF + JPG | 5 pages | PASS |
| 33 | Remove Annotations | PDF with comment + highlight | No annotations remain | PASS |
| 34 | Remove Metadata | PDF with author/title/creator set | All metadata fields empty | PASS |
| 35 | Grayscale PDF | PDF | Valid PDF | PASS |
| 36 | Resize PDF Pages | Letter | Page width 612 | PASS |
| 37 | Scan to PDF | JPG | 1-page PDF | PASS |
| 38 | Redact PDF | term 'secret' | Term no longer in text | PASS |
| 39 | Extract Images from PDF | PDF with image | ZIP with the image | PASS |
| 40 | Extract Tables from PDF | PDF with table | XLSX with table rows | PASS |
| 41 | Translate PDF | - | Needs ANTHROPIC_API_KEY: unavailable banner + 503 verified; invalid-key error verified with fake key. Real translation NOT run | CONFIGURATION REQUIRED |
| 42 | Rotate PDF Pages | 180°, page 2 | Page 2 rotation = 180 | PASS |
| 43 | Chat with PDF | - | Same as Translate | CONFIGURATION REQUIRED |
| 44 | Summarize PDF | - | Same as Translate | CONFIGURATION REQUIRED |

## 7. Bugs discovered
1. Canonical, Open Graph, sitemap and robots URLs were http:// on the live site (Railway proxy). 
2. PDF to Word on Urdu PDFs with broken text mapping produced garbled Urdu with missing spaces; scanned PDFs produced a Word file with only a picture and no text.
3. Word/Excel/PowerPoint to PDF downloaded as "in0.pdf".
4. AI tools appeared fully available even when no API key is configured.
5. Invalid option values (angle, DPI, margin, page size, colour, compression level) returned a vague "Processing failed" message.
6. Empty files and several files sent to a one-file tool were not rejected explicitly.
7. Contact form: weak validation, no spam protection, wrong default recipient, only one SMTP mode.
8. Dockerfile: Urdu OCR data download could silently produce an invalid file; gunicorn workers had no threads, so one slow conversion could block the site.
9. Contact email was not shown on Contact, footer, About, Privacy.

## 8. Files modified
app.py, tools.py, registry.py, content1.py, Dockerfile, README.md, TEST_REPORT.md, templates/base.html, templates/contact.html, templates/tool.html. No design/CSS files were changed.

## 9. Corrections implemented
1. ProxyFix + https base URL (BASE_URL variable still overrides).
2. PDF to Word: text PDFs still use layout conversion (tables and images kept); scanned PDFs and garbled Urdu are rebuilt from OCR text as right-to-left paragraphs.
3. Office output renamed converted.pdf.
4. AI tools: "Temporarily unavailable" banner, upload hidden, API returns 503 without a key; clear messages for invalid key (401/403), missing model (404), busy (429).
5. Tools needing LibreOffice, Ghostscript or Tesseract show the same unavailable state if missing on the server.
6. Option validation with clear messages; empty files, more than 20 files and multiple files to single-file tools rejected.
7. Contact form: email format check, honeypot, length limits, SMTP over SSL (465) and STARTTLS (587), default recipient kashif.asif72@gmail.com, never a fake success.
8. kashif.asif72@gmail.com added (clickable) to Contact, footer, About and Privacy.
9. Dockerfile: Urdu data download must succeed and be >100 KB; gunicorn 2 workers x 4 threads.

## 10. Retest after corrections
All 44 tools and all 38 extra checks were re-run after the fixes: 41 PASS, 3 CONFIGURATION REQUIRED, 0 FAIL. PDF to Word was additionally retested on 5 documents (Urdu text PDF, scanned Urdu, scanned English, table+image PDF, plain text PDF).

## 11. Security audit
| Check | Result |
|---|---|
| Wrong extension rejected (e.g. DOCX to Rotate PDF) | PASS |
| Fake file (text renamed .pdf / .docx) rejected by signature check | PASS |
| Empty and corrupt PDFs on every PDF tool: clean 400 error, no crash | PASS |
| Password-protected PDF: explains password needed | PASS |
| 51 MB upload (limit 50 MB) refused with JSON error | PASS |
| Download path traversal (../, encoded ../, unknown job) | PASS (404) |
| User filenames never used on disk; random 32-char job folders | PASS |
| Auto-delete after 30 minutes | Implemented (runs on each request); not observed over time |
| Rate limit, 150 s processing limit | Implemented; rate limit is per server process |
| API keys only in Railway variables, never in code or pages | PASS |
| Header hardening (nosniff, frame, referrer) | PASS |

## 12. SEO / website
Pages, navigation and 70 sitemap URLs return 200; titles, descriptions, canonical (now https), Open Graph, JSON-LD (valid on all 44 tools and 17 guides), robots.txt, custom 404 and 17 guides with internal links all verified. Mobile layout: responsive CSS present, NOT tested on a real phone.

## 13. Contact Us email status
Email shown and clickable on Contact, footer, About and Privacy. The form is **not yet delivering**: it needs SMTP_HOST, SMTP_PORT, SMTP_USER and SMTP_PASS on Railway (Gmail needs an App Password). Until then it says the message was NOT sent and shows the email. Real delivery: NOT TESTED (no credentials).

## 14. Railway deployment status
The live site is running a previous version (http canonical, old behaviour). The fixes above are **not deployed yet**; they need to be uploaded to GitHub, after which Railway redeploys. Deployment of the new commit: NOT VERIFIED. Live tool processing and Railway memory use: NOT TESTED.

## 15. Remaining items
1. Upload the new files to GitHub, wait for Railway, then re-test live.
2. Set SMTP variables (contact form) and ANTHROPIC_API_KEY (3 AI tools). Real AI output has not been tested.
3. Honest limits: PDF to InPage gives TXT/RTF (no native .inp); PDF to PowerPoint makes image slides; PDF to Word rebuilds scans as plain text; Edit PDF only adds text/images; Sign PDF is visual; PDF/A is not officially validated; table detection needs ruled/aligned tables.
4. Not tested: very large real files, many users at once, phones, live OCR speed on Railway.
