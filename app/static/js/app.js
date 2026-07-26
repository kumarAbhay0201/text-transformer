document.getElementById('transformBtn').addEventListener('click', async () => {
  const text = document.getElementById('inputText').value;
  const output = document.getElementById('outputText');

  try {
    const response = await fetch('/api/transform', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text })
    });

    const data = await response.json();
    output.textContent = data.transformed_text;
  } catch (error) {
    output.textContent = 'Unable to transform text.';
  }
});
