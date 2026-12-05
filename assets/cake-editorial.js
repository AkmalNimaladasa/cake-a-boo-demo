'use strict';
const gallery = document.querySelector('#gallery-grid');
if (gallery) {
  const cards = [...gallery.querySelectorAll('[data-kind]')];
  const filters = [...document.querySelectorAll('[data-filter]')];
  const total = document.querySelector('#gallery-count');
  const previous = document.querySelector('#prev');
  const next = document.querySelector('#next');
  const pages = document.querySelector('#pagination');
  const pageText = document.querySelector('#page-text');
  let kind = 'All', page = 1;
  const batch = 6;
  function embed(slot) {
    if (slot.querySelector('iframe')) return;
    const viewer = document.createElement('iframe');
    viewer.src = slot.dataset.embed;
    viewer.title = (slot.dataset.title || 'Cake-A-Boo post')+' on Instagram';
    viewer.loading = 'lazy'; viewer.referrerPolicy = 'strict-origin-when-cross-origin';
    viewer.allowFullscreen = true;
    slot.querySelector('button').hidden = true;
    slot.append(viewer);
  }
  for (const slot of gallery.querySelectorAll('[data-embed]')) {
    slot.querySelector('button').addEventListener('click', () => { embed(slot); slot.querySelector('iframe')?.focus(); });
  }
  function render() {
    const matches = cards.filter(c => kind === 'All' || c.dataset.kind === kind);
    const last = Math.max(1, Math.ceil(matches.length / batch));
    const start = (page-1)*batch;
    const shown = matches.slice(start,start+batch);
    const active = new Set(shown);
    cards.forEach(card => {
      card.hidden = !active.has(card);
      const slot = card.querySelector('[data-embed]');
      if (!slot) return;
      if (active.has(card)) {
        // Photos and reels render inline; no separate open step.
        embed(slot);
      } else {
        // Stop playback and release remote frames when changing pages or filters.
        slot.querySelector('iframe')?.remove();
        slot.querySelector('button').hidden = false;
      }
    });
    total.textContent = matches.length ? `Showing ${start+1}–${start+shown.length} of ${matches.length}` : 'No posts';
    pageText.textContent = `Page ${page} of ${last}`;
    previous.disabled = page === 1; next.disabled = page === last; pages.hidden = last === 1;
  }
  function backToGallery(){ document.querySelector('.gallery-bar').scrollIntoView({block:'start'}); }
  filters.forEach(button => button.addEventListener('click', () => {
    kind = button.dataset.filter; page = 1;
    filters.forEach(b => b.setAttribute('aria-pressed', String(b===button)));
    render();
  }));
  previous.addEventListener('click',()=>{page--;render();backToGallery();});
  next.addEventListener('click',()=>{page++;render();backToGallery();});
  render();
}
const form = document.querySelector('#cake-form');
if(form){
  const date = form.elements.date, draft=document.querySelector('#draft'), message=document.querySelector('#message'), status=document.querySelector('#status');
  const today=new Date();
  date.min=[today.getFullYear(),today.getMonth()+1,today.getDate()].map((n,i)=>i?String(n).padStart(2,'0'):String(n)).join('-');
  const choices={birthday:'Birthday',wedding:'Wedding or engagement',anniversary:'Anniversary'};
  const prefill=new URLSearchParams(location.search).get('occasion');
  if(Object.hasOwn(choices,prefill)) form.elements.occasion.value=choices[prefill];
  form.addEventListener('submit',e=>{
    e.preventDefault(); if(!form.reportValidity()) return;
    const values=new FormData(form);
    const day=new Intl.DateTimeFormat('en-LK',{day:'numeric',month:'long',year:'numeric'}).format(new Date(values.get('date')+'T12:00:00'));
    const notes=String(values.get('notes')||'').trim();
    message.value=['Hi Cake-A-Boo! Could you let me know if you’re available for a custom cake?','',
      'Occasion: '+values.get('occasion'),'Event date: '+day,'Servings: '+values.get('servings'),
      ...(notes?['Design and flavour notes: '+notes]:[]),'','Could you share a price estimate and pickup or delivery options? Thank you!'].join('\n');
    draft.hidden=false; status.textContent='Draft ready. Nothing has been sent.';message.focus();
  });
  document.querySelector('#copy').addEventListener('click',async()=>{
    try{await navigator.clipboard.writeText(message.value);status.textContent='Draft copied.';}
    catch{message.focus();message.select();status.textContent='Draft selected. Use your device’s Copy command.';}
  });
}

const mediaViewer = document.querySelector('#media-viewer');
if (mediaViewer && typeof mediaViewer.showModal === 'function') {
  const large = document.querySelector('#media-large');
  let opener;
  for (const photo of document.querySelectorAll('.zoom-media')) {
    photo.addEventListener('click', e => {
      if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey||e.button!==0) return;
      e.preventDefault();
      opener=photo;
      large.src=photo.href;
      large.alt=photo.querySelector('img').alt;
      mediaViewer.showModal();
    });
  }
  document.querySelector('#media-close').addEventListener('click',()=>mediaViewer.close());
  mediaViewer.addEventListener('close',()=>{large.removeAttribute('src'); opener?.focus();});
}
