// Small progressive enhancement: prevent accidental duplicate checkout submissions.
document.querySelectorAll('form').forEach((form) => {
  form.addEventListener('submit', () => {
    const submit = form.querySelector('button[type="submit"], button:not([type])');
    if (submit && form.checkValidity()) {
      submit.dataset.originalText = submit.textContent;
      submit.textContent = 'Please wait...';
      submit.disabled = true;
    }
  });
});
