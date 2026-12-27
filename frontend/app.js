
const API_BASE_URL = "https://documind-elg4.onrender.com";

// Get HTML elements
const pdfFile = document.getElementById("pdfFile");
const fileName = document.getElementById("fileName");
const uploadBtn = document.getElementById("uploadBtn");
const uploadStatus = document.getElementById("uploadStatus");

const questionInput = document.getElementById("questionInput");
const askBtn = document.getElementById("askBtn");
const askStatus = document.getElementById("askStatus");

const answerSection = document.getElementById("answerSection");
const answerText = document.getElementById("answerText");
const sources = document.getElementById("sources");
const responseTime = document.getElementById("responseTime");
// Document management elements
const documentsList = document.getElementById("documentsList");
const documentsStatus = document.getElementById("documentsStatus");
const refreshDocumentsBtn = document.getElementById("refreshDocumentsBtn");
const documentSelect = document.getElementById("documentSelect");


// Display selected PDF filename
pdfFile.addEventListener("change", () => {
    const file = pdfFile.files[0];

    if (file) {
        fileName.textContent = `Selected: ${file.name}`;
        uploadStatus.textContent = "";
    } else {
        fileName.textContent = "";
    }
});


// Upload PDF to FastAPI
uploadBtn.addEventListener("click", async () => {
    const file = pdfFile.files[0];

    if (!file) {
        uploadStatus.textContent = "Please select a PDF first.";
        return;
    }

    if (file.type !== "application/pdf" &&
        !file.name.toLowerCase().endsWith(".pdf")) {
        uploadStatus.textContent = "Please select a valid PDF file.";
        return;
    }

    const formData = new FormData();
    formData.append("file", file);

    uploadBtn.disabled = true;
    uploadBtn.textContent = "Uploading...";
    uploadStatus.textContent = "Processing your document...";

    try {
        const response = await fetch(`${API_BASE_URL}/upload`, {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Upload failed.");
        }

        uploadStatus.textContent =
            `Success! ${data.filename} uploaded. ` +
            `${data.total_chunks} chunks processed.`;

        uploadStatus.style.color = "#22c55e";
        await loadDocuments();

    } catch (error) {
        uploadStatus.textContent = `Error: ${error.message}`;
        uploadStatus.style.color = "#f87171";
        await loadDocuments();

    } finally {
        uploadBtn.disabled = false;
        uploadBtn.textContent = "Upload Document";
    }
});


// Ask a question about uploaded documents
askBtn.addEventListener("click", async () => {
    const question = questionInput.value.trim();

    if (!question) {
        askStatus.textContent = "Please enter a question.";
        return;
    }

    askBtn.disabled = true;
    askBtn.textContent = "Generating...";
    askStatus.textContent = "Searching documents and generating an answer...";

    answerSection.classList.add("hidden");

    const startTime = performance.now();

    try {
        const response = await fetch(`${API_BASE_URL}/ask`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question,
                document_hash: documentSelect.value || null
            })
        });

        const data = await response.json();


        if (!response.ok) {
            throw new Error(data.detail || "Unable to generate answer.");
        }

        const elapsedTime =
            ((performance.now() - startTime) / 1000).toFixed(2);

        // Display formatted AI answer
        const rawAnswer = data.answer || "No answer generated.";

        const formattedAnswer = marked.parse(rawAnswer);

        answerText.innerHTML = DOMPurify.sanitize(formattedAnswer);

        // Render mathematical equations
        if (window.MathJax && window.MathJax.typesetPromise) {
            await window.MathJax.typesetPromise([answerText]);
        }

        // Display source documents and snippets
        // Display source documents and snippets
        sources.replaceChildren();

        const sourceList = Array.isArray(data.sources)
            ? data.sources
            : [];

        if (sourceList.length > 0) {

            sourceList.forEach((source) => {

                const sourceCard = document.createElement("div");
                sourceCard.className = "source-card";

                const heading = document.createElement("h4");
                heading.textContent =
                    `[${source.citation_id || "Source"}] ${source.filename || "Unknown document"}`;

                const chunkInfo = document.createElement("p");
                chunkInfo.textContent =
                    `Chunk: ${source.chunk_index ?? "N/A"}`;

                const snippet = document.createElement("p");
                snippet.className = "source-snippet";
                snippet.textContent = source.snippet || "No snippet available.";

                sourceCard.appendChild(heading);
                sourceCard.appendChild(chunkInfo);
                sourceCard.appendChild(snippet);

                sources.appendChild(sourceCard);
            });

        } else {
            sources.textContent = "No source documents available.";
        }

        // Display response time
        responseTime.textContent = `Response time: ${elapsedTime} seconds`;

        answerSection.classList.remove("hidden");
        askStatus.textContent = "";

    } catch (error) {
        askStatus.textContent = `Error: ${error.message}`;
        askStatus.style.color = "#f87171";

    } finally {
        askBtn.disabled = false;
        askBtn.textContent = "Generate Answer";
    }
});
// Fetch and display uploaded documents
async function loadDocuments() {

    documentsList.textContent = "Loading documents...";
    documentsStatus.textContent = "";

    try {
        const response = await fetch(`${API_BASE_URL}/documents`);

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Unable to load documents."
            );
        }

        documentsList.replaceChildren();
        // Populate the document selection dropdown
        documentSelect.replaceChildren();

        const allOption = document.createElement("option");
        allOption.value = "";
        allOption.textContent = "All uploaded documents";

        documentSelect.appendChild(allOption);

        data.documents.forEach((doc) => {
            const option = document.createElement("option");

            option.value = doc.file_hash;
            option.textContent = doc.filename;

            documentSelect.appendChild(option);
        });

        if (!data.documents || data.documents.length === 0) {
            documentsList.textContent = "No documents uploaded yet.";
            return;
        }

        data.documents.forEach((doc) => {

            const card = document.createElement("div");
            card.className = "document-card";

            const details = document.createElement("div");
            details.className = "document-details";

            const name = document.createElement("h4");
            name.textContent = doc.filename;

            const fileInfo = document.createElement("p");
            fileInfo.textContent = "PDF Document";

            const deleteBtn = document.createElement("button");
            deleteBtn.className = "delete-btn";
            deleteBtn.textContent = "Delete";

            deleteBtn.addEventListener("click", async () => {

                const confirmed = confirm(
                    `Are you sure you want to delete ${doc.filename}?`
                );

                if (!confirmed) {
                    return;
                }

                deleteBtn.disabled = true;
                deleteBtn.textContent = "Deleting...";

                try {
                    const deleteResponse = await fetch(
                        `${API_BASE_URL}/documents/${encodeURIComponent(doc.file_hash)}`,
                        {
                            method: "DELETE"
                        }
                    );

                    const deleteData = await deleteResponse.json();

                    if (!deleteResponse.ok) {
                        throw new Error(
                            deleteData.detail || "Unable to delete document."
                        );
                    }

                    documentsStatus.textContent =
                        `${doc.filename} deleted successfully.`;

                    documentsStatus.style.color = "#22c55e";

                    await loadDocuments();

                } catch (error) {

                    documentsStatus.textContent =
                        `Error: ${error.message}`;

                    documentsStatus.style.color = "#f87171";

                    deleteBtn.disabled = false;
                    deleteBtn.textContent = "Delete";
                }
            });

            details.appendChild(name);
            details.appendChild(fileInfo);

            card.appendChild(details);
            card.appendChild(deleteBtn);

            documentsList.appendChild(card);
        });

        documentsStatus.textContent =
            `Total uploaded documents: ${data.total_documents}`;

    } catch (error) {

        documentsList.textContent = "Unable to load documents.";

        documentsStatus.textContent =
            `Error: ${error.message}`;

        documentsStatus.style.color = "#f87171";
    }
}


// Refresh documents when the button is clicked
refreshDocumentsBtn.addEventListener("click", loadDocuments);


// Load documents when the application starts
loadDocuments();