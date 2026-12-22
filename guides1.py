G = []
def A(slug, title, desc, tools, body): G.append(dict(slug=slug, title=title, desc=desc, tools=tools, body=body, date="2026-12-22"))

A("how-to-extract-urdu-text-from-pdf","How to Extract Urdu Text from a PDF (Copy, Paste and OCR Methods)",
"Learn why Urdu text breaks when you copy it from a PDF, and how to extract clean Urdu text from both normal and scanned PDFs.",
["pdf-to-text","pdf-to-inpage","ocr-pdf"],"""
<p>Anyone who has tried to copy Urdu from a PDF knows the frustration. You select a paragraph, paste it into Word or a messaging app, and the letters appear separated, reversed or replaced by strange symbols. Sometimes nothing can be selected at all. This guide explains why that happens and shows practical ways to get clean, editable Urdu text out of a PDF, whether the file was created on a computer or scanned from paper.</p>

<h2>Why Urdu text breaks when copied from a PDF</h2>
<p>A PDF is designed to look the same everywhere, not to be easily edited. Inside the file, text is stored as positioned glyphs, the individual drawn shapes of letters. For English this usually causes no trouble because each glyph maps neatly to one character. Urdu is harder for three reasons.</p>
<p>First, Urdu is written right to left and its letters change shape depending on where they sit in a word: initial, medial, final or isolated. Some PDF creators store those shaped forms directly as separate characters (the Arabic presentation forms) instead of storing the underlying letters. When you copy that text, you get the shaped forms, which look fine in the PDF but behave badly elsewhere.</p>
<p>Second, many older Urdu documents were produced with software that used its own font encoding. The PDF then contains codes that only make sense with that specific font. Copying them gives meaningless characters, because the file never recorded which real Unicode letter each glyph represents.</p>
<p>Third, a PDF made from a scan or photograph contains no text at all, only a picture of a page. There is nothing to copy until the picture is read by optical character recognition (OCR).</p>

<h2>Step 1: Find out which kind of PDF you have</h2>
<p>Open the file and try to select a single word with your cursor. If the word highlights, the PDF has a text layer. If you can only drag a box over the whole page, or nothing highlights, it is an image-only scan. Next, copy a short Urdu line and paste it into a plain text editor. If the pasted letters look correct and connected, the text layer is healthy. If they look broken, reversed or full of symbols, the text layer is unreliable and OCR will usually give a better result than copying.</p>

<h2>Step 2: Extract text from a normal PDF</h2>
<p>If your PDF has a healthy text layer, the quickest route is a text extraction tool. With the <a href="/pdf-to-text">PDF to Text</a> tool on MyPDFVilla you upload the file, keep the default Automatic mode and download a UTF-8 text file. UTF-8 is the standard encoding that stores Urdu correctly, so the file opens properly in Notepad, Word, Google Docs and most editors.</p>
<p>Our extraction also normalises the shaped letter forms that some PDFs store, converting them back to the regular Urdu letters so that spelling and searching work. If the extracted text still looks wrong, the tool can fall back to OCR automatically when it detects obvious corruption, and you can also force OCR yourself.</p>

<h2>Step 3: Use OCR for scanned or garbled PDFs</h2>
<p>OCR works by looking at the page image and recognising letter shapes. For Urdu this is demanding, because the script is cursive and uses dots and diacritics that are easy to confuse. Modern OCR engines handle it reasonably well when the scan is clear. On the PDF to Text and <a href="/pdf-to-inpage">PDF to InPage</a> pages, choose "Force OCR" when you know the PDF is a scan or when the normal extraction produced garbage. Both Urdu and English are recognised together, which is useful for documents that mix the two languages.</p>
<p>If you would rather keep the PDF itself and just make it searchable, use <a href="/ocr-pdf">OCR PDF</a>. It adds an invisible text layer on top of the original page image, so the document looks unchanged but you can search and copy from it.</p>

<h2>How to get better OCR results</h2>
<ul>
<li><b>Scan at 300 DPI.</b> Lower resolutions blur dots and small marks. Very high resolutions make files huge without much extra accuracy.</li>
<li><b>Keep the page straight.</b> Tilted photos confuse line detection. Place the page flat and photograph from directly above.</li>
<li><b>Use even lighting.</b> Shadows across the page create dark areas that OCR may read as marks or miss entirely.</li>
<li><b>Avoid heavy compression.</b> Very small, over-compressed JPG scans lose fine detail that Urdu needs.</li>
<li><b>Prefer clean fonts.</b> Printed Naskh and Nastaliq books usually read better than handwriting or decorative calligraphy.</li>
</ul>

<h2>Always proofread the result</h2>
<p>No OCR system is perfect, especially for Urdu. Expect occasional wrong dots, missing diacritics or merged words. After extraction, read through the text once against the original, focusing on names, numbers and dates, where a single wrong dot changes the meaning. For important documents such as legal papers, certificates or contracts, proofreading is not optional.</p>

<h2>Common problems and quick fixes</h2>
<p><b>The text appears left to right.</b> Your editor may not know the paragraph direction. In Word, place the cursor in the paragraph and press Ctrl + Right Shift to switch to right to left. In many editors there is a text direction button on the toolbar.</p>
<p><b>Letters look disconnected.</b> This often means your font does not support proper Urdu shaping. Switch to a Urdu-capable font such as Noto Nastaliq Urdu, Jameel Noori Nastaleeq or a standard Naskh font.</p>
<p><b>English words are scrambled inside Urdu lines.</b> Mixed-direction text sometimes needs manual correction after extraction. Check each English phrase and fix its position.</p>
<p><b>The PDF is password protected.</b> Unlock it first with the <a href="/unlock-pdf">Unlock PDF</a> tool if you know the password, then run extraction.</p>

<h2>Privacy when extracting text</h2>
<p>Documents that contain Urdu text are often personal, such as letters, forms or identity papers. On MyPDFVilla, uploaded files are processed in a private temporary folder under random names and deleted automatically within 30 minutes. Even so, avoid uploading highly sensitive documents on any online service unless you are comfortable with it, and delete downloaded results you no longer need.</p>

<h2>Summary</h2>
<p>Urdu text breaks in PDFs because of right-to-left shaping, font encodings and image-only scans. Check whether your PDF has a text layer, extract it with a Unicode-aware tool, and fall back to OCR when the text is garbled or missing. Then proofread carefully. With these steps you can turn almost any Urdu PDF into text you can edit, search and reuse.</p>
""")

A("convert-pdf-to-inpage-guide","PDF to InPage: A Practical Guide to Moving Urdu Text into InPage",
"A clear, honest guide to converting Urdu PDF content for use in InPage, including what is and is not possible.",
["pdf-to-inpage","pdf-to-text","ocr-pdf"],"""
<p>InPage has been the standard desktop publishing tool for Urdu printing in Pakistan for decades. Newspapers, book publishers, printing presses and office workers use it daily. A very common request is: "I have a PDF in Urdu; how do I get it into InPage?" The honest answer is that there is no magic button that turns a PDF into an editable native InPage file. But there is a practical workflow that gets you most of the way there, and this guide explains it step by step.</p>

<h2>What InPage files are, and why direct conversion is hard</h2>
<p>InPage saves documents in its own proprietary format with the .inp extension. The structure of that format is not publicly documented. A PDF, on the other hand, is a page description format: it records where each shape goes on the page, not the logical structure of paragraphs and styles. Converting between the two perfectly would require reverse engineering both. For that reason, any website that promises a perfect, one-click "PDF to .inp" conversion should be treated with caution. MyPDFVilla does not claim to create native .inp files. Instead, it extracts the text so that you can place it into InPage yourself.</p>

<h2>The workflow that actually works</h2>
<p>The reliable approach has three stages: extract the Urdu text from the PDF, clean it, and bring it into InPage using copy and paste or text import.</p>
<ol>
<li><b>Extract.</b> Upload your PDF to the <a href="/pdf-to-inpage">PDF to InPage</a> tool. It reads the Urdu and English text and produces two files: a UTF-8 text file and an RTF file with right-to-left paragraphs.</li>
<li><b>Check.</b> Open the text file and compare it with the original PDF. Fix obvious errors, especially if the PDF was a scan and OCR was used.</li>
<li><b>Import.</b> Open InPage, create or open your document, and paste the text into a text frame. Then apply your preferred Nastaliq font and paragraph settings.</li>
</ol>

<h2>Which file should you use: TXT or RTF?</h2>
<p>The UTF-8 TXT file is the safest choice. It contains only characters, no formatting, so there is little to go wrong. The RTF file keeps paragraph direction and is useful if you want to open the text in Word first and tidy it up. Both are generated from the same extracted text, so use whichever fits your workflow.</p>
<p>A practical note about versions: how well InPage accepts pasted Unicode text depends on the version you use. Newer releases handle Unicode Urdu well; older versions may behave differently with pasted text, so try a short paragraph first. If a paragraph pastes incorrectly, paste it through a plain text editor such as Notepad first, which strips hidden formatting that can interfere.</p>

<h2>Handling scanned PDFs</h2>
<p>Many Urdu documents circulate as scans of printed pages. These contain no text, so extraction alone returns nothing. The PDF to InPage tool uses OCR when it finds no readable text, and you can select "Force OCR" if a PDF has text that looks garbled. OCR for Urdu is good but never perfect. Plan to proofread everything, particularly names, numbers and quotations. A few minutes of careful reading is far cheaper than reprinting a book with a wrong dot in a name.</p>

<h2>Preserving paragraphs and structure</h2>
<p>PDFs break lines at the end of every printed line. If text were copied as is, every line would become its own paragraph. The extraction joins lines that belong together and keeps blank-line separations as paragraph breaks. This is a best-effort process. Headings, poetry, tables and multi-column pages may need manual adjustment, because the PDF does not record which lines form a poem couplet or which column comes first.</p>
<p>For poetry and couplets in particular, check line breaks after extraction and restore them by hand where necessary. For tables, consider the <a href="/extract-tables-from-pdf">Extract Tables from PDF</a> tool and copy the cells from the resulting spreadsheet.</p>

<h2>Fonts and Nastaliq styling</h2>
<p>A PDF does not give you the original font as an editable resource, and extraction returns only characters. The look of Urdu in InPage comes from the font you select there. Choose a Nastaliq font such as Jameel Noori Nastaleeq or another font you have licensed, set the size and line spacing, and apply styles. This is also an opportunity to reflow the text to your new page size instead of trying to imitate the old layout.</p>

<h2>A realistic expectation checklist</h2>
<ul>
<li>You will get the text, not the layout. Page design must be rebuilt in InPage.</li>
<li>Images in the PDF are not included in the text files. Use <a href="/extract-images-from-pdf">Extract Images from PDF</a> to save them separately.</li>
<li>Scanned documents rely on OCR, so proofreading is essential.</li>
<li>Very decorative calligraphy and handwriting may not be recognised well.</li>
<li>Mixed Urdu and English lines can need small direction fixes.</li>
</ul>

<h2>Tips for faster work on long documents</h2>
<p>If you are converting a long book, split it first with the <a href="/split-pdf">Split PDF</a> tool into chapters. Processing smaller files is quicker, easier to proofread and lets you work chapter by chapter in InPage. Keep a consistent naming scheme such as chapter-01, chapter-02 and so on so the pieces stay in order.</p>
<p>Also consider the quality of the source. A clean, high-resolution scan gives far better results than a blurry photograph taken at an angle. If you have access to the original file from the publisher or typesetter, always prefer it to a PDF scan.</p>

<h2>Privacy and safety</h2>
<p>Uploaded files are held only temporarily and are deleted automatically within 30 minutes. They are not shared publicly. Still, if a document is confidential, such as an unpublished manuscript, think carefully before uploading it to any online service and keep your own backups.</p>

<h2>Summary</h2>
<p>There is no honest way to convert a PDF into a perfect native InPage file in one click. The dependable method is to extract the Urdu text, proofread it and place it into InPage, then rebuild the layout with proper fonts. With clean sources and a careful check, this method saves hours of retyping and gives you a solid starting point for your publication.</p>
""")

A("how-to-reduce-pdf-file-size","How to Reduce PDF File Size Without Ruining Quality",
"Why PDFs become large, which compression settings to use, and simple tricks to shrink a PDF for email and online forms.",
["compress-pdf","pdf-to-jpg","remove-metadata"],"""
<p>A PDF that is too big for an email attachment or a job-portal upload is one of the most common document headaches. Many portals accept only 2 MB or 5 MB, while a scanned document easily reaches 20 MB or more. The good news is that you can usually shrink a PDF dramatically while keeping it perfectly readable. This guide explains what makes PDFs large and how to reduce their size sensibly.</p>

<h2>Why PDF files get so large</h2>
<p>Understanding the cause helps you choose the right fix. Most heavy PDFs fall into one of these groups.</p>
<p><b>Scanned pages.</b> A scan is a photograph of each page. A 300 DPI colour scan of an A4 page can be a couple of megabytes by itself, so a 20-page document becomes huge quickly.</p>
<p><b>High-resolution photos.</b> Reports and brochures often contain images far larger than needed for screen viewing. A photo with 4000 pixels across, shown at the width of a thumbnail, still carries all its data.</p>
<p><b>Embedded fonts and leftovers.</b> Documents edited many times can carry unused objects, duplicate resources and old revisions inside the file.</p>
<p><b>Plain text.</b> By contrast, text-only PDFs are usually small. If your text-only file is large, something else is hiding in it.</p>

<h2>What compression actually does</h2>
<p>PDF compression works in two main ways. The first is lossless clean-up: removing unused data, merging duplicate resources and packing the file structure more efficiently. This does not change how the document looks at all. The second is lossy image compression: lowering the resolution and quality of images. This gives the big savings, but it does reduce image detail, so it has to be balanced.</p>

<h2>Choosing a compression level</h2>
<p>The <a href="/compress-pdf">Compress PDF</a> tool offers three levels so you can control that balance.</p>
<ul>
<li><b>Low:</b> lossless clean-up only. Use this for documents where every pixel matters, such as artwork. Savings are modest.</li>
<li><b>Medium:</b> reduces large images to a screen-friendly resolution with good quality. This is the best starting point for most documents.</li>
<li><b>High:</b> stronger reduction with visibly lower image quality. Use it when file size is the priority, for instance when a portal enforces a strict limit.</li>
</ul>
<p>A good habit is to start with Medium, check the result and size, and only move to High if you still need a smaller file.</p>

<h2>Step-by-step: shrinking a PDF</h2>
<ol>
<li>Open the Compress PDF page and upload your file.</li>
<li>Select Medium compression.</li>
<li>Click Compress PDF and download the result.</li>
<li>Compare the new size. Open the file and zoom in on photos and stamps to confirm they are still readable.</li>
<li>If the file is still too big, run it again at High, or use the tips below.</li>
</ol>

<h2>Extra tricks when compression is not enough</h2>
<p><b>Split the document.</b> If a portal limits each file but allows several, divide the PDF into parts using <a href="/split-pdf">Split PDF</a> and upload them separately.</p>
<p><b>Remove pages you do not need.</b> Blank pages, covers and duplicates add up. The <a href="/delete-pdf-pages">Delete PDF Pages</a> tool removes them quickly.</p>
<p><b>Re-scan at a lower resolution.</b> If you control the scanning, 150 to 200 DPI in grayscale is often enough for plain text documents, and files will be much smaller than colour 300 DPI scans. For documents that you also want to search, run OCR afterwards.</p>
<p><b>Convert colour to grayscale.</b> For black and white documents, the <a href="/grayscale-pdf">Grayscale PDF</a> tool can reduce size when pages are colour scans, though note it turns pages into images, so text is not selectable afterwards.</p>
<p><b>Strip hidden data.</b> <a href="/remove-metadata">Remove Metadata</a> clears document information and, while this alone rarely saves much space, it is a good privacy step before sharing.</p>

<h2>Common mistakes to avoid</h2>
<ul>
<li><b>Compressing again and again.</b> Repeated lossy compression degrades images each time. Always compress from the original if you can.</li>
<li><b>Using High on a document with fine print.</b> Small text in scanned pages can become hard to read. Check before sending.</li>
<li><b>Expecting miracles from text PDFs.</b> If a PDF is mostly text, there is little to remove, and a small result is normal.</li>
<li><b>Deleting the original.</b> Keep the full-quality copy somewhere safe.</li>
</ul>

<h2>Real-world examples</h2>
<p>Imagine a 12 MB admission form containing six phone photos of certificates. Medium compression typically reduces the embedded photos to a sensible size, often bringing the file to a fraction of the original. A 40-page scanned book chapter may drop dramatically when compressed at Medium, because every page is an image. A report exported from Word with only text and one logo, however, may barely change, because it was already efficient.</p>
<p>The exact outcome depends on the content, so there is no single guaranteed percentage. The best approach is to try it and look at the result.</p>

<h2>Before you send</h2>
<p>Open the final file and scroll through every page. Check that signatures, stamps, small text and numbers are readable. Confirm that the page count is right. If you are submitting to an official portal, also make sure the file name and format meet their rules.</p>

<h2>Summary</h2>
<p>PDF files become large mostly because of images and scans. Use lossless clean-up when quality is critical, Medium compression for general use and High when size limits are strict. Combine compression with splitting, page removal and grayscale conversion when needed, always keep the original, and check the result before you upload it.</p>
""")
