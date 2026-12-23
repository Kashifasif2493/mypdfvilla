C = {}
def add(slug, intro, steps, faq): C[slug] = dict(intro=intro, steps=steps, faq=faq)

add("merge-pdf","Merge PDF joins several PDF files into one document, in the order you upload them. It is handy for combining scanned pages, invoices, assignments or application papers into a single file you can email or print once.",
["Select two or more PDF files (or drop them together).","Check the order shown in the list; upload again if you need a different order.","Click Merge PDF and wait a few seconds.","Download merged.pdf."],
[("Is there a limit on the number of files?","The limit is the total upload size (50 MB by default), not a fixed file count."),("Will the quality change?","No. Pages are copied as they are, so text, images and links stay the same."),("Can I merge password-protected PDFs?","Unlock them first with the Unlock PDF tool, then merge.")])
add("split-pdf","Split PDF breaks one document into several smaller PDFs. Use it to separate chapters, pull out a signed page, or divide a large scan into parts before sharing.",
["Upload one PDF.","Type page ranges separated by semicolons, for example 1-3;4-6, or leave empty for one file per page.","Click Split PDF.","Download the ZIP containing every part."],
[("What does an empty range do?","Every page becomes its own PDF inside the ZIP."),("Can I split non-consecutive pages together?","Yes. A group like 1,3,5 creates one PDF with those pages."),("Why did I get a ZIP?","Splitting creates several files, so they are packed together for one download.")])
add("compress-pdf","Compress PDF reduces file size so documents are easier to email or upload to portals with size limits. It cleans unused data and, on Medium and High, lowers the resolution of large images.",
["Upload your PDF.","Choose Low, Medium or High compression.","Click Compress PDF.","Download compressed.pdf and compare the size."],
[("Why did my file barely shrink?","Text-only PDFs are already small. Big savings appear when the PDF contains large photos or scans."),("Which level should I pick?","Medium suits most documents; High is for sending quickly when image quality matters less."),("Is text still selectable?","Yes. Compression does not turn text into images.")])
add("rotate-pdf","Rotate PDF turns pages by 90, 180 or 270 degrees, which fixes scans that came out sideways or upside down.",
["Upload your PDF.","Pick the rotation angle.","Optionally enter pages such as 1-3,5; leave empty to rotate everything.","Click Rotate PDF and download the result."],
[("Can I rotate only some pages?","Yes, enter the page numbers or ranges."),("Is the rotation permanent?","It is saved in the new file; your original upload is not changed."),("Does rotating affect quality?","No, pages are only reoriented, not re-rendered.")])
add("organize-pdf","Organize PDF Pages lets you reorder pages by typing the order you want. It also drops pages you leave out, so you can reorder and trim in one step.",
["Upload your PDF.","Type the new order, for example 3,1,2.","Click Organize PDF.","Download organized.pdf."],
[("What happens to pages I do not list?","They are left out of the new file."),("Can I repeat a page?","Yes, listing a page number twice copies that page twice."),("Is there a visual drag-and-drop view?","Not yet; this version uses typed page numbers.")])
add("delete-pdf-pages","Delete PDF Pages removes pages you do not need, such as blank sheets, cover pages or pages with private information, and keeps the rest unchanged.",
["Upload your PDF.","Enter pages to delete, for example 2,4-5.","Click Delete PDF Pages.","Download pages_deleted.pdf."],
[("Can I delete every page?","No. At least one page must remain."),("What if a page number is too high?","You will see a message that the range is outside the document."),("Is the original file affected?","No. You receive a new file.")])
add("extract-pdf-pages","Extract PDF Pages creates a new PDF containing only the pages you choose. It is useful for sending a single section, form or receipt instead of the whole document.",
["Upload your PDF.","Enter pages to keep, for example 1-3,7.","Click Extract PDF Pages.","Download extracted.pdf."],
[("How is this different from Split PDF?","Extract gives one new PDF with the chosen pages; Split creates many files."),("Does the page order follow my list?","Pages appear in the order you type them."),("Are links and text kept?","Yes, pages are copied as they are.")])
add("word-to-pdf","Word to PDF converts DOC and DOCX files into PDF so the layout looks the same on every device. The conversion uses LibreOffice, a mature open-source office engine.",
["Upload a .doc or .docx file.","Click Word to PDF.","Wait while the document is converted.","Download the PDF."],
[("Will fonts and layout match Word exactly?","Usually very close, but if a font is not installed on our server it is replaced with a similar one."),("Does it support Urdu documents?","Urdu text converts, but the result depends on the fonts used in the document."),("Is my file kept?","No. It is deleted automatically within 30 minutes.")])
add("excel-to-pdf","Excel to PDF converts XLS and XLSX workbooks to PDF for sharing or printing. Each sheet follows its own page setup.",
["Upload an .xls or .xlsx file.","Click Excel to PDF.","Wait for the conversion.","Download the PDF."],
[("Why are columns split over pages?","The sheet is printed using its own print area and page size. Adjust Page Layout in Excel and convert again."),("Are formulas shown?","The PDF shows calculated values, not formulas."),("Can I convert CSV?","Not in this tool; open the CSV in Excel, save as XLSX, then convert.")])
add("powerpoint-to-pdf","PowerPoint to PDF turns PPT and PPTX presentations into PDF handouts that anyone can open without PowerPoint.",
["Upload a .ppt or .pptx file.","Click PowerPoint to PDF.","Wait for conversion.","Download the PDF."],
[("Are animations kept?","No. PDF is static, so each slide appears as one page."),("Can fonts change?","If a font is missing on the server a similar one is used."),("Are speaker notes included?","No, only slides are exported.")])
add("jpg-to-pdf","JPG to PDF places your photos or scans on separate PDF pages in the order you upload them. It accepts JPG, JPEG and PNG images.",
["Select one or more images.","Check the order in the list.","Click JPG to PDF.","Download images.pdf."],
[("Can I mix JPG and PNG?","Yes, both formats work together."),("Will the images be shrunk?","They are embedded without extra compression."),("Is the text in the image searchable?","No. Use OCR PDF afterwards to make it searchable.")])
add("html-to-pdf","HTML to PDF converts a saved HTML file into a PDF. It is useful for invoices, reports or web pages you have saved locally.",
["Upload a .html or .htm file.","Click HTML to PDF.","Wait for conversion.","Download the PDF."],
[("Are images and CSS loaded from the internet?","No. External resources are not fetched; use a self-contained file."),("Can I enter a web address?","Not in this version; upload a saved HTML file."),("Will JavaScript run?","No, only the static page content is converted.")])
add("pdf-to-word","PDF to Word converts a PDF into an editable DOCX file, keeping paragraphs, images and basic tables where possible.",
["Upload a text-based PDF.","Click PDF to Word.","Wait while it is analysed and converted.","Open the DOCX and check formatting."],
[("Does it work on scanned PDFs?","Yes. Scanned pages are read with OCR and rebuilt as plain editable paragraphs, so layout and images are not kept."),("Will the layout be perfect?","Simple documents convert well; complex multi-column layouts may need small fixes."),("Can it convert Urdu?","Selectable Urdu text converts, but font appearance may differ in Word.")])
add("pdf-to-excel","PDF to Excel finds tables in a PDF and writes each one to its own sheet in an XLSX file.",
["Upload a PDF that contains tables.","Click PDF to Excel.","Wait for detection.","Open the workbook and review each sheet."],
[("What if no table is found?","You will see a clear message. Scanned or image-only tables are not detected."),("Why are some cells merged or empty?","Detection follows the lines and spacing in the PDF; irregular tables may need manual cleanup."),("Are all pages checked?","Yes, every page is scanned.")])
add("pdf-to-powerpoint","PDF to PowerPoint turns each PDF page into a slide in a PPTX file, sized to match the page.",
["Upload your PDF.","Click PDF to PowerPoint.","Wait for conversion.","Download the PPTX."],
[("Is the text editable?","No. Each slide contains the page as a picture, which keeps the look exact."),("Will large PDFs work?","Yes, within the upload limit; more pages take longer."),("Can I get editable text?","Use PDF to Word for editable text.")])
add("pdf-to-jpg","PDF to JPG renders every page as a JPG image, useful for sharing pages on chat apps or social media.",
["Upload your PDF.","Choose quality: 100, 150 or 300 DPI.","Click PDF to JPG.","Download the ZIP of page images."],
[("Which DPI should I choose?","150 is good for screens; 300 for printing."),("Are all pages converted?","Yes, one image per page."),("Why a ZIP?","Several images are packed in one download.")])
add("pdf-to-png","PDF to PNG renders pages as lossless PNG images, which keeps text and line art sharp.",
["Upload your PDF.","Choose quality in DPI.","Click PDF to PNG.","Download the ZIP of images."],
[("PNG or JPG?","PNG is sharper for text and diagrams; JPG files are smaller."),("Is transparency kept?","Pages are rendered on a white background."),("Is there a page limit?","Only the upload size and processing time limits apply.")])
add("pdf-to-text","PDF to Text extracts the words from a PDF into a plain UTF-8 text file. Scanned pages are read with OCR when needed, including Urdu and English.",
["Upload your PDF.","Keep Automatic mode, or choose Force OCR for scans.","Click PDF to Text.","Download text.txt."],
[("Does it keep formatting?","No, only the text and paragraph breaks."),("What about scanned PDFs?","OCR reads them; accuracy depends on scan quality."),("Is Urdu supported?","Yes, Urdu and English are recognised together.")])
add("pdf-to-inpage","PDF to InPage extracts Urdu and English text and gives you a UTF-8 TXT file plus an RTF file with right-to-left paragraphs. You can open or paste the text into InPage and apply your Nastaliq font. This tool does not create native .inp files.",
["Upload a PDF with Urdu text, or a scanned PDF.","Use Automatic mode; choose Force OCR if text looks broken.","Click PDF to InPage.","Download the ZIP with the TXT and RTF files, then copy the text into InPage."],
[("Does it create .inp files?","No. InPage's native format is proprietary; we provide TXT and RTF only."),("Why does my Urdu look broken?","Some PDFs store Urdu glyphs without proper text mapping. Force OCR reads the page image instead."),("Are scanned books supported?","Yes through OCR; clear scans give the best accuracy and always proofread the result.")])
