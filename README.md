# aviaciocat-media

Imatges de les targetes First Wave d'AVIACIÓ.cat (1600 × 900 px).

- `first-wave/AAAA-MM-DD/<slug>.png`: les targetes de cada dia, amb el `cards.json` que les ha generat.
- `kit/`: la plantilla (`x-card.html`), el renderitzador (`render_x_cards.py`) i les tipografies Newsreader i Schibsted Grotesk (llicència SIL OFL).

Ús: `python3 kit/render_x_cards.py cards.json SORTIDA`

## CONDUCCIÓ.cat (Cold Start)

Les targetes Cold Start de CONDUCCIÓ.cat (abans ELMOTOR.cat), del mateix grup, fan servir aquest repositori fins que tinguin el seu. Es desen a la branca `elmotor`, perquè la tasca diària de Cold Start i la de First Wave no es trepitgin en fer push a `main`.

- `elmotor/cold-start/AAAA-MM-DD/<slug>.png`: les targetes de cada dia, amb el `cards.json` que les ha generat. A `elmotor/cold-start/exemple/` hi ha un exemple.
- `elmotor/kit/`: la plantilla de CONDUCCIÓ.cat (`x-card.html`), el renderitzador (`render_x_cards.py`, amb el camp `section` al JSON) i les mateixes tipografies.

Ús: `python3 elmotor/kit/render_x_cards.py cards.json SORTIDA`
