FROM python:3.11-slim
RUN apt-get update && apt-get install -y --no-install-recommends \
    libreoffice-writer libreoffice-calc libreoffice-impress \
    tesseract-ocr tesseract-ocr-eng ghostscript curl ca-certificates fonts-noto-core fonts-noto-ui-core \
    && rm -rf /var/lib/apt/lists/*
RUN TD=$(dirname $(find /usr/share -name eng.traineddata | head -1)) && curl -fsSL -o $TD/urd.traineddata https://raw.githubusercontent.com/tesseract-ocr/tessdata_fast/main/urd.traineddata && test $(stat -c%s $TD/urd.traineddata) -gt 100000 && echo $TD
ENV TESSDATA_PREFIX=/usr/share/tesseract-ocr/5/tessdata
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD gunicorn app:app --bind 0.0.0.0:${PORT:-8000} --workers 2 --threads 4 --timeout 180
