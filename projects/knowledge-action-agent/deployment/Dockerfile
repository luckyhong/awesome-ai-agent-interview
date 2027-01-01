# Local teaching image; base tag is not an immutable digest.
FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PYTHONUTF8=1
WORKDIR /app
COPY requirements-web.txt .
RUN python -m pip install --no-cache-dir -r requirements-web.txt \
    && mkdir -p /data && touch /data/.initialized && chown -R 10001:10001 /data
COPY academy_agent/*.py academy_agent/stage.txt academy_agent/*.html academy_agent/*.css academy_agent/*.js ./academy_agent/
COPY fixtures/week*.json ./fixtures/
USER 10001:10001
EXPOSE 8765
CMD ["python", "-m", "academy_agent.container_entry"]
