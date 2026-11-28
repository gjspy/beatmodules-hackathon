// The map, the stall dialog and the server all refer to the same case ID.
const $ = (id) => document.getElementById(id);
const dialog = $('stall');
const help = $('instructions');
const complete = $('complete');
const leo = $('leo');
const locations = {
  'fake-article': { x: 26, y: 31, theme: 'news', symbol: '▤' },
  'scam-shop': { x: 75, y: 42, theme: 'shop', symbol: '▰' },
  'misleading-image': { x: 29, y: 73, theme: 'photo', symbol: '▧' },
};
const spawn = { x: 52, y: 76 };
const reach = 17;
const walkSpeed = 31;
const directions = {
  a: [-1, 0], arrowleft: [-1, 0], d: [1, 0], arrowright: [1, 0],
  w: [0, -1], arrowup: [0, -1], s: [0, 1], arrowdown: [0, 1],
};

const heldKeys = new Set();
const stamps = new Set();
const cluesByCase = new Map();
let position = { ...spawn };
let session = newSession();
let stalls = [];
let nearby = null;
let active = null;
let summaryPending = false;
let frame = 0;
let lastFrame = null;

function newSession() {
  // A random visit ID gives each playthrough a clean slate without asking for a name.
  return Array.from(crypto.getRandomValues(new Uint8Array(16)),
    (byte) => byte.toString(16).padStart(2, '0')).join('');
}

async function api(path, body) {
  // A stalled connection can recover on retry. It should not leave the player waiting forever.
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), 8000);
  try {
    const options = { signal: controller.signal };
    if (body) {
      options.method = 'POST';
      options.headers = { 'Content-Type': 'application/json' };
      options.body = JSON.stringify(body);
    }
    const response = await fetch(path, options);
    if (!response.ok) throw new Error('Server request failed');
    return await response.json();
  } finally {
    clearTimeout(timer);
  }
}

function button(text, run) {
  const control = document.createElement('button');
  control.type = 'button';
  control.textContent = text;
  control.addEventListener('click', run);
  return control;
}

function paintPosition() {
  leo.style.left = position.x + '%';
  leo.style.top = position.y + '%';

  // Only announce when the nearest stall changes. Walking frames stay quiet.
  let next = null;
  let distance = reach;
  for (const stall of stalls) {
    const gap = Math.hypot(position.x - stall.x, position.y - stall.y);
    if (gap < distance) {
      distance = gap;
      next = stall;
    }
  }
  if (next !== nearby) {
    nearby?.control.classList.remove('nearby');
    nearby = next;
    nearby?.control.classList.add('nearby');
    $('interact').disabled = !nearby;
    $('interact').textContent = nearby ? 'Open ' + nearby.stall : 'Open nearby stall';
    $('guide').textContent = nearby ? nearby.stall + ' is nearby' : 'Walk to a stall or tap it to open.';
  }
}

function stopWalking() {
  // Moving only while keys are held prevents a stuck key when a dialog takes focus.
  heldKeys.clear();
  cancelAnimationFrame(frame);
  frame = 0;
  lastFrame = null;
  leo.classList.remove('walking');
}

function walk(now) {
  const elapsed = lastFrame === null ? 0.017 : Math.min((now - lastFrame) / 1000, 0.04);
  lastFrame = now;
  let dx = 0;
  let dy = 0;
  for (const key of heldKeys) {
    dx += directions[key][0];
    dy += directions[key][1];
  }

  // Normalising keeps diagonal walking at the same speed. The limits keep Leo on the map.
  dx = Math.sign(dx);
  dy = Math.sign(dy);
  const magnitude = Math.hypot(dx, dy);
  if (magnitude) {
    const nextX = Math.max(5, Math.min(95, position.x + dx / magnitude * elapsed * walkSpeed));
    const nextY = Math.max(13, Math.min(92, position.y + dy / magnitude * elapsed * walkSpeed));
    leo.classList.toggle('walking', nextX !== position.x || nextY !== position.y);
    position = { x: nextX, y: nextY };
    paintPosition();
  } else {
    leo.classList.remove('walking');
  }
  frame = requestAnimationFrame(walk);
}

function updateStamps() {
  $('progress').textContent = stamps.size + ' of ' + stalls.length + ' stamps';
  $('stamp-slots').replaceChildren(...stalls.map(({ id }) => {
    const slot = document.createElement('span');
    if (stamps.has(id)) slot.textContent = '✓';
    return slot;
  }));
  for (const stall of stalls) {
    const earned = stamps.has(stall.id);
    stall.control.classList.toggle('stamped', earned);
    stall.control.setAttribute('aria-label', stall.stall + (earned ? ', stamp earned' : ''));
  }
}

function postAction(visit, route, fields, showResult) {
  return async () => {
    if (active !== visit || visit.pending) return;
    visit.pending = true;
    dialog.setAttribute('data-busy', '');
    $('stall-status').textContent = 'One moment…';
    try {
      const result = await api(route, {
        session_id: visit.session,
        scenario_id: visit.data.id,
        ...fields,
      });
      // An older response must not update a different stall opened in the meantime.
      if (active === visit) showResult(result);
      // Save checks that reached the server even if the player backed out while waiting.
      else if (session === visit.session && fields.check_id) {
        visit.clues.set(fields.check_id, result.clue);
        if (active?.data?.id === visit.data.id) showClues(active, fields.check_id);
      }
    } catch {
      if (active === visit) showFeedback('Could not reach SIGNAL. Try this action again.');
    } finally {
      visit.pending = false;
      if (active === visit) {
        dialog.removeAttribute('data-busy');
        $('stall-status').textContent = '';
      }
    }
  };
}

function showClues(visit, highlighted) {
  // Reopening a stall restores the clues already found on this visit.
  for (const [id, clue] of visit.clues) {
    if (visit.visibleClues.has(id)) continue;
    const check = visit.data.checks.find((item) => item.id === id);
    const card = document.createElement('div');
    const label = document.createElement('strong');
    label.textContent = check.label;
    const explanation = document.createElement('p');
    explanation.textContent = clue;
    if (id === highlighted) card.className = 'reveal';
    card.append(label, explanation);
    $('clues').append(card);
    visit.visibleClues.add(id);
    const control = visit.checkControls.get(id);
    control.dataset.checked = '';
    control.textContent = check.label + ' · Checked';

    // The matching crop and different caption teach us to trace where a photo came from.
    if (visit.data.id === 'misleading-image' && id === 'image-search' && visit.data.image) {
      $('gallery-photo').src = $('evidence-photo').src;
      $('source-photo').hidden = false;
      $('source-photo').classList.toggle('reveal', id === highlighted);
    }
  }
}

function showFeedback(message, earned = false) {
  const panel = $('feedback');
  panel.textContent = message;
  panel.className = earned ? 'earned' : '';
  if (message) panel.scrollIntoView({ block: 'nearest', behavior: 'instant' });
}

function showAnswer(visit, result) {
  if (!result.complete) {
    showFeedback(result.feedback);
    return;
  }
  const { id, stall } = visit.data;
  if (stamps.has(id)) {
    showFeedback(result.feedback + ' This stall already has a stamp.', true);
    return;
  }
  stamps.add(id);
  updateStamps();
  showFeedback(result.feedback + ' Stamp earned.', true);
  $('toast').textContent = 'Stamp earned at ' + stall + '.';
  // Let the player finish reading before opening the end-of-visit recap.
  summaryPending = stamps.size === stalls.length;
}

async function openStall(entry) {
  if (document.querySelector('dialog[open]')) return;
  stopWalking();

  // Open the stall immediately. A late response only fills this particular visit.
  const visit = { session, data: null, clues: cluesByCase.get(entry.id) ?? new Map(),
    visibleClues: new Set(), pending: false };
  cluesByCase.set(entry.id, visit.clues);
  active = visit;
  $('place').textContent = entry.stall + ' · Fictional';
  $('claim-title').textContent = entry.stall;
  $('stall-status').textContent = 'Opening the claim…';
  $('case-body').hidden = true;
  dialog.removeAttribute('data-busy');
  // Leaving the stall returns keyboard focus to its map marker.
  entry.control.focus({ preventScroll: true });
  dialog.showModal();
  dialog.querySelector('.dialog-content').scrollTop = 0;
  try {
    const data = await api('/api/scenarios/' + encodeURIComponent(entry.id));
    if (active !== visit || !dialog.open) return;
    visit.data = data;
    $('claim-title').textContent = data.title;
    $('claim').textContent = data.content;
    $('stall-status').textContent = '';
    showFeedback('');
    $('clues').replaceChildren();

    const photo = $('evidence-photo');
    $('photo-comparison').hidden = !data.image;
    $('source-photo').hidden = true;
    $('gallery-photo').removeAttribute('src');
    if (data.image) photo.src = '/' + data.image;
    else photo.removeAttribute('src');

    visit.checkControls = new Map(data.checks.map((check) => {
      const requestCheck = postAction(visit, '/api/check', { check_id: check.id }, (result) => {
        visit.clues.set(check.id, result.clue);
        showClues(visit, check.id);
      });
      const control = button(check.label, () => {
        if (visit.clues.has(check.id)) $('stall-status').textContent = 'Source already checked.';
        else requestCheck();
      });
      return [check.id, control];
    }));
    $('checks').replaceChildren(...visit.checkControls.values());
    $('choices').replaceChildren(...data.choices.map((choice) =>
      button(choice.text, postAction(visit, '/api/answer', { choice_id: choice.id },
        (result) => showAnswer(visit, result)))));
    $('case-body').hidden = false;
    showClues(visit);
  } catch {
    if (active === visit) $('stall-status').textContent = 'Could not open this claim. Go back and try this stall again.';
  }
}

function interact() {
  if (nearby) openStall(nearby);
  else if (stalls.length) $('guide').textContent = 'Move closer to a stall or open it using its button.';
}

function restart() {
  stopWalking();
  session = newSession();
  stamps.clear();
  cluesByCase.clear();
  summaryPending = false;
  $('toast').textContent = '';
  position = { ...spawn };
  paintPosition();
  $('guide').textContent = 'New visit. Walk to a stall or tap it to open.';
  updateStamps();
}

$('interact').addEventListener('click', interact);
$('close').addEventListener('click', () => dialog.close());
dialog.addEventListener('close', () => {
  if (dialog.open) return;
  active = null;
  if (summaryPending) {
    summaryPending = false;
    complete.showModal();
  }
});
$('help').addEventListener('click', () => {
  stopWalking();
  help.showModal();
});
$('restart').addEventListener('click', restart);
$('play-again').addEventListener('click', () => {
  complete.close();
  restart();
  $('help').focus();
});

// The setting removes decorative motion without removing movement or feedback.
const deviceMotion = matchMedia('(prefers-reduced-motion: reduce)');
let motionOverride = null;
function applyMotion() {
  const reduced = motionOverride ?? deviceMotion.matches;
  document.documentElement.classList.toggle('motion-override', motionOverride !== null);
  document.documentElement.classList.toggle('reduce-motion', reduced);
  $('motion').setAttribute('aria-pressed', String(reduced));
}
$('motion').addEventListener('click', () => {
  motionOverride = !(motionOverride ?? deviceMotion.matches);
  applyMotion();
});
deviceMotion.addEventListener('change', applyMotion);
applyMotion();

document.addEventListener('keydown', (event) => {
  if (document.querySelector('dialog[open]') || event.ctrlKey || event.metaKey || event.altKey) return;
  const key = event.key.toLowerCase();
  if (Object.hasOwn(directions, key)) {
    event.preventDefault();
    heldKeys.add(key);
    if (!frame) walk(performance.now());
  } else if (key === 'e' && !event.repeat) {
    interact();
  }
});
document.addEventListener('keyup', (event) => {
  heldKeys.delete(event.key.toLowerCase());
  if (!heldKeys.size) stopWalking();
});
window.addEventListener('blur', stopWalking);
document.addEventListener('visibilitychange', () => {
  if (document.hidden) stopWalking();
});

async function start() {
  try {
    const data = await api('/api/scenarios');
    // Match by case ID so reordering the JSON cannot move a claim to the wrong stall.
    stalls = data.filter(({ id }) => Object.hasOwn(locations, id)).map((item) => {
      const entry = { ...item, ...locations[item.id] };
      const marker = button(item.stall, () => openStall(entry));
      const art = document.createElement('span');
      art.className = 'booth';
      art.setAttribute('aria-hidden', 'true');
      const symbol = document.createElement('span');
      symbol.className = 'booth-symbol';
      symbol.textContent = entry.symbol;
      art.append(symbol);
      marker.prepend(art);
      marker.className = 'stall-marker ' + entry.theme;
      marker.style.left = entry.x + '%';
      marker.style.top = entry.y + '%';
      $('stalls').append(marker);
      entry.control = marker;
      return entry;
    });
    $('guide').textContent = 'Walk to a stall or tap it to open.';
    paintPosition();
    updateStamps();
  } catch {
    $('guide').textContent = 'Could not load Riverside. Refresh to try again.';
  }
}
start();
