// RETAIL DATA PROCESSING PORTAL

// =====================================
// 1. NAVIGATION FUNCTIONALITY
// =====================================

const navButtons = document.querySelectorAll(".nav-btn");
const pages = document.querySelectorAll(".page");

navButtons.forEach(button => {

    button.addEventListener("click", () => {

        navButtons.forEach(btn => {
            btn.classList.remove("active");
        });

        pages.forEach(page => {
            page.classList.remove("active");
        });

        button.classList.add("active");

        const pageId = button.dataset.page;

        document.getElementById(pageId)
            .classList.add("active");

        // Load execution history

        if (pageId === "history") {

            loadExecutionHistory();

        }

    });

});


// =====================================
// 2. CSV FILE SELECTION
// =====================================

const csvFiles = document.getElementById("csvFiles");
const fileList = document.getElementById("fileList");
const dropArea = document.getElementById("dropArea");

function displayFiles(files) {

    fileList.innerHTML = "";

    Array.from(files).forEach(file => {

        const fileItem = document.createElement("div");

        fileItem.classList.add("file-item");

        const fileSize = (file.size / (1024 * 1024))
            .toFixed(2);

        fileItem.textContent =
            `${file.name} - ${fileSize} MB`;

        fileList.appendChild(fileItem);

    });

}


// =====================================
// 3. CSV FILE VALIDATION
// =====================================

function validateFiles(files) {

    for (const file of files) {

        if (!file.name.toLowerCase().endsWith(".csv")) {

            alert("Please upload CSV files only.");

            csvFiles.value = "";
            fileList.innerHTML = "";

            return false;

        }

    }

    return true;

}


csvFiles.addEventListener("change", () => {

    if (validateFiles(csvFiles.files)) {

        displayFiles(csvFiles.files);

    }

});


// =====================================
// 4. DRAG AND DROP FUNCTIONALITY
// =====================================

dropArea.addEventListener("dragover", event => {

    event.preventDefault();

    dropArea.classList.add("dragover");

});


dropArea.addEventListener("dragleave", () => {

    dropArea.classList.remove("dragover");

});


dropArea.addEventListener("drop", event => {

    event.preventDefault();

    dropArea.classList.remove("dragover");

    if (isProcessing) return;

    const files = event.dataTransfer.files;

    if (validateFiles(files)) {

        csvFiles.files = files;

        displayFiles(files);

    }

});


// =====================================
// 5. UPLOAD FORM ELEMENTS
// =====================================

const uploadForm = document.getElementById("uploadForm");
const datasetType = document.getElementById("datasetType");
const statusMessage = document.getElementById("statusMessage");
const progressBar = document.getElementById("progressBar");
const pipelineSteps = document.querySelectorAll(".pipeline-steps li");

const uploadButton = uploadForm.querySelector(
    'button[type="submit"]'
);

let isProcessing = false;


// =====================================
// 6. RESET PIPELINE STATUS
// =====================================

function resetPipeline() {

    progressBar.style.width = "0%";

    pipelineSteps.forEach(step => {

        step.classList.remove("completed");

    });

}


// =====================================
// 7. READ API RESPONSE
// =====================================

async function readResponse(response) {

    const contentType =
        response.headers.get("content-type") || "";

    if (!contentType.includes("application/json")) {

        throw new Error(
            `Unexpected server response (HTTP ${response.status}).`
        );

    }

    const result = await response.json();

    if (!response.ok || result.status !== "Success") {

        throw new Error(
            result.message || "Processing failed!"
        );

    }

    return result;

}


// =====================================
// 8. CSV UPLOAD AND AUTOMATION
// =====================================

uploadForm.addEventListener("submit", async event => {

    event.preventDefault();

    if (isProcessing) return;

    if (csvFiles.files.length === 0) {

        alert("Please select a CSV file.");

        return;

    }

    if (!validateFiles(csvFiles.files)) {

        return;

    }

    if (
        datasetType.value === "all" &&
        csvFiles.files.length !== 4
    ) {

        alert("Please select all four CSV files.");

        return;

    }

    if (
        datasetType.value !== "all" &&
        csvFiles.files.length !== 1
    ) {

        alert("Please select only one CSV file.");

        return;

    }

    resetPipeline();

    const formData = new FormData(uploadForm);

    isProcessing = true;

    uploadButton.disabled = true;
    orderButton.disabled = true;
    csvFiles.disabled = true;
    datasetType.disabled = true;

    uploadButton.textContent = "Processing...";

    statusMessage.style.color = "#2563eb";

    statusMessage.textContent =
        "Processing datasets. Please wait. Do not close this page.";

    try {

        const response = await fetch("/upload", {

            method: "POST",
            body: formData

        });

        const result = await readResponse(response);


        // =====================================
        // 9. SUCCESS STATUS
        // =====================================

        progressBar.style.width = "100%";

        pipelineSteps.forEach(step => {

            step.classList.add("completed");

        });

        statusMessage.style.color = "#16a34a";

        statusMessage.textContent =
            `Automation completed successfully! ` +
            `Total Records: ${Number(result.total_records).toLocaleString("en-IN")} | ` +
            `Execution Time: ${result.execution_time} minutes`;

        uploadForm.reset();

        fileList.innerHTML = "";

    } catch (error) {

        // =====================================
        // 10. ERROR STATUS
        // =====================================

        statusMessage.style.color = "#dc2626";

        statusMessage.textContent =
            `Error: ${error.message}`;

        progressBar.style.width = "0%";

    } finally {

        isProcessing = false;

        uploadButton.disabled = false;
        orderButton.disabled = false;
        csvFiles.disabled = false;
        datasetType.disabled = false;

        uploadButton.textContent = "Upload & Process";

        loadExecutionHistory();

    }

});


// =====================================
// 11. MANUAL ORDER FORM ELEMENTS
// =====================================

const orderForm = document.getElementById("orderForm");

const orderButton = orderForm.querySelector(
    'button[type="submit"]'
);

const orderStatus = document.createElement("p");

orderStatus.style.marginTop = "15px";
orderStatus.style.fontWeight = "600";
orderStatus.style.lineHeight = "1.8";

orderStatus.setAttribute("role", "status");

orderForm.appendChild(orderStatus);


// =====================================
// 12. MANUAL ORDER SUBMISSION
// =====================================

orderForm.addEventListener("submit", async event => {

    event.preventDefault();

    if (isProcessing) {

        alert("Pipeline is already running!");

        return;

    }

    const formData = new FormData(orderForm);

    isProcessing = true;

    orderButton.disabled = true;
    uploadButton.disabled = true;

    orderButton.textContent = "Processing Order...";

    orderStatus.style.color = "#2563eb";

    orderStatus.textContent =
        "Processing order. Please wait. Do not close this page.";

    try {

        // Send order to Flask backend

        const response = await fetch("/manual-order", {

            method: "POST",
            body: formData

        });

        const result = await readResponse(response);


        // =====================================
        // 13. MANUAL ORDER SUCCESS STATUS
        // =====================================

        orderStatus.style.color = "#16a34a";

        orderStatus.textContent =
            `Order added successfully! | ` +
            `Order ID: ${result.order_id} | ` +
            `Net Sales: ${Number(result.net_sales).toLocaleString("en-IN")} | ` +
            `Profit: ${Number(result.profit).toLocaleString("en-IN")} | ` +
            `Total Records: ${Number(result.total_records).toLocaleString("en-IN")} | ` +
            `Execution Time: ${result.execution_time} minutes`;

        orderForm.reset();

    } catch (error) {

        // =====================================
        // 14. MANUAL ORDER ERROR STATUS
        // =====================================

        orderStatus.style.color = "#dc2626";

        orderStatus.textContent =
            `Error: ${error.message}`;

    } finally {

        // Reset form buttons

        isProcessing = false;

        orderButton.disabled = false;
        uploadButton.disabled = false;

        orderButton.textContent = "Submit Order";

        loadExecutionHistory();

    }

});


// =====================================
// 15. EXECUTION HISTORY ELEMENT
// =====================================

const historyBody = document.getElementById("historyBody");


// =====================================
// 16. DISPLAY HISTORY MESSAGE
// =====================================

function showHistoryMessage(message) {

    if (!historyBody) return;

    historyBody.innerHTML = "";

    const row = document.createElement("tr");
    const cell = document.createElement("td");

    cell.colSpan = 6;

    cell.textContent = message;

    cell.style.textAlign = "center";
    cell.style.padding = "20px";

    row.appendChild(cell);

    historyBody.appendChild(row);

}


// =====================================
// 17. LOAD EXECUTION HISTORY
// =====================================

async function loadExecutionHistory() {

    if (!historyBody) return;

    showHistoryMessage("Loading execution history...");

    try {

        const response = await fetch("/history", {

            cache: "no-store"

        });

        const result = await readResponse(response);

        const history = result.history;

        historyBody.innerHTML = "";

        if (!Array.isArray(history) || history.length === 0) {

            showHistoryMessage(
                "No execution history available."
            );

            return;

        }


        // =====================================
        // 18. DISPLAY HISTORY RECORDS
        // =====================================

        history.forEach(record => {

            const row = document.createElement("tr");

            const values = [

                record.timestamp,

                record.execution_type,

                record.status,

                record.total_records == null
                    ? "-"
                    : Number(record.total_records)
                        .toLocaleString("en-IN"),

                record.execution_time == null
                    ? "-"
                    : `${record.execution_time} min`,

                record.message || "-"

            ];

            values.forEach((value, index) => {

                const cell = document.createElement("td");

                cell.textContent = value ?? "-";

                // Status formatting

                if (index === 2) {

                    cell.style.fontWeight = "600";

                    cell.style.color =
                        record.status === "Success"
                            ? "#16a34a"
                            : "#dc2626";

                }

                row.appendChild(cell);

            });

            historyBody.appendChild(row);

        });

    } catch (error) {

        showHistoryMessage(
            `Unable to load history: ${error.message}`
        );

    }

}