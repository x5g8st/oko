'use strict';
const form = document.querySelector('[data-brief]');
if (form) {
  const box = document.getElementById('eredmeny');
  const details = document.getElementById('details');
  const route = document.getElementById('route');
  const download = document.getElementById('download');
  const boxes = [...form.querySelectorAll('input[name="related"]')];
  const key = 'oko-related-v2:' + form.dataset.id;
  let exportText = '';
  try {
    const saved = JSON.parse(sessionStorage.getItem(key));
    if (Array.isArray(saved)) boxes.forEach(el => { el.checked = saved.includes(el.value); });
  } catch { /* Optional session storage. */ }
  function invalidate() {
    box.hidden = true;
    exportText = '';
  }
  form.addEventListener('input', () => {
    invalidate();
    form.elements.city.setCustomValidity('');
  });
  form.addEventListener('change', event => {
    if (event.target.name !== 'related') return;
    try {
      sessionStorage.setItem(key, JSON.stringify(boxes.filter(el => el.checked).map(el => el.value)));
    } catch { /* Optional session storage. */ }
  });
  form.addEventListener('submit', event => {
    event.preventDefault();
    const data = new FormData(form);
    const city = String(data.get('city') ?? '').trim();
    if (!city) {
      form.elements.city.setCustomValidity('Adjon meg egy települést.');
      form.elements.city.reportValidity();
      return;
    }
    const selected = boxes.filter(el => el.checked).map(el => el.parentElement.textContent.trim());
    const rows = [
      ['Fő helyzet', form.dataset.title],
      ['Kapcsolódó feladatok', selected.join(', ') || 'Nincs megjelölve'],
      ['Település', city],
      ['Telephely', data.get('place')],
      ['Időzítés', data.get('timing')],
      ['Pontosítás', data.get('detail')],
    ];
    const notes = String(data.get('notes') ?? '').trim();
    if (notes) rows.push(['Helyzetleírás', notes]);
    const next = form.dataset.next;
    details.replaceChildren();
    for (const [label, value] of rows) {
      const dt = document.createElement('dt');
      dt.textContent = label;
      const dd = document.createElement('dd');
      dd.textContent = value;
      details.append(dt, dd);
    }
    route.textContent = next;
    exportText = [
      'OKO | Egyeztetési összefoglaló (előnézet)',
      'Nem ajánlat, nem megrendelés. Az adatok nem kerültek beküldésre.',
      '',
      ...rows.map(([label, value]) => label + ': ' + value),
      '',
      'Következő lépés: ' + next,
    ].join('\n');
    box.hidden = false;
    document.getElementById('brief-title').focus();
  });
  download.addEventListener('click', () => {
    if (!exportText) return;
    const url = URL.createObjectURL(new Blob([exportText], {type:'text/plain;charset=utf-8'}));
    const a = document.createElement('a');
    a.href = url;
    a.download = 'oko-egyeztetesi-osszefoglalo.txt';
    document.body.append(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 10000);
  });
  form.hidden = false;
}
