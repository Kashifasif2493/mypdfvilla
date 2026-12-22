from guides4 import G, A

A("how-to-rotate-reorder-and-delete-pdf-pages","How to Rotate, Reorder and Delete PDF Pages Quickly",
"Fix sideways scans, rearrange pages and remove unwanted ones with simple page-number inputs, including examples you can copy.",
["rotate-pdf","rotate-pdf-pages","organize-pdf","delete-pdf-pages"],"""
<p>Scanned and combined PDFs rarely come out perfect. One page is upside down, two pages are swapped, and a blank sheet sneaked in at the back. Fortunately these problems are easy to fix with page-level tools. This guide explains how to rotate, reorder and delete pages, with practical examples of the page-number formats each tool expects.</p>

<h2>Understanding page numbers</h2>
<p>All of these tools use the position of a page in the document, starting from 1. The first page is 1, the second page is 2 and so on, regardless of any printed numbers on the pages themselves. This matters when a document has a cover or roman-numeral front matter: the third page in the file might be labelled page 1 in print. Always use the position in the PDF viewer's page counter.</p>
<p>You can type single pages separated by commas, ranges with a dash, or a mixture. For example, <b>2,4-6,9</b> means pages 2, 4, 5, 6 and 9. If a range is outside the document you will see a clear error, such as a page number greater than the total.</p>

<h2>Rotating pages</h2>
<p>Scanners and phone cameras often capture pages sideways. Rotating does not change the content, it only changes how the page is displayed. Two tools handle this.</p>
<p><a href="/rotate-pdf">Rotate PDF</a> rotates all pages by default, and optionally only the pages you list. <a href="/rotate-pdf-pages">Rotate PDF Pages</a> is designed for the common case where only a few pages are wrong. Both let you choose 90 degrees clockwise, 180 degrees or 90 degrees counter-clockwise.</p>
<ol>
<li>Open the tool and upload the PDF.</li>
<li>Choose the angle. If a page looks as if its top is facing right, rotate it 90 degrees counter-clockwise. If it is upside down, choose 180.</li>
<li>Enter the pages to rotate, for example 3,7-8.</li>
<li>Download the result and check the pages.</li>
</ol>
<p>If you get the direction wrong, simply run the tool again on the new file. Rotating by 90 degrees clockwise three times equals one 90-degree counter-clockwise turn, so there is no harm in experimenting.</p>

<h2>Reordering pages</h2>
<p>Pages end up in the wrong order when scans are taken out of sequence or when documents are merged incorrectly. <a href="/organize-pdf">Organize PDF Pages</a> lets you type the exact new order. For a five-page document where page 3 should come first, enter <b>3,1,2,4,5</b>.</p>
<p>There are two important rules. First, pages you do not mention are left out, so include every page you want to keep. Second, you may repeat a page number if you want a page to appear twice, for example to reuse a signature page. The result is a new PDF in exactly the order you typed.</p>
<p>A helpful method for long documents is to write down the correct sequence on paper first, then type it once. It is much faster than moving pages one at a time and reduces mistakes.</p>

<h2>Deleting pages</h2>
<p>Blank pages, duplicate scans, cover sheets and pages with private information are common candidates for removal. <a href="/delete-pdf-pages">Delete PDF Pages</a> takes the pages to remove and keeps everything else in its original order. For example, <b>1,12-14</b> deletes the first page and the last three of a 14-page document.</p>
<p>The tool will not let you delete every page, since that would leave an empty file. If you find it easier to think about what to keep, use <a href="/extract-pdf-pages">Extract PDF Pages</a> instead and enter the pages you want. The two tools produce the same kind of result from opposite directions.</p>

<h2>Examples you can copy</h2>
<ul>
<li><b>Remove blank back pages from a double-sided scan:</b> delete even pages, for example 2,4,6,8.</li>
<li><b>Swap two pages:</b> in a 6-page file where pages 3 and 4 are reversed, organise with 1,2,4,3,5,6.</li>
<li><b>Move the last page to the front:</b> in a 4-page file, use 4,1,2,3.</li>
<li><b>Rotate only landscape scans:</b> rotate 5-7 by 90 degrees clockwise.</li>
<li><b>Keep only the signature page:</b> extract the last page number.</li>
</ul>

<h2>Verify before you send</h2>
<p>After any page change, scroll through the entire file once. Confirm the page count, order, orientation and that nothing important was removed. For documents with printed page numbers, check that they run in sequence. If you applied automatic numbering, do it again with <a href="/add-page-numbers">Add Page Numbers</a> after all edits are finished.</p>

<h2>Combine with other tools</h2>
<p>Page operations work well alongside other steps. Merge several scans with <a href="/merge-pdf">Merge PDF</a> before reordering, split a large file with <a href="/split-pdf">Split PDF</a> to work on sections, and compress the final version with <a href="/compress-pdf">Compress PDF</a> if the size is too large. If a PDF is protected, unlock it first, because page tools cannot open a document that requires a password.</p>

<h2>Common problems</h2>
<p><b>"Invalid page range."</b> Check for typing mistakes: use commas between pages, a dash for ranges, and avoid spaces or letters.</p>
<p><b>The wrong pages were removed.</b> Go back to your original file. Each tool creates a new file, so the original is unchanged. Retry with the correct numbers.</p>
<p><b>The order looks right but a page is missing.</b> When reordering, every page you want must be listed. Count your numbers to match the page total.</p>
<p><b>A page is still sideways after rotation.</b> Some scanned pages carry their own rotation. Try another angle or run the rotation again.</p>

<h2>Privacy</h2>
<p>Documents are processed in a private temporary folder and deleted automatically within 30 minutes. Removing a page from a PDF is a good way to avoid sharing information that does not need to leave your hands.</p>

<h2>Summary</h2>
<p>Page tools solve everyday scanning problems quickly. Use the position of each page in the file, rotate only what is wrong, give a full order list when rearranging and double-check the final document. With a minute of careful input you can turn a messy scan into a clean, correctly ordered PDF.</p>
""")

A("how-to-convert-excel-powerpoint-and-html-to-pdf","How to Convert Excel, PowerPoint and HTML Files to PDF",
"Learn how to turn spreadsheets, slide decks and saved web pages into clean PDFs, including print settings that prevent split columns.",
["excel-to-pdf","powerpoint-to-pdf","html-to-pdf"],"""
<p>PDF is the format people trust for sharing finished work, because it looks the same on every phone, computer and printer. Spreadsheets, presentations and web pages, however, are designed for screens and editing, and converting them without preparation can give surprising results: columns spilling onto extra pages, slides with missing fonts or web pages without their styling. This guide shows how to prepare each file type and convert it successfully.</p>

<h2>Excel to PDF</h2>
<p>Spreadsheets are not designed around pages, so the way they split into PDF pages depends on their print settings. The <a href="/excel-to-pdf">Excel to PDF</a> tool converts XLS and XLSX files using each sheet's own page setup, which means you control the result by preparing the workbook before uploading.</p>
<h3>Prepare the workbook</h3>
<ul>
<li><b>Set the print area.</b> Select the range you want, then define it as the print area so that stray cells are not included.</li>
<li><b>Choose orientation.</b> Wide tables usually fit better in landscape.</li>
<li><b>Fit to page width.</b> Use the scaling option that fits all columns on one page wide. This prevents a column or two from landing on an extra page.</li>
<li><b>Repeat header rows.</b> For long tables, set the top row to repeat on every page.</li>
<li><b>Hide what you do not need.</b> Hidden helper columns and unused sheets should be removed or hidden.</li>
</ul>
<p>Remember that the PDF shows calculated values, not formulas. If a recipient needs to check the formulas, share the Excel file instead. For a workbook with many sheets, every sheet is converted, so delete the ones you do not want to share. CSV files are plain text and are not accepted by this tool; open them in a spreadsheet program, save as XLSX and then convert.</p>

<h2>PowerPoint to PDF</h2>
<p>A PDF handout lets people read slides without PowerPoint and prevents layout changes from missing fonts. <a href="/powerpoint-to-pdf">PowerPoint to PDF</a> accepts PPT and PPTX files and turns each slide into one page.</p>
<h3>What to expect</h3>
<p>PDF is static, so animations and transitions are not carried over: you get the final state of each slide. Speaker notes are not included. Fonts that are not installed on the conversion system are replaced by similar ones, which can slightly change line breaks. To minimise this, use common fonts in your presentation or embed fonts where your presentation software allows.</p>
<h3>Tips for better handouts</h3>
<ul>
<li>Use high-resolution images, but avoid giant photos that inflate size.</li>
<li>Check text contrast; light text on photos may look different when static.</li>
<li>Delete hidden slides you do not want to share.</li>
<li>After conversion, compress with <a href="/compress-pdf">Compress PDF</a> if the file is large.</li>
</ul>

<h2>HTML to PDF</h2>
<p>Saving a web page or an invoice as PDF is useful for records and sharing. With <a href="/html-to-pdf">HTML to PDF</a> you upload a saved .html or .htm file and receive a PDF.</p>
<h3>Important limitations</h3>
<p>The converter works on the file you upload and does not browse the internet. External resources such as images, stylesheets and fonts hosted on other websites are not fetched, and JavaScript is not executed. For a good result, use a self-contained HTML file: styles written inside the file, images embedded or stored together with it, and no reliance on scripts to build the page. Pages that are generated dynamically by scripts may come out blank or incomplete.</p>
<p>If you are producing invoices or reports from your own code, write simple, print-friendly HTML with inline CSS, sensible fixed widths and clear page margins. Keep layouts simple; complex modern web layouts may not convert identically to how a browser displays them.</p>

<h2>Check the PDF after conversion</h2>
<ol>
<li>Open the file and scroll through every page.</li>
<li>Check that tables are complete and not cut.</li>
<li>Check the fonts, images and special characters.</li>
<li>Count the pages and compare with what you expected.</li>
<li>If something looks wrong, adjust the source file and convert again rather than trying to repair the PDF.</li>
</ol>

<h2>Combine, protect and share</h2>
<p>After converting several files, you can join them with <a href="/merge-pdf">Merge PDF</a> into one report pack, add page numbers with <a href="/add-page-numbers">Add Page Numbers</a>, and apply a password with <a href="/protect-pdf">Protect PDF</a> when the content is confidential. If you later need the data back as a spreadsheet, use <a href="/pdf-to-excel">PDF to Excel</a>, keeping in mind that table detection is not perfect.</p>

<h2>Troubleshooting</h2>
<p><b>Columns are split across pages.</b> Set the Excel print scaling to fit all columns on one page and use landscape orientation.</p>
<p><b>The conversion fails.</b> The file may be corrupt, protected with a password or extremely complex. Open it, save a fresh copy and try again.</p>
<p><b>Fonts look different.</b> Use widely available fonts in the source file.</p>
<p><b>HTML is missing images.</b> Embed images in the file instead of linking to them online.</p>

<h2>Privacy</h2>
<p>Business spreadsheets and presentations often include confidential data. Files uploaded to MyPDFVilla are held in a private temporary folder and deleted automatically within 30 minutes. If your file contains highly sensitive information, remove it before uploading.</p>

<h2>Summary</h2>
<p>Good PDF output starts with a prepared source: set print areas and scaling in Excel, use common fonts in PowerPoint and provide a self-contained HTML file. Convert, verify every page, and then combine, number, compress or protect the result as needed.</p>
""")

A("how-to-repair-compare-and-archive-pdf-files","How to Repair, Compare and Archive PDF Files (PDF/A)",
"Fix PDFs that will not open, see exactly what changed between two versions, and convert documents to PDF/A for long-term storage.",
["repair-pdf","compare-pdf","pdf-to-pdfa"],"""
<p>Beyond everyday editing, PDFs sometimes need maintenance. A file will not open after a failed download, two versions of a contract look similar but one may contain a quiet change, or an office requires documents in an archival format for long-term storage. This guide covers three tools for those situations: Repair PDF, Compare PDF and PDF to PDF/A.</p>

<h2>Repairing a damaged PDF</h2>
<p>PDF files can be damaged by interrupted downloads, faulty storage devices, incomplete email transfers or software crashes. Symptoms include error messages such as "the file is damaged and could not be repaired", blank pages, missing images or a viewer that crashes. A PDF consists of objects plus a table that tells viewers where each object is. If that table is broken or truncated, viewers cannot find the content even though much of it may still be present.</p>
<p>The <a href="/repair-pdf">Repair PDF</a> tool tries to open the file in a forgiving way, re-read whatever structure can be found and save a clean new copy. Upload the damaged file, click the button and download repaired.pdf. Then open it and check every page.</p>
<h3>What to expect</h3>
<p>Repair is best-effort. Minor damage, such as a broken index, is often fixed completely. Severe damage may result in lost pages or images, and some files cannot be recovered at all, in which case you will see a message. If the file is password protected, unlock it first, since repair cannot process encrypted content without the password. When possible, download or request the file again from the source, because a fresh copy is always better than a repaired one.</p>
<h3>Prevent damage</h3>
<ul>
<li>Wait until a download completes before opening the file.</li>
<li>Use "safely remove" for USB drives.</li>
<li>Keep backups of important documents.</li>
<li>Avoid renaming other file types to .pdf.</li>
</ul>

<h2>Comparing two PDFs</h2>
<p>When a contract, report or policy comes back with edits, it can be hard to spot what changed. Reading both versions side by side is slow and error-prone, and a single changed number or clause can matter greatly. <a href="/compare-pdf">Compare PDF</a> checks the text of two files and produces an HTML report that highlights differences.</p>
<ol>
<li>Upload exactly two PDFs. Upload the original first and the revised version second.</li>
<li>Click Compare PDF and download comparison.html.</li>
<li>Open it in any browser. Lines are shown side by side: added text is highlighted in green, removed text in red and changed text in yellow.</li>
</ol>
<p>The comparison works on text, so images, drawings and layout changes are not detected. Scanned documents have no text until you run <a href="/ocr-pdf">OCR PDF</a>, and OCR errors can create false differences, so interpret those results carefully. The tool is an aid for review, not a legal guarantee. For important contracts, read the highlighted sections and consider professional review.</p>
<h3>Getting a cleaner comparison</h3>
<ul>
<li>Compare files created the same way. A Word-exported PDF against a scanned copy will show many false differences.</li>
<li>Remove cover pages or add-ons first with <a href="/delete-pdf-pages">Delete PDF Pages</a> so that the page structure matches.</li>
<li>Keep file order consistent: original first, revision second.</li>
</ul>

<h2>What PDF/A is and why it matters</h2>
<p>PDF/A is a special version of PDF designed for long-term preservation. A normal PDF may rely on external fonts or features that might not be available in future decades. PDF/A requires that everything needed to display the document is contained inside the file, and it prohibits features that could stop working, such as certain encryption or external content. Libraries, courts, government offices and companies with retention policies often require it.</p>
<p>The <a href="/pdf-to-pdfa">PDF to PDF/A</a> tool converts a document to the PDF/A-2 profile using Ghostscript. Upload your PDF, click convert and download pdfa.pdf.</p>
<h3>Things to know</h3>
<ul>
<li>The result targets PDF/A-2 compatibility, but the site does not run an official validator. If you must prove compliance, check it with a dedicated validation tool.</li>
<li>Colours are converted to a consistent colour space, so they may look slightly different.</li>
<li>Encrypted files must be unlocked first with <a href="/unlock-pdf">Unlock PDF</a>.</li>
<li>Some unusual files with special fonts cannot be converted and will show an error.</li>
</ul>

<h2>A simple maintenance routine</h2>
<ol>
<li>Receive or download a file and open it to confirm it works. If not, try repair.</li>
<li>When a revision arrives, compare it with the earlier version.</li>
<li>Clean the final version: remove metadata with <a href="/remove-metadata">Remove Metadata</a> if appropriate.</li>
<li>Convert the approved final copy to PDF/A for archiving.</li>
<li>Store the archive copy and a backup in separate locations.</li>
</ol>

<h2>Privacy</h2>
<p>Contracts and records are often confidential. Files uploaded to MyPDFVilla are processed in a private temporary folder under random names and deleted automatically within 30 minutes. For highly sensitive documents, consider your own risk level before using any online service.</p>

<h2>Summary</h2>
<p>Repair rescues damaged files when it can, Compare shows text differences between versions so that changes do not slip by, and PDF/A prepares documents for long-term storage. Use them together as part of a simple routine, and remember their limits: repair is best-effort, comparison covers text only and PDF/A output is not officially validated.</p>
""")
