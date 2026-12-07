ARG PANTRY_IMAGE=ghcr.io/inumineq/pantry-mcp:0.2.0
FROM ${PANTRY_IMAGE}
USER root
ENV PANTRY_HOME_ASSISTANT_INGRESS=true
COPY start.py /app/start-home-assistant.py
ENTRYPOINT ["python", "/app/start-home-assistant.py"]
CMD ["pantry-mcp", "serve"]
