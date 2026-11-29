# aviaciocat-media

Imatges de les targetes First Wave d'AVIACIÓ.cat (1600 × 900 px).

- `first-wave/AAAA-MM-DD/<slug>.png`: les targetes de cada dia, amb el `cards.json` que les ha generat.
- `kit/`: la plantilla (`x-card.html`), el renderitzador (`render_x_cards.py`) i les tipografies Newsreader i Schibsted Grotesk (llicència SIL OFL).

Ús: `python3 kit/render_x_cards.py cards.json SORTIDA`
