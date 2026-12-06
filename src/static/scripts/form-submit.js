
const forms = document.querySelectorAll('form')

for (const form of document.querySelectorAll('form')) {
  form.addEventListener('submit', function() {
    const submitButton = this.querySelector('[type="submit"]')
    submitButton.disabled = true
    submitButton.style.cursor = 'not-allowed'
    submitButton.style.pointerEvents = 'all'
  })
}
