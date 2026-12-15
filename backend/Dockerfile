FROM python:3.12-slim
WORKDIR /app

#Instalar Pandoc e dependencias LaTex

RUN apt-get update && apt-get install -y --no-install-recommends \
    pandoc \
    texlive-xetex \
    texlive-fonts-recommended \
    texlive-plain-generic \
    lmodern \
    fonts-liberation

#Instalar dependencias Python  
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

#Copiar aplicação
COPY . .

#Criar directorio dos PDFs
RUN mkdir -p /app/pdfs

ENV PDF_DIR=/app/pdfs

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
