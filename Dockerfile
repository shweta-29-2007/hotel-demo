FROM python:3.12-slim
WORKDIR /app
COPY q1.py .
CMD [ "python","q1.py" ]