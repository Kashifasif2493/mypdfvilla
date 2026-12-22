from guides2 import G, A

A("word-to-pdf-without-losing-formatting","Word to PDF: How to Convert Documents Without Losing Formatting",
"Tips for converting DOC and DOCX files to PDF so fonts, tables, images and Urdu text look right on every device.",
["word-to-pdf","compress-pdf","protect-pdf"],"""
<p>Sending a Word file means trusting the recipient's computer to display it correctly. Fonts may be missing, tables may shift and page breaks may land in new places. A PDF avoids these problems by fixing the layout. Converting Word to PDF is simple, but a few preparation steps make the difference between a clean result and a document that looks slightly off. This guide covers how to convert and what to check first.</p>

<h2>Why PDF is better for sharing</h2>
<p>Word documents are editable and depend on the software and fonts of whoever opens them. A PDF stores the finished page. Your margins, images, headers and page numbers stay where you placed them. For CVs, assignments, invoices, certificates and official letters, this consistency matters. A PDF also discourages accidental editing, and it is accepted by almost every portal and printer.</p>

<h2>Step-by-step conversion</h2>
<ol>
<li>Save your finished document as .doc or .docx.</li>
<li>Open <a href="/word-to-pdf">Word to PDF</a> and upload the file.</li>
<li>Click Word to PDF and wait while the document is converted by LibreOffice, a well-established open-source office engine.</li>
<li>Download the PDF and scroll through every page.</li>
</ol>
<p>The same approach works for spreadsheets and slides with <a href="/excel-to-pdf">Excel to PDF</a> and <a href="/powerpoint-to-pdf">PowerPoint to PDF</a>.</p>

<h2>Prepare your document first</h2>
<p><b>Use common fonts.</b> If your document uses a font that is not installed on the conversion server, a similar font is substituted, which can change line breaks and page count. Standard fonts such as Arial, Times New Roman and widely available open-source fonts convert more predictably than rare or custom ones. For Urdu, using a widely supported font helps.</p>
<p><b>Accept changes and remove comments.</b> Tracked changes and review comments can appear in the output. Finalise your edits first so the PDF shows the clean version.</p>
<p><b>Check page breaks.</b> Look at where tables and headings land. Insert deliberate page breaks where needed rather than relying on automatic ones.</p>
<p><b>Compress oversized images.</b> Very large pictures inflate the PDF. Reducing them in Word first or compressing the PDF afterwards keeps the file small.</p>

<h2>What to check after converting</h2>
<ul>
<li><b>Fonts and spacing.</b> Compare the first and last pages with the original, since small differences compound over a long document.</li>
<li><b>Tables.</b> Confirm that columns, borders and alignment look the same.</li>
<li><b>Images.</b> Make sure pictures are present, sharp and positioned correctly.</li>
<li><b>Headers, footers and page numbers.</b> Check that they appear on each page as expected.</li>
<li><b>Links.</b> Click a few hyperlinks to confirm they still work.</li>
<li><b>Page count.</b> A noticeable change often signals a font substitution.</li>
</ul>

<h2>Converting Urdu and right-to-left documents</h2>
<p>Documents written in Urdu require extra care. Right-to-left paragraphs, mixed English and Urdu lines, and Nastaliq fonts can behave differently across systems. Choose a font family that is widely available and keep paragraph direction explicitly set in Word. After conversion, inspect lines that mix English words and Urdu text, since direction can be affected. If the exact typography is critical, such as for printing, test a sample page first and compare it with your original.</p>

<h2>Reduce size and add protection</h2>
<p>When a converted PDF is too large for email or a portal, run <a href="/compress-pdf">Compress PDF</a>. If the content is private, add a password with <a href="/protect-pdf">Protect PDF</a>. For multi-part submissions, combine documents using <a href="/merge-pdf">Merge PDF</a>.</p>

<h2>Common problems and fixes</h2>
<p><b>The layout changed slightly.</b> This almost always comes from font differences. Switch to a more common font in the original and convert again.</p>
<p><b>The conversion failed.</b> The file may be corrupt, protected or extremely complex. Open it in Word, save a fresh copy and try again.</p>
<p><b>Missing images.</b> Linked images that are stored outside the document do not travel with it. Embed pictures directly instead of linking them.</p>
<p><b>Macros and fields.</b> Features such as macros do not carry into a PDF. Dynamic fields appear as their current values.</p>

<h2>PDF compared with other formats</h2>
<p>Choose PDF when the layout must stay fixed, for example a final CV. Keep Word format when the recipient must edit the content. If you later need to go back from PDF to an editable form, the <a href="/pdf-to-word">PDF to Word</a> tool can help, although complex layouts may need manual clean-up. It is always better to keep your original Word file than to rely on converting back.</p>

<h2>Privacy and file handling</h2>
<p>Uploaded files are processed in a private temporary location and deleted automatically within 30 minutes. For documents containing sensitive personal or business information, consider whether an online service is appropriate, and keep your own backups.</p>

<h2>A quick checklist before you click convert</h2>
<ul>
<li>Spell-check the document and read it once more on screen.</li>
<li>Update the table of contents and page numbers so they match the final layout.</li>
<li>Confirm that margins suit printing if the PDF will be printed.</li>
<li>Remove draft watermarks, hidden text and personal comments you do not want to share.</li>
<li>Name the file clearly, for example Name-CV-2026.pdf, so recipients can find it later.</li>
</ul>
<p>Taking two minutes for this list prevents the common situation where a mistake is noticed only after the PDF has been emailed to dozens of people. Because a PDF is meant to be final, it is far easier to fix the source file first and convert once than to correct and resend afterwards.</p>

<h2>Summary</h2>
<p>Converting Word to PDF locks the layout for reliable sharing. Prepare the document with common fonts and clean edits, convert it, then check fonts, tables, images and page count. Add compression or a password if needed, and keep the original Word file for future edits.</p>
""")

A("how-to-remove-hidden-data-and-redact-pdf","How to Remove Metadata and Redact Sensitive Information from a PDF",
"Learn what hidden data PDFs carry, how true redaction differs from covering text with a box, and how to clean a file before sharing.",
["remove-metadata","redact-pdf","remove-annotations"],"""
<p>Before you publish a PDF or send it to someone outside your organisation, it is worth asking: what is inside this file that I cannot see? PDFs can carry hidden details such as author names, editing software, comments and even text that appears blacked out but can still be copied. This guide explains the common leaks and shows how to clean a document properly.</p>

<h2>What hidden data can a PDF contain?</h2>
<p><b>Metadata.</b> Document properties often include the title, author, subject, keywords, creator application and creation and modification dates. If the file was exported from Word, the author name may be your full name or your employer's name.</p>
<p><b>XMP data.</b> This is an additional block of descriptive information that many programs write into PDFs.</p>
<p><b>Annotations.</b> Comments, highlights, sticky notes and drawings added during review can remain in the file.</p>
<p><b>Hidden or covered text.</b> If someone places a black rectangle over text without actually removing it, the original text still exists underneath and can be copied or searched.</p>
<p><b>Form data.</b> Filled form fields may keep values that you assumed were removed.</p>

<h2>Why it matters</h2>
<p>Well-known cases exist in which organisations released documents with supposedly hidden text that readers could easily recover by copying it. Metadata can reveal who wrote a document, how many revisions it went through or what software was used. For individuals, it can expose a real name when you wanted to remain anonymous. For businesses, it can leak internal comments to clients.</p>

<h2>Removing metadata</h2>
<ol>
<li>Open <a href="/remove-metadata">Remove Metadata</a>.</li>
<li>Upload your PDF.</li>
<li>Click Remove Metadata and download clean.pdf.</li>
</ol>
<p>This clears the standard document information fields and XMP data. The visible content stays the same. Note that names which appear in the document body itself, such as in a signature line or footer, are visible content and are not removed by this tool.</p>

<h2>Removing comments and markup</h2>
<p>If the file was reviewed by others, use <a href="/remove-annotations">Remove Annotations</a> to delete comments, highlights and sticky notes before you share it. Read through any important comments first, because removal deletes all of them and cannot be undone on the new file (your original remains unchanged).</p>

<h2>Real redaction versus covering with a box</h2>
<p>This is the most important distinction. Drawing a black rectangle over text is only a visual change. The underlying text remains. True redaction removes the matching text from the page and replaces it with a solid block, so nothing can be copied or searched afterwards.</p>
<p>With <a href="/redact-pdf">Redact PDF</a>, you enter the words or phrases to remove, separated by commas, for example a name, phone number or ID number. The tool finds every occurrence in the selectable text, removes it and fills the area with black. Always scroll through the finished file to confirm that every instance is gone.</p>

<h2>Limits you should know</h2>
<ul>
<li><b>Text must be selectable.</b> Redaction searches the text layer. For scanned PDFs, run <a href="/ocr-pdf">OCR PDF</a> first so that the words can be found, then redact.</li>
<li><b>Matching uses the text you type.</b> Variants such as different spellings, abbreviations or spacing need separate entries.</li>
<li><b>Images are not scanned.</b> Text that appears inside a picture, like a screenshot of an ID card, is not found by text search. Remove or replace such images separately.</li>
<li><b>It cannot be reversed.</b> Redaction is permanent in the new file, so keep your original safe.</li>
</ul>

<h2>A safe workflow before sharing a document</h2>
<ol>
<li>Make a copy of the original and work on the copy.</li>
<li>Delete pages that are not needed using <a href="/delete-pdf-pages">Delete PDF Pages</a>.</li>
<li>Redact private words and numbers.</li>
<li>Remove annotations.</li>
<li>Remove metadata.</li>
<li>Open the final file, search for the sensitive words to confirm they are gone, and try copying a redacted area.</li>
<li>Optionally flatten the file with <a href="/flatten-pdf">Flatten PDF</a> so form fields and markup become fixed content, and protect it with a password using <a href="/protect-pdf">Protect PDF</a>.</li>
</ol>

<h2>Who benefits from this</h2>
<p>Job seekers sharing a CV publicly may want to remove a phone number. Students posting samples might hide names. Small businesses sending contracts or quotes to many clients should strip internal comments. Journalists and researchers handling sensitive documents have even stronger reasons to be careful. In every case, a few minutes of cleaning reduces the risk of accidental disclosure.</p>

<h2>Privacy of the tools themselves</h2>
<p>It would be ironic to expose a sensitive document while trying to protect it. On MyPDFVilla, files are processed in a private temporary folder under random names and deleted automatically within 30 minutes. If your document is extremely sensitive, you may prefer offline software. Choose the approach that matches your risk level.</p>

<h2>Summary</h2>
<p>PDFs can reveal more than you see: metadata, comments and text hidden under boxes. Remove metadata and annotations, use true redaction for private text, verify the result by searching and copying, and keep the original safe. These steps turn a risky document into one that is safe to share.</p>
""")

A("how-to-convert-photos-to-pdf-on-mobile","How to Convert Photos to PDF on Your Phone: Scan Documents Properly",
"Step-by-step tips for photographing documents, turning images into a single PDF, and making the result clear, small and searchable.",
["jpg-to-pdf","scan-to-pdf","ocr-pdf"],"""
<p>Most of us now carry the only scanner we need in our pocket. Phone cameras take sharp pictures, and many forms, applications and offices accept scanned documents by email or upload. The challenge is turning a handful of photos into one neat PDF that is readable, a sensible size and accepted by the receiving site. This guide explains how to photograph documents well and convert them to PDF using only your phone and a browser.</p>

<h2>Step 1: Take good photos</h2>
<p>The quality of the PDF depends on the quality of your pictures. A few habits make a big difference.</p>
<ul>
<li><b>Use a flat surface and a plain background.</b> A dark table behind a white page helps edges stand out.</li>
<li><b>Light the page evenly.</b> Natural daylight from a window is ideal. Avoid shining the flash straight onto glossy paper, which causes glare.</li>
<li><b>Avoid shadows.</b> Do not let your hand or phone cast a shadow across the text.</li>
<li><b>Shoot from directly above.</b> Holding the phone parallel to the page prevents the trapezoid distortion that happens when you shoot at an angle.</li>
<li><b>Fill the frame.</b> Get close enough that the page fills most of the picture, but keep all four edges visible.</li>
<li><b>Tap to focus.</b> Make sure the text is sharp before you capture.</li>
<li><b>Use the right orientation.</b> Photograph portrait pages in portrait mode so you do not need to rotate later.</li>
</ul>

<h2>Step 2: Convert the photos to PDF</h2>
<ol>
<li>Open <a href="/jpg-to-pdf">JPG to PDF</a> or <a href="/scan-to-pdf">Scan to PDF</a> in your phone's browser.</li>
<li>Tap Browse Files. On most phones you can choose existing photos or take new ones with the camera.</li>
<li>Select all pages. They will be placed in the order shown in the list, one image per page.</li>
<li>Tap the button to create the PDF and download images.pdf.</li>
</ol>
<p>JPG, JPEG and PNG images are supported. Select pages in order, first page first, because the PDF follows the upload order.</p>

<h2>Step 3: Check the result</h2>
<p>Open the PDF and zoom in on each page. Check that text is crisp, edges are not cut off and pages are in the correct order. If a page is sideways, fix it with <a href="/rotate-pdf-pages">Rotate PDF Pages</a>. If a page is missing, add it using <a href="/add-images-to-pdf">Add Images to PDF</a>, or merge two PDFs with <a href="/merge-pdf">Merge PDF</a>.</p>

<h2>Step 4: Reduce the file size</h2>
<p>Modern phone photos are large, often several megabytes each. A ten-page scan can easily reach 30 MB or more, which many portals reject. Run <a href="/compress-pdf">Compress PDF</a> at Medium level, then check readability. If you need an even smaller file, try High, and consider re-photographing pages at a lower camera resolution.</p>

<h2>Step 5: Make it searchable</h2>
<p>A PDF built from photos is just images. If you want to search it or copy text, apply <a href="/ocr-pdf">OCR PDF</a>. It adds a hidden text layer without changing how the pages look. This is helpful for personal records, study notes and any archive you will search later.</p>

<h2>Documents that need special care</h2>
<p><b>ID cards and certificates.</b> Place them on a dark, plain surface and keep them straight. Many portals want both sides on one page, so you may combine two photos using editing software before converting, or upload them as two pages if allowed.</p>
<p><b>Book pages.</b> Curved pages distort text. Press the book flat or photograph one page at a time.</p>
<p><b>Whiteboards and receipts.</b> Reduce glare by changing your angle slightly and use even lighting. Receipts are often thin and curl, so smooth them flat.</p>

<h2>Common mistakes</h2>
<ul>
<li>Uploading photos in the wrong order and discovering it only after submission.</li>
<li>Sending a 40 MB file by email that bounces back.</li>
<li>Photos taken at an angle, making text slanted and hard to read.</li>
<li>Leaving the camera on a very low-quality setting, making small text unreadable.</li>
<li>Forgetting to check every page before sending.</li>
</ul>

<h2>Add a signature or stamp</h2>
<p>Many forms need your signature. Rather than printing, signing and scanning again, you can place a typed or image signature on the PDF with <a href="/sign-pdf">Sign PDF</a>. Note that this is a visual signature, and some official processes require a formally certified digital signature, so check the requirement before relying on it.</p>

<h2>Privacy tips</h2>
<p>Scanned documents often contain sensitive information. Files uploaded to MyPDFVilla are held temporarily in a private folder under random names and deleted automatically within 30 minutes. After you finish, delete the photos and PDFs you no longer need from your phone's gallery and downloads folder, as these often sync to cloud backups.</p>

<h2>Summary</h2>
<p>Good scans start with good photos: even light, straight angles and sharp focus. Convert the images in the right order, check each page, compress if the file is too large and apply OCR if you need searchable text. With these steps your phone can replace a flatbed scanner for most everyday paperwork.</p>
""")
