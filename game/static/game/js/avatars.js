const AVATARS = ['🧙','🦸','🤖','🦊','🐼','🦁','🐸','🐧','🦋','🦄','🐯','🎩','🦅','🐙','🎓','🦖','🧪','🔭','📐','🎲'];

function buildAvatarGrid(gridId, inputId, defaultAvatar) {
  const grid = document.getElementById(gridId);
  if (!grid) return;
  let selected = defaultAvatar;
  AVATARS.forEach(emoji => {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'av-btn' + (emoji === defaultAvatar ? ' selected' : '');
    btn.textContent = emoji;
    btn.onclick = () => {
      grid.querySelectorAll('.av-btn').forEach(b => b.classList.remove('selected'));
      btn.classList.add('selected');
      selected = emoji;
      document.getElementById(inputId).value = emoji;
    };
    grid.appendChild(btn);
  });
  document.getElementById(inputId).value = defaultAvatar;
}
