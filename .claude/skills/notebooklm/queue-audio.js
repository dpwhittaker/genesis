// Queues a lesson's two Deep Dive episodes in an open Gemini Notebook (NotebookLM)
// notebook, one after the other: Audio Overview tile → Customize dialog → Deep Dive,
// English, the length preset, the focus prompt → "Generate now".
//
// Don't run this file directly: queue-audio-js.sh prepends `const CONFIG = {...}` (each
// episode's length preset and focus prompt, checked) and prints the whole script, which
// goes in ONE javascript_tool call on the notebook tab. It returns what it queued and
// what the Studio panel listed afterwards. With CONFIG.dryRun it fills and checks each
// dialog, then closes it instead of generating.

const sleep = ms => new Promise(r => setTimeout(r, ms));
const waitFor = async (fn, what, ms = 10000) => {
  const t0 = Date.now();
  while (Date.now() - t0 < ms) { const v = fn(); if (v) return v; await sleep(200); }
  throw new Error('timed out waiting for ' + what);
};
const text = el => el ? el.textContent.replace(/\s+/g, ' ').trim() : '';
// The Studio tile is a div, not a button, and opens the Customize dialog directly.
const tile = () => document.querySelector('[aria-label="Audio Overview"].create-artifact-button-container');
// The page has other textareas (web search, chat) and a hidden emoji-palette dialog,
// so find the Customize dialog through its focus box.
const focusBox = () => document.querySelector('textarea[aria-label="What should the AI hosts focus on in this episode?"]');
const setValue = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set;

const queued = [];
for (const { name, length, focus } of CONFIG.episodes) {
  // After the first Generate now, a "Get notified" card slides in above the tiles and
  // the first click can land mid-animation (Session 13, 2026-11-04). Scroll the tile
  // into view, let it settle, and click again if the dialog has not opened.
  for (let attempt = 0; !focusBox() && attempt < 3; attempt++) {
    const t = await waitFor(tile, 'the Audio Overview tile');
    t.scrollIntoView({ block: 'center' });
    await sleep(800);
    t.click();
    try { await waitFor(focusBox, 'the Customize dialog', 6000); } catch (e) { if (attempt === 2) throw e; }
  }
  const box = await waitFor(focusBox, 'the Customize dialog');
  const dlg = box.closest('mat-dialog-container');
  const button = label => [...dlg.querySelectorAll('button')].find(b => text(b) === label);

  // Format tiles are mat-radio-buttons around real radio inputs; Deep Dive is the first.
  const deep = [...dlg.querySelectorAll('mat-radio-button')].find(r => text(r).startsWith('Deep Dive'));
  if (!deep) throw new Error('no Deep Dive format tile');
  const deepInput = deep.querySelector('input[type=radio]');
  if (!deepInput.checked) deepInput.click();
  await waitFor(() => deepInput.checked, 'Deep Dive to be selected');

  // Language and Length are menu buttons (seen 2026-12-03; before that a mat-select and
  // a Short / Default / Long toggle group). Each button's text is its arrow icon's
  // ligature plus the current value: "keyboard_arrow_downEnglish".
  const menus = [...dlg.querySelectorAll('button[aria-haspopup=menu]')];
  const langBtn = menus.find(b => !/(Short|Default|Long)$/.test(text(b)));
  const lang = text(langBtn).replace(/^keyboard_arrow_down/, '');
  if (!lang.startsWith('English')) throw new Error(`the language is "${lang}", not English`);

  const lenBtn = menus.find(b => /(Short|Default|Long)$/.test(text(b)));
  if (!lenBtn) throw new Error('no Length menu button');
  if (!text(lenBtn).endsWith(length)) {
    const item = () => [...document.querySelectorAll('.cdk-overlay-container [role=menuitemradio]')]
      .find(m => m.offsetParent !== null && text(m).replace(/check$/, '') === length);
    if (!item()) lenBtn.click();
    (await waitFor(item, `the "${length}" length option`)).click();
  }
  await waitFor(() => text(lenBtn).endsWith(length), `"${length}" to be selected`);
  await waitFor(() => !document.querySelector('.cdk-overlay-container [role=menuitemradio]'), 'the Length menu to close');

  box.focus();
  setValue.call(box, focus);
  box.dispatchEvent(new Event('input', { bubbles: true }));
  box.dispatchEvent(new Event('change', { bubbles: true }));
  if (box.value !== focus) throw new Error('the focus box did not take the prompt');

  // "6 sources" on the source picker: all of the notebook's sources, unless someone unticked one.
  // The button's text carries its arrow icon's ligature, after the count until late 2026
  // ("6 sourceskeyboard_arrow_down") and before it since (Session 14, 2026-12-18:
  // "keyboard_arrow_right4 sources"), so strip either and fail loudly if it is missing.
  const sources = [...dlg.querySelectorAll('button')].map(b => text(b).replace(/keyboard_arrow_(down|up|left|right)/g, '').trim())
    .find(s => /^\d+ sources?$/.test(s));
  if (!sources) throw new Error('no "N sources" button in the Customize dialog');
  if (CONFIG.dryRun) {
    dlg.querySelector('button[aria-label="Close dialog"]').click();
  } else {
    // "Generate now", not "Generate later".
    (await waitFor(() => { const b = button('Generate now'); return b && !b.disabled && b; }, 'an enabled "Generate now"')).click();
  }
  await waitFor(() => !focusBox(), 'the dialog to close', 20000);
  await sleep(2000);
  queued.push({ name, length, sources, focusChars: focus.length, generated: !CONFIG.dryRun });
}
({ queued, studio: [...document.querySelectorAll('artifact-library-item')].map(text) })
