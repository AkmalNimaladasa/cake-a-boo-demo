'use strict';
const grid = document.querySelector('#instagram-posts');
const dialog = document.querySelector('#post-view');
const frame = document.querySelector('#photo-frame');
const postLink = document.querySelector('#photo-link');
let opener;
for (const item of window.cakeABooPosts || []) {
  let url;
  try { url = new URL(item.url); } catch { continue; }
  const match = url.pathname.match(/^\/(?:cake_a_boo_colombo\/)?(p|reel)\/([A-Za-z0-9_-]+)\/?$/);
  if (url.origin !== 'https://www.instagram.com' || !match) continue;
  const post = document.createElement('article');
  post.className = 'post';
  const caption = document.createElement('h3'); caption.textContent = item.label;
  const load = document.createElement('button');
  load.type = 'button'; load.className = 'button outline'; load.textContent = 'View cake photo';
  load.setAttribute('aria-label', 'View photo: '+item.label);
  const open = document.createElement('a');
  open.href = url.href; open.target = '_blank'; open.rel = 'noopener noreferrer';
  open.textContent = 'Original post'; open.className = 'textlink';
  post.append(caption,load,open); grid.append(post); grid.hidden = false;
  load.addEventListener('click', () => {
    opener = load;
    const embed = document.createElement('iframe');
    embed.src = 'https://www.instagram.com/'+match[1]+'/'+match[2]+'/embed/';
    embed.title = item.label+' on Instagram';
    embed.referrerPolicy = 'strict-origin-when-cross-origin'; embed.allowFullscreen = true;
    frame.replaceChildren(embed);
    postLink.href = url.href;
    document.querySelector('#photo-title').textContent = item.label;
    dialog.showModal();
  });
}
document.querySelector('#close-post').addEventListener('click',() => dialog.close());
dialog.addEventListener('close', () => { frame.replaceChildren(); opener?.focus(); });
const form = document.querySelector('#cake-form');
const draft = document.querySelector('#draft');
const message = document.querySelector('#message');
const status = document.querySelector('#status');
const date = form.elements.date;
function today(){
  const d = new Date();
  return [d.getFullYear(), d.getMonth()+1, d.getDate()].map((n,i) => i ? String(n).padStart(2,'0') : String(n)).join('-');
}
date.min = today();
form.addEventListener('submit', e => {
  e.preventDefault();
  if (!form.reportValidity()) return;
  const data = new FormData(form);
  const formatted = new Intl.DateTimeFormat('en-LK',{day:'numeric',month:'long',year:'numeric'}).format(new Date(data.get('date') + 'T12:00:00'));
  const notes = String(data.get('notes') || '').trim();
  message.value = ['Hi Cake-A-Boo! Could you let me know if you’re available for a custom cake?', '', 'Occasion: '+data.get('occasion'), 'Event date: '+formatted, 'Servings: '+data.get('servings'), ...(notes?['Design: '+notes]:[]), '', 'Could you also share a price estimate and the pickup or delivery options? Thanks!'].join('\n');
  draft.hidden = false;
  status.textContent = 'Draft ready. Nothing has been sent.';
  message.focus();
});
document.querySelector('#copy').addEventListener('click', async () => {
  try { await navigator.clipboard.writeText(message.value); status.textContent = 'Draft copied.'; }
  catch { message.focus(); message.select(); status.textContent = 'Draft selected. Use your device’s Copy command.'; }
});

for (const link of document.querySelectorAll('[data-occasion]')) {
  link.addEventListener('click', () => { form.elements.occasion.value = link.dataset.occasion; });
}
