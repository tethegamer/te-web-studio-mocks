/* =====================================================================
   CONTACT CONFIG  (edit this ONE object; no other file needs changing)
   Any empty value hides the matching button/link.
     phone:     e.g. '+17045551234'  -> shows "Text order" + call link
     email:     e.g. 'orders@example.com' -> shows "Email order"
     instagram: handle or URL, e.g. 'nywaysweettreats'
     city:      e.g. 'Charlotte, NC'  (shown in the footer)
   "Copy order" always works.
   ===================================================================== */
const CONTACT = {phone:'9802099747', email:'nyhandrapolk0@gmail.com', instagram:'it_nyway', city:''};
/* Checkout backend URL for the "Pay now" button (Stripe Checkout).
   Empty = button hidden. Example: 'https://nyway-checkout.onrender.com' (no trailing slash). */
const CHECKOUT_URL = '';
/* ===================================================================== */

(() => {
'use strict';

const DELIVERY_FEE = 10;
const BIZ = 'NYWAY Sweet Treats';

/* ---------- Menu data: single source of truth for prices ---------- */
// options: [label, price, plus?]  (plus = "starting at" price, shown as $45+)
const MENU = [
  {id:'cakes', name:'Mini Cakes & Cupcakes', icon:'cupcake', items:[
    {id:'mini-cakes', name:'Mini Cakes', options:[['Each',15]]},
    {id:'cupcakes', name:'Cupcakes', options:[['Single',4],['6',22],['12',40]]}]},
  {id:'pops', name:'Cake Pops', icon:'cakepop', items:[
    {id:'cake-pops', name:'Cake Pops', hideName:true, options:[['Single',4],['6',21],['12',40]]}]},
  {id:'bc', name:'Brownies & Cookies', icon:'cookie', items:[
    {id:'brownies', name:'Brownies', options:[['Single',4],['6',21],['12',40]]},
    {id:'cookies', name:'Cookies', options:[['Single',3],['6',16],['12',30]]},
    {id:'custom-cookies', name:'Custom Decorated Cookies (12)', options:[['Set of 12',45,true]]}]},
  {id:'choc', name:'Chocolate Covered Treats', icon:'strawberry', items:[
    {id:'strawberries', name:'Strawberries', options:[['6',20],['12',38]]},
    {id:'pretzels', name:'Chocolate Covered Pretzels', options:[['6',16],['12',30]]},
    {id:'rkt', name:'Rice Krispie Treats', options:[['6',21],['12',40]]}]},
  {id:'pudding', name:'Puddings', icon:'pudding', note:'Oreo, Strawberry & any flavor you want.', items:[
    {id:'pudding', name:'Pudding', hideName:true, choices:['Oreo','Strawberry','Any flavor (tell us in notes)'], options:[['Small',6],['Medium',9],['Large',12]]}]},
  {id:'fruit', name:'Chocolate Covered Fruit', icon:'apple', note:'Apples, Grapes, Pineapple & Bananas. Topped with your favorite candy like Jolly Ranchers, Sprinkles, Crushed Cookies & More.', items:[
    {id:'cc-fruit', name:'Chocolate Covered Fruit', hideName:true, choices:['Apples','Grapes','Pineapple','Bananas'], options:[['1',8],['2',15],['6',40]]}]},
  {id:'candy', name:'Candy Fruit', icon:'fruitcup', note:'Fresh fruit with sweet toppings.', items:[
    {id:'candy-fruit', name:'Candy Fruit', hideName:true, options:[['Small Cup',8],['Large Cup',13]]}]},
  {id:'spicy', name:'Spicy Bowls', icon:'chili', note:'Fruits with a Kick!', items:[
    {id:'spicy-bowl', name:'Spicy Bowl', hideName:true, options:[['Bowl',30]]}]},
  {id:'boxes', name:'Treat Boxes', icon:'gift', featured:true, items:[
    {id:'sweet-box', name:'Sweet Treat Box', desc:'Strawberries, Pretzels, Cake Pops, Cookies', options:[['Box',45]]},
    {id:'luxury-box', name:'Luxury Treat Box', desc:'6 Strawberries, 6 Pretzels, 6 Cake Pops, 2 Cookies', top:true, options:[['Box',65]]}]},
  {id:'party', name:'Party Packages', icon:'tier', featured:true, items:[
    {id:'small-cel', name:'Small Celebration', desc:'12 Strawberries, 12 Pretzels, 12 Cake Pops', options:[['Package',125]]},
    {id:'pretty-party', name:'Pretty Party', desc:'24 Strawberries, 12 Pretzels, 12 Cake Pops, 12 Cupcakes', options:[['Package',200]]},
    {id:'lux-cel', name:'Luxury Celebration', desc:'24 Strawberries, 24 Pretzels, 24 Cake Pops, 24 Cupcakes', options:[['Package',325]]},
    {id:'ultimate', name:'Ultimate Dessert Party', desc:'50 Strawberries, 50 Pretzels, 50 Cookies, 24 Cake Pops, 24 Cupcakes', top:true, options:[['Package',550]]}]}
];

// Add-ons: price shown as listed; "min" is the starting price used in the estimate.
const ADDONS = [
  {id:'decor', name:'Custom Decorations', shown:'$5–$20+', min:5},
  {id:'pack', name:'Luxury Packaging', shown:'$5+', min:5},
  {id:'label', name:'Personalized Labels', shown:'$5+', min:5},
  {id:'rush', name:'Rush Orders', shown:'$15+', min:15},
  {id:'delivery', name:'Delivery', shown:'$10', min:10, fixed:true, noCheck:true}
];

/* ---------- helpers ---------- */
const $ = (s, r=document) => r.querySelector(s);
const $$ = (s, r=document) => [...r.querySelectorAll(s)];
const money = n => '$' + Number(n).toFixed(2); // cart, totals, order summary
const moneyList = n => '$' + (Number.isInteger(n) ? n : n.toFixed(2)); // menu/price list: exactly as on the flyer
const optLabel = l => /^\d+$/.test(l) ? l + ' pc' : l;
const priceTxt = o => moneyList(o[1]) + (o[2] ? '+' : '');
const el = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
const icon = (name, cls='ico') => `<svg class="${cls}" aria-hidden="true"><use href="#i-${name}"/></svg>`;
const ITEMS = {};
MENU.forEach(c => c.items.forEach(i => { i.cat = c; ITEMS[i.id] = i; }));

/* ---------- render: featured + menu + add-ons ---------- */
function featuredCard(it, cat){
  const o = it.options[0];
  const c = el('article', 'card' + (it.top ? ' top' : ''));
  c.innerHTML = `${icon(cat.icon,'ico corner')}<h4></h4><div class="price">${moneyList(o[1])}</div><ul></ul><button type="button" class="btn btn-primary" data-add data-item="${it.id}" data-opt="${o[0]}">Add to order</button>`;
  $('h4', c).textContent = it.name;
  const ul = $('ul', c);
  it.desc.split(/,\s*/).forEach(t => ul.appendChild(el('li', '', t)));
  return c;
}
function renderFeatured(){
  const [boxes, party] = [MENU.find(c => c.id === 'boxes'), MENU.find(c => c.id === 'party')];
  boxes.items.forEach(i => $('#featBoxes').appendChild(featuredCard(i, boxes)));
  party.items.forEach(i => $('#featParty').appendChild(featuredCard(i, party)));
}
function renderMenu(){
  const grid = $('#menuGrid');
  MENU.filter(c => !c.featured).forEach(cat => {
    const d = el('article', 'cat');
    d.innerHTML = `<div class="cat-head">${icon(cat.icon)}<h3></h3></div>`;
    $('h3', d).textContent = cat.name;
    if (cat.id === 'choc'){ // real photo of her chocolate covered strawberries
      const ph = el('div', 'cat-photo');
      ph.innerHTML = '<picture><source srcset="media/chocolate-strawberries-tray.webp" type="image/webp"><img src="media/chocolate-strawberries-tray.jpg" alt="Chocolate covered strawberries with decorated pretzel rods and chocolate cookies" loading="lazy" decoding="async" width="720" height="840"></picture>';
      d.appendChild(ph);
    }
    if (cat.note) d.appendChild(el('p', 'note', cat.note));
    cat.items.forEach(it => {
      const row = el('div', 'item');
      if (!it.hideName) row.appendChild(el('div', 'item-name', it.name));
      const chips = el('div', 'chip-row');
      it.options.forEach(o => {
        const s = el('span', 'pchip');
        s.innerHTML = '<i></i><b></b>';
        $('i', s).textContent = optLabel(o[0]);
        $('b', s).textContent = priceTxt(o);
        chips.appendChild(s);
      });
      row.appendChild(chips);
      d.appendChild(row);
    });
    grid.appendChild(d);
  });
}
function renderAddons(){
  const ul = $('#addonList');
  ADDONS.forEach(a => {
    const li = el('li');
    li.innerHTML = '<span class="a-name"></span><span class="a-price"></span>';
    $('.a-name', li).textContent = a.name;
    $('.a-price', li).textContent = a.shown;
    ul.appendChild(li);
  });
  const box = $('#addonChecks');
  ADDONS.filter(a => !a.noCheck).forEach(a => {
    const l = el('label', 'chk');
    l.innerHTML = '<input type="checkbox"><span></span><b></b>';
    const inp = $('input', l); inp.value = a.id; inp.dataset.addon = a.id;
    $('span', l).textContent = a.name;
    $('b', l).textContent = a.shown;
    inp.addEventListener('change', update);
    box.appendChild(l);
  });
}

/* ---------- order builder: picks ---------- */
let activeCat = MENU[0].id;
function renderChips(){
  const wrap = $('#chips'); wrap.innerHTML = '';
  MENU.forEach(c => {
    const b = el('button', '', c.name);
    b.type = 'button'; b.dataset.cat = c.id;
    b.setAttribute('aria-pressed', c.id === activeCat);
    wrap.appendChild(b);
  });
}
function renderPicks(){
  const cat = MENU.find(c => c.id === activeCat);
  const box = $('#picks'); box.innerHTML = '';
  cat.items.forEach(it => {
    const p = el('div', 'pick');
    p.innerHTML = `<div class="pick-head">${icon(cat.icon)}<div><h4></h4><p class="desc"></p></div></div>`;
    $('h4', p).textContent = it.hideName ? cat.name : it.name;
    const d = it.desc || (it.hideName ? cat.note : '') || '';
    const dp = $('.desc', p); if (d) dp.textContent = d; else dp.remove();
    if (it.choices){
      const s = el('select'); s.setAttribute('aria-label', 'Choose a flavor or fruit for ' + it.name);
      it.choices.forEach(c => s.appendChild(new Option(c, c)));
      p.appendChild(s);
    }
    const opts = el('div', 'opts');
    it.options.forEach(o => {
      const b = el('button', 'opt'); b.type = 'button';
      b.dataset.add = ''; b.dataset.item = it.id; b.dataset.opt = o[0];
      b.setAttribute('aria-label', `Add ${it.name} ${optLabel(o[0])} for ${priceTxt(o)}`);
      b.innerHTML = '<span></span><b></b><i class="plus">+</i>';
      $('span', b).textContent = optLabel(o[0]);
      $('b', b).textContent = priceTxt(o);
      opts.appendChild(b);
    });
    p.appendChild(opts);
    box.appendChild(p);
  });
}

/* ---------- cart ---------- */
const cart = new Map(); // key -> {item, opt, choice, qty}
const CART_KEY = 'nyway-cart-v1';
const MAX_QTY = 50; // max quantity per cart line
function saveCart(){
  try { localStorage.setItem(CART_KEY, JSON.stringify([...cart.values()].map(l => ({item: l.item.id, opt: l.opt[0], choice: l.choice, qty: l.qty})))); } catch(e){}
}
function loadCart(){
  try {
    const arr = JSON.parse(localStorage.getItem(CART_KEY) || '[]');
    if (!Array.isArray(arr)) return;
    arr.forEach(x => {
      const item = ITEMS[x.item]; if (!item) return;
      const opt = item.options.find(o => o[0] === x.opt); if (!opt) return;
      const qty = Math.max(1, Math.min(MAX_QTY, parseInt(x.qty, 10) || 1));
      const choice = item.choices && item.choices.includes(x.choice) ? x.choice : '';
      cart.set([item.id, choice, opt[0]].join('|'), {item, opt, choice, qty});
    });
  } catch(e){}
}
loadCart();
function addToCart(itemId, optLabelKey, choice){
  const item = ITEMS[itemId]; if (!item) return;
  const opt = item.options.find(o => o[0] === optLabelKey); if (!opt) return;
  const key = [itemId, choice || '', opt[0]].join('|');
  const line = cart.get(key);
  if (line) line.qty = Math.min(MAX_QTY, line.qty + 1); else cart.set(key, {item, opt, choice: choice || '', qty: 1});
  update();
}
function lineName(l){ return l.item.hideName ? l.item.cat.name : l.item.name; }
function summaryName(l){ // order-summary label; custom cookies already say "Set of 12" in the detail
  if (l.item.id === 'custom-cookies') return 'Custom Decorated Cookies – Set of 12';
  return lineName(l);
}
function summaryDetail(l){
  if (l.item.id === 'custom-cookies') return l.choice || '';
  return lineDetail(l);
}
function lineDetail(l){
  return [l.choice, optLabel(l.opt[0])].filter(Boolean).join(' · ');
}
function calc(){
  let items = 0, hasPlus = false, count = 0;
  cart.forEach(l => { items += l.opt[1] * l.qty; count += l.qty; if (l.opt[2]) hasPlus = true; });
  const checked = $$('[data-addon]:checked').map(i => ADDONS.find(a => a.id === i.dataset.addon));
  // an empty cart has no add-on or delivery charges
  const addons = cart.size ? checked.reduce((s, a) => s + a.min, 0) : 0;
  if (cart.size && checked.length) hasPlus = true;
  const delivery = (cart.size > 0 && $('input[name=fulfil]:checked').value === 'delivery') ? DELIVERY_FEE : 0;
  return {items, addons, checked, delivery, count, hasPlus, total: items + addons + delivery};
}
let cartSig = null;
function renderCart(){
  const box = $('#cartLines');
  // Only rebuild the cart DOM when the cart itself changed, so typing in the form
  // (or a field losing focus) never replaces the stepper/Remove buttons mid-tap.
  const sig = JSON.stringify([...cart.entries()].map(([k, l]) => [k, l.qty, l.opt[1]]));
  if (sig === cartSig && box.childNodes.length) return;
  cartSig = sig;
  box.innerHTML = '';
  if (!cart.size){ box.appendChild(el('p', 'empty', 'Your cart is empty. Tap a treat above to add it.')); return; }
  cart.forEach((l, key) => {
    const d = el('div', 'line');
    d.innerHTML = '<div><div class="l-name"></div><div class="l-sub"></div></div><div class="l-price"></div><div class="stepper"><button type="button" data-dec aria-label="Remove one">&minus;</button><span class="q" aria-live="polite"></span><button type="button" data-inc aria-label="Add one">+</button><button type="button" class="rm" data-rm>Remove</button></div>';
    d.dataset.key = key;
    $('.l-name', d).textContent = lineName(l);
    $('.l-sub', d).textContent = lineDetail(l) + ' @ ' + priceTxt(l.opt);
    $('.l-price', d).textContent = money(l.opt[1] * l.qty) + (l.opt[2] ? '+' : '');
    $('.q', d).textContent = l.qty;
    box.appendChild(d);
  });
}

/* ---------- form + summary ---------- */
const F = {
  name: () => $('#fName').value.trim(), phone: () => $('#fPhone').value.trim(),
  date: () => $('#fDate').value, addr: () => $('#fAddr').value.trim(), notes: () => $('#fNotes').value.trim(),
  fulfil: () => $('input[name=fulfil]:checked').value
};
function prettyDate(v){
  if (!v) return '(not set)';
  const [y, m, d] = v.split('-').map(Number);
  return new Date(y, m - 1, d).toLocaleDateString('en-US', {weekday:'short', month:'short', day:'numeric', year:'numeric'});
}
function buildSummary(c){
  const L = [];
  L.push(`${BIZ.toUpperCase()} - ORDER REQUEST`, '');
  L.push(`Name: ${F.name() || '(not set)'}`);
  L.push(`Phone: ${F.phone() || '(not set)'}`);
  const del = F.fulfil() === 'delivery';
  L.push(`Type: ${del ? 'Delivery' + (c.delivery ? ' (+' + money(DELIVERY_FEE) + ')' : '') : 'Pickup'}`);
  if (del) L.push(`Address: ${F.addr() || '(not set)'}`);
  L.push(`Desired ${del ? 'delivery' : 'pickup'} date: ${prettyDate(F.date())}`, '', 'Items:');
  if (!cart.size) L.push('  (nothing added yet)');
  cart.forEach(l => { const d = summaryDetail(l); L.push(`  - ${l.qty} x ${summaryName(l)}${d ? ' (' + d + ')' : ''}: ${money(l.opt[1] * l.qty)}${l.opt[2] ? '+' : ''}`); });
  if (cart.size && c.checked.length){ L.push('', 'Add-ons:'); c.checked.forEach(a => L.push(`  - ${a.name} (${a.shown})`)); }
  if (F.notes()) L.push('', 'Notes: ' + F.notes());
  L.push('', `Estimated total: ${money(c.total)}${c.hasPlus ? '+' : ''}`);
  if (c.hasPlus) L.push('(Custom items and add-ons are "starting at" prices; final total confirmed before payment.)');
  L.push('Payment is required upfront to secure the order.');
  return L.join('\n');
}
function sanitizePhone(p){ // E.164 for sms:/tel: links, e.g. 9802099747 -> +19802099747
  const d = p.replace(/[^\d+]/g, '');
  if (d.startsWith('+')) return d;
  if (d.length === 10) return '+1' + d;
  if (d.length === 11 && d[0] === '1') return '+' + d;
  return d;
}
function validPhone(p){ // exactly 10 digits, or 11 starting with 1
  const d = p.replace(/\D/g, '');
  return d.length === 10 || (d.length === 11 && d[0] === '1');
}
function displayPhone(p){ // (980) 209-9747
  const d = p.replace(/\D/g, '').replace(/^1(?=\d{10}$)/, '');
  return d.length === 10 ? `(${d.slice(0,3)}) ${d.slice(3,6)}-${d.slice(6)}` : p;
}
function igUrl(v){ return /^https?:\/\//i.test(v) ? v : 'https://instagram.com/' + v.replace(/^@/, '').replace(/^instagram\.com\//i, ''); }

function update(){
  saveCart();
  const c = calc();
  renderCart();
  const t = $('#totals'); t.innerHTML = '';
  const row = (k, v, cls) => { const d = el('div', cls); d.appendChild(el('dt', '', k)); d.appendChild(el('dd', '', v)); t.appendChild(d); };
  row('Treats (' + c.count + ')', money(c.items) + (cart.size && [...cart.values()].some(l => l.opt[2]) ? '+' : ''));
  if (cart.size && c.checked.length) row('Add-ons (starting at)', money(c.addons) + '+');
  if (c.delivery) row('Delivery', money(c.delivery));
  row('Estimated total', money(c.total) + (c.hasPlus ? '+' : ''), 'grand');
  const text = buildSummary(c);
  const pre = $('#summaryText'); pre.textContent = '';
  text.split('\n').forEach(t => { const sp = document.createElement('span'); sp.className = /^\s+- /.test(t) ? 'sl sl-item' : 'sl'; sp.textContent = t || '\u00a0'; pre.appendChild(sp); });
  // contact links (re-built each update so they always carry the latest summary)
  if (CONTACT.phone) $('#btnText').href = 'sms:' + sanitizePhone(CONTACT.phone) + '?&body=' + encodeURIComponent(text);
  if (CONTACT.email) $('#btnEmail').href = 'mailto:' + CONTACT.email + '?subject=' + encodeURIComponent(BIZ + ' order request' + (F.name() ? ' - ' + F.name() : '')) + '&body=' + encodeURIComponent(text);
  // floating bar
  $('#cbCount').textContent = c.count;
  $('#cbTotal').textContent = money(c.total) + (c.hasPlus ? '+' : '');
  syncCartbar();
  $('#dateLabel').textContent = F.fulfil() === 'delivery' ? 'Desired delivery date' : 'Desired pickup date';
  $('#addrField').hidden = F.fulfil() !== 'delivery';
  return text;
}

function validate(opts){
  const scroll = !opts || opts.scroll !== false;
  $$('.bad').forEach(e => e.classList.remove('bad'));
  const need = [];
  if (!cart.size) need.push([ $('#picks'), 'Add at least one treat to your cart.' ]);
  const minDate = $('#fDate').min, dv = F.date();
  if (!dv) need.push([ $('#fDate'), 'Choose your desired date.' ]);
  else if (minDate && dv < minDate) need.push([ $('#fDate'), 'Choose a date that is today or later.' ]);
  if (F.fulfil() === 'delivery' && !F.addr()) need.push([ $('#fAddr'), 'Add your delivery address.' ]);
  if (!F.name()) need.push([ $('#fName'), 'Add your name.' ]);
  if (!F.phone()) need.push([ $('#fPhone'), 'Add your phone number.' ]);
  else if (!validPhone(F.phone())) need.push([ $('#fPhone'), 'Enter a valid phone number.' ]);
  const err = $('#formError');
  if (!need.length){ err.hidden = true; return true; }
  need.forEach(([e]) => { if (e.tagName === 'INPUT' || e.tagName === 'TEXTAREA') e.classList.add('bad'); });
  err.textContent = need.map(n => n[1]).join(' ');
  err.hidden = false;
  if (scroll){
    const first = need[0][0];
    first.scrollIntoView({block:'center', behavior:'smooth'});
    if (first.tagName === 'INPUT') first.focus({preventScroll:true});
  }
  return false;
}

// Visible confirmation appears on the tapped button itself, so no floating toast covers content.
// #toast stays as a visually hidden aria-live region for screen readers.
const confirmT = new WeakMap();
function confirmOn(btn, msg){
  if (!btn) return;
  btn.dataset.confirm = msg;
  btn.classList.add('confirmed');
  clearTimeout(confirmT.get(btn));
  confirmT.set(btn, setTimeout(() => btn.classList.remove('confirmed'), 1600));
}

let toastT;
function toast(msg){
  const t = $('#toast'); t.textContent = msg; t.classList.add('show');
  clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('show'), 2400);
}
async function copyText(text){
  try { if (navigator.clipboard && window.isSecureContext){ await navigator.clipboard.writeText(text); return true; } } catch(e){}
  const ta = document.createElement('textarea');
  ta.value = text; ta.setAttribute('readonly', ''); ta.style.cssText = 'position:fixed;top:0;left:0;opacity:0';
  document.body.appendChild(ta); ta.select(); ta.setSelectionRange(0, 99999);
  let ok = false; try { ok = document.execCommand('copy'); } catch(e){}
  ta.remove(); return ok;
}

/* ---------- contact config -> UI ---------- */
function applyContact(){
  const has = {phone: !!CONTACT.phone, email: !!CONTACT.email, instagram: !!CONTACT.instagram, city: !!CONTACT.city};
  $('#btnText').hidden = !has.phone;
  $('#btnEmail').hidden = !has.email;
  if (has.phone){ const li = $('#cPhone'); li.hidden = false; const a = $('a', li); a.href = 'tel:' + sanitizePhone(CONTACT.phone); a.textContent = displayPhone(CONTACT.phone); }
  if (has.email){ const li = $('#cEmail'); li.hidden = false; const a = $('a', li); a.href = 'mailto:' + CONTACT.email; a.textContent = CONTACT.email; }
  if (has.instagram){ const li = $('#cInsta'); li.hidden = false; const a = $('a', li); a.href = igUrl(CONTACT.instagram); a.textContent = 'Instagram: @' + CONTACT.instagram.replace(/^https?:\/\/(www\.)?instagram\.com\//i, '').replace(/^@/, '').replace(/\/$/, ''); }
  if (has.city){ const li = $('#cCity'); li.hidden = false; li.textContent = 'Serving ' + CONTACT.city; }
  $('#contactList').hidden = !(has.phone || has.email || has.instagram || has.city);
}

/* ---------- cart bar visibility (mobile) ---------- */
let orderInView = false;
function syncCartbar(){
  const count = $$('.q', $('#cartLines')).reduce((s, q) => s + Number(q.textContent), 0);
  $('#cartbar').hidden = !(count > 0 && !orderInView);
}

/* ---------- wire up ---------- */
function init(){
  renderFeatured(); renderMenu(); renderAddons(); renderChips(); renderPicks();
  applyContact();
  $('#yr').textContent = new Date().getFullYear();

  // min date = today (local)
  const n = new Date(), pad = x => String(x).padStart(2, '0');
  $('#fDate').min = `${n.getFullYear()}-${pad(n.getMonth() + 1)}-${pad(n.getDate())}`;

  document.addEventListener('click', e => {
    const add = e.target.closest('[data-add]');
    if (add){
      const pick = add.closest('.pick'); const sel = pick && $('select', pick);
      addToCart(add.dataset.item, add.dataset.opt, sel ? sel.value : '');
      add.classList.add('flash'); setTimeout(() => add.classList.remove('flash'), 250);
      const it = ITEMS[add.dataset.item];
      toast('Added ' + (it.hideName ? it.cat.name : it.name) + ' ✓');
      confirmOn(add, 'Added \u2713');
      return;
    }
    const chip = e.target.closest('#chips button');
    if (chip){ activeCat = chip.dataset.cat; $$('#chips button').forEach(b => b.setAttribute('aria-pressed', b === chip)); renderPicks(); return; }
    const line = e.target.closest('.line');
    if (line){
      const l = cart.get(line.dataset.key); if (!l) return;
      if (e.target.closest('[data-inc]')) l.qty = Math.min(MAX_QTY, l.qty + 1);
      else if (e.target.closest('[data-dec]')){ l.qty--; if (l.qty <= 0) cart.delete(line.dataset.key); }
      else if (e.target.closest('[data-rm]')) cart.delete(line.dataset.key);
      else return;
      update();
    }
  });

  $('#orderForm').addEventListener('input', update);
  $('#orderForm').addEventListener('change', update);
  const revalidate = () => { if (!$('#formError').hidden) validate({scroll:false}); };
  $('#orderForm').addEventListener('input', revalidate);
  $('#orderForm').addEventListener('change', revalidate);
  document.addEventListener('click', e => { if (e.target.closest('[data-add],.stepper button')) setTimeout(revalidate, 0); });
  $('#orderForm').addEventListener('submit', e => e.preventDefault());

  $('#btnCopy').addEventListener('click', async () => {
    if (!validate()) return;
    const ok = await copyText(update());
    toast(ok ? 'Order copied! Send it to us to confirm.' : 'Could not copy. Select the summary and copy it.');
    confirmOn($('#btnCopy'), ok ? 'Copied \u2713' : 'Copy failed');
  });
  ['#btnText', '#btnEmail'].forEach(s => $(s).addEventListener('click', e => { update(); if (!validate()) e.preventDefault(); }));

  // chips: hide the right-edge fade once scrolled to the end
  const chipRow = $('#chips');
  const chipFade = () => chipRow.classList.toggle('at-end', chipRow.scrollLeft + chipRow.clientWidth >= chipRow.scrollWidth - 4);
  chipRow.addEventListener('scroll', chipFade, {passive:true});
  window.addEventListener('resize', chipFade);
  chipFade();

  // ---- Pay now (Stripe Checkout via the checkout backend) ----
  const payBtn = $('#btnPay');
  if (payBtn){
    payBtn.hidden = !CHECKOUT_URL;
    payBtn.addEventListener('click', async () => {
      if (!CHECKOUT_URL || !validate({scroll:false})) return;
      const payload = {
        cart: [...cart.values()].map(l => ({item: l.item.id, option: l.opt[0], choice: l.choice, qty: l.qty})),
        fulfil: F.fulfil(),
        date: F.date(),
        addons: $$('[data-addon]:checked').map(i => i.dataset.addon),
        name: F.name(), phone: F.phone(), address: F.addr(), notes: F.notes()
      };
      payBtn.disabled = true; const old = payBtn.textContent; payBtn.textContent = 'Opening secure checkout…';
      try {
        const r = await fetch(CHECKOUT_URL.replace(/\/$/, '') + '/create-checkout-session', {
          method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(payload)});
        const data = await r.json().catch(() => ({}));
        if (!r.ok || !data.url) throw new Error(data.error || 'Could not start checkout.');
        window.location.href = data.url;
      } catch (e){
        const err = $('#formError'); err.textContent = e.message || 'Could not start checkout. You can send your order by text instead.'; err.hidden = false;
        payBtn.disabled = false; payBtn.textContent = old;
      }
    });
  }

  // ---- return states from Stripe: ?paid=1 / ?canceled=1 ----
  const qs = new URLSearchParams(window.location.search);
  const banner = $('#payBanner');
  if (banner && qs.get('paid') === '1'){
    banner.hidden = false;
    banner.textContent = 'Thank you! Your payment went through and your order is in. We\u2019ll contact you to confirm the details.';
    banner.classList.add('ok');
    cart.clear(); saveCart(); update();
  } else if (banner && qs.get('canceled') === '1'){
    banner.hidden = false;
    banner.textContent = 'Checkout was canceled. Your cart is still here whenever you\u2019re ready.';
  }
  if (banner && !banner.hidden){
    history.replaceState(null, '', window.location.pathname + window.location.hash);
    $('#order').scrollIntoView();
  }

  // hero clip: autoplay only when motion is allowed
  const hv = $('#heroVideo');
  if (hv){
    const rm = window.matchMedia('(prefers-reduced-motion: reduce)');
    const sync = () => { if (rm.matches){ hv.pause(); hv.removeAttribute('autoplay'); } else { hv.play().catch(() => {}); } };
    sync(); rm.addEventListener && rm.addEventListener('change', sync);
  }

  // gallery lightbox
  const lb = $('#lightbox');
  if (lb && typeof lb.showModal === 'function'){
    const items = $$('#galleryGrid .g-item');
    let idx = 0, opener = null;
    const show = i => {
      idx = (i + items.length) % items.length;
      const it = items[idx];
      $('#lbWebp').srcset = it.dataset.full + '.webp';
      const img = $('#lbImg'); img.src = it.dataset.full + '.jpg'; img.alt = $('img', it).alt;
      $('#lbCap').textContent = it.dataset.cap || '';
    };
    items.forEach((it, i) => it.addEventListener('click', () => { opener = it; show(i); lb.showModal(); }));
    $('#lbClose').addEventListener('click', () => lb.close());
    $('#lbPrev').addEventListener('click', () => show(idx - 1));
    $('#lbNext').addEventListener('click', () => show(idx + 1));
    lb.addEventListener('click', e => { if (e.target === lb) lb.close(); });
    lb.addEventListener('keydown', e => { if (e.key === 'ArrowRight') show(idx + 1); if (e.key === 'ArrowLeft') show(idx - 1); });
    lb.addEventListener('close', () => { if (opener) opener.focus(); });
  }

  // nav
  const nav = $('#nav'), tog = $('#navToggle');
  tog.addEventListener('click', () => { const o = nav.classList.toggle('open'); tog.setAttribute('aria-expanded', o); tog.setAttribute('aria-label', o ? 'Close menu' : 'Open menu'); });
  nav.addEventListener('click', e => { if (e.target.closest('a')){ nav.classList.remove('open'); tog.setAttribute('aria-expanded', false); } });
  const closeNav = () => { nav.classList.remove('open'); tog.setAttribute('aria-expanded', false); tog.setAttribute('aria-label', 'Open menu'); };
  document.addEventListener('click', e => {
    if (nav.classList.contains('open') && !nav.contains(e.target) && !tog.contains(e.target)) closeNav();
  });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && nav.classList.contains('open')){ closeNav(); tog.focus(); }
  });
  const hdr = $('.site-header');
  const setHdrH = () => document.documentElement.style.setProperty('--hdr-h', Math.round(hdr.getBoundingClientRect().height) + 'px');
  setHdrH(); window.addEventListener('resize', setHdrH);
  const onScroll = () => hdr.classList.toggle('scrolled', window.scrollY > 24);
  onScroll(); window.addEventListener('scroll', onScroll, {passive:true});

  if ('IntersectionObserver' in window){
    new IntersectionObserver(es => { orderInView = es[0].isIntersecting; syncCartbar(); }, {threshold:0.05}).observe($('#order'));
    const links = $$('.nav a[href^="#"]:not(.nav-cta)');
    const io = new IntersectionObserver(es => es.forEach(en => {
      if (en.isIntersecting) links.forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#' + en.target.id));
    }), {rootMargin:'-45% 0px -50% 0px'});
    ['featured', 'menu', 'addons', 'policies', 'order'].forEach(id => io.observe($('#' + id)));
  }
  update();
}
init();
})();
