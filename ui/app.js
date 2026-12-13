async function run(data) {
  const hits = await post('/api', data)
  statusLine.textContent = hits.length + ' matches · fictional inventory · ranked by similarity'
  for (const hit of hits) {
    const panel = card(hit.id + ' / ' + hit.stock + ' in stock', hit.name + '  ·  €' + hit.price, hit.description)
    const meter = element(panel, 'meter', '')
    meter.value = hit.score
    meter.setAttribute('aria-label', 'Cosine similarity')
    element(panel, 'small', 'Similarity ' + hit.score)
  }
  if (hits.length) {
    const copy = element(results, 'button', 'Copy matching IDs')
    copy.onclick = async () => {
      const ids = hits.map(hit => hit.id).join(', ')
      try {
        await navigator.clipboard.writeText(ids)
        copy.textContent = 'Copied'
      } catch { copy.textContent = ids }
    }
  }
}
form.requestSubmit()
