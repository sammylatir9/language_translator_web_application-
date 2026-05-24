const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

let recognition;

if (SpeechRecognition) {
    recognition = new SpeechRecognition();
    recognition.continuous = false;
    recognition.lang = "en-US";
    recognition.interimResults = false;

    recognition.onresult = function (event) {
        const transcript = event.results[0][0].transcript;

        console.log("🎤 Heard:", transcript);

        document.getElementById("textInput").value = transcript;
        document.getElementById("status").innerText = "✅ Speech captured";

        translateText(); // auto translate
    };

    recognition.onerror = function (event) {
        console.error("Speech error:", event.error);
        document.getElementById("status").innerText = "❌ " + event.error;
    };

} else {
    console.error("❌ SpeechRecognition not supported");
}

async function translateText() {
    const text = document.getElementById("textInput").value;
    const targetLang = document.getElementById("languageSelect").value;

    const response = await fetch("/translate", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            text: text,
            target_lang: targetLang
        })
    });

    const data = await response.json();

    document.getElementById("outputText").innerText = data.translation;
    document.getElementById("audioPlayer").src = data.audio_url;
}
function startRecording() {
    console.log("🎤 Mic button clicked"); // DEBUG

    if (!recognition) {
        alert("Speech recognition not supported");
        return;
    }

    const status = document.getElementById("status");
    status.innerText = "🎤 Listening...";

    recognition.start();
}