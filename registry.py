import tools as T
PDF = ".pdf"
def O(n, l, t="text", d="", ch=None, ph=""): return dict(name=n, label=l, type=t, default=d, choices=ch or [], ph=ph)
PAGES = O("pages", "Pages (e.g. 1-3,5). Empty = all", ph="1-3,5")
ang = O("angle", "Rotation", "select", "90", [("90", "90° clockwise"), ("180", "180°"), ("270", "90° counter-clockwise")])
# slug, name, category, description, accept, multiple, options, fn, how-to tip
R = [
("merge-pdf","Merge PDF","Organize PDF","Combine several PDF files into one document.",PDF,True,[],T.merge,"Upload 2 or more PDFs in the order you want them combined."),
("split-pdf","Split PDF","Organize PDF","Split a PDF into separate files by page ranges.",PDF,False,[O("ranges","Ranges separated by ; (e.g. 1-3;4-6). Empty = every page","text","","",'1-3;4-6')],T.split,"Leave the ranges empty to get one file per page."),
("compress-pdf","Compress PDF","Organize PDF","Reduce PDF file size while keeping it readable.",PDF,False,[O("level","Compression","select","medium",[("low","Low (lossless cleanup)"),("medium","Medium"),("high","High (smaller, lower quality)")])],T.compress,"Results depend on the images inside the PDF; text-only PDFs shrink less."),
("rotate-pdf","Rotate PDF","Organize PDF","Rotate all or selected pages of a PDF.",PDF,False,[ang,PAGES],T.rotate,"Choose the angle and optionally the pages."),
("organize-pdf","Organize PDF Pages","Organize PDF","Reorder the pages of a PDF.",PDF,False,[O("order","New page order (e.g. 3,1,2)","text","","","3,1,2")],T.organize,"Write page numbers in the order you want."),
("delete-pdf-pages","Delete PDF Pages","Organize PDF","Remove unwanted pages from a PDF.",PDF,False,[O("pages","Pages to delete (e.g. 2,4-5)")],T.delete_pages,"Enter the pages that should be removed."),
("extract-pdf-pages","Extract PDF Pages","Organize PDF","Keep only selected pages in a new PDF.",PDF,False,[O("pages","Pages to extract (e.g. 1-3,7)")],T.extract_pages,"Enter the pages you want to keep."),
("word-to-pdf","Word to PDF","Convert to PDF","Convert DOC and DOCX files to PDF.",".doc,.docx",False,[],T.office2pdf,"Layout is produced by LibreOffice; complex Word features may differ slightly."),
("excel-to-pdf","Excel to PDF","Convert to PDF","Convert XLS and XLSX spreadsheets to PDF.",".xls,.xlsx",False,[],T.office2pdf,"Each sheet is printed using its own page setup."),
("powerpoint-to-pdf","PowerPoint to PDF","Convert to PDF","Convert PPT and PPTX presentations to PDF.",".ppt,.pptx",False,[],T.office2pdf,"Fonts not installed on the server may be substituted."),
("jpg-to-pdf","JPG to PDF","Convert to PDF","Turn JPG or PNG images into a PDF.",".jpg,.jpeg,.png",True,[],T.images2pdf,"Images are added in the order uploaded, one per page."),
("html-to-pdf","HTML to PDF","Convert to PDF","Convert an HTML file to PDF.",".html,.htm",False,[],T.html2pdf,"Upload a self-contained HTML file; external resources are not fetched."),
("pdf-to-word","PDF to Word","Convert from PDF","Convert PDF to an editable DOCX file.",PDF,False,[],T.pdf2word,"Text PDFs keep layout, tables and images. Scanned PDFs and Urdu PDFs with broken text are rebuilt from OCR text (plain paragraphs, no layout)."),
("pdf-to-excel","PDF to Excel","Convert from PDF","Extract detected tables into an XLSX file.",PDF,False,[],T.tables2xlsx,"Only tables with detectable structure are converted."),
("pdf-to-powerpoint","PDF to PowerPoint","Convert from PDF","Convert each PDF page into a PPTX slide.",PDF,False,[],T.pdf2ppt,"Slides contain page images (not editable text)."),
("pdf-to-jpg","PDF to JPG","Convert from PDF","Convert PDF pages to JPG images.",PDF,False,[O("dpi","Quality (DPI)","select","150",[("100","100 – small"),("150","150 – standard"),("300","300 – high")])],T.pdf2img("jpg"),"You receive a ZIP containing one image per page."),
("pdf-to-png","PDF to PNG","Convert from PDF","Convert PDF pages to PNG images.",PDF,False,[O("dpi","Quality (DPI)","select","150",[("100","100 – small"),("150","150 – standard"),("300","300 – high")])],T.pdf2img("png"),"You receive a ZIP containing one image per page."),
("pdf-to-text","PDF to Text","Convert from PDF","Extract text (with OCR fallback) from a PDF.",PDF,False,[O("mode","Text source","select","auto",[("auto","Automatic (OCR only if needed)"),("ocr","Force OCR (scanned or garbled Urdu)")])],T.pdf2text,"Pages with no selectable text use OCR when it is configured."),
("pdf-to-inpage","PDF to InPage","Convert from PDF","Extract Urdu and English text as TXT and InPage-friendly RTF.",PDF,False,[O("mode","Text source","select","auto",[("auto","Automatic (OCR only if needed)"),("ocr","Force OCR (scanned or garbled Urdu)")])],T.inpage,"Native .inp files are NOT generated. Open the RTF/TXT and copy it into InPage."),
("edit-pdf","Edit PDF","Edit PDF","Add text or an image to any page of a PDF.",".pdf,.png,.jpg,.jpeg",True,[O("text","Text to add"),O("page","Page (number, all or last)","text","1"),O("pos","Position","select","br",[("br","Bottom right"),("bl","Bottom left"),("bc","Bottom centre"),("tr","Top right"),("tl","Top left"),("cc","Centre")]),O("size","Font size","number","14"),O("color","Colour","select","black",[("black","Black"),("blue","Blue"),("red","Red")])],T.edit,"Upload the PDF first, then an optional image. Text uses Latin letters. Existing text cannot be changed."),
("sign-pdf","Sign PDF","Edit PDF","Add a typed or image signature to your PDF.",".pdf,.png,.jpg,.jpeg",True,[O("text","Typed signature (optional)"),O("page","Page (number, all or last)","text","last"),O("pos","Position","select","br",[("br","Bottom right"),("bl","Bottom left"),("bc","Bottom centre"),("tr","Top right"),("tl","Top left"),("cc","Centre")]),O("color","Colour","select","blue",[("black","Black"),("blue","Blue"),("red","Red")])],T.sign,"Upload the PDF first, then optionally a PNG/JPG of your signature. This is a visual signature, not a certified digital signature."),
("watermark-pdf","Watermark PDF","Edit PDF","Add a text watermark to every page.",PDF,False,[O("text","Watermark text","text","CONFIDENTIAL")],T.watermark,"Latin text only for now."),
("add-page-numbers","Add Page Numbers","Edit PDF","Number every page of your PDF.",PDF,False,[],T.page_numbers,"Numbers appear at the bottom centre."),
("protect-pdf","Protect PDF","Edit PDF","Encrypt a PDF with a password (AES-256).",PDF,False,[O("password","Password","password")],T.protect,"Remember the password; it cannot be recovered."),
("unlock-pdf","Unlock PDF","Edit PDF","Remove the password from a PDF you own.",PDF,False,[O("password","Current password","password")],T.unlock,"You must know the password."),
("ocr-pdf","OCR PDF","Edit PDF","Make scanned PDFs searchable (Urdu + English).",PDF,False,[O("lang","Language","select","urd+eng",[("urd+eng","Urdu + English"),("eng","English"),("urd","Urdu")])],T.ocr,"Requires Tesseract (included in the Dockerfile)."),
("repair-pdf","Repair PDF","Advanced PDF Tools","Try to recover a damaged PDF.",PDF,False,[],T.repair,"Recovery is not guaranteed."),
("compare-pdf","Compare PDF","Advanced PDF Tools","Compare the text of two PDFs.",PDF,True,[],T.compare,"Upload exactly 2 PDFs; you get an HTML difference report."),
("pdf-to-pdfa","PDF to PDF/A","Advanced PDF Tools","Convert a PDF to archival PDF/A-2.",PDF,False,[],T.pdfa,"Uses Ghostscript. Result is PDF/A-2 compatible; formal validation is not performed."),
("crop-pdf","Crop PDF","Advanced PDF Tools","Trim margins from all pages.",PDF,False,[O("margin","Margin to cut (points)","number","20")],T.crop,"72 points = 1 inch."),
("flatten-pdf","Flatten PDF","Advanced PDF Tools","Merge form fields and annotations into the page.",PDF,False,[],T.flatten,"Result can no longer be edited as a form."),
("add-images-to-pdf","Add Images to PDF","Advanced PDF Tools","Append images to an existing PDF.",PDF+",.jpg,.jpeg,.png",True,[],T.add_images,"Upload the PDF first, then the images."),
("remove-annotations","Remove Annotations","Advanced PDF Tools","Delete comments and markup from a PDF.",PDF,False,[],T.rm_annots,"All annotations are removed."),
("remove-metadata","Remove Metadata","Advanced PDF Tools","Strip author, title and other hidden metadata.",PDF,False,[],T.rm_meta,"Document information and XMP data are cleared."),
("grayscale-pdf","Grayscale PDF","Advanced PDF Tools","Convert a PDF to black and white tones.",PDF,False,[],T.grayscale,"Pages become images, so text is no longer selectable."),
("resize-pdf-pages","Resize PDF Pages","Advanced PDF Tools","Change the page size (A4, A3, Letter, Legal).",PDF,False,[O("size","Page size","select","a4",[("a4","A4"),("a3","A3"),("letter","Letter"),("legal","Legal")])],T.resize,"Content is scaled to fit."),
("scan-to-pdf","Scan to PDF","Advanced PDF Tools","Turn photos of documents into a PDF.",".jpg,.jpeg,.png",True,[],T.images2pdf,"On mobile you can pick from the camera."),
("redact-pdf","Redact PDF","Advanced PDF Tools","Permanently black out words or phrases.",PDF,False,[O("terms","Words/phrases, comma separated")],T.redact,"Works on selectable text; redaction is permanent."),
("extract-images-from-pdf","Extract Images from PDF","Other Tools","Save embedded images from a PDF.",PDF,False,[],T.extract_images,"You receive a ZIP of the original images."),
("extract-tables-from-pdf","Extract Tables from PDF","Other Tools","Export detected tables to Excel.",PDF,False,[],T.tables2xlsx,"Only structured tables are detected."),
("translate-pdf","Translate PDF","Other Tools","Translate PDF text into another language (AI).",PDF,False,[O("lang","Translate into","select","Urdu",[("Urdu","Urdu"),("English","English"),("Arabic","Arabic"),("Hindi","Hindi"),("French","French"),("Spanish","Spanish")])],T.translate,"The first ~40,000 characters are translated. Output is a text file."),
("rotate-pdf-pages","Rotate PDF Pages","Other Tools","Rotate only specific pages.",PDF,False,[ang,O("pages","Pages to rotate (e.g. 2,4-5)")],T.rotate,"Enter the pages to rotate."),
("chat-with-pdf","Chat with PDF","Other Tools","Ask a question about your PDF (AI).",PDF,False,[O("question","Your question")],T.chat,"Ask one question at a time; the answer downloads as a text file."),
("summarize-pdf","Summarize PDF","Other Tools","Get a short AI summary of a PDF.",PDF,False,[O("length","Length","select","medium",[("short","Short (5 bullets)"),("medium","Medium"),("long","Long")])],T.summarize,"The first ~40,000 characters are summarized."),
]
TOOLS = {r[0]: dict(slug=r[0], name=r[1], cat=r[2], desc=r[3], accept=r[4], multiple=r[5], opts=r[6], fn=r[7], tip=r[8], live=r[7] is not None) for r in R}
CATS = list(dict.fromkeys(t["cat"] for t in TOOLS.values()))
POPULAR = ["merge-pdf","compress-pdf","pdf-to-word","word-to-pdf","split-pdf","pdf-to-jpg","sign-pdf","pdf-to-inpage"]

REQ = {"word-to-pdf":"soffice","excel-to-pdf":"soffice","powerpoint-to-pdf":"soffice","html-to-pdf":"soffice","pdf-to-pdfa":"gs","ocr-pdf":"ocr","translate-pdf":"ai","chat-with-pdf":"ai","summarize-pdf":"ai"}
for _s, _r in REQ.items(): TOOLS[_s]["req"] = _r
