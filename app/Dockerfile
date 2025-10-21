# ======================
# Stage 1 — builder
# ======================
FROM python:3.11-slim AS builder
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential curl && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./
RUN pip wheel --no-cache-dir -w /wheels -r requirements.txt || \
    (pip install --no-cache-dir --index-url https://download.pytorch.org/whl/cpu torch && \
     pip wheel --no-cache-dir -w /wheels -r requirements.txt)

# ======================
# Stage 2 — runtime
# ======================
FROM python:3.11-slim AS runtime
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=7860 \
    APP_STORAGE=sql \
    DB_URL=sqlite:///./opengenserve.db

WORKDIR /app
COPY --from=builder /wheels /wheels
RUN pip install --no-cache-dir /wheels/*

COPY app ./app
EXPOSE 7860

HEALTHCHECK --interval=30s --timeout=5s --start-period=30s CMD \
  python - <<'PY' || exit 1
import sys, urllib.request
try:
    with urllib.request.urlopen('http://127.0.0.1:7860/health', timeout=2) as r:
        sys.exit(0 if r.status==200 else 1)
except Exception:
    sys.exit(1)
PY

CMD ["/bin/sh", "-lc", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-7860} --proxy-headers"]
