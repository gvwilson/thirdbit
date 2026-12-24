const fixToc = () => {
  const toc = document.querySelector('ol#toc')
  if (! toc) {
    return
  }
  Array.from(document.querySelectorAll('h2')).forEach((header, i) => {
    const label = `chapter.${i+1}`
    header.id = label
    const text = header.innerHTML
    const item = document.createElement('li')
    item.innerHTML = `<a href="#${label}">${text}</a>`
    toc.appendChild(item)
  })
}

const fixFootnotes = () => {
  const popup = document.createElement('div')
  popup.className = 'footnote-popup'
  document.body.appendChild(popup)

  document.querySelectorAll('a.footnote-ref').forEach(link => {
    const note = document.getElementById(link.getAttribute('href').slice(1))
    if (!note) {
      return
    }
    const hide = () => {
      popup.style.display = 'none'
    }
    const show = () => {
      popup.innerHTML = note.innerHTML
      popup.querySelectorAll('.footnote-backref').forEach(back => back.remove())
      popup.style.display = 'block'
      const rect = link.getBoundingClientRect()
      const below = rect.bottom + 6 + popup.offsetHeight <= window.innerHeight
      popup.style.top = `${Math.max(8, below ? rect.bottom + 6 : rect.top - popup.offsetHeight - 6)}px`
      popup.style.left = `${Math.max(8, Math.min(rect.left, window.innerWidth - popup.offsetWidth - 8))}px`
    }
    link.addEventListener('mouseenter', show)
    link.addEventListener('mouseleave', hide)
    link.addEventListener('focus', show)
    link.addEventListener('blur', hide)
    link.addEventListener('click', hide)
  })
}

const fixPage = () => {
  fixToc()
  fixFootnotes()
}
