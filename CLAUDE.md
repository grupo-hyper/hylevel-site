# Site HyLevel Club

Site estático, sem build, publicado a partir da `main`.

- Depois de alterar qualquer CSS ou JS em `assets/`, rode `python3 scripts/versionar.py` e inclua os HTML alterados no mesmo commit. Isso evita que o navegador use CSS ou JS antigo do cache com a página nova.
- Todo `<svg>` de ícone leva `width` e `height` no próprio HTML, para não crescer se o CSS falhar.
