FROM python:3.11-slim
WORKDIR /app
COPY src/ src/
COPY portal/ portal/
USER 65534
EXPOSE 8000
CMD ["python", "-m", "http.server", "8000", "--directory", "portal"]
