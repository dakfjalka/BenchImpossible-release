FROM python:3.12-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg tesseract-ocr tesseract-ocr-eng && rm -rf /var/lib/apt/lists/*
RUN python -m pip install --no-cache-dir numpy==2.2.6 scipy==1.15.3 Pillow==11.2.1
WORKDIR /app
COPY data/ /app/data/
RUN chmod -R a+rX /app/data
