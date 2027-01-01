<!-- © Atia Hegazy — atiaeno.com -->
<div align="center">

<img src="docs/hero.webp" width="100%" alt="The ghost shop brochure, closed and open, on a yellow background">

# محلك شبح!

**كاين فالزنقة، وما كاينش فـ Google.**

*Your shop is a ghost: it's there in the street, but not on Google.*

A printed A4 trifold ad for [MoorishTech](https://moorishtechllc.com), made for small shops in Nador, Morocco.

![Format](https://img.shields.io/badge/format-A4_trifold-EC6E24?style=flat-square)
![Language](https://img.shields.io/badge/language-Darija-15191D?style=flat-square)
![Status](https://img.shields.io/badge/status-draft-FFC233?style=flat-square)

</div>

## The idea

Many good shops can't be found online. So the cover shows one hiding under a bedsheet. Open the brochure, the sheet flies off, and the shop appears.

<table>
<tr>
<td width="50%" align="center"><img src="docs/cover.webp" alt="Cover: a shop under a white bedsheet with two eye holes"><br><b>1. Cover</b><br>The ghost</td>
<td width="50%" align="center"><img src="docs/back.webp" alt="Back: a headline, a WhatsApp QR code and contact details"><br><b>3. Back</b><br>«بان قبل جارك!» Be seen before your neighbour</td>
</tr>
<tr>
<td colspan="2" align="center"><img src="docs/inside.webp" alt="Inside: the sheet flies away and the shop appears with a map pin and three services"><br><b>2. Inside</b><br>«هاهو بان!» There it is!</td>
</tr>
</table>

## Three services, one line each

| | Darija | Meaning |
| --- | --- | --- |
| **تبان** | يقلبو عليك، يلقاوك. | They search for you, they find you. |
| **تبيع** | المحل مسدود، والبيع خدام. | The shop is closed, the sales keep going. |
| **تسير** | السلعة والطلبات فبلاصة وحدة. | Stock and orders in one place. |

## Look

| Colour | Hex | Font | Used for |
| --- | --- | --- | --- |
| Orange | `#E86A22` | Lalezar | Headlines |
| Ink | `#15191D` | Beiruti | The line under a headline |
| Sun yellow | `#FFC233` | Cairo | Body text |
| Cream | `#FFF4E8` | | |

## Earlier versions

<table>
<tr>
<td width="50%" align="center"><img src="docs/v7.webp" alt="Version 7: a closed shop shutter that opens onto a lit shop"><br><b><a href="07_MOCKUP">The shutter</a></b></td>
<td width="50%" align="center"><img src="docs/v6.webp" alt="Orange layout, inside pages"><br><b><a href="06_ORANGE_MOCKUP">Orange layout</a></b></td>
</tr>
<tr>
<td align="center"><img src="docs/v1.webp" alt="First version, inside pages in turquoise and navy"><br><b><a href="02_DIGITAL">First version</a></b></td>
<td align="center"><img src="docs/site.webp" alt="Website draft: a night market where one shop lights up"><br><b><a href="site">Website draft</a></b></td>
</tr>
</table>

## Folders

| Folder | What is inside |
| --- | --- |
| [`09_MOCKUP`](09_MOCKUP) | The small magazine, «صنعتك زوينة، خسارة تبقى مخبية.»: newest design. The people in its photos are AI-generated |
| [`08_MOCKUP`](08_MOCKUP) | The ghost shop: design, artwork and source |
| [`07_MOCKUP`](07_MOCKUP) | The shutter |
| [`06_ORANGE_MOCKUP`](06_ORANGE_MOCKUP) | Orange layout |
| [`01_PRINT`](01_PRINT), [`02_DIGITAL`](02_DIGITAL), [`03_MOCKUP`](03_MOCKUP), [`05_QA`](05_QA) | First version: print PDF, digital files, mockups and checks |
| [`04_SOURCE`](04_SOURCE) | Shared fonts, photos, 3D scenes and scripts |
| [`site`](site) | One-page website draft |

## Render it again

You need Google Chrome and Python.

```bash
pip install playwright pillow zxing-cpp
python 08_MOCKUP/build8.py
```

This writes `Exterior.png` and `Interior.png` at 300 dpi and checks the margins and the QR code.

## Status

This is a design draft, not a print file. The text still needs a native Darija proofread.

The fonts are under the SIL Open Font License. The MoorishTech name and logo, the photos and the artwork are not licensed for reuse.

---

<div align="center">Designed by <a href="https://atiaeno.com">Atia Hegazy</a></div>
