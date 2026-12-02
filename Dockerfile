### CONTRUCCION docker build
FROM python:3.12-slim

WORKDIR /app

COPY main.py .


## EJECUCION docker run
CMD ["python", "main.py"]
