async function uploadFile() {
    let files = document.getElementById("fileInput").files;

    if (files.length === 0) {
        alert("Select at least one file");
        return;
    }

    for (let file of files) {
        let formData = new FormData();
        formData.append("file", file);

        await fetch("/upload", {
            method: "POST",
            body: formData
        });
    }

    // show uploaded file names
    let names = Array.from(files).map(f => f.name).join("\n");
    document.getElementById("uploadStatus").innerText =
        "Uploaded:\n" + names;
}


// ================= CHAT =================

function addMessage(text, type) {
    let chatBox = document.getElementById("chatBox");

    let msg = document.createElement("div");
    msg.className = "msg " + type;
    msg.innerText = text;

    chatBox.appendChild(msg);
    chatBox.scrollTop = chatBox.scrollHeight;
}


function resetChat() {
    document.getElementById("chatBox").innerHTML = "";
}


// typing animation
function typeMessage(text, type) {
    let chatBox = document.getElementById("chatBox");

    let msg = document.createElement("div");
    msg.className = "msg " + type;

    chatBox.appendChild(msg);

    let i = 0;
    function typing() {
        if (i < text.length) {
            msg.innerText += text.charAt(i);
            i++;
            chatBox.scrollTop = chatBox.scrollHeight;
            setTimeout(typing, 10);
        }
    }

    typing();
}


async function ask() {
    let input = document.getElementById("query");
    let sendBtn = document.getElementById("sendBtn");

    let query = input.value.trim();
    if (!query) return;

    addMessage(query, "user");
    input.value = "";

    sendBtn.disabled = true;

    addMessage("Generating...", "bot loading");

    try {
        // ✅ FILE FILTER LOGIC
        let fileFilter = null;

        if (query.toLowerCase().includes("file 1")) {
            fileFilter = 0;
        } else if (query.toLowerCase().includes("file 2")) {
            fileFilter = 1;
        }

        let res = await fetch("/query", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                query: query,
                file_filter: fileFilter
            })
        });

        let data = await res.json();

        let chatBox = document.getElementById("chatBox");
        chatBox.removeChild(chatBox.lastChild); // remove loading

        let answer = data.answer || "No answer";
        let sources = data.sources || [];

        let fullResponse = "🧠 " + answer;

        if (sources.length > 0) {
            fullResponse += "\n\n📄 Sources:\n";
            sources.slice(0, 3).forEach((s) => {
                fullResponse += "• " + s.substring(0, 120) + "...\n";
            });
        }

        typeMessage(fullResponse, "bot");

    } catch (error) {
        let chatBox = document.getElementById("chatBox");
        chatBox.removeChild(chatBox.lastChild);

        addMessage("⚠️ Error fetching response", "bot");
    }

    sendBtn.disabled = false;
}


// ENTER key
document.getElementById("query").addEventListener("keydown", function(e) {
    if (e.key === "Enter") {
        e.preventDefault();
        ask();
    }
});