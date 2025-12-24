document.getElementById('detectButton').addEventListener('click', async () => {
    const linkInput = document.getElementById('linkInput').value;
    const resultElement = document.getElementById('result');
    resultElement.textContent = 'Detecting...';

    try {
        const response = await fetch('/detect', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ link: linkInput })
        });

        const data = await response.json();
        if (data.is_phishing) {
            resultElement.textContent = 'Result: Phishing Link!';
            resultElement.style.color = 'red';
        } else {
            resultElement.textContent = 'Result: Safe Link.';
            resultElement.style.color = 'green';
        }
    } catch (error) {
        console.error('Error:', error);
        resultElement.textContent = 'Error during detection.';
        resultElement.style.color = 'black';
    }
});
