
(function(){
  const items = window.EASY_STEP_GLYPHS || [];
  let i = 0;
  const glyph = document.getElementById("rotating-glyph");
  const label = document.getElementById("rotating-label");
  if (!glyph || !label || items.length < 2) return;
  setInterval(function(){
    i = (i + 1) % items.length;
    glyph.textContent = items[i].glyph;
    label.textContent = items[i].label;
  }, 1800);
})();
