// HTML Elements ko select karna
const downloadBtn = document.getElementById('download-btn');
const videoUrlInput = document.getElementById('video-url');
const resultBox = document.getElementById('result-box');
const loading = document.getElementById('loading');
const errorMsg = document.getElementById('error-msg');
const successBox = document.getElementById('success-box');
const finalDownloadLink = document.getElementById('final-download-link');

// Button click event listener
downloadBtn.addEventListener('click', async () => {
    const url = videoUrlInput.value.trim();
    
    // Check agar input khali hai
    if (!url) {
        alert('Pehle ek valid URL paste karein bhai!');
        return;
    }

    // UI reset aur loader show karna
    resultBox.classList.remove('hidden');
    loading.classList.remove('hidden');
    errorMsg.classList.add('hidden');
    successBox.classList.add('hidden');

    try {
        // Python Backend (/download route) ko POST request bhejna
        const response = await fetch('/download', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ url: url })
        });

        const data = await response.json();
        loading.classList.add('hidden'); // Link check hone ke baad loader band

        if (response.ok && data.download_url) {
            // Success: Green button me download link attach karna aur dikhana
            finalDownloadLink.href = data.download_url;
            successBox.classList.remove('hidden');
        } else {
            // Backend ne link return nahi kiya ya koi error diya
            errorMsg.classList.remove('hidden');
        }
    } catch (err) {
        // Network ya server crash error
        loading.classList.add('hidden');
        errorMsg.classList.remove('hidden');
    }
});