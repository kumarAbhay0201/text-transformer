document.addEventListener('DOMContentLoaded', () => {
  const toggleButton = document.getElementById('toggleApiKey');
  const apiKeyInput = document.getElementById('apiKey');
  const charCount = document.getElementById('charCount');
  const inputText = document.getElementById('inputText');
  const transformButton = document.getElementById('transformBtn');
  const copyButtons = document.querySelectorAll('.copy-btn');

  const outputMap = {
    instagramOutput: document.getElementById('instagramOutput'),
    facebookOutput: document.getElementById('facebookOutput'),
    linkedinOutput: document.getElementById('linkedinOutput'),
    xOutput: document.getElementById('xOutput'),
    redditOutput: document.getElementById('redditOutput'),
    redditTitleOutput: document.getElementById('redditTitleOutput'),
    threadsOutput: document.getElementById('threadsOutput')
  };

  const updateCounter = () => {
    if (charCount && inputText) {
      charCount.textContent = `${inputText.value.length} / 1000`;
    }
  };

  const resetOutputs = () => {
    Object.values(outputMap).forEach((element) => {
      if (element) {
        element.textContent = 'Waiting for your polished post…';
        element.classList.add('empty-state');
      }
    });
  };

  const setOutputValue = (key, value) => {
    const element = outputMap[key];
    if (!element) {
      return;
    }

    element.textContent = value || 'No transformed text returned.';
    element.classList.remove('empty-state', 'skeleton-stack');
    element.innerHTML = element.textContent;
  };

  const showLoadingSkeletons = () => {
    Object.values(outputMap).forEach((element) => {
      if (!element) {
        return;
      }

      element.classList.add('skeleton-stack', 'empty-state');
      element.innerHTML = `
        <div class="skeleton-line medium"></div>
        <div class="skeleton-line short"></div>
      `;
    });

    if (transformButton) {
      transformButton.disabled = true;
      transformButton.textContent = 'Transforming...';
    }
  };

  const hideLoadingSkeletons = () => {
    if (transformButton) {
      transformButton.disabled = false;
      transformButton.textContent = 'Transform';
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

  copyButtons.forEach((button) => {
    button.addEventListener('click', async () => {
      const targetId = button.dataset.copyTarget;
      const element = document.getElementById(targetId);
      const text = element?.textContent?.trim();

      if (!text) {
        return;
      }

      try {
        await navigator.clipboard.writeText(text);
        button.textContent = 'Copied';
        setTimeout(() => {
          button.textContent = 'Copy';
        }, 1200);
      } catch (error) {
        button.textContent = 'Copy failed';
        setTimeout(() => {
          button.textContent = 'Copy';
        }, 1200);
      }
    });
  });

  if (transformButton) {
    transformButton.addEventListener('click', async () => {
      const text = inputText?.value?.trim() || '';
      const apiKey = apiKeyInput?.value?.trim() || '';

      if (!text) {
        resetOutputs();
        return;
      }

      showLoadingSkeletons();

      try {
        const response = await fetch('/api/transform', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ message: text, key: apiKey })
        });

        const data = await response.json();
        if (!response.ok) {
          throw new Error(data.detail || 'Unable to transform text.');
        }

        setOutputValue('instagramOutput', data.instagram);
        setOutputValue('facebookOutput', data.facebook);
        setOutputValue('linkedinOutput', data.linkedin);
        setOutputValue('xOutput', data.x);
        setOutputValue('redditOutput', data.reddit);
        setOutputValue('redditTitleOutput', data.reddit_title);
        setOutputValue('threadsOutput', data.threads);
      } catch (error) {
        resetOutputs();
        if (outputMap.instagramOutput) {
          outputMap.instagramOutput.textContent = error.message || 'Unable to transform text.';
          outputMap.instagramOutput.classList.remove('empty-state');
        }
      } finally {
        hideLoadingSkeletons();
      }
    });
  }
});
