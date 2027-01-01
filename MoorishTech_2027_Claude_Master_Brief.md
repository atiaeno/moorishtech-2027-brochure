# MOORISHTECH — NADOR 2027
## Master brief créatif et technique pour Claude

**Projet :** dépliant publicitaire professionnel A4, 3 volets, 6 faces, campagne de janvier 2027.

**Objectif :** amener les commerçants, indépendants, artisans, entreprises et porteurs de projets de Nador à réaliser l'importance de leur présence numérique, puis à demander un diagnostic gratuit. Ne pas vendre un site web dès le premier contact : provoquer une réflexion, rassurer, puis proposer une solution.

**Concept créatif :** « 2027… واش مشروعك مازال ما عندوش وجود رقمي؟ »
**Signature :** « عام جديد، حضور جديد. » / « خلي مشروعك يتلقى. »
**Marque :** MoorishTech.
**Ambassadeur proposé :** Ayoub El Aissaoui (العيساوي), créateur de contenu connu pour son humour et sa proximité avec le public. Instagram communiqué précédemment : https://www.instagram.com/l3issaoui1/ (à confirmer avec l'équipe avant publication).
**Langue :** darija marocaine naturelle en caractères arabes, facile à comprendre à Nador. Les noms de services français ou anglais ne sont ajoutés que s'ils facilitent la compréhension.
**Interdictions :** aucun prix, aucune remise fictive, aucune statistique non vérifiée, aucune promesse de classement Google, aucune fausse citation ni recommandation attribuée à Ayoub.

---

## 1. Mission et méthode pour Claude

Tu agis comme directeur artistique senior, designer éditorial, spécialiste du marketing local et opérateur prépresse. Tu dois réaliser des fichiers réellement exploitables, pas uniquement décrire un design.

1. Lis ce document intégralement et inventorie les assets fournis.
2. Charge les skills ci-dessous. Si un outil manque, annonce-le et propose un workflow équivalent sans prétendre qu'il existe.
3. Propose deux directions visuelles courtes ; choisis la plus adaptée à cet objectif et développe-la, sauf si le client a explicitement sélectionné une autre direction.
4. Conçois une maquette des six faces, puis les deux planches à plat.
5. Génère une illustration publicitaire 3D originale ou compose-la à partir des assets autorisés. Préserve une vraie hiérarchie typographique ; ne transforme pas les textes en image.
6. Crée le fichier source éditable, les exports, et un mockup 3D du dépliant plié.
7. Contrôle le résultat visuellement à taille réelle, teste le pliage et le QR code, puis corrige les défauts.
8. Rends tous les fichiers finaux avec un compte rendu de contrôle. Signale les données ou permissions manquantes avant impression.

### Skills Claude et outils recommandés

Dépôt officiel Anthropic : https://github.com/anthropics/skills

- **canvas-design** : https://github.com/anthropics/skills/tree/main/skills/canvas-design — composition originale, direction artistique et design graphique statique.
- **pdf** : https://github.com/anthropics/skills/tree/main/skills/pdf — création, inspection et manipulation des PDF ; complète ce skill par un véritable contrôle prépresse.
- **frontend-design** (facultatif, landing page et diagnostic web uniquement) : https://github.com/anthropics/skills/tree/main/skills/frontend-design.
- **Blender** (logiciel 3D, pas un skill Claude) : https://github.com/blender/blender — rendu de smartphone, objets 3D et mockup du dépliant, via Blender installé localement si disponible.
- **Scribus** (logiciel de PAO, pas un skill Claude) : https://www.scribus.net/ — recommandé pour la composition imprimable et les exports PDF/X avec gestion des couleurs, à condition de valider le rendu arabe et la version utilisée.
- Alternative : Affinity Publisher ou Adobe InDesign si disponibles ; ne prétends pas disposer de ces applications sans les vérifier.

### Installation dans Claude Code

Exécuter dans Claude Code si le dépôt officiel n'est pas déjà installé :

```text
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
/plugin install document-skills@anthropic-agent-skills
```

Puis demander explicitement : « Use canvas-design and pdf skills for this project. Use frontend-design only if building the optional landing page. »

Dans Claude.ai, utiliser les skills accessibles dans le compte ou importer les skills compatibles selon les options disponibles ; ne pas supposer que l'interface donne accès à Blender, Scribus, un générateur d'images ou à Instagram.

---

## 2. Stratégie : utiliser la notoriété de l'ambassadeur intelligemment

Ayoub n'est pas juste un modèle photo. Son rôle est de poser la question qui fait sourire, puis de provoquer un déclic chez le commerçant. Son humour doit rester chaleureux, sans se moquer des personnes qui n'ont pas de site.

### Références et droits

- Demander au client 3 à 5 photos haute résolution d'Ayoub, avec droit d'utilisation commerciale et, pour une version stylisée, accord sur l'usage de son image en 3D.
- Privilégier une photo réelle : expression reconnaissable, sympathique, sourcil levé ou geste de surprise, regard vers le lecteur ou le téléphone.
- Instagram sert de référence pour le ton et les codes visuels ; ne pas extraire automatiquement des photos du profil pour une publicité si les droits ne sont pas confirmés.
- Ne jamais inventer une citation, un témoignage ou une approbation personnelle. Toute réplique ci-dessous est une proposition de copywriting à faire valider.
- Si les références autorisées manquent, créer un cadre « Photo Ayoub à intégrer » dans les maquettes, sans substituer un faux visage ni inventer un portrait photoréaliste.
- Si une version 3D stylisée est utilisée, conserver les traits distinctifs sur la base d'assets validés et faire approuver l'illustration avant publication.

### Concept visuel principal : « Le déclic 2027 »

Ayoub en véritable photo détourée, pose expressive, dans une scène publicitaire 3D originale. Un smartphone surdimensionné montre une recherche générique « [الخدمة] الناظور » sans résultat correspondant au commerce fictif ; le texte d'interface est une illustration et non une capture de résultats réels. Des objets 3D simples (boutique, repère de carte, curseur de recherche) rendent l'idée compréhensible instantanément.

L'année **2027** doit être imposante et sculpturale, en 3D douce (matière satinée, ombres réalistes, turquoise). L'ensemble évoque une campagne premium, pas un jouet enfantin ni un montage de stickers.

- Ne pas encombrer la couverture : Ayoub + 2027 + accroche + marque, maximum.
- Créer un univers visuel cohérent pour les autres faces : petits éléments 3D complémentaires (vitrine, panier, tableau de bord), pas six personnages différents.
- Utiliser une référence authentique à Nador (vue urbaine ou Marchica autorisée), sans transformer le dépliant en brochure touristique.
- Variante possible : Ayoub stylisé en personnage 3D original, expressif et mature, si le client valide explicitement cette représentation.

### Prompt image — à donner au générateur d'images disponible

> Create an original premium Moroccan digital transformation advertising campaign visual. Use the supplied, commercially authorized reference photo of Ayoub El Aissaoui as the real photographic subject; preserve recognizable appearance and natural proportions. His warm comic expression conveys surprise as he looks at an oversized modern smartphone. A bold sculptural turquoise 2027, a tiny realistic Moroccan shop, a simple location pin and a search symbol emerge from the phone in an elegant 3D editorial composition. Use a midnight navy studio background, subtle teal reflections, realistic lighting, refined depth and generous negative space reserved for Arabic headline typography. Local Nador feeling without stereotypes. Mature, witty, human, sophisticated. No generated typography, fake logos, watermarks, invented brand names, or busy graphic clutter. High-resolution print-ready raster asset, wide enough for cropping. Compose all Arabic text separately in the layout tool.

Adapter le prompt : si la photo autorisée ou un outil d'image n'est pas disponible, ne pas générer le visage ; préparer un mockup avec emplacement photo.

---

## 3. Texte définitif du dépliant (6 faces)

Respecter les textes, la langue, le ton et l'absence de prix. De légères coupes éditoriales sont permises seulement pour la lisibilité, sans perdre les messages essentiels ; les changements doivent être signalés. Ne pas ajouter de faux badges ou de promesses.

### FACE 1 — Couverture (impact immédiat)

**2027**

**واش حنا فـ 2027 ومشروعك مازال ما عندوش وجود رقمي؟**

عام جديد، حضور جديد.

**خلي مشروعك يتلقى.**

MOORISHTECH

**Visuel :** Ayoub, expression humoristique naturelle, 2027 en 3D, smartphone. Faire du visage et du message les deux points d'attention principaux.

### FACE 2 — Le déclic (une question simple)

**إلى كنتي كليان، واش غادي تلقى مشروعك؟**

اليوم، قبل ما الناس يشريو ولا يمشيو لشي محل، بزاف منهم كيقلبو عليه فالإنترنت.

- واش مشروعك كيبان فـ Google؟
- واش الناس يقدرو يشوفو الخدمات والمنتوجات ديالك؟
- واش يقدرو يتواصلو معاك بسهولة؟
- واش الحضور ديالك فالويب كيعكس قيمة المشروع؟

**عندك مشروع مزيان، علاش يبقى غير الناس اللي حداك هما اللي كيعرفوه؟**

**Visuel :** une recherche illustrée sur smartphone, des questions claires, espace blanc.

### FACE 3 — L'opportunité locale et internationale

**مشروعك فالناظور… والكليان ديالك يقدر يكون فالعالم كامل.**

سواء عندك محل، مطعم، شركة، ورشة، كتبيع منتوجات ولا كتقدم خدمات، الإنترنت يقدر يفتح ليك أبواب جديدة.

- توصل لزبناء جدد.
- تعرف الناس بالخدمات ديالك.
- تكسب ثقة الكليان.
- توصل للجالية المغربية فالخارج.
- تبقى المعلومات ديال مشروعك متاحة حتى ملي المحل مسدود.

**الإنترنت ماشي بديل للمشروع ديالك، هو فرصة باش تكبرو.**

**Visuel :** Nador, vitrine locale, liaison visuelle 3D entre projet et téléphone d'un client. Pas de statistiques inventées.

### FACE 4 — Nos solutions (pas de prix)

**كل مشروع عندو احتياجاتو، وحنا عندنا الحلول.**

**تبان**
باش الناس يعرفوك ويلقاوك.
- لوغو وهوية بصرية.
- موقع إلكتروني احترافي.
- تهيئة الحضور فـ Google وGoogle Maps.
- تهيئة صفحات التواصل الاجتماعي.

**تبيع**
باش الكليان يقدر يطلب ويشري منك أونلاين.
- متجر إلكتروني وعرض المنتوجات.
- استقبال الطلبات.
- تكوين فاستعمال المتجر.

**تسير**
باش تخدم منظم وتطور مشروعك.
- تسيير السلعة والمخزون.
- تسيير الزبناء والطلبات.
- أنظمة معلوماتية حسب احتياجاتك.

**Visuel :** 3 modules homogènes, avec objets 3D sobres : loupe/repère, panier, tableau de bord. Aucun tableau tarifaire.

### FACE 5 — Accompagnement et services complémentaires

**ما محتاجش تكون خبير فالتكنولوجيا.**

نتا كتعرف المشروع ديالك، وحنا كنعاونوك باش تطورو رقمياً.

1. كنسمعو ليك ونفهمو المشروع.
2. كنشخصو الحضور الرقمي ديالك.
3. كنقترحو الحل اللي مناسب ليك.
4. كنصممو ونطورو المشروع معاك.
5. كنكونوك ونواكبوك من بعد الإطلاق.

**خدمات إضافية:**
- SEO وتحسين الظهور فمحركات البحث.
- صناعة المحتوى وتسيير الإعلانات.
- مواقع وتجارب تفاعلية 3D.
- الاستضافة والصيانة والدعم التقني.

**Visuel :** parcours simple et lisible. Mettre l'accent sur la proximité humaine.

### FACE 6 — Diagnostic gratuit et contact

**خلي 2027 تكون بداية جديدة لمشروعك.**

ما عارفش منين تبدا؟

**استافد من فحص مجاني للحضور الرقمي ديال مشروعك.**

كنشوفو كيفاش كيبان مشروعك فالإنترنت، وشنو تقدر تحسن باش يسهل على الكليان يلقاك.

**سكانِي الكود ولا تواصل معانا فـ WhatsApp.**

- WhatsApp : 07 08 25 25 00 [à confirmer]
- Email : admin@moorishtechllc.com [à confirmer]
- Site : moorishtechllc.com [à confirmer]
- الناظور — المغرب

MOORISHTECH
**عام جديد، حضور جديد.**

**Visuel :** véritable QR code lisible (voir section QA), espace de respiration et contraste élevé. Ne pas imprimer les mentions « à confirmer » une fois les coordonnées validées.

---

## 4. Identité visuelle et contraintes éditoriales

| Élément | Direction |
|---|---|
| Bleu nuit | #0B1F3A |
| Turquoise | #14B8A6 |
| Blanc | #FFFFFF |
| Accent CTA | #F59E0B, ponctuellement |
| Typographie arabe | Cairo ou Tajawal, fichiers de police licenciés |
| Chiffres et noms latins | Même famille ou complément sobre et lisible |
| Style | Publicité premium, contemporaine, graphique et humaine |
| Images | Photographie autorisée, 3D éditoriale et images originales |
| Ton | Proche, positif, jamais culpabilisant |

Ne pas reprendre un template générique de dépliant, ni une interface propriétaire à l'identique. Éviter les dégradés excessifs, les effets lumineux partout, les gros titres répétés et les icônes gratuites. Chaque face doit être distincte, équilibrée et immédiatement compréhensible.

Respecter la direction de lecture droite-à-gauche pour le texte arabe, les paragraphes, les listes et la séquence du dépliant. Vérifier la liaison des caractères arabes, ponctuation mixte, chiffres, acronymes et alignements. N'insère pas le texte arabe via un générateur d'images. Tester le moteur de composition avec des phrases du brief avant de réaliser les six faces.

---

## 5. Spécifications print — impératives

- Format ouvert fini : **297 × 210 mm (A4 paysage)**.
- 2 pages/impositions : une face extérieure et une face intérieure, contenant chacune 3 panneaux.
- Fond perdu : **3 mm** sur les quatre côtés (303 × 216 mm en incluant les fonds perdus).
- Marges de sécurité : au moins 5 mm des coupes et des plis ; plus si nécessaire.
- Images raster : viser 300 ppp effectifs à la taille imprimée. Les textes, logos et éléments graphiques restent vectoriels lorsque possible.
- Couleurs : conversion CMJN selon le profil ICC demandé par l'imprimeur (ne pas se contenter d'étiqueter le PDF comme CMYK). Contrôler la lisibilité, les noirs et la couverture d'encre.
- Fixer le type de pli avec l'imprimeur : pli roulé/en portefeuille ou accordéon. Pour un pli roulé, le panneau rentrant est légèrement plus étroit ; utiliser les dimensions fournies par l'imprimeur, pas trois panneaux identiques arbitrairement.
- Si le type de pli reste inconnu, proposer un provisoire avec hypothèse explicitement indiquée. Ne pas certifier prêt à imprimer avant confirmation.
- Organiser les panneaux pour une ouverture RTL correcte. Fournir un schéma numéroté des deux côtés et réaliser un test papier ou simulation de pliage montrant Face 1, Face 6, puis les faces intérieures dans l'ordre de lecture.
- Export préféré : PDF/X-4 ou le standard spécifié par l'imprimeur, avec polices intégrées, TrimBox 297 × 210 mm et BleedBox correcte. Traits de coupe seulement si l'imprimeur les demande ; ne pas imprimer les guides de pli sur l'artwork.
- Une version RGB légère est distincte pour écran/WhatsApp. Ne pas remplacer le PDF print par un HTML imprimé sans valider ses caractéristiques.
- Prévisualisation raster à 300 ppp du format avec bleed : environ 3579 × 2551 px (303 × 216 mm).

---

## 6. 3D : livrables distincts

Le 3D sert ici à trois choses différentes :

1. **Direction artistique :** illustrer le numérique visuellement, sans sacrifier la lisibilité.
2. **Mockup produit :** présenter le dépliant en situation (fermé, entrouvert, ouvert), papier réaliste, proportions A4 exactes. Utiliser les vrais panneaux exportés comme textures ; ne pas générer un faux contenu de brochure.
3. **Service MoorishTech :** inclure les sites 3D interactifs parmi les offres complémentaires, sans laisser entendre que chaque site est en 3D.

Si Blender est installé, construire un mockup avec géométrie réelle, shader papier mat, éclairage studio et rendu haute résolution. Conserver fichier .blend, textures et scripts éventuels. Si Blender manque, un mockup 2D propre est acceptable en l'indiquant ; ne prétendre à aucun rendu 3D non produit.

---

## 7. Activation de campagne (option créative hors dépliant)

Déploiement recommandé : janvier 2027, Nador et environs.

- Semaine 1 : teaser « 2027… واش مشروعك مازال ما عندوش وجود رقمي؟ »
- Semaine 2 : série « قلب على راسك » — Ayoub invite des commerçants volontaires à rechercher leur propre activité sur Google.
- Semaine 3 : visites terrain, distribution du dépliant et diagnostic gratuit.
- Semaine 4 : présentation des solutions تبان / تبيع / تسير selon les besoins.

### Reel proposé (20–30 secondes), à faire valider par Ayoub

Un commerçant est occupé dans sa boutique. Ayoub regarde un smartphone, surpris, puis lui pose une question avec humour bienveillant :

« آ صاحبي، المحل ديالك باين فالزنقة، ولكن واش باين حتى فالتيليفون؟ »

« حنا فـ 2027… الكليان قبل ما يجي عندك، يقدر يقلب عليك فالإنترنت. واش غادي يلقاك؟ »

« عام جديد، حضور جديد. MoorishTech — خلي مشروعك يتلقى. »

Ce sont des répliques proposées, pas des citations authentiques. Demander l'accord des commerçants filmés et ne pas dévoiler leurs données personnelles. Variante en rifain possible, à faire adapter par un locuteur natif.

### Déclinaisons facultatives après le dépliant

- Facebook/Instagram feed 1080 × 1350.
- Stories/Reels 1080 × 1920.
- Affiche A3.
- Landing page « Diagnostic gratuit » via frontend-design : formulaire court (nom commercial, activité, ville, contact, consentement), CTA WhatsApp et présentation transparente du diagnostic ; aucun formulaire factice si le backend n'existe pas.

---

## 8. Livrables attendus

Créer dans un dossier de projet (ne pas fournir de liens fictifs) :

- `01_PRINT/MoorishTech_2027_Print.pdf` — PDF deux pages avec prépresse validé.
- `02_DIGITAL/MoorishTech_2027_Digital.pdf` — PDF léger RGB.
- `02_DIGITAL/Exterior.png` et `Interior.png` — prévisualisations nettes.
- `03_MOCKUP/MoorishTech_2027_Mockup.png` — 3D du dépliant fabriqué, couverture et intérieur.
- `04_SOURCE/` — source éditable et assets séparés, polices si licence le permet, éventuel fichier Blender et scripts.
- `05_QA/Fold_Map.pdf` — schéma des faces et plis.
- `05_QA/Preflight_Report.md` — validations physiques, typographiques, couleurs, QR et liste des éléments en attente.

Ne pas écrire « fini » ou « prêt à imprimer » si le contrôle prépresse, les photos, les droits ou les coordonnées manquent. Livrer alors explicitement une **maquette à valider**.

---

## 9. Checklist obligatoire avant livraison

- [ ] 6 faces différentes, textes exacts, pas de prix.
- [ ] Accroche 2027 visible depuis le premier regard.
- [ ] Visuel d'Ayoub autorisé et approuvé ; pas de faux témoignage.
- [ ] Aucun résultat de recherche inventé présenté comme réel.
- [ ] Arabe correct, RTL, aucun caractère isolé, ni texte coupé ou masqué.
- [ ] Toutes les faces lisibles à taille réelle, même en petit format.
- [ ] Deux pages au bon format, fond perdu, marges et plis confirmés.
- [ ] Ordre de lecture correct en pliant le dépliant.
- [ ] Photos à définition suffisante, ressources licenciées.
- [ ] Polices intégrées et contrôle PDF/X/CMJN par les outils adaptés.
- [ ] Coordonnées confirmées ; QR code testé avec téléphone, zone de silence suffisante, destination correcte (ex. https://wa.me/212708252500 uniquement après validation du numéro).
- [ ] Mockup fidèle à la vraie maquette.
- [ ] Rapport QA honnête des contrôles réalisés et non réalisables.

## 10. Instruction finale à Claude

Réalise ce projet de manière autonome jusqu'aux fichiers finaux vérifiables. Si tu n'as pas la photo autorisée d'Ayoub, le logo, le profil ICC, les dimensions de pli ou les coordonnées validées, avance sur la maquette en utilisant des placeholders identifiés ; rassemble les demandes de validation indispensables. Ne te contente pas de rédiger un prompt ou une proposition de design. Si l'environnement permet réellement la production, crée, inspecte et livre les exports et sources.
