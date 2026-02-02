/**
 * WebText2Speech - Frontend
 */

document.addEventListener('DOMContentLoaded', () => {
    const textInput = document.getElementById('text-input');
    const charCurrent = document.getElementById('char-current');
    const convertBtn = document.getElementById('convert-btn');
    const audioSection = document.getElementById('audio-section');
    const audioPlayer = document.getElementById('audio-player');
    const downloadBtn = document.getElementById('download-btn');
    const errorMessage = document.getElementById('error-message');
    const voiceSelect = document.getElementById('voice-select');
    const speedInput = document.getElementById('speed-input');
    const speedValue = document.getElementById('speed-value');

    let currentAudioBlob = null;
    let currentAudioUrl = null;

    // Character counter
    textInput.addEventListener('input', () => {
        charCurrent.textContent = textInput.value.length.toLocaleString();
        hideError();
    });

    // Speed slider
    speedInput.addEventListener('input', () => {
        speedValue.textContent = parseFloat(speedInput.value).toFixed(1);
    });

    // Convert button
    convertBtn.addEventListener('click', async () => {
        const text = textInput.value.trim();
        if (!text) {
            showError('Please enter some text to convert to speech.');
            return;
        }
        await synthesizeSpeech(text);
    });

    // Download button
    downloadBtn.addEventListener('click', () => {
        if (currentAudioBlob) downloadAudio(currentAudioBlob);
    });

    // Ctrl+Enter shortcut
    textInput.addEventListener('keydown', (e) => {
        if (e.ctrlKey && e.key === 'Enter') {
            e.preventDefault();
            convertBtn.click();
        }
    });

    async function synthesizeSpeech(text) {
        setLoading(true);
        hideError();
        hideAudioSection();

        try {
            const formData = new FormData();
            formData.append('text', text);
            formData.append('voice', voiceSelect.value);
            formData.append('speed', speedInput.value);

            const response = await fetch('/synthesize', {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                const errorData = await response.json().catch(() => ({}));
                throw new Error(errorData.detail || `Server error: ${response.status}`);
            }

            const audioBlob = await response.blob();

            if (currentAudioUrl) URL.revokeObjectURL(currentAudioUrl);

            currentAudioBlob = audioBlob;
            currentAudioUrl = URL.createObjectURL(audioBlob);
            audioPlayer.src = currentAudioUrl;
            showAudioSection();

            try { await audioPlayer.play(); } catch (e) { }

        } catch (error) {
            console.error('Synthesis error:', error);
            showError(error.message || 'Failed to convert text to speech.');
        } finally {
            setLoading(false);
        }
    }

    function downloadAudio(blob) {
        const timestamp = new Date().toISOString().slice(0, 19).replace(/[:-]/g, '');
        const a = document.createElement('a');
        a.href = URL.createObjectURL(blob);
        a.download = `speech_${timestamp}.wav`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
    }

    function setLoading(isLoading) {
        convertBtn.disabled = isLoading;
        convertBtn.classList.toggle('loading', isLoading);
    }

    function showError(message) {
        errorMessage.textContent = message;
        errorMessage.classList.remove('hidden');
    }

    function hideError() {
        errorMessage.classList.add('hidden');
    }

    function showAudioSection() {
        audioSection.classList.remove('hidden');
    }

    function hideAudioSection() {
        audioSection.classList.add('hidden');
    }
});
