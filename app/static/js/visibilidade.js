'use strict';
document.querySelectorAll('[data-toggle]').forEach(button => button.addEventListener('click', () => {
  const field = document.getElementById(button.dataset.toggle);
  if (!field) return;
  const mostrar = field.type === 'password';
  field.type = mostrar ? 'text' : 'password';
  button.textContent = mostrar ? 'Ocultar' : 'Mostrar';
  button.setAttribute('aria-pressed', String(mostrar));
}));
