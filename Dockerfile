FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml ./
COPY opsforge_bridge ./opsforge_bridge
RUN pip install --no-cache-dir .
COPY policies ./policies
COPY web ./web
EXPOSE 8080
CMD ["uvicorn","opsforge_bridge.api:app","--host","0.0.0.0","--port","8080"]
