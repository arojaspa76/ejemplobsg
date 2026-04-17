FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PORT=8501

WORKDIR /app

COPY requirements.txt .
RUN pip install --upgrade pip setuptools wheel && \
    pip install -r requirements.txt

COPY app.py .
COPY src ./src

EXPOSE 8501

CMD ["sh", "-c", "streamlit run app.py --server.headless true --server.address 0.0.0.0 --server.port ${PORT}"]

