const startBtn = document.getElementById("start-record");
const stopBtn = document.getElementById("stop-record");

const pitchDisplay = document.getElementById("pitch");
const confidenceDisplay = document.getElementById("confidence");
const minRangeDisplay = document.getElementById("min-range");
const maxRangeDisplay = document.getElementById("max-range");
const recommendationDisplay = document.getElementById("recommendation");

let mediaRecorder;
let audioChunks = [];

const API_BASE = "http://localhost:8000/api/v1";

async function fetchRange() {
    const res = await fetch(`${API_BASE}/range`);
    const data = await res.json();
    minRangeDisplay.textContent = `Min Pitch: ${data.min_pitch ?? "--"}`;
    maxRangeDisplay.textContent = `Max Pitch: ${data.max_pitch ?? "--"}`;
}

async function fetchRecommendation() {
    const res = await fetch(`${API_BASE}/recommendation`);
    const data = await res.json();
    recommendationDisplay.textContent = data.suggested_exercise;
}

function sendAudio(audioBlob) {
    const formData = new FormData();
    formData.append("file", audioBlob, "voice.webm");

    fetch(`${API_BASE}/analyze`, {
        method: "POST",
        body: formData
    })
    .then(res => res.json())
    .then(data => {
        pitchDisplay.textContent = `Pitch: ${data.pitch ?? "--"} Hz`;
        confidenceDisplay.textContent = `Confidence: ${data.confidence}`;
        fetchRange();
        fetchRecommendation();
    })
    .catch(err => console.error(err));
}

startBtn.addEventListener("click", async () => {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    mediaRecorder = new MediaRecorder(stream);
    audioChunks = [];

    mediaRecorder.ondataavailable = (event) => {
        if (event.data.size > 0) {
            audioChunks.push(event.data);
        }
    };

    mediaRecorder.onstop = () => {
        const audioBlob = new Blob(audioChunks, { type: "audio/webm" });
        sendAudio(audioBlob);
    };

    mediaRecorder.start();
    startBtn.disabled = true;
    stopBtn.disabled = false;
});

stopBtn.addEventListener("click", () => {
    mediaRecorder.stop();
    startBtn.disabled = false;
    stopBtn.disabled = true;
});