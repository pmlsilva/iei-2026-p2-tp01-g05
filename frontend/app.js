
const editor = document.getElementById("editor");
const preview = document.getElementById("preview");
const fileInput = document.getElementById("fileInput");
const status = document.getElementById("status");
const convertBtn = document.getElementById("convertBtn");

// Pré-visualização em tempo real
function updatePreview() {

    const html = marked.parse(editor.value);

    preview.innerHTML = DOMPurify.sanitize(html);
}

editor.addEventListener("input", updatePreview);

// Carregar ficheiro Markdown
fileInput.addEventListener("change", function (event) {

    const file = event.target.files[0];

    if (!file) return;

    if (!file.name.toLowerCase().endsWith(".md")) {
        status.textContent = "Selecione um ficheiro .md";
        return;
    }

    const reader = new FileReader();

    reader.onload = function (e) {
        editor.value = e.target.result;
        updatePreview();
        status.textContent = "Ficheiro carregado!";
    };

    reader.onerror = function () {
        status.textContent = "Erro ao ler o ficheiro.";
    };

    reader.readAsText(file, "UTF-8");
});

// Converter Markdown para PDF
convertBtn.addEventListener("click", async function () {

    const markdown = editor.value;

    if (!markdown.trim()) {
        status.textContent = "Introduza algum conteúdo Markdown.";
        return;
    }

    const formData = new FormData();

    formData.append("markdown", markdown);
    formData.append(
        "output_format",
        document.getElementById("format").value
    );

    status.textContent = "A gerar PDF...";
    convertBtn.disabled = true;

    try {

        const response = await fetch("/api/convert", {
            method: "POST",
            body: formData
        });

        if (!response.ok) {

            const error = await response.json();

            throw new Error(
                error.detail || "Erro na conversão."
            );
        }

        const blob = await response.blob();

        const url = window.URL.createObjectURL(blob);

        const link = document.createElement("a");

        link.href = url;
        link.download = "documento.pdf";

        document.body.appendChild(link);
        link.click();
        link.remove();

        window.URL.revokeObjectURL(url);

        status.textContent = "PDF gerado com sucesso!";
        await loadHistory();

    } catch (error) {

        status.textContent = "Erro: " + error.message;

    } finally {

        convertBtn.disabled = false;
    }
});

// Limpar editor
document.getElementById("clearBtn")
    .addEventListener("click", function () {

        editor.value = "";
        fileInput.value = "";
        updatePreview();

        status.textContent = "Editor limpo.";
    });

// Inicializar pré-visualização
updatePreview();

// Carregar histórico de PDFs
// Carregar histórico de PDFs
async function loadHistory() {

    const historyDiv = document.getElementById("history");

    historyDiv.textContent = "A carregar histórico...";

    try {

        const response = await fetch("/api/history");

        if (!response.ok) {
            throw new Error("Não foi possível carregar o histórico.");
        }

        const data = await response.json();

        historyDiv.replaceChildren();

        if (data.files.length === 0) {

            const message = document.createElement("p");
            message.textContent = "Ainda não existem PDFs convertidos.";

            historyDiv.appendChild(message);
            return;
        }

        data.files.forEach(file => {

            const item = document.createElement("div");
            item.className = "history-item";

            // Nome clicável para descarregar
            const name = document.createElement("a");

            name.textContent = "📄 " + file.filename;

            name.href = "/api/download/" +
                encodeURIComponent(file.filename);

            name.download = file.filename;
            name.className = "file-download";

            // Data e tamanho
            const date = document.createElement("small");

            date.textContent =
                "Data: " + file.date +
                " | Tamanho: " + formatSize(file.size);

            item.appendChild(name);
            item.appendChild(date);

            historyDiv.appendChild(item);

        });

    } catch (error) {

        historyDiv.textContent = error.message;

    }
}


// Converter tamanho para KB ou MB
function formatSize(bytes) {

    if (bytes < 1024) {
        return bytes + " bytes";
    }

    if (bytes < 1024 * 1024) {
        return (bytes / 1024).toFixed(2) + " KB";
    }

    return (bytes / (1024 * 1024)).toFixed(2) + " MB";
}


// Atualizar histórico manualmente
document.getElementById("refreshHistory")
    .addEventListener("click", loadHistory);


// Carregar histórico quando abrir a aplicação
loadHistory();
