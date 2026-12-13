
import os
import uuid
import subprocess
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

app = FastAPI(title="Markdown to PDF API")

# Configuração CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

PDF_DIR = Path(os.getenv("PDF_DIR", "/app/pdfs"))
PDF_DIR.mkdir(parents=True, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "Markdown to PDF API",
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
    if output_format not in ["report", "beamer"]:
        raise HTTPException(
            status_code=400,
            detail="Formato inválido. Escolha report ou beamer."
        )

    # Receber o Markdown
    if file is not None:
        if not file.filename.lower().endswith(".md"):
            raise HTTPException(
                status_code=400,
                detail="O ficheiro deve ter extensão .md"
            )

        content = await file.read()

        if len(content) > 2 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="O ficheiro não pode ultrapassar 2 MB."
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

    # Identificador único
    document_id = str(uuid.uuid4())

    input_path = PDF_DIR / f"{document_id}.md"
    output_path = PDF_DIR / f"{document_id}.pdf"

    try:
        input_path.write_text(markdown_text, encoding="utf-8")

        # Configuração do Pandoc
        command = [
            "pandoc",
            str(input_path),
            "-o", str(output_path),
            "--pdf-engine=xelatex",
            "-V", "geometry:margin=2.5cm",
            "-V", "colorlinks=true"
        ]

        if output_format == "beamer":
            command.extend([
                "-t", "beamer",
                "-V", "theme:Madrid"
            ])
        else:
            command.extend([
                "-V", "fontsize=11pt"
            ])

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

        if not output_path.exists():
            raise HTTPException(
                status_code=500,
                detail="O PDF não foi criado."
            )

        return FileResponse(
            path=str(output_path),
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
        if input_path.exists():
            input_path.unlink()
