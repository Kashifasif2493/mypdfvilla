import os, re, io, zipfile, shutil, subprocess, difflib, uuid
import fitz

class ToolError(Exception): pass

def _num(o, key, default, lo, hi, label):
    try: v = float(o.get(key, default))
    except (TypeError, ValueError): raise ToolError(f"{label} must be a number.")
    if not lo <= v <= hi: raise ToolError(f"{label} must be between {lo:g} and {hi:g}.")
    return v

def _choice(o, key, default, allowed, label):
    v = o.get(key, default)
    if v not in allowed: raise ToolError(f"Invalid {label}.")
    return v

def parse_pages(spec, n):
    if not spec or not spec.strip(): return list(range(n))
    out = []
    for part in spec.replace(" ", "").split(","):
        if not part: continue
        m = re.fullmatch(r"(\d+)(?:-(\d+))?", part)
        if not m: raise ToolError(f"Invalid page range: '{part}'. Use format like 1-3,5")
        a = int(m.group(1)); b = int(m.group(2) or a)
        if a < 1 or b > n or a > b: raise ToolError(f"Page range '{part}' is outside 1-{n}")
        out += list(range(a - 1, b))
    return out

def _open(p, pw=None):
    try:
        d = fitz.open(p)
    except Exception:
        raise ToolError("This file could not be opened. It may be corrupt or not a valid PDF.")
    if d.needs_pass:
        if not pw or not d.authenticate(pw):
            raise ToolError("This PDF is password-protected. Please unlock it first or enter the correct password.")
    return d

def _out(od, name): return os.path.join(od, name)
def _save(d, od, name, **kw):
    o = _out(od, name); d.save(o, garbage=3, deflate=True, **kw); d.close(); return o

def _zip(od, name, files):
    o = _out(od, name)
    with zipfile.ZipFile(o, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files: z.write(f, os.path.basename(f))
    return o

def _soffice(src, od, fmt="pdf"):
    exe = shutil.which("soffice") or shutil.which("libreoffice")
    if not exe: raise ToolError("LibreOffice is not installed on this server (REQUIRES EXTERNAL CONFIGURATION: use the included Dockerfile).")
    prof = os.path.join(od, "lo_" + uuid.uuid4().hex[:6])
    try:
        subprocess.run([exe, f"-env:UserInstallation=file://{prof}", "--headless", "--convert-to", fmt, "--outdir", od, src],
                       check=True, timeout=120, capture_output=True)
    except Exception:
        raise ToolError("Document conversion failed or timed out. The file may be corrupt or too complex.")
    finally: shutil.rmtree(prof, ignore_errors=True)
    res = os.path.splitext(os.path.basename(src))[0] + ".pdf"
    p = _out(od, res)
    if not os.path.exists(p): raise ToolError("Conversion produced no output.")
    final = _out(od, "converted.pdf"); os.replace(p, final)
    return final

# ---------- Organize ----------
def merge(f, o, od):
    if len(f) < 2: raise ToolError("Please upload at least 2 PDF files to merge.")
    out = fitz.open()
    for p in f:
        d = _open(p); out.insert_pdf(d); d.close()
    return _save(out, od, "merged.pdf")

def split(f, o, od):
    d = _open(f[0]); n = len(d); files = []
    groups = [parse_pages(g, n) for g in o["ranges"].split(";")] if o.get("ranges", "").strip() else [[i] for i in range(n)]
    for i, g in enumerate(groups, 1):
        x = fitz.open(); [x.insert_pdf(d, from_page=p, to_page=p) for p in g]
        pth = _out(od, f"split_{i}.pdf"); x.save(pth, garbage=3, deflate=True); x.close(); files.append(pth)
    d.close(); return _zip(od, "split.zip", files)

def compress(f, o, od):
    d = _open(f[0]); lvl = _choice(o, "level", "medium", ("low", "medium", "high"), "compression level")
    if lvl != "low":
        try: d.rewrite_images(dpi_threshold=150 if lvl == "medium" else 100, dpi_target=110 if lvl == "medium" else 72, quality=70 if lvl == "medium" else 45)
        except Exception: pass
    p = _out(od, "compressed.pdf"); d.save(p, garbage=4, deflate=True, clean=True); d.close(); return p

def rotate(f, o, od):
    a = int(_choice(o, "angle", "90", ("90", "180", "270"), "rotation angle")); d = _open(f[0])
    for i in parse_pages(o.get("pages", ""), len(d)): d[i].set_rotation((d[i].rotation + a) % 360)
    return _save(d, od, "rotated.pdf")

def delete_pages(f, o, od):
    d = _open(f[0]); rm = set(parse_pages(o.get("pages", ""), len(d)))
    if not o.get("pages", "").strip(): raise ToolError("Enter the pages to delete.")
    if len(rm) >= len(d): raise ToolError("You cannot delete all pages.")
    d.select([i for i in range(len(d)) if i not in rm]); return _save(d, od, "pages_deleted.pdf")

def extract_pages(f, o, od):
    d = _open(f[0])
    if not o.get("pages", "").strip(): raise ToolError("Enter the pages to extract.")
    d.select(parse_pages(o["pages"], len(d))); return _save(d, od, "extracted.pdf")

def organize(f, o, od):
    d = _open(f[0])
    if not o.get("order", "").strip(): raise ToolError("Enter the new page order, e.g. 3,1,2.")
    d.select([int(x) - 1 for x in o["order"].replace(" ", "").split(",") if x.isdigit() and 0 < int(x) <= len(d)])
    return _save(d, od, "organized.pdf")

# ---------- To PDF ----------
def office2pdf(f, o, od): return _soffice(f[0], od)
def html2pdf(f, o, od): return _soffice(f[0], od, "pdf:writer_web_pdf_Export")

def images2pdf(f, o, od):
    out = fitz.open()
    for p in f:
        try:
            im = fitz.open(p); r = im[0].rect
            pdf = fitz.open("pdf", im.convert_to_pdf()); out.insert_pdf(pdf)
        except Exception: raise ToolError(f"'{os.path.basename(p)}' is not a valid image (JPG/PNG).")
    return _save(out, od, "images.pdf")

def add_images(f, o, od):
    d = _open(f[0])
    for p in f[1:]:
        try: d.insert_pdf(fitz.open("pdf", fitz.open(p).convert_to_pdf()))
        except Exception: raise ToolError("One of the images is invalid.")
    if len(f) < 2: raise ToolError("Upload the PDF first, then one or more images.")
    return _save(d, od, "with_images.pdf")

# ---------- From PDF ----------
def pdf2img(fmt):
    def fn(f, o, od):
        dpi = int(_choice(o, "dpi", "150", ("72", "100", "150", "200", "300"), "quality (DPI)")); d = _open(f[0]); files = []
        for i, pg in enumerate(d, 1):
            pth = _out(od, f"page_{i}.{fmt}"); pg.get_pixmap(dpi=dpi).save(pth); files.append(pth)
        d.close(); return _zip(od, f"pdf_to_{fmt}.zip", files)
    return fn

import unicodedata, shutil as _sh
def ocr_ready(lang="urd+eng"):
    if not _sh.which("tesseract"): return False
    try:
        have = subprocess.run(["tesseract", "--list-langs"], capture_output=True, text=True, timeout=20).stdout.split()
    except Exception: return False
    return all(l in have for l in lang.split("+"))

def _mangled(t):
    return bool(re.search(r"[\u0600-\u06FF\uFB50-\uFEFF]", t)) and bool(re.search(r"[\u0180-\u02FF]", t))

def _page_text(pg, mode="auto"):
    t = pg.get_text("text")
    if mode == "ocr" or not t.strip() or _mangled(t):
        if ocr_ready():
            try: return unicodedata.normalize("NFKC", pg.get_textpage_ocr(language="urd+eng", dpi=250, full=True).extractText())
            except Exception: pass
        if mode == "ocr" or not t.strip():
            raise ToolError("OCR is not available on this server (Tesseract with Urdu data missing), so scanned pages cannot be read.")
    return unicodedata.normalize("NFKC", t)

def pdf2text(f, o, od):
    d = _open(f[0]); t = "\n\n".join(_page_text(p, o.get("mode", "auto")) for p in d)
    if not t.strip(): raise ToolError("No text found in this PDF.")
    p = _out(od, "text.txt"); open(p, "w", encoding="utf-8").write(t); return p

def _rtf_esc(s):
    out = []
    for ch in s:
        c = ord(ch)
        if ch in "\\{}": out.append("\\" + ch)
        elif c < 128: out.append(ch)
        else: out.append("\\u%d?" % (c - 65536 if c > 32767 else c))
    return "".join(out)

def inpage(f, o, od):
    d = _open(f[0]); text = "\n\n".join(_page_text(p, o.get("mode", "auto")) for p in d)
    if not text.strip(): raise ToolError("No text could be extracted. For scanned PDFs, OCR (Urdu) must be configured.")
    paras = [re.sub(r"\s*\n\s*", " ", x).strip() for x in re.split(r"\n\s*\n", text) if x.strip()]
    rtf = ["{\\rtf1\\ansi\\ansicpg1252\\deff0{\\fonttbl{\\f0 Jameel Noori Nastaleeq;}{\\f1 Arial;}}\\viewkind4\\uc1"]
    for p in paras:
        if re.search(r"[\u0600-\u06FF]", p): rtf.append("\\pard\\rtlpar\\qr\\f0\\fs32 " + _rtf_esc(p) + "\\par")
        else: rtf.append("\\pard\\ltrpar\\ql\\f1\\fs24 " + _rtf_esc(p) + "\\par")
    rtf.append("}")
    a, b = _out(od, "inpage_text.txt"), _out(od, "inpage_text.rtf")
    open(a, "w", encoding="utf-8").write("\n\n".join(paras)); open(b, "w", encoding="ascii").write("\n".join(rtf))
    return _zip(od, "pdf_to_inpage.zip", [a, b])

def _text_docx(d, od, ocr_mode):
    import docx
    from docx.oxml import OxmlElement
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    doc = docx.Document()
    for i, pg in enumerate(d):
        text = _page_text(pg, ocr_mode)
        for para in [re.sub(r"\s*\n\s*", " ", x).strip() for x in re.split(r"\n\s*\n", text) if x.strip()]:
            p = doc.add_paragraph(); r = p.add_run(para)
            if re.search(r"[\u0600-\u06FF]", para):
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                p._p.get_or_add_pPr().append(OxmlElement("w:bidi"))
                r._r.get_or_add_rPr().append(OxmlElement("w:rtl"))
        if i < len(d) - 1: doc.add_page_break()
    p = _out(od, "converted.docx"); doc.save(p); return p

def pdf2word(f, o, od):
    from pdf2docx import Converter
    d = _open(f[0]); whole = " ".join(pg.get_text() for pg in d)
    scanned, garbled = not whole.strip(), _mangled(whole)
    if scanned or garbled:
        # scanned or Urdu with broken text mapping: rebuild from OCR/clean text (layout is simplified)
        r = _text_docx(d, od, "ocr" if ocr_ready() else "auto"); d.close(); return r
    d.close(); p = _out(od, "converted.docx"); c = Converter(f[0])
    try: c.convert(p)
    finally: c.close()
    return p

def _tables(path):
    import pdfplumber
    res = []
    with pdfplumber.open(path) as pdf:
        for i, pg in enumerate(pdf.pages, 1):
            for t in pg.extract_tables(): res.append((i, t))
    return res

def tables2xlsx(f, o, od):
    import openpyxl
    _open(f[0]).close(); tb = _tables(f[0])
    if not tb: raise ToolError("No tables were detected. Scanned PDFs or image-only tables are not supported.")
    wb = openpyxl.Workbook(); wb.remove(wb.active)
    for k, (pg, t) in enumerate(tb, 1):
        ws = wb.create_sheet(f"P{pg}_T{k}"[:31])
        for r in t: ws.append([c or "" for c in r])
    p = _out(od, "tables.xlsx"); wb.save(p); return p

def pdf2ppt(f, o, od):
    from pptx import Presentation; from pptx.util import Emu
    d = _open(f[0]); pr = Presentation(); files = []
    for i, pg in enumerate(d):
        ip = _out(od, f"s{i}.png"); pg.get_pixmap(dpi=130).save(ip)
        pr.slide_width, pr.slide_height = Emu(int(pg.rect.width * 12700)), Emu(int(pg.rect.height * 12700))
        s = pr.slides.add_slide(pr.slide_layouts[6]); s.shapes.add_picture(ip, 0, 0, pr.slide_width, pr.slide_height)
    p = _out(od, "converted.pptx"); pr.save(p); return p

def extract_images(f, o, od):
    d = _open(f[0]); files = []
    for pi, pg in enumerate(d, 1):
        for k, im in enumerate(pg.get_images(full=True), 1):
            try:
                b = d.extract_image(im[0]); pth = _out(od, f"p{pi}_{k}.{b['ext']}"); open(pth, "wb").write(b["image"]); files.append(pth)
            except Exception: pass
    if not files: raise ToolError("No embedded images were found in this PDF.")
    return _zip(od, "images.zip", files)

# ---------- Edit / Advanced ----------
def watermark(f, o, od):
    d = _open(f[0]); t = o.get("text", "").strip() or "CONFIDENTIAL"
    for pg in d:
        r = pg.rect; c = fitz.Point(r.width / 2 - len(t) * r.width / 30, r.height / 2); fs = r.width / 10
        pg.insert_text(c, t, fontsize=fs, color=(.5, .5, .5), fill_opacity=.3, morph=(fitz.Point(r.width / 2, r.height / 2), fitz.Matrix(-45)))
    return _save(d, od, "watermarked.pdf")

def page_numbers(f, o, od):
    d = _open(f[0]); n = len(d)
    for i, pg in enumerate(d, 1):
        s = f"{i} / {n}"; r = pg.rect
        pg.insert_text(fitz.Point(r.width / 2 - 15, r.height - 24), s, fontsize=10, color=(0, 0, 0))
    return _save(d, od, "numbered.pdf")

def protect(f, o, od):
    pw = o.get("password", "")
    if len(pw) < 4: raise ToolError("Password must be at least 4 characters.")
    d = _open(f[0]); p = _out(od, "protected.pdf")
    d.save(p, encryption=fitz.PDF_ENCRYPT_AES_256, user_pw=pw, owner_pw=pw + "_owner"); d.close(); return p

def unlock(f, o, od):
    d = _open(f[0], o.get("password", "")); p = _out(od, "unlocked.pdf")
    d.save(p, encryption=fitz.PDF_ENCRYPT_NONE, garbage=3, deflate=True); d.close(); return p

def ocr(f, o, od):
    d = _open(f[0]); out = fitz.open(); lang = o.get("lang", "urd+eng")
    if not ocr_ready(lang): raise ToolError("OCR engine (Tesseract with the selected language data) is not available on this server.")
    try:
        for pg in d:
            b = pg.get_pixmap(dpi=200).pdfocr_tobytes(language=lang); out.insert_pdf(fitz.open("pdf", b))
    except Exception: raise ToolError("OCR engine (Tesseract with language data) is not configured on this server.")
    return _save(out, od, "ocr.pdf")

def repair(f, o, od):
    try: d = fitz.open(f[0])
    except Exception: raise ToolError("This file is too damaged to repair.")
    if len(d) == 0: raise ToolError("No recoverable pages found.")
    return _save(d, od, "repaired.pdf", clean=True)

def crop(f, o, od):
    m = _num(o, "margin", 20, 0, 300, "Margin"); d = _open(f[0])
    for pg in d:
        r = pg.rect; pg.set_cropbox(fitz.Rect(r.x0 + m, r.y0 + m, r.x1 - m, r.y1 - m))
    return _save(d, od, "cropped.pdf")

def flatten(f, o, od):
    d = _open(f[0])
    try: d.bake(annots=True, widgets=True)
    except Exception: pass
    return _save(d, od, "flattened.pdf")

def rm_annots(f, o, od):
    d = _open(f[0])
    for pg in d:
        for a in list(pg.annots() or []): pg.delete_annot(a)
    return _save(d, od, "no_annotations.pdf")

def rm_meta(f, o, od):
    d = _open(f[0]); d.set_metadata({})
    try: d.del_xml_metadata()
    except Exception: pass
    return _save(d, od, "clean.pdf")

def grayscale(f, o, od):
    d = _open(f[0]); out = fitz.open()
    for pg in d:
        pix = pg.get_pixmap(dpi=150, colorspace=fitz.csGRAY)
        np = out.new_page(width=pg.rect.width, height=pg.rect.height); np.insert_image(np.rect, pixmap=pix)
    return _save(out, od, "grayscale.pdf")

SIZES = {"a4": (595, 842), "a3": (842, 1191), "letter": (612, 792), "legal": (612, 1008)}
def resize(f, o, od):
    size = _choice(o, "size", "a4", tuple(SIZES), "page size"); d = _open(f[0]); w, h = SIZES[size]; out = fitz.open()
    for pg in d:
        np = out.new_page(width=w, height=h); np.show_pdf_page(np.rect, d, pg.number, keep_proportion=True)
    return _save(out, od, "resized.pdf")

def redact(f, o, od):
    d = _open(f[0]); terms = [t.strip() for t in o.get("terms", "").split(",") if t.strip()]
    if not terms: raise ToolError("Enter at least one word or phrase to redact.")
    hits = 0
    for pg in d:
        for t in terms:
            for r in pg.search_for(t): pg.add_redact_annot(r, fill=(0, 0, 0)); hits += 1
        pg.apply_redactions()
    if not hits: raise ToolError("None of the terms were found as selectable text (scanned PDFs need OCR first).")
    return _save(d, od, "redacted.pdf")

def compare(f, o, od):
    if len(f) != 2: raise ToolError("Upload exactly 2 PDF files.")
    t = []
    for p in f:
        d = _open(p); t.append(["\n".join(pg.get_text() for pg in d).splitlines()]); d.close()
    diff = difflib.HtmlDiff(wrapcolumn=80).make_file(t[0][0], t[1][0], "File 1", "File 2", context=True, numlines=2)
    p = _out(od, "comparison.html"); open(p, "w", encoding="utf-8").write(diff); return p


# ---------- Sign / Edit ----------
def _pos(pg, w, h, pos, m=36):
    r = pg.rect
    x = {"l": r.x0 + m, "r": r.x1 - m - w, "c": (r.x0 + r.x1 - w) / 2}[pos[1]]
    y = {"t": r.y0 + m, "b": r.y1 - m - h, "c": (r.y0 + r.y1 - h) / 2}[pos[0]]
    return fitz.Rect(x, y, x + w, y + h)

def _targets(spec, n):
    spec = (spec or "last").strip().lower()
    if spec == "all": return list(range(n))
    if spec == "last": return [n - 1]
    return parse_pages(spec, n)

def _stamp(f, o, od, name, italic):
    if not f[0].lower().endswith(".pdf"): raise ToolError("Please upload the PDF first, then the optional image.")
    d = _open(f[0]); img = f[1] if len(f) > 1 else None; txt = (o.get("text") or "").strip()
    if not img and not txt: raise ToolError("Enter text or upload an image.")
    size = _num(o, "size", 22 if italic else 14, 6, 120, "Font size"); col = {"black": (0, 0, 0), "blue": (0, 0.2, 0.7), "red": (0.8, 0, 0)}[_choice(o, "color", "black", ("black", "blue", "red"), "colour")]
    for i in _targets(o.get("page"), len(d)):
        pg = d[i]; pos = o.get("pos", "br")
        if img:
            try: ir = fitz.open(img)[0].rect
            except Exception: raise ToolError("The image could not be read (use PNG or JPG).")
            w = float(o.get("imgw", 150)); rect = _pos(pg, w, w * ir.height / ir.width, pos); pg.insert_image(rect, filename=img)
            if txt: pg.insert_text((rect.x0, rect.y1 + size + 2), txt, fontsize=size * 0.6, color=col)
        else:
            rect = _pos(pg, max(60, len(txt) * size * 0.5), size * 1.4, pos)
            pg.insert_text((rect.x0, rect.y1 - size * 0.3), txt, fontsize=size, color=col, fontname="tiit" if italic else "helv")
    return _save(d, od, name)
def sign(f, o, od): return _stamp(f, o, od, "signed.pdf", True)
def edit(f, o, od): return _stamp(f, o, od, "edited.pdf", False)

def pdfa(f, o, od):
    gs = shutil.which("gs")
    if not gs: raise ToolError("Ghostscript is not installed on this server (included in the Dockerfile).")
    _open(f[0]).close(); out = _out(od, "pdfa.pdf")
    try: subprocess.run([gs, "-dPDFA=2", "-dBATCH", "-dNOPAUSE", "-dQUIET", "-sColorConversionStrategy=RGB", "-sDEVICE=pdfwrite", "-dPDFACompatibilityPolicy=1", f"-sOutputFile={out}", f[0]], check=True, timeout=120, capture_output=True)
    except Exception: raise ToolError("PDF/A conversion failed.")
    return out

# ---------- AI tools (need ANTHROPIC_API_KEY) ----------
def _ai(system, user, max_tokens=2000):
    import json, urllib.request, urllib.error
    key = os.getenv("ANTHROPIC_API_KEY")
    if not key: raise ToolError("AI features are not configured (set ANTHROPIC_API_KEY on the server).")
    body = json.dumps({"model": os.getenv("ANTHROPIC_MODEL", "claude-haiku-5-5"), "max_tokens": max_tokens, "system": system, "messages": [{"role": "user", "content": user}]}).encode()
    rq = urllib.request.Request("https://api.anthropic.com/v1/messages", body, {"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    try: r = json.load(urllib.request.urlopen(rq, timeout=90))
    except urllib.error.HTTPError as e:
        if e.code in (401, 403): raise ToolError("The AI service rejected the server's API key. The site owner must check ANTHROPIC_API_KEY.")
        if e.code == 404: raise ToolError("The configured AI model is not available. The site owner must check ANTHROPIC_MODEL.")
        if e.code == 429: raise ToolError("The AI service is busy. Please try again in a minute.")
        raise ToolError("The AI service returned an error. Please try again later.")
    except Exception: raise ToolError("The AI service did not respond. Please try again.")
    return "".join(b.get("text", "") for b in r.get("content", []))

def _doc_text(path, limit=40000):
    d = _open(path); t = "\n\n".join(_page_text(p) for p in d)[:limit]
    if not t.strip(): raise ToolError("No readable text found in this PDF.")
    return t

def _txt(od, name, t):
    p = _out(od, name); open(p, "w", encoding="utf-8").write(t); return p

def summarize(f, o, od):
    n = {"short": "5 bullet points", "medium": "about 200 words", "long": "about 500 words"}[o.get("length", "medium")]
    return _txt(od, "summary.txt", _ai("You summarize documents faithfully in the document's own language unless told otherwise. Do not invent facts.", f"Summarize this document in {n}:\n\n" + _doc_text(f[0])))

def chat(f, o, od):
    q = (o.get("question") or "").strip()
    if not q: raise ToolError("Type your question.")
    a = _ai("Answer only from the document provided. If the answer is not in it, say so. Reply in the language of the question.", f"Document:\n{_doc_text(f[0])}\n\nQuestion: {q}")
    return _txt(od, "answer.txt", f"Q: {q}\n\n{a}")

def translate(f, o, od):
    lang = o.get("lang", "Urdu"); t = _doc_text(f[0]); parts = [t[i:i + 7000] for i in range(0, len(t), 7000)]
    out = [_ai(f"Translate the text into {lang}. Output only the translation, preserving paragraphs.", p, 4000) for p in parts]
    return _txt(od, "translation.txt", "\n\n".join(out))
