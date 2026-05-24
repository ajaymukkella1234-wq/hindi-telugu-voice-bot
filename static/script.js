let recognition;
let lastBotReply = "";

const startBtn = document.getElementById("startBtn");
const stopBtn = document.getElementById("stopBtn");
const playBtn = document.getElementById("playBtn");
const transcriptText = document.getElementById("transcript");
const chatArea = document.getElementById("chatArea");

if ("webkitSpeechRecognition" in window) {
    recognition = new webkitSpeechRecognition();

    recognition.continuous = false;
    recognition.interimResults = false;

    // Hindi language works better for Hindi + Telugu mixed Roman words
    recognition.lang = "hi-IN";

    recognition.onstart = function () {
        transcriptText.innerText = "Listening... please speak now.";
    };

    recognition.onresult = function (event) {
        const userSpeech = event.results[0][0].transcript;
        transcriptText.innerText = userSpeech;

        addMessage("user", userSpeech);
        sendToBot(userSpeech);
    };

    recognition.onerror = function (event) {
        transcriptText.innerText = "Mic error: " + event.error;
    };

    recognition.onend = function () {
        console.log("Speech recognition ended.");
    };
} else {
    alert("Your browser does not support Speech Recognition. Please use Google Chrome.");
}

startBtn.addEventListener("click", function () {
    if (recognition) {
        recognition.start();
    }
});

stopBtn.addEventListener("click", function () {
    if (recognition) {
        recognition.stop();
    }
});

playBtn.addEventListener("click", function () {
    speakText(lastBotReply);
});

function addMessage(type, message) {
    const div = document.createElement("div");
    div.classList.add("message", type);

    if (type === "user") {
        div.innerHTML = `<b>User:</b> ${message}`;
    } else {
        div.innerHTML = `<b>Bot:</b> ${message}`;
    }

    chatArea.appendChild(div);
    chatArea.scrollTop = chatArea.scrollHeight;
}

function sendToBot(message) {
    fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            message: message
        })
    })
    .then(response => response.json())
    .then(data => {
        lastBotReply = data.reply;
        addMessage("bot", data.reply);
        speakText(data.reply);
    })
    .catch(error => {
        console.error("Error:", error);
    });
}

function speakText(text) {
    if (!text) {
        alert("No bot response to play.");
        return;
    }

    const speech = new SpeechSynthesisUtterance(text);

    // Hindi voice. Telugu mixed Roman words also readable.
    speech.lang = "hi-IN";
    speech.rate = 0.9;
    speech.pitch = 1;

    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(speech);
}