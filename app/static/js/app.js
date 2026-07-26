document.addEventListener('DOMContentLoaded', () => {
  const toggleButton = document.getElementById('toggleApiKey');
  const apiKeyInput = document.getElementById('apiKey');
  const charCount = document.getElementById('charCount');
  const inputText = document.getElementById('inputText');
  const output = document.getElementById('outputText');
  const transformButton = document.getElementById('transformBtn');

  const updateCounter = () => {
    if (charCount && inputText) {
      charCount.textContent = `${inputText.value.length} / 1000`;
    }
  };

  if (toggleButton && apiKeyInput) {
    toggleButton.addEventListener('click', () => {
      const isHidden = apiKeyInput.type === 'password';
      apiKeyInput.type = isHidden ? 'text' : 'password';
      toggleButton.innerHTML = isHidden
        ? '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 3l18 18"></path><path d="M10.6 10.6A3 3 0 0 0 13.4 13.4"></path><path d="M9 5.3A10.7 10.7 0 0 1 12 5c6.5 0 10 7 10 7a18.6 18.6 0 0 1-4.2 5.2"></path><path d="M6.2 6.2A17.8 17.8 0 0 0 2 12s3.5 7 10 7a10.7 10.7 0 0 0 3.8-.7"></path></svg>'
        : '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12Z"></path><circle cx="12" cy="12" r="3"></circle></svg>';
      toggleButton.setAttribute('aria-label', isHidden ? 'Hide API key' : 'Show API key');
    });
  }

  if (inputText) {
    inputText.addEventListener('input', updateCounter);
    updateCounter();
  }

  if (transformButton) {
    transformButton.addEventListener('click', async () => {
      const text = inputText?.value || '';

      try {
        const response = await fetch('/api/transform', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ text })
        });

        const data = await response.json();
        if (output) {
          output.textContent = data.transformed_text;
        }
      } catch (error) {
        if (output) {
          output.textContent = 'Unable to transform text.';
        }
      }
    });
  }
});
