# Ajan servisi ve sahte Terminal Yönetim API'si aynı imajdan çalışır (bkz. docker-compose.yml).
# Kurulum deseni uv'nin resmi Docker kılavuzundandır: https://docs.astral.sh/uv/guides/integration/docker/
#
# Not: bu dosya Docker kurulu olmayan bir makinede yazıldı; imaj henüz derlenip denenmedi
# (bkz. docs/YAYIN.md).

FROM python:3.12-slim-trixie

# uv sürümü sabitlenir; kilit dosyası bu sürümle üretildi.
COPY --from=ghcr.io/astral-sh/uv:0.11.6 /uv /uvx /bin/

ENV UV_NO_DEV=1 \
    UV_LINK_MODE=copy \
    UV_COMPILE_BYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Önce yalnızca bağımlılıklar: kaynak değişse de bu katman önbellekten gelir.
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=uv.lock,target=uv.lock \
    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    uv sync --frozen --no-install-project

COPY pyproject.toml uv.lock README.md ./
COPY src ./src
COPY firms ./firms

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked

ENV PATH="/app/.venv/bin:$PATH"

# Kök kullanıcıyla çalışmaz; veri ve denetim kaydı /app/data altına yazılır.
RUN useradd --create-home app && mkdir -p /app/data/audit && chown -R app:app /app/data
USER app

EXPOSE 8200
CMD ["posagent", "serve", "--firm", "demo_a", "--host", "0.0.0.0", "--port", "8200"]
