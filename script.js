let predictionData = null;

async function uploadImage() {
    const fileInput = document.getElementById('imageUpload');
    if (!fileInput.files[0]) {
        alert("Please upload an image!");
        return;
    }

    const formData = new FormData();
    formData.append('file', fileInput.files[0]);

    const res = await fetch('/predict', { method: 'POST', body: formData });
    const data = await res.json();

    if (data.success) {
        predictionData = data.prediction;
        document.getElementById('result').innerHTML = `
            <h3>Prediction: 🌿 ${data.prediction.class}</h3>
            <p>Confidence: ${data.prediction.confidence}%</p>
            <p><b>Disease:</b> ${data.prediction.disease_info.name}</p>
            <p><b>Symptoms:</b> ${data.prediction.disease_info.symptoms}</p>
            <p><b>Treatment:</b> ${data.prediction.disease_info.treatment}</p>
            <p><b>Severity:</b> ${data.prediction.disease_info.severity}</p>
        `;
    } else {
        alert("Prediction failed: " + data.error);
    }
}

function stopWebcam() {
      if (videoStream) {
        videoStream.getTracks().forEach(track => track.stop());
        videoStream = null;
        document.getElementById('webcamContainer').style.display = 'none';
      }
    }


function showTreatment() {
    if (!predictionData) return alert("No prediction yet!");
    alert(`💊 Treatment Plan:\n${predictionData.disease_info.treatment}`);
}

function exportPlan() {
    if (!predictionData) return alert("Predict first!");
    const text = `
Plant Disease Detection Report
===============================
Disease: ${predictionData.class}
Confidence: ${predictionData.confidence}%
Symptoms: ${predictionData.disease_info.symptoms}
Treatment: ${predictionData.disease_info.treatment}
Severity: ${predictionData.disease_info.severity}
    `;
    const blob = new Blob([text], { type: 'text/plain' });
    const link = document.createElement('a');
    link.download = 'Treatment_Plan.txt';
    link.href = URL.createObjectURL(blob);
    link.click();
}

// 🎙️ Kannada Voice Assistant
function speakKannada(text) {
  if (!text || text.trim() === "") return;
  responsiveVoice.speak(text, "Kannada Female", { rate: 1.0 });
}

