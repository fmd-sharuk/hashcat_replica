// crack.js — All DOM manipulation and form logic for HashCrack

document.addEventListener('DOMContentLoaded', () => {
  const hashInput    = document.getElementById('hash-input');
  const algoSelect   = document.getElementById('algo-select');
  const crackForm    = document.getElementById('crack-form');
  const crackBtn     = document.getElementById('crack-btn');
  const cardsPanel   = document.getElementById('cards-panel');
  const resultPanel  = document.getElementById('result-panel');
  const hashError    = document.getElementById('hash-error');
  const wordlistError = document.getElementById('wordlist-error');
  const uploadRadio  = document.getElementById('upload-radio');
  const fileInput    = document.getElementById('file-input');
  const fileInputWrapper = document.getElementById('file-input-wrapper');

  // All pre-loaded wordlist radios (name="wordlist_name")
  function getPreloadedRadios() {
    return document.querySelectorAll('input[name="wordlist_name"]');
  }

  // ── 8.1 Algorithm change handler ──────────────────────────────────────────
  // When CARDS selected: show #cards-panel
  // When standard algo: hide #cards-panel
  algoSelect.addEventListener('change', function () {
    cardsPanel.style.display = this.value === 'CARDS' ? 'block' : 'none';
  });

  // ── 8.2 Wordlist mutual exclusion ─────────────────────────────────────────
  // When any pre-loaded radio is selected: disable file input, clear its value
  getPreloadedRadios().forEach(radio => {
    radio.addEventListener('change', () => {
      fileInput.disabled = true;
      fileInput.value = '';
      fileInputWrapper.classList.add('disabled');
    });
  });

  // When upload radio is selected: enable file input, uncheck pre-loaded radios
  if (uploadRadio) {
    uploadRadio.addEventListener('change', () => {
      fileInput.disabled = false;
      fileInputWrapper.classList.remove('disabled');
      getPreloadedRadios().forEach(r => { r.checked = false; });
    });
  }

  // When a file is chosen: auto-select upload radio, uncheck pre-loaded radios
  if (fileInput) {
    fileInput.addEventListener('change', () => {
      if (fileInput.files.length > 0) {
        if (uploadRadio) uploadRadio.checked = true;
        getPreloadedRadios().forEach(r => { r.checked = false; });
        fileInput.disabled = false;
        fileInputWrapper.classList.remove('disabled');
      }
    });
  }

  // ── 8.3 Form submit handler ───────────────────────────────────────────────
  crackForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    // Clear previous errors
    hashError.textContent = '';
    wordlistError.textContent = '';

    // Validate: hash not empty
    const hashVal = hashInput.value.trim();
    if (!hashVal) {
      hashError.textContent = 'Please enter a hash value.';
      hashInput.focus();
      return;
    }

    // Validate: wordlist selected
    const selectedPreloaded = document.querySelector('input[name="wordlist_name"]:checked');
    const hasUploadFile = uploadRadio && uploadRadio.checked && fileInput.files.length > 0;

    if (!selectedPreloaded && !hasUploadFile) {
      wordlistError.textContent = 'Please select a wordlist or upload a file.';
      return;
    }

    // Show loading state
    resultPanel.style.display = 'block';
    document.getElementById('result-loading').style.display = 'flex';
    document.getElementById('result-success').style.display = 'none';
    document.getElementById('result-failure').style.display = 'none';
    crackBtn.disabled = true;
    crackBtn.textContent = 'Cracking...';

    // Build FormData from the form
    const formData = new FormData(crackForm);

    // Ensure correct field names for the backend
    // The form has name="wordlist_name" for pre-loaded radios and name="file" for upload
    // Remove wordlist_source (upload radio) from formData — backend doesn't need it
    formData.delete('wordlist_source');

    // If upload is selected, make sure wordlist_name is not sent
    if (hasUploadFile) {
      formData.delete('wordlist_name');
    } else {
      // Pre-loaded selected — remove any file entry
      formData.delete('file');
    }

    try {
      const response = await fetch('/crack', { method: 'POST', body: formData });
      const data = await response.json();
      renderResult(data);
    } catch (err) {
      // Show error in result panel
      document.getElementById('result-loading').style.display = 'none';
      document.getElementById('result-failure').style.display = 'block';
      document.getElementById('result-failure').querySelector('h2').textContent =
        '✗ Network error — please try again.';
    } finally {
      crackBtn.disabled = false;
      crackBtn.textContent = 'CRACK HASH';
    }
  });

  // ── 8.4 Result rendering ──────────────────────────────────────────────────
  function renderResult(data) {
    // Show result panel, hide loading
    resultPanel.style.display = 'block';
    document.getElementById('result-loading').style.display = 'none';

    const successDiv = document.getElementById('result-success');
    const failureDiv = document.getElementById('result-failure');
    const cardsNote  = document.getElementById('cards-note');

    if (data.error) {
      // Backend validation error — show in failure panel
      successDiv.style.display = 'none';
      failureDiv.style.display = 'block';
      failureDiv.querySelector('h2').textContent = '✗ ' + data.error;
      cardsNote.style.display = 'none';
    } else if (data.found) {
      // Password found — green success panel
      successDiv.style.display = 'block';
      failureDiv.style.display = 'none';

      document.getElementById('result-password').textContent = data.password;
      document.getElementById('result-algo').textContent = data.algo;
      document.getElementById('result-wordlist').textContent = data.wordlist;
      document.getElementById('result-words-checked').textContent =
        Number(data.words_checked).toLocaleString();

      cardsNote.style.display = 'none';
    } else {
      // Not found — red failure panel
      successDiv.style.display = 'none';
      failureDiv.style.display = 'block';

      // Reset heading in case it was changed by an error
      failureDiv.querySelector('h2').textContent = '✗ Password Not Found in Wordlist';

      document.getElementById('result-failure-algo').textContent = data.algo;
      document.getElementById('result-failure-wordlist').textContent = data.wordlist;
      document.getElementById('result-failure-words-checked').textContent =
        Number(data.words_checked).toLocaleString();

      // Show CARDS note if applicable
      cardsNote.style.display = data.is_cards ? 'block' : 'none';
    }

    // Scroll result panel into view smoothly
    resultPanel.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }
});
