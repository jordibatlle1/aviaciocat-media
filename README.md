# aviaciocat-media

Imatges de les targetes First Wave d'AVIACIÓ.cat (1600 × 900 px).

- `first-wave/AAAA-MM-DD/<slug>.png`: les targetes de cada dia, amb el `cards.json` que les ha generat.
- `kit/`: la plantilla (`x-card.html`), el renderitzador (`render_x_cards.py`) i les tipografies Newsreader i Schibsted Grotesk (llicència SIL OFL).

Ús: `python3 kit/render_x_cards.py cards.json SORTIDA`

## ELMOTOR.cat (Cold Start)

Les targetes Cold Start d'ELMOTOR.cat, del mateix grup, viuen en aquest repositori, però a la branca `elmotor`, perquè la tasca diària de Cold Start i la de First Wave no es trepitgin. La branca `main` és només d'AVIACIÓ.cat.

- A la branca `elmotor`: `elmotor/kit/` (plantilla, renderitzador i tipografies) i `elmotor/cold-start/AAAA-MM-DD/` (les targetes de cada dia amb el seu `cards.json`).
