FROM python:3.13-slim
WORKDIR /app
COPY pyproject.toml ./
COPY opsforge_bridge ./opsforge_bridge
RUN pip install --no-cache-dir .
ENTRYPOINT ["opsforge"]
CMD ["doctor"]
