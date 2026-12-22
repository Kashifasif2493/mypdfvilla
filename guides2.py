from guides1 import G, A

A("make-scanned-pdf-searchable-ocr","How to Make a Scanned PDF Searchable with OCR",
"What OCR is, how it works on scanned documents, and a step-by-step way to turn image-only PDFs into searchable, copyable text.",
["ocr-pdf","pdf-to-text","jpg-to-pdf"],"""
<p>You scan a stack of papers, save them as a PDF and later try to search for a name, only to find that nothing is found. The reason is simple: a scanned PDF is just a set of pictures. To the computer, a page of text looks no different from a photograph of a mountain. Optical character recognition, usually called OCR, solves this by reading the pictures and adding real text. This guide explains how OCR works, when you need it and how to get good results.</p>

<h2>What OCR does</h2>
<p>OCR software analyses the image of a page, finds lines and words, and recognises the shape of each character. It then produces text that matches what it sees. In a searchable PDF, this recognised text is placed invisibly behind the page image. The page looks exactly the same, but you can now search for words, select and copy text, and let screen readers read the document aloud.</p>
<p>This is different from converting the file to Word. With OCR PDF, the original appearance stays intact, which is important for legal papers, certificates and anything that must look like the original.</p>

<h2>When you need OCR</h2>
<ul>
<li>You scanned paper documents using a scanner or phone app.</li>
<li>You cannot select any text in the PDF with your cursor.</li>
<li>Searching for a word you can clearly see returns no results.</li>
<li>You want to extract the text to edit it elsewhere.</li>
<li>You need to make documents more accessible for people using screen readers.</li>
</ul>
<p>If you can already select and copy text correctly, you do not need OCR, and running it again is unnecessary.</p>

<h2>Step-by-step: making a PDF searchable</h2>
<ol>
<li>Go to the <a href="/ocr-pdf">OCR PDF</a> tool.</li>
<li>Upload your scanned PDF. If you only have photos, first combine them using <a href="/jpg-to-pdf">JPG to PDF</a> in the correct order.</li>
<li>Choose the language. Urdu + English is available for documents that mix both, which is common in Pakistan. Choose English alone for English-only pages for better speed.</li>
<li>Click OCR PDF and wait. Longer documents take longer because each page is analysed.</li>
<li>Download the result, then open it and use the search function to test a few words.</li>
</ol>

<h2>Choosing the right language</h2>
<p>OCR engines read better when they know which language to expect. Selecting English for an English document avoids mistakes where the engine tries to interpret letters as Urdu shapes. For mixed documents, selecting both languages gives the engine the flexibility to switch, which is helpful but can slightly reduce accuracy compared to a single-language run. If your document is entirely Urdu, choose Urdu on its own.</p>

<h2>How to get accurate results</h2>
<p>Accuracy depends mostly on the quality of the scan, not on the tool. These habits make a visible difference.</p>
<p><b>Scan at around 300 DPI.</b> This resolution is a widely used sweet spot. Lower values lose detail; much higher values slow processing without adding much.</p>
<p><b>Use black text on a plain background.</b> Colored or patterned backgrounds, watermarks and stamps over text confuse recognition.</p>
<p><b>Keep pages straight and flat.</b> Curved book pages and tilted photos distort lines. If you photograph pages, press them flat and shoot straight from above.</p>
<p><b>Avoid shadows and glare.</b> Light your page evenly. Your own shadow across the paper is a frequent cause of missing words.</p>
<p><b>Check orientation.</b> Rotate sideways pages first using <a href="/rotate-pdf">Rotate PDF</a>, because recognition works best on upright text.</p>

<h2>What OCR cannot do well</h2>
<p>It is important to be realistic. OCR struggles with handwriting, very small or faded print, heavy decoration, tables with complex borders and low-quality fax copies. Urdu in Nastaliq is particularly challenging because letters join and stack, and dots matter greatly. Expect good but imperfect results, and plan to proofread if accuracy matters.</p>

<h2>Searchable PDF versus plain text</h2>
<p>If you want to keep the document looking like the original, choose a searchable PDF. If you want text you can edit, choose <a href="/pdf-to-text">PDF to Text</a>, which reads the pages with OCR when needed and returns a UTF-8 text file. For Urdu publishing work, <a href="/pdf-to-inpage">PDF to InPage</a> returns TXT and RTF files designed for that workflow.</p>

<h2>File size after OCR</h2>
<p>Adding a text layer slightly increases file size. If your scanned PDF is already large, compress it with <a href="/compress-pdf">Compress PDF</a>. Many people run compression first on huge scans and OCR afterwards, which also speeds up the OCR stage.</p>

<h2>Privacy considerations</h2>
<p>Scanned documents often contain personal details such as ID numbers, addresses and financial information. Files uploaded to MyPDFVilla are stored only temporarily under random names and are deleted automatically within 30 minutes. If a document includes data you would not want to share online, consider redacting it first with <a href="/redact-pdf">Redact PDF</a> (note that redaction needs searchable text, so OCR comes first), or avoid uploading it at all.</p>

<h2>Troubleshooting</h2>
<p><b>The OCR finished but search finds nothing.</b> The scan may be too blurry, or the language setting may be wrong. Try again with a cleaner scan or a different language option.</p>
<p><b>The processing takes long.</b> Large page counts and high resolutions take time. Split the file into parts and process them separately.</p>
<p><b>Words are misspelled.</b> Recognition errors are normal. Proofread important content, particularly numbers and names.</p>

<h2>Summary</h2>
<p>A scanned PDF is only an image until OCR adds a text layer. With a clear 300 DPI scan, the correct language and a quick proofread, you can turn paper records into searchable, copyable digital documents while keeping their original appearance.</p>
""")

A("how-to-password-protect-pdf","How to Password Protect a PDF (and Remove the Password Safely)",
"Learn how PDF passwords work, how to add strong protection to sensitive files, and how to unlock a PDF you own.",
["protect-pdf","unlock-pdf","remove-metadata"],"""
<p>PDFs are the standard way to share contracts, bank statements, ID copies and personal records. Because they travel by email and messaging apps, it makes sense to protect sensitive files with a password. This guide explains how PDF passwords work, how to choose a strong one, how to add protection, and how to remove it again when you no longer need it.</p>

<h2>How PDF password protection works</h2>
<p>A PDF can be encrypted so that its contents are scrambled until the correct password is entered. Modern PDF encryption uses AES-256, a strong standard also used in many security products. When a file is protected with it, the text, images and data inside cannot be read without the password, even if someone obtains the file itself.</p>
<p>There are two kinds of passwords in the PDF specification. A user (open) password is required to open and view the document. An owner (permissions) password controls what a person may do once the file is open, such as printing or copying. The MyPDFVilla Protect PDF tool sets an open password, so the document cannot be viewed without it.</p>

<h2>When you should protect a PDF</h2>
<ul>
<li>Sending identity documents, tax records or bank statements by email.</li>
<li>Sharing contracts or proposals that should only be read by the recipient.</li>
<li>Storing sensitive files in cloud folders that others may access.</li>
<li>Sending confidential reports to clients or colleagues.</li>
</ul>
<p>Protecting a file does not make it invisible. It only means that someone who obtains the file cannot read it without the password. You still need to send the password through a different channel, for example by phone or a separate message, rather than in the same email as the file.</p>

<h2>Choosing a strong password</h2>
<p>The encryption is only as strong as the password. Short or predictable passwords can be guessed. Follow these principles.</p>
<ul>
<li>Use at least 12 characters where possible. The tool requires a minimum of 4, but longer is much safer.</li>
<li>Combine words, numbers and symbols, or use a passphrase made of several unrelated words.</li>
<li>Do not use names, birth dates, phone numbers or simple patterns like 12345678.</li>
<li>Use a different password for each important file.</li>
<li>Store the password in a password manager, not in the same folder as the PDF.</li>
</ul>

<h2>Step-by-step: add a password</h2>
<ol>
<li>Open the <a href="/protect-pdf">Protect PDF</a> tool.</li>
<li>Upload your PDF.</li>
<li>Type the password you want.</li>
<li>Click Protect PDF and download protected.pdf.</li>
<li>Open the new file to confirm that it asks for the password, then send it.</li>
</ol>
<p>Important: if you forget the password, the file cannot be recovered. Keep the original unprotected version safe in a secure location until you are sure you can always find the password.</p>

<h2>Removing a password you know</h2>
<p>Sometimes you want the opposite: a file that opens without typing a password each time. If you know the password and you own the file or have permission to change it, the <a href="/unlock-pdf">Unlock PDF</a> tool creates a copy without the password. Upload the protected file, enter the current password and download the unlocked version.</p>
<p>This tool does not guess or crack passwords. If you do not know the password, it cannot help, and that is intentional. Removing protection from files you do not have the right to open would be improper and may be illegal.</p>

<h2>Other privacy steps before sharing</h2>
<p>A password protects the file in transit, but you can also reduce what the file reveals in the first place.</p>
<p><b>Remove metadata.</b> PDFs often store author names, software names and dates. Use <a href="/remove-metadata">Remove Metadata</a> to clear them.</p>
<p><b>Redact sensitive details.</b> If only some information is private, such as an ID number, use <a href="/redact-pdf">Redact PDF</a> to remove it permanently instead of sharing the whole document.</p>
<p><b>Delete extra pages.</b> Share only what the recipient needs, using <a href="/extract-pdf-pages">Extract PDF Pages</a>.</p>
<p><b>Remove comments.</b> Internal notes and highlights may not be meant for outsiders. <a href="/remove-annotations">Remove Annotations</a> clears them.</p>

<h2>Common questions</h2>
<p><b>Is a password-protected PDF completely safe?</b> It is strong protection against casual access, but its safety depends on your password and how you share it. Weak passwords can be guessed, and sending the password alongside the file defeats the purpose.</p>
<p><b>Will every PDF viewer open protected files?</b> Most modern viewers support AES-256 and ask for the password. Very old software may not.</p>
<p><b>Can I print or copy from a protected file?</b> Once the correct password is entered, you can use the document normally. This tool protects opening, not individual permissions.</p>

<h2>Is it safe to upload sensitive PDFs to an online tool?</h2>
<p>This is a fair question. On MyPDFVilla, files are processed in a private temporary folder under random names and deleted automatically within 30 minutes, and the password you type is used only for processing. Even so, for extremely sensitive material you may prefer to use offline software on your own device. Use your judgement based on the sensitivity of the document.</p>

<h2>Summary</h2>
<p>Password protection with AES-256 is an effective way to keep sensitive PDFs private. Choose a long, unique password, share it separately, keep an unprotected backup safe, and combine protection with metadata removal and redaction for the best privacy.</p>
""")

A("how-to-merge-and-split-pdf-files","How to Merge and Split PDF Files: A Complete Beginner's Guide",
"Combine several PDFs into one or divide a large PDF into smaller files, with clear steps, page-range examples and useful tips.",
["merge-pdf","split-pdf","extract-pdf-pages"],"""
<p>Working with PDFs often means joining files together or breaking them apart. You might need to combine a CV with certificates into one application file, or separate a signed page from a long contract. These two jobs, merging and splitting, are among the most common PDF tasks. This guide shows how to do both quickly and avoid the usual mistakes.</p>

<h2>Why merge PDF files?</h2>
<p>Merging reduces clutter and avoids mistakes. Instead of sending five attachments, you send one. Some online forms accept only a single file, so everything must be combined first. Common examples include:</p>
<ul>
<li>Job and admission applications: CV, degrees, ID copy and photos in one PDF.</li>
<li>Invoices and receipts: combining a month of receipts into one expense report.</li>
<li>Assignments: a cover page, main text and references merged into a final submission.</li>
<li>Scanned documents: several scanned pages saved as separate files that need to become one document.</li>
</ul>

<h2>How to merge PDFs step by step</h2>
<ol>
<li>Open the <a href="/merge-pdf">Merge PDF</a> tool.</li>
<li>Select two or more PDF files. You can drag and drop them together.</li>
<li>Check the list. Files are combined in the order shown, so rename or re-upload them if the order is wrong. A helpful trick is to name files 01, 02, 03 before uploading.</li>
<li>Click Merge PDF and download merged.pdf.</li>
<li>Scroll through the result to verify the page order.</li>
</ol>
<p>Pages are copied as they are, so text, images and links keep their quality. If one of the files is password protected, unlock it first with <a href="/unlock-pdf">Unlock PDF</a>.</p>

<h2>Merging photos and Word files</h2>
<p>You do not need everything to be a PDF already. Photos of documents can be turned into a PDF with <a href="/jpg-to-pdf">JPG to PDF</a>, and Word documents with <a href="/word-to-pdf">Word to PDF</a>. Convert each item, then merge the resulting PDFs. This is the cleanest way to build a complete application pack.</p>

<h2>Why split a PDF?</h2>
<p>Splitting is useful when a document is too large or contains parts meant for different people. For instance, you may need to send only the signature page, divide a book into chapters, or break a very large file into pieces to meet an upload limit.</p>

<h2>Understanding page ranges</h2>
<p>The <a href="/split-pdf">Split PDF</a> tool uses page ranges separated by semicolons. Each group becomes its own PDF. Here are examples for a 10-page document.</p>
<ul>
<li><b>1-3;4-6;7-10</b> creates three files: pages 1 to 3, 4 to 6 and 7 to 10.</li>
<li><b>1;2;3</b> creates three one-page files.</li>
<li><b>1,3,5;2,4</b> creates two files, one with pages 1, 3 and 5 and one with pages 2 and 4.</li>
<li><b>Empty</b> creates one file per page.</li>
</ul>
<p>The result is a ZIP archive containing all the parts, which you can extract on your computer or phone.</p>

<h2>Split versus Extract</h2>
<p>People often confuse these two tools. Split can produce many files at once. If you only want one new PDF containing specific pages, <a href="/extract-pdf-pages">Extract PDF Pages</a> is simpler: enter the pages you want to keep, and you get a single PDF. Likewise, to remove unwanted pages and keep everything else, use <a href="/delete-pdf-pages">Delete PDF Pages</a>.</p>

<h2>Reordering after merging</h2>
<p>If the merged file has the right pages in the wrong order, <a href="/organize-pdf">Organize PDF Pages</a> lets you type a new order, such as 3,1,2. Pages you do not list are left out, so include every page you want to keep. This is faster than re-merging when only a few pages are out of place.</p>

<h2>Tips for clean results</h2>
<p><b>Check page sizes.</b> Merging A4 and Letter documents produces mixed page sizes. You can unify them using <a href="/resize-pdf-pages">Resize PDF Pages</a>.</p>
<p><b>Fix orientation.</b> If some scanned pages are sideways, rotate them first with <a href="/rotate-pdf-pages">Rotate PDF Pages</a> and then merge.</p>
<p><b>Mind the file size.</b> A merged file is as large as the sum of its parts. If it is too big for email, compress it afterwards with <a href="/compress-pdf">Compress PDF</a>.</p>
<p><b>Add page numbers.</b> For long bundles, apply <a href="/add-page-numbers">Add Page Numbers</a> after merging so that readers can refer to exact pages.</p>
<p><b>Keep your originals.</b> Merging creates a new file. Your source files remain unchanged on your device, so keep them in case you need to rebuild the document.</p>

<h2>Common problems</h2>
<p><b>"At least two files" message.</b> Merge needs two or more PDFs. Make sure you selected multiple files.</p>
<p><b>Invalid range.</b> If you see a range error, check that your page numbers do not exceed the document length and that the first number is not larger than the second.</p>
<p><b>Corrupt file.</b> If a file will not open, try <a href="/repair-pdf">Repair PDF</a> first.</p>

<h2>Privacy</h2>
<p>Files are processed in a private temporary folder and deleted automatically within 30 minutes. Do not upload documents you are not comfortable sharing with an online service, and always keep a copy of important originals.</p>

<h2>Summary</h2>
<p>Merging combines several documents into one, in the order you provide. Splitting divides a PDF using page ranges, and Extract or Delete handle one-off page changes. With a few small habits, such as naming files in order, checking the result and keeping originals, you can assemble and divide PDFs confidently in minutes.</p>
""")
