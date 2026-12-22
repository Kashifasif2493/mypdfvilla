# MyPDFVilla – Test Report (Phase 2)
Tested locally with real generated files, incl. Urdu text PDF and scanned Urdu PDF.

FULLY WORKING (tested): merge, split, compress, rotate, rotate pages, organize, delete pages, extract pages, jpg-to-pdf, scan-to-pdf, add images, pdf-to-jpg/png, pdf-to-text, pdf-to-inpage (Urdu text PDF AND scanned Urdu PDF via OCR; TXT+RTF), pdf-to-word, pdf-to-powerpoint, word/excel/powerpoint/html to PDF (LibreOffice), ocr-pdf (Urdu+English), watermark, page numbers, protect, unlock, repair, compare, crop, flatten, remove annotations, remove metadata, grayscale, resize, redact, sign (image + typed), edit (add text/image).
PARTIALLY TESTED: extract images, pdf-to-excel / extract tables (correct "none found" message on sample; need PDFs with images/tables).
REQUIRES EXTERNAL CONFIGURATION: summarize/translate/chat (set ANTHROPIC_API_KEY; code path ready, error message verified, not run with a key); PDF/A (needs Ghostscript, added to Dockerfile; not run here).
NOT YET TESTED: Railway deploy, very large files, real-world password-protected PDFs, contact-form SMTP, real phones.
Limits: Edit PDF adds text/images only (cannot change existing text). Sign PDF is a visual signature. InPage: TXT/RTF only, no native .inp.
