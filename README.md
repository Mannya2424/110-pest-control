# 110 Pest Control Services

The website at [110pestcontrol.com](https://110pestcontrol.com). Static files served by GitHub Pages, English and Spanish.

## Changing something

Every page is generated, so don't edit the `.html` files by hand.

1. Change the wording in `_build/content.py` (both languages), the layout in `_build/build.py`, or the look in `styles.css`.
2. Run `python3 _build/build.py`.
3. Commit everything it changed.

## The 3D house

- `_build/3d/models.js` holds the pests, palms, technicians and other models, `house.js` the house, `stage.js` the camera, lighting and animation, `pack.js` merges pieces so it draws fast.
- Run `sh _build/3d/build.sh` (needs Node) to rebuild `js/stage.js`, then the page build above.
- `images/toys/*.webp` are stills of the same models. `images/hero*.webp` show while the 3D loads.
- Devices without WebGL, with reduced motion or with data saver on get the flat drawing from `_build/scenes.py`.

## Quote form

The form posts to FormSubmit, which emails pestcontrol110@outlook.com and then sends the visitor to `/thanks/` or `/es/gracias/`.
Links like `/contact/?pest=rats` preselect the service. The keys are in `CHOICES` in `_build/content.py`.

## Policies and WDO

- Policy pages (privacy, terms, cookies, refunds, accessibility) live in `_build/legal.py`. Update them, and `UPDATED`, before adding analytics, ads, embeds, a new form service or a mailing list.
- `WDO_LIVE` in `_build/content.py` hides all WDO inspection content. Set it to `True` only once the state shows the termite/WDO category on the business license, then rebuild.
