
import os
import uuid
import subprocess
from pathlib import Path
from datetime import datetime

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse


app = FastAPI(title="Markdown 2 PDF API")


# Permite que o frontend comunique com a API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Pasta onde ficam guardados os documentos PDF.
PDF_DIR = Path(os.getenv("PDF_DIR", "/app/pdfs"))
PDF_DIR.mkdir(parents=True, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "Markdown 2 PDF API",
        "status": "online"
    }


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.post("/api/convert")
async def convert_markdown(
    file: UploadFile = File(None),
    markdown: str = Form(None),
    output_format: str = Form("report")
):
    # Verificar se o formato escolhido é suportado.
    if output_format not in ["report", "beamer"]:
        raise HTTPException(
            status_code=400,
            detail="Formato inválido. Escolha report ou beamer."
        )

    # Obter o conteúdo enviado pelo utilizador.
    if file is not None:

        if not file.filename or not file.filename.lower().endswith(".md"):
            raise HTTPException(
                status_code=400,
                detail="O ficheiro deve ter extensão .md"
            )

        content = await file.read()

        if len(content) > 2 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="Ficheiro superior a 2 MB."
            )

        try:
            markdown_text = content.decode("utf-8")
        except UnicodeDecodeError:
            raise HTTPException(
                status_code=400,
                detail="O ficheiro deve utilizar codificação UTF-8."
            )

    elif markdown and markdown.strip():

        markdown_text = markdown

        if len(markdown_text.encode("utf-8")) > 2 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="O texto Markdown não pode ultrapassar 2 MB."
            )

    else:
        raise HTTPException(
            status_code=400,
            detail="Envie um ficheiro Markdown ou introduza texto."
        )

    # Criar um identificador para evitar conflitos entre documentos.
    document_id = str(uuid.uuid4())

    input_path = PDF_DIR / f"{document_id}.md"
    output_path = PDF_DIR / f"documento-{document_id}.pdf"

    try:
        # Guardar temporariamente o conteúdo Markdown.
        input_path.write_text(markdown_text, encoding="utf-8")

        # Preparar o comando que vai executar a conversão com Pandoc.
        command = [
            "pandoc",
            str(input_path),
            "-o", str(output_path),
            "--pdf-engine=xelatex",
            "-V", "geometry:margin=2.5cm",
            "-V", "colorlinks=true"
        ]

        # Definir as opções específicas do formato escolhido.
        if output_format == "beamer":
            command.extend([
                "-t", "beamer",
                "-V", "theme:Madrid"
            ])
        else:
            command.extend([
                "-V", "fontsize=11pt"
            ])

        # Executar o Pandoc e aguardar pelo resultado.
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=120
        )

        if result.returncode != 0:
            raise HTTPException(
                status_code=500,
                detail="Erro na conversão: " + result.stderr[-2000:]
            )

        if not output_path.is_file():
            raise HTTPException(
                status_code=500,
                detail="O PDF não foi criado."
            )

        # Enviar o PDF convertido para o utilizador.
        return FileResponse(
            output_path,
            media_type="application/pdf",
            filename=f"documento-{document_id}.pdf"
        )

    except subprocess.TimeoutExpired:
        raise HTTPException(
            status_code=504,
            detail="Tempo limite excedido durante a conversão."
        )

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Erro interno: {str(error)}"
        )

    finally:
        # Apagar o Markdown temporário, mantendo o PDF guardado.
        if input_path.exists():
            input_path.unlink()


@app.get("/api/history")
def get_history():
    # Procurar os PDFs existentes na pasta.
    history = []

    for pdf in PDF_DIR.glob("*.pdf"):
        stat = pdf.stat()

        history.append({
            "filename": pdf.name,
            "size": stat.st_size,
            "date": datetime.fromtimestamp(
                stat.st_mtime
            ).strftime("%d/%m/%Y %H:%M:%S"),
            "timestamp": stat.st_mtime
        })

    # Mostrar primeiro os documentos mais recentes.
    history.sort(
        key=lambda document: document["timestamp"],
        reverse=True
    )

    # O timestamp serve apenas para ordenar os documentos.
    for document in history:
        document.pop("timestamp")

    return {
        "total": len(history),
        "files": history
    }


@app.get("/api/download/{filename}")
def download_pdf(filename: str):
    # Verificar o nome antes de procurar o ficheiro.
    if not filename.endswith(".pdf") or Path(filename).name != filename:
        raise HTTPException(
            status_code=400,
            detail="Nome de ficheiro inválido."
        )

    pdf_path = PDF_DIR / filename

    if not pdf_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="PDF não encontrado."
        )

    # Devolver o PDF para descarregamento.
    return FileResponse(
        path=str(pdf_path),
        media_type="application/pdf",
        filename=filename
    )
