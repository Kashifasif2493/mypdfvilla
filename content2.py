from content1 import C, add

add("edit-pdf","Edit PDF adds text or an image to any page of your PDF, for example filling a form line, adding a date or placing a stamp. It adds new content; it does not rewrite the existing text.",
["Upload the PDF, then optionally an image.","Type the text, choose the page (a number, all or last), position, size and colour.","Click Edit PDF.","Download edited.pdf."],
[("Can I change existing text?","No. This tool only adds new text or images."),("Does it support Urdu text?","Added text uses Latin letters in this version."),("Can I place it exactly?","You choose from six positions on the page.")])
add("sign-pdf","Sign PDF places your signature on a page, either as a typed name or as a PNG/JPG picture of your handwritten signature. It is a visual signature, not a certified digital signature.",
["Upload the PDF, then optionally a signature image.","Or type your name in the signature box.","Choose the page and position.","Click Sign PDF and download signed.pdf."],
[("Is this legally binding?","Visual signatures are accepted for many everyday documents, but rules differ; check requirements for contracts."),("Which image works best?","A PNG with a transparent background."),("Can I sign several pages?","Enter all as the page, or a page number.")])
add("watermark-pdf","Watermark PDF stamps a diagonal text across every page, such as CONFIDENTIAL or DRAFT, to mark ownership or status.",
["Upload your PDF.","Type the watermark text.","Click Watermark PDF.","Download watermarked.pdf."],
[("Is the watermark removable?","It is part of the page content, so removing it needs editing software."),("Does it support Urdu?","Latin text only for now."),("Which pages get it?","All pages.")])
add("add-page-numbers","Add Page Numbers prints a page counter like 3 / 12 at the bottom centre of every page, which helps with long reports and printed bundles.",
["Upload your PDF.","Click Add Page Numbers.","Wait a moment.","Download numbered.pdf."],
[("Can I choose where numbers go?","They appear at the bottom centre in this version."),("Can I skip the first page?","Not yet; every page is numbered."),("Does it change the content?","Only the numbers are added.")])
add("protect-pdf","Protect PDF locks your document with a password using AES-256 encryption, so only people who know it can open the file.",
["Upload your PDF.","Enter a password of at least 4 characters.","Click Protect PDF.","Download protected.pdf and store the password safely."],
[("Can the password be recovered?","No. If you forget it the file cannot be opened."),("How strong is it?","AES-256, the encryption standard used for sensitive documents. Use a long password."),("Is my password stored?","No. It is used for processing only.")])
add("unlock-pdf","Unlock PDF removes the password from a PDF you own, so you can open it without typing the password each time.",
["Upload the protected PDF.","Enter its current password.","Click Unlock PDF.","Download unlocked.pdf."],
[("Can it crack unknown passwords?","No. You must know the correct password."),("Is it legal?","Only unlock files you own or have permission to change."),("What if I enter the wrong password?","You will see a message and can try again.")])
add("ocr-pdf","OCR PDF turns scanned PDFs into searchable ones by recognising text from the page images. It supports Urdu and English, and the original look of the page is preserved.",
["Upload a scanned PDF.","Choose Urdu + English, English or Urdu.","Click OCR PDF; large files take longer.","Download ocr.pdf and try searching in it."],
[("How accurate is it?","Clear, straight scans give good results; blurry or tilted scans reduce accuracy. Always proofread."),("Will the file grow bigger?","Slightly, because a hidden text layer is added."),("Can I get plain text instead?","Use PDF to Text or PDF to InPage.")])
add("repair-pdf","Repair PDF tries to rebuild a damaged PDF that will not open, by re-reading its structure and saving a clean copy.",
["Upload the damaged PDF.","Click Repair PDF.","Wait for recovery.","Download repaired.pdf and check the pages."],
[("Is repair guaranteed?","No. Badly corrupted files may be unrecoverable."),("Will anything be lost?","Unreadable parts may be dropped."),("Does it unlock passwords?","No, use Unlock PDF.")])
add("compare-pdf","Compare PDF checks the text of two PDF files and produces an HTML report highlighting what was added, removed or changed. It helps when reviewing contract revisions or edited reports.",
["Upload exactly two PDFs: original first, revised second.","Click Compare PDF.","Download comparison.html.","Open it in your browser."],
[("Does it compare images?","No, only text."),("Do scanned files work?","Run OCR PDF on them first."),("What do the colours mean?","Green is added, red is removed and yellow is changed.")])
add("pdf-to-pdfa","PDF to PDF/A converts a document to the PDF/A-2 archival profile, used for long-term storage by libraries, courts and offices. It relies on Ghostscript.",
["Upload your PDF.","Click PDF to PDF/A.","Wait for conversion.","Download pdfa.pdf."],
[("Is it formally validated?","The output targets PDF/A-2 but we do not run an official validator."),("Why did the colours change?","PDF/A needs consistent colour handling, so colours are converted to RGB."),("Why might it fail?","Some files with unusual fonts or encryption cannot be converted.")])
add("crop-pdf","Crop PDF trims a margin from all four sides of every page, which removes scanner borders or extra white space.",
["Upload your PDF.","Enter the margin to cut in points (72 points = 1 inch).","Click Crop PDF.","Download cropped.pdf."],
[("Is cropped content deleted?","The visible area is reduced; the page's hidden area may remain in the file."),("Can I crop sides differently?","This version uses the same margin on all sides."),("What value should I try?","Start with 20 to 30 points.")])
add("flatten-pdf","Flatten PDF merges form fields and annotations into the page itself, so they can no longer be edited and display the same everywhere.",
["Upload your filled form or annotated PDF.","Click Flatten PDF.","Wait a moment.","Download flattened.pdf."],
[("Can I undo flattening?","No. Keep your original file."),("Why flatten?","To prevent changes and avoid forms looking different in other viewers."),("Is text still selectable?","Yes.")])
add("add-images-to-pdf","Add Images to PDF appends JPG or PNG images as new pages at the end of an existing PDF.",
["Upload the PDF first.","Add one or more images after it.","Click Add Images to PDF.","Download with_images.pdf."],
[("Where do the images go?","Each image becomes a new page after the existing pages."),("Can I place an image on an existing page?","Use Edit PDF for that."),("Which formats?","JPG, JPEG and PNG.")])
add("remove-annotations","Remove Annotations deletes comments, highlights, sticky notes and other markup from a PDF, which is useful before sharing a clean copy.",
["Upload your PDF.","Click Remove Annotations.","Wait a moment.","Download no_annotations.pdf."],
[("What counts as an annotation?","Comments, highlights, notes, stamps and drawings added as markup."),("Are form fields removed?","No, use Flatten PDF for forms."),("Can I choose which ones?","All annotations are removed.")])
add("remove-metadata","Remove Metadata clears hidden document information such as author, title, creator software and XMP data before you share a file publicly.",
["Upload your PDF.","Click Remove Metadata.","Wait a moment.","Download clean.pdf."],
[("What is metadata?","Hidden details like author name, creation date and software used."),("Does it change the visible content?","No."),("Is everything removed?","Standard document info and XMP are cleared; content like visible names stays.")])
add("grayscale-pdf","Grayscale PDF converts colour pages to black-and-white tones, which saves colour ink when printing.",
["Upload your PDF.","Click Grayscale PDF.","Wait for conversion.","Download grayscale.pdf."],
[("Is text still selectable?","No. Pages become images, so run OCR PDF if you need searchable text."),("Will the file size change?","It may grow for text-heavy files."),("What quality is used?","150 DPI.")])
add("resize-pdf-pages","Resize PDF Pages changes every page to A4, A3, Letter or Legal and scales the content to fit.",
["Upload your PDF.","Choose the page size.","Click Resize PDF Pages.","Download resized.pdf."],
[("Is the content stretched?","No. It is scaled proportionally and centred."),("Can I use a custom size?","Not yet; four standard sizes are offered."),("Does text stay selectable?","Yes.")])
add("scan-to-pdf","Scan to PDF turns photos of documents taken with your phone into a PDF. Take clear, well-lit pictures and upload them in page order.",
["Take photos of each page on a flat surface.","Select the images (on mobile you can use the camera).","Click Scan to PDF.","Download images.pdf."],
[("Does it straighten or enhance photos?","Not yet; images are placed as they are, so photograph straight and well lit."),("Can I make the text searchable?","Yes, run OCR PDF afterwards."),("Which formats are accepted?","JPG, JPEG and PNG.")])
add("redact-pdf","Redact PDF permanently blacks out words or phrases, removing the underlying text so it cannot be copied. Use it for names, numbers or addresses before sharing.",
["Upload your PDF.","Enter words or phrases separated by commas.","Click Redact PDF.","Download redacted.pdf and check every page."],
[("Is redaction permanent?","Yes. The matching text is removed from the page, not just covered."),("Do scanned files work?","Not directly; run OCR PDF first."),("Is matching case-sensitive?","Search matches the text as typed; try variants if needed.")])
add("extract-images-from-pdf","Extract Images from PDF saves the original embedded pictures from a PDF without re-rendering them, so you keep their full quality.",
["Upload your PDF.","Click Extract Images.","Wait a moment.","Download the ZIP of images."],
[("Will I get page screenshots?","No, only embedded pictures. Use PDF to JPG for page images."),("What if nothing is found?","The PDF may contain only text or vector graphics."),("Which formats do I get?","The original format, such as JPEG or PNG.")])
add("extract-tables-from-pdf","Extract Tables from PDF detects tables in a PDF and exports them to Excel, one sheet per table.",
["Upload a PDF with tables.","Click Extract Tables.","Wait for detection.","Open tables.xlsx and review."],
[("Do scanned tables work?","No. Run OCR PDF first, though accuracy may vary."),("Why are some tables missed?","Tables without clear lines or spacing can be hard to detect."),("Is every page checked?","Yes.")])
add("translate-pdf","Translate PDF reads the text of your document and translates it into Urdu, English, Arabic, Hindi, French or Spanish using AI. The first 40,000 characters are translated.",
["Upload your PDF.","Choose the target language.","Click Translate PDF.","Download translation.txt and proofread it."],
[("How accurate is it?","Good for understanding, but review important documents with a human translator."),("Does it keep the layout?","No, it returns translated text."),("Is my text sent elsewhere?","The text is sent to the AI service only to produce the translation.")])
add("rotate-pdf-pages","Rotate PDF Pages turns only specific pages, such as one sideways scan in the middle of a document, leaving the others untouched.",
["Upload your PDF.","Choose the angle.","Enter the pages, for example 2,4-5.","Click Rotate and download the file."],
[("How is this different from Rotate PDF?","Here you target particular pages; the other tool rotates all by default."),("Can I rotate the same page twice?","Run the tool again on the result."),("Is quality affected?","No.")])
add("chat-with-pdf","Chat with PDF lets you ask a question about your document and get an answer based only on its content, powered by AI.",
["Upload your PDF.","Type your question.","Click Chat with PDF.","Download answer.txt."],
[("Does it make things up?","It is told to answer only from the document and say when the answer is missing, but always verify important answers."),("How long can the PDF be?","The first 40,000 characters are used."),("Can I ask follow-ups?","Ask one question at a time in this version.")])
add("summarize-pdf","Summarize PDF produces a short, medium or long summary of your document using AI, saving time on long reports and papers.",
["Upload your PDF.","Choose the summary length.","Click Summarize PDF.","Download summary.txt."],
[("Is the summary reliable?","It is a helpful overview, but check the source for important details."),("Which language is used?","The summary follows the document's language."),("Is there a length limit?","The first 40,000 characters are summarized.")])
