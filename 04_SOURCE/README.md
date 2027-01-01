<!-- © Atia Hegazy — atiaeno.com -->
# Editable source

- `brochure.html`, `brochure.css`: text and layout, in real millimetres. Edit these.
- `assets/`: photos, cut-outs, logo, Cairo fonts (OFL), 3D renders, ICC profile. `assets/render/*.blend` and `mockup.blend` open in Blender 4.5.
- `concept/`: first concept image, its font list and the prompts. Its sample text is not the final text.
- `scripts/`: run in this order, where `<work>` is any temporary folder.
  1. `scenes.py <scene> <out.png> 96`: 3D artwork (cover, coverfront, lagoon, find, basket, board, phone, shop)
  2. `build.py <work>`: layout PDF, QR code and margin check
  3. `export.py <work> <gswin64c.exe>`: print PDF, digital PDF, previews
  4. `preflight.py <work> <gswin64c.exe>`: print checks
  5. `mockup.py main|steps <out.png> <Exterior.png> <Interior.png> 160 1`, then `foldmap.py`
- Needs Python 3.11 with bpy 4.5, playwright, pikepdf, pymupdf, pillow, numpy, segno, zxing-cpp, plus Chrome and Ghostscript 10.
- To change the WhatsApp number, edit `URL` in `build.py` and the number in `brochure.html`.

## Direction
Two directions were considered: "Le déclic" (Ayoub bursts out of the phone) and "قلب على راسك" (a magnifier over an empty street). The first was chosen: his face and 2027 are understood at a glance. The search field is the recurring thread: cover, phone, shop sign, magnifier.
