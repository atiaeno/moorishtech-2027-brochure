<!-- © Atia Hegazy — atiaeno.com -->
# MoorishTech 2027 trifold: print quality report

Date: 2027-01-01. **Status: DRAFT FOR APPROVAL (maquette à valider). Not cleared for printing.**

## Must be confirmed before printing

| # | Item | Why |
|---|---|---|
| 1 | Ayoub El Aissaoui's written approval | Needed for commercial use of both photos and for appearing as ambassador. No approval document was supplied. |
| 2 | Photo ownership | The photos came from the `D:\other\ayoub` project. The photographer's rights are unknown. His sweatshirt on Face 5 carries a printed design. |
| 3 | Email | The brief says `admin@moorishtechllc.com` (used here). The live website says `contact@moorishtechllc.com`. |
| 4 | WhatsApp 07 08 25 25 00 | Same number as the live website, but still marked "à confirmer" in the brief. The QR opens `https://wa.me/212708252500`. |
| 5 | Fold type and panel widths | Assumed: roll fold, 100 / 100 / 97 mm, opening right to left. |
| 6 | Paper and ICC profile | Assumed: coated paper, PSO Coated v3 (FOGRA51). Uncoated paper needs a new export. |
| 7 | Darija proofreading by a native speaker | The text matches the brief, but was not reviewed by a native proofreader. |

## Checked and passed

| Check | Result |
|---|---|
| Format | 2 pages, trim 297 × 210 mm, 3 mm bleed on four sides, TrimBox and BleedBox set |
| PDF standard | Written as PDF/X-4 with embedded output intent |
| Colour | Every object is CMYK or gray. No RGB left |
| Ink coverage | Maximum 296 % outside, 263 % inside (measured at 150 ppi) |
| Fonts | 5 Cairo weights, all embedded. Text is live, not an image |
| Images | All 300 ppi or more at printed size (Ayoub: 326 and 338 ppi) |
| Safe margins | All text at least 5 mm from trim and folds |
| Text | Every Arabic line of the six faces is present, compared automatically with the brief |
| Prices, statistics, quotes | None |
| QR code | Vector, black ink only, about 39 mm wide plus quiet zone. Decoded by software from both PDFs |
| Ayoub's photos | Cut out by Codex. 0 changed pixels in the solid area; only edge pixels were cleaned. The cover adds a dark fade over the lower sweatshirt |
| Rendering | Both PDFs look the same in MuPDF and Poppler; the print PDF also in Ghostscript |
| Folding order | Simulated in 3D with exact panel widths (`Fold_Map.pdf`) |

## Not checked

- PDF/X-4 compliance in Acrobat Preflight or a similar certified tool: none is installed here.
- QR scan with a real phone.
- Paper print at real size and a hand-folded test.
- Printed colour proof. The turquoise will look duller in CMYK than on screen; this is normal.
- Small dark-blue text prints with four inks. Ask the printer whether registration is good enough, or switch it to one ink.

## Additions to the brief's text

- Face 2, inside the phone: "مشروعك ما بانش هنا" and "صورة توضيحية" (marks it as an illustration, not a real search result).
- Face 3: "Map data © OpenStreetMap contributors", required by the map licence.
- Face 1: the brand name appears as the official logo instead of typed capitals.

## Replaced because assets were missing

- No authorised photo of Nador was supplied. Face 3 uses a 3D relief built from the real outline of the Marchica lagoon.
- The logo is a 600 px PNG: sharp at this size (about 400 ppi), but a vector version is better for larger formats.
