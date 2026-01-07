const sendBtn = document.getElementById('send')
const clearBtn = document.getElementById('clear')
const promptEl = document.getElementById('prompt')
const respEl = document.getElementById('response')

sendBtn.addEventListener('click', async () => {
  const prompt = promptEl.value.trim()
  if (!prompt) return
  respEl.textContent = 'Thinking...'
  try {
    const res = await fetch('/api/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ prompt }),
    })
    const data = await res.json()
    respEl.textContent = data.response || JSON.stringify(data, null, 2)
  } catch (err) {
    respEl.textContent = 'Error: ' + err.message
  }
})

clearBtn.addEventListener('click', () => {
  promptEl.value = ''
  respEl.textContent = '(response will appear here)'
})
