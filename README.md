# Blind Box Studio

## Add a collection

Create a folder under `collections/` with a unique name, e.g. `my-new-series`. Upload a packaging picture named `box.jpeg` and an optional rare prize named `secret.jpeg` or multiple rare prizes named `secret-1.jpeg`, `secret-2.jpeg`, etc. (PNG, JPG, JPEG and WebP also supported). Upload regular character pictures with unique filenames. Add `collection.json`:

```json
{
  "name": "My New Series",
  "secretName": "Secret",
  "characters": [
    {
      "name": "Character One",
      "image": "character-1.jpeg"
    },
    {
      "name": "Character Two",
      "image": "character-2.jpeg"
    }
  ]
}
```

Every folder with a collection.json is discovered automatically at deployment. Secrets are recognized by the reserved filename stems `secret` and `secret-N`; no manual weights are needed. The combined secret probability is 1/72, split equally between secret characters. Regular characters split the remaining probability equally. Optional `secretNames` maps each filename stem to its display name. With no secret, regulars have equal odds. Shake hints, box swaps and doodle reveals are shared across collections.

GitHub Pages deploys on main pushes via Actions. To preview locally, run `python3 scripts/build_collections.py` then `python3 -m http.server 8000 --directory _site`. Pull history is session-only.
