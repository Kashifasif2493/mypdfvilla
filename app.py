import os, re, time, uuid, shutil, tempfile, smtplib, threading
from email.message import EmailMessage
from collections import defaultdict, deque
from werkzeug.middleware.proxy_fix import ProxyFix
from functools import lru_cache
from flask import Flask, render_template, request, jsonify, send_file, abort, Response
from registry import TOOLS, CATS, POPULAR
from tools import ToolError
from content2 import C as CONTENT
from guides6 import G as GUIDES
GBY = {g['slug']: g for g in GUIDES}

app = Flask(__name__)
app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)
CONTACT_EMAIL = os.getenv("CONTACT_EMAIL", "kashif.asif72@gmail.com")
app.config["MAX_CONTENT_LENGTH"] = int(os.getenv("MAX_UPLOAD_MB", "50")) * 1024 * 1024
def BASE():
    b = os.getenv("BASE_URL")
    if b: return b.rstrip("/")
    h = request.host_url.rstrip("/")
    return h if ("localhost" in h or "127.0.0.1" in h) else h.replace("http://", "https://")

@lru_cache(maxsize=None)
def _have(what):
    import shutil as sh, tools as T
    return {"soffice": bool(sh.which("soffice") or sh.which("libreoffice")), "gs": bool(sh.which("gs")), "ocr": T.ocr_ready()}[what]
def avail(t):
    r = t.get("req")
    if not r: return True
    return bool(os.getenv("ANTHROPIC_API_KEY")) if r == "ai" else _have(r)
MSG = {"ai": "This AI tool is temporarily unavailable (the AI service is not configured on the server).", "soffice": "This tool is temporarily unavailable (the document converter is not installed on the server).", "gs": "This tool is temporarily unavailable (Ghostscript is not installed on the server).", "ocr": "This tool is temporarily unavailable (the OCR engine is not installed on the server)."}
WORK = os.path.join(tempfile.gettempdir(), "mypdfvilla"); os.makedirs(WORK, exist_ok=True)
TTL = 1800; HITS = defaultdict(deque); LIMIT = int(os.getenv("RATE_LIMIT_PER_MIN", "20"))
SIG = {".pdf": b"%PDF", ".jpg": b"\xff\xd8", ".jpeg": b"\xff\xd8", ".png": b"\x89PNG", ".docx": b"PK", ".xlsx": b"PK", ".pptx": b"PK", ".doc": b"\xd0\xcf", ".xls": b"\xd0\xcf", ".ppt": b"\xd0\xcf"}

def cleanup():
    now = time.time()
    for d in os.listdir(WORK):
        p = os.path.join(WORK, d)
        if now - os.path.getmtime(p) > TTL: shutil.rmtree(p, ignore_errors=True)

@app.context_processor
def ctx(): return dict(email=CONTACT_EMAIL, base=BASE(), TOOLS=TOOLS, CATS=CATS, adsense=os.getenv("ADSENSE_CLIENT_ID", ""), year=time.strftime("%Y"))

@app.route("/")
def home(): return render_template("home.html", guides=GUIDES[:3], popular=[TOOLS[s] for s in POPULAR], recent=[TOOLS[s] for s in ("pdf-to-inpage","redact-pdf","compare-pdf","ocr-pdf")])

PAGES = {
"about-us": ("About Us", "Questions or feedback? Email us at <a href=\"mailto:kashif.asif72@gmail.com\">kashif.asif72@gmail.com</a>.<br><br>MyPDFVilla is an online PDF toolkit created to make everyday document tasks simple. We offer tools to merge, split, compress, convert, protect and clean PDF files directly in your browser, with special attention to Urdu text: our PDF to InPage tool extracts Urdu and English text into TXT and InPage-friendly RTF.<br><br>We process files on our servers only for as long as needed to create your result, then delete them automatically. We are honest about limits: some tools are still in development and are clearly marked."),
"privacy-policy": ("Privacy Policy", "<h2>Uploaded files</h2><p>Files are processed on our server only to produce your result. They are stored in a private temporary folder under random names and are automatically deleted within 30 minutes. They are never shared publicly.</p><h2>Cookies, analytics and advertising</h2><p>The site itself uses no tracking cookies. If we enable Google AdSense or analytics in future, those third parties may use cookies, and this policy will be updated first. You can manage ad personalisation in your Google account settings.</p><h2>Contact messages</h2><p>Messages sent via the contact form, or by email to <a href=\"mailto:kashif.asif72@gmail.com\">kashif.asif72@gmail.com</a>, are used only to reply to you.</p><h2>Third-party services</h2><p>Hosting is provided by Railway. No uploaded document is sent to any other third-party service.</p>"),
"terms-and-conditions": ("Terms and Conditions", "<h2>Use of the service</h2><p>You may use MyPDFVilla for lawful purposes only and only with files you have the right to process.</p><h2>Responsibility</h2><p>You are responsible for keeping originals of your files. We do our best to give accurate results but cannot guarantee that conversions are perfect, especially for scanned or complex documents.</p><h2>Limits and abuse</h2><p>We apply file-size limits and rate limits and may block abusive use.</p><h2>Changes</h2><p>These terms may be updated from time to time.</p>"),
"disclaimer": ("Disclaimer", "MyPDFVilla is provided “as is”. Conversion results, OCR accuracy and Urdu text extraction can vary with the quality of the source file. The PDF to InPage tool produces TXT and RTF files for use in InPage workflows; it does not create native .inp files. Always review output before relying on it for important or legal purposes."),
"faq": ("Frequently Asked Questions", "<h2>Are my files safe?</h2><p>Files are processed in a private temporary folder and deleted automatically within 30 minutes.</p><h2>Is it free?</h2><p>Yes, tools are free within the file-size and rate limits.</p><h2>Does PDF to InPage create .inp files?</h2><p>No. It creates TXT and RTF files that you can open or paste into InPage.</p><h2>Why is a tool marked “in development”?</h2><p>Those tools need extra services (such as AI or Ghostscript) and are not yet implemented.</p>"),
}
@app.route("/guides")
def guides(): return render_template("guides.html", guides=GUIDES)

@app.route("/guides/<slug>")
def guide(slug):
    g = GBY.get(slug)
    if not g: abort(404)
    return render_template("article.html", g=g, rel=[TOOLS[s] for s in g["tools"]], more=[x for x in GUIDES if x["slug"] != slug][:3])

@app.route("/<slug>")
def page(slug):
    if slug in PAGES: t, c = PAGES[slug]; return render_template("page.html", title=t, content=c, slug=slug)
    if slug == "all-tools": return render_template("alltools.html")
    if slug in TOOLS: return render_template("tool.html", t=TOOLS[slug], c=CONTENT[slug], down=(None if avail(TOOLS[slug]) else MSG[TOOLS[slug]["req"]]), rg=[g for g in GUIDES if slug in g["tools"]])
    abort(404)

@app.route("/contact-us", methods=["GET", "POST"])
def contact():
    msg = err = None
    if request.method == "POST":
        f = {k: request.form.get(k, "").strip() for k in ("name", "email", "subject", "message")}
        if request.form.get("website"): return render_template("contact.html", msg="Thank you! Your message has been sent.")
        if not all(f.values()) or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", f["email"]): err = "Please fill in all fields with a valid email address."
        elif len(f["message"]) > 5000 or len(f["subject"]) > 200 or len(f["name"]) > 100: err = "Your message is too long."
        elif not (os.getenv("SMTP_HOST") and os.getenv("SMTP_USER") and os.getenv("SMTP_PASS")): err = "The contact form is not configured yet, so your message was NOT sent. Please email us directly at " + CONTACT_EMAIL + "."
        else:
            try:
                m = EmailMessage(); m["Subject"] = "[MyPDFVilla] " + f["subject"].replace("\n", " "); m["From"] = os.getenv("SMTP_USER"); m["To"] = os.getenv("CONTACT_TO", CONTACT_EMAIL); m["Reply-To"] = f["email"]
                m.set_content(f"From: {f['name']} <{f['email']}>\n\n{f['message']}")
                host, port = os.getenv("SMTP_HOST"), int(os.getenv("SMTP_PORT", "587"))
                if port == 465:
                    with smtplib.SMTP_SSL(host, port, timeout=20) as s: s.login(os.getenv("SMTP_USER"), os.getenv("SMTP_PASS")); s.send_message(m)
                else:
                    with smtplib.SMTP(host, port, timeout=20) as s: s.starttls(); s.login(os.getenv("SMTP_USER"), os.getenv("SMTP_PASS")); s.send_message(m)
                msg = "Thank you! Your message has been sent."
            except Exception: err = "Sending failed, so your message was NOT delivered. Please email us directly at " + CONTACT_EMAIL + "."
    return render_template("contact.html", msg=msg, err=err)

@app.route("/api/<slug>", methods=["POST"])
def api(slug):
    t = TOOLS.get(slug)
    if not t: abort(404)
    if not t["live"]: return jsonify(error="This tool is still in development."), 501
    if not avail(t): return jsonify(error=MSG[t["req"]]), 503
    ip = request.headers.get("X-Forwarded-For", request.remote_addr).split(",")[0].strip(); q = HITS[ip]; now = time.time()
    while q and now - q[0] > 60: q.popleft()
    if len(q) >= LIMIT: return jsonify(error="Too many requests. Please wait a minute."), 429
    q.append(now); cleanup()
    files = request.files.getlist("files")
    if not files or not files[0].filename: return jsonify(error="Please choose a file first."), 400
    if len(files) > 20: return jsonify(error="Too many files (maximum 20)."), 400
    if not t["multiple"] and len(files) > 1: return jsonify(error="This tool accepts one file at a time."), 400
    job = uuid.uuid4().hex; jd = os.path.join(WORK, job); od = os.path.join(jd, "out"); os.makedirs(od)
    allowed = [a.strip() for a in t["accept"].split(",")]; paths = []
    try:
        for i, f in enumerate(files):
            ext = os.path.splitext(f.filename)[1].lower()
            if ext not in allowed: raise ToolError(f"'{f.filename}' is not supported. Allowed: {t['accept']}")
            p = os.path.join(jd, f"in{i}{ext}"); f.save(p)
            if os.path.getsize(p) == 0: raise ToolError(f"'{f.filename}' is empty.")
            with open(p, "rb") as fh: head = fh.read(4)
            if ext in SIG and not head.startswith(SIG[ext]) and ext not in (".html", ".htm"): raise ToolError(f"'{f.filename}' does not look like a real {ext} file.")
            paths.append(p)
        opts = {o["name"]: request.form.get(o["name"], o["default"]) for o in t["opts"]}
        res = {}
        def run():
            try: res["p"] = t["fn"](paths, opts, od)
            except ToolError as e: res["e"] = str(e)
            except Exception: res["e"] = "Processing failed. The file may be corrupt, protected or unsupported."
        th = threading.Thread(target=run); th.start(); th.join(150)
        if th.is_alive(): raise ToolError("Processing took too long and was cancelled.")
        if "e" in res: raise ToolError(res["e"])
        for p in paths: os.remove(p)
        return jsonify(url=f"/download/{job}/{os.path.basename(res['p'])}", name=os.path.basename(res["p"]), size=os.path.getsize(res["p"]))
    except ToolError as e:
        shutil.rmtree(jd, ignore_errors=True); return jsonify(error=str(e)), 400

@app.route("/download/<job>/<name>")
def download(job, name):
    if not (job.isalnum() and len(job) == 32) or "/" in name or ".." in name: abort(404)
    p = os.path.join(WORK, job, "out", name)
    if not os.path.isfile(p): abort(404)
    return send_file(p, as_attachment=True, download_name=name)

@app.route("/robots.txt")
def robots(): return Response(f"User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /download/\nSitemap: {BASE()}/sitemap.xml\n", mimetype="text/plain")

@app.route("/sitemap.xml")
def sitemap():
    urls = [""] + ["all-tools", "guides", "contact-us"] + list(PAGES) + list(TOOLS) + ["guides/" + g["slug"] for g in GUIDES]
    x = "".join(f"<url><loc>{BASE()}/{u}</loc></url>" for u in urls)
    return Response(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{x}</urlset>', mimetype="application/xml")

@app.errorhandler(404)
def nf(e): return render_template("404.html"), 404
@app.errorhandler(413)
def big(e): return jsonify(error=f"File too large. Maximum is {os.getenv('MAX_UPLOAD_MB','50')} MB."), 413
@app.after_request
def sec(r):
    r.headers.update({"X-Content-Type-Options": "nosniff", "X-Frame-Options": "SAMEORIGIN", "Referrer-Policy": "strict-origin-when-cross-origin"}); return r

if __name__ == "__main__": app.run(debug=True)
