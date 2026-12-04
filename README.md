# Solution – Scheikunde

Website met digitale materialen (animaties, simulaties, video's, oefeningen) bij de scheikundemethode **Solution**.
De site is een gewone statische website: geen installatie of build nodig, en hij draait direct op **GitHub Pages**.

## Website online zetten (GitHub Pages)

1. Zorg dat de bestanden op de `main`-branch staan (merge deze branch naar `main`).
2. Ga op GitHub naar **Settings → Pages**.
3. Kies bij *Source*: **Deploy from a branch**, branch **main**, map **/ (root)**, en klik op *Save*.
4. Na een minuutje staat de site op `https://<gebruikersnaam>.github.io/<repository-naam>/`.

Elke wijziging die je daarna op `main` zet, staat binnen een minuut online.

Lokaal bekijken kan ook: open `index.html` in je browser, of start in deze map `python3 -m http.server` en ga naar <http://localhost:8000>.

## Hoe zit de site in elkaar?

```
index.html            Startpagina met logo en keuze van het leerjaar
leerjaar.html         Overzicht van de hoofdstukken van één leerjaar
hoofdstuk.html        Eén hoofdstuk: alle tools van het hoofdstuk, elk één keer
materiaal.html        Bekijken van één materiaal (met volledig-scherm-knop en knoppen terug naar het hoofdstuk)

assets/js/data.js     ← ALLE INHOUD: leerjaren, hoofdstukken, paragrafen, materialen
assets/js/app.js      Weergave (hoef je normaal niet aan te passen)
assets/css/style.css  Huisstijl (kleuren, lettertypen, elementtegels)

materialen/           Eigen animaties en bestanden, per leerjaar en hoofdstuk
  3hv/h1/atoommodel/      Animatie: het atoommodel van Bohr (§1.1)
  3hv/h1/bouw-een-atoom/  Simulatie met drie spellen: bouw een atoom (§1.2); met ?spel=1 meteen de spellen (oefening bij §1.2),
                          met ?ionen=1 "Bouw een ion" (§2.1), met ?spel=1&ionen=1 de spellen met ionen (oefening bij §2.1)
  3hv/h1/periodiek-systeem/  Simulatie: interactief periodiek systeem (§1.3)
  3hv/h2/bindingen/       Simulatie: ionbinding (§2.2), metaalbinding (§2.3, ?tab=metaal), atoombinding (§2.4, ?tab=covalent)
                          en het spel Bouw een molecuul (§2.4, ?tab=spel)
  3hv/h3/faseovergangen/  Simulatie: deeltjesmodel en faseovergangen, macro- en microniveau naast elkaar (§3.2); met het mengsel
                          water met ethanol: kooktraject in plaats van kookpunt (§3.3)
  3hv/h3/stofeigenschappen/  Simulatie: stofeigenschappen van zouten, metalen en moleculaire stoffen (§3.1–§3.2);
                          ?tab=zout|metaal|moleculair|vergelijk|spel opent dat tabblad, &deel=<onderdeel> een onderdeel
                          (zout: rooster, bros, geleiding · metaal: geleiding, vervormen · moleculair: krachten);
                          &verdieping=1 zet de verdieping bij moleculaire stoffen (en in het spel) meteen aan
  3hv/h3/scheidingsmethoden/  Simulatie: zeven scheidingsmethoden, macro- en microniveau naast elkaar, met overzicht en spel (§3.4);
                          ?tab=methode|overzicht|spel opent dat tabblad, &deel=filtreren|bezinken|centrifugeren|destilleren|
                          extraheren|adsorberen|indampen opent die methode
  3hv/h4/reactievergelijkingen/  Simulatie met spel: van zin via reactieschema naar kloppende reactievergelijking (§4.1);
                          ?tab=stappen|spel opent dat tabblad, &voorbeeld=roest|waterstof|magnesium|natriumchloride|
                          ammoniak|methaan|waterstofperoxide|propaan opent dat voorbeeld. &tellen=1 zet in het spel "Atomen
                          automatisch tellen" meteen aan (standaard uit: leerlingen tellen zelf). Reacties voor het spel staan
                          in de lijst REACTIES bovenin het bestand (zin, stoffen met toestand, coëfficiënten, afleiders)
  3hv/h5/de-mol/          Simulatie: de mol, tellen door te wegen (§5.2); ?tab=mol|vergelijk opent dat tabblad
  3hv/h5/rekenen-aan-reacties/  Simulatie met spel: rekenen aan reacties via mol (§5.3); ?tab=rekenen|spel opent dat tabblad,
                          &reactie=<id> kiest een reactie (standaard kalksteen, het voorbeeld uit het boek; ook bijv. water, methaan, roest; zie REACTIES).
                          &molmassa=1 zet in het spel "Molaire massa's gegeven" meteen aan (standaard uit: leerlingen rekenen ze zelf uit)
```

De pagina's worden automatisch opgebouwd uit `assets/js/data.js`. **Je past dus alleen dat bestand aan.**
Dat kan zelfs direct op github.com: open het bestand, klik op het potloodje, wijzig en klik op *Commit changes*.

## Materiaal toevoegen

Zoek in `data.js` het juiste hoofdstuk en zet een nieuw blok in de lijst `materialen: [ ... ]` van dat hoofdstuk.
Let op de komma tussen twee blokken. Met `paragrafen: [2]` geef je aan bij welke paragraaf (of paragrafen) het hoort;
dat staat als label (§2.2) op de tegel.

### Eén tool die meer kan: onderdelen

Elke tool staat maar één keer op de hoofdstukpagina. Kan een tool meer dingen (zoals *Bindingen*: zouten, metalen,
moleculen en een spel), beschrijf dat dan met `onderdelen`. Ze verschijnen in de tegel onder *Wat kun je ermee?*
en zijn daar los aan te klikken. Een tool kan meer soorten hebben: `type: ["simulatie", "oefening"]`.

```js
{
  id: "bindingen",
  type: ["simulatie", "oefening"],
  paragrafen: [2, 3, 4],
  titel: "Bindingen: zouten, metalen en moleculen",
  beschrijving: "Eén simulatie voor de drie soorten binding …",
  url: "materialen/3hv/h2/bindingen/index.html",
  formaat: "groot",
  onderdelen: [
    { id: "uitleg-bindingen", paragraaf: [2, 3, 4], titel: "Uitleg: ionbinding, metaalbinding en atoombinding",
      tekst: "Wat de leerling hier kan doen." },
    { id: "bouw-een-molecuul", type: "oefening", paragraaf: 4, titel: "Spel: bouw een molecuul", tekst: "…",
      url: "materialen/3hv/h2/bindingen/index.html?tab=spel" }
  ]
}
```

Zonder `url` opent een onderdeel het gewone adres van de tool. Een onderdeel kun je direct openen met
`materiaal.html?jaar=3hv&h=2&m=bindingen&deel=uitleg-bindingen` (of kort: `&m=uitleg-bindingen`).
Houd uitleg die bij elkaar hoort samen in één onderdeel, zodat uitleg en oefening naast elkaar passen.

Een onderdeel met `verborgen: true` staat niet op de tegel, maar oude links ernaartoe blijven werken
(bij *Bindingen* bijv. `&m=metaalbinding`, dat het tabblad Metaalbinding opent).

### Een eigen animatie of HTML-bestand

1. Maak een map, bijvoorbeeld `materialen/3hv/h2/zoutrooster/`, en zet daar een `index.html` in
   (upload op GitHub via *Add file → Upload files*).
2. Voeg in `data.js` toe:

```js
{
  id: "zoutrooster",                       // uniek binnen het hoofdstuk, zonder spaties
  type: "animatie",
  titel: "Het ionrooster van keukenzout",
  beschrijving: "Bekijk hoe natrium- en chloride-ionen een rooster vormen.",
  url: "materialen/3hv/h2/zoutrooster/index.html"
}
```

### Een YouTube-video

```js
{
  id: "uitleg-mol",
  type: "video",
  titel: "Uitlegvideo: de mol",
  beschrijving: "Korte uitleg over het begrip mol.",
  youtube: "ABCDEFGHIJK"                   // de code na ?v= in de YouTube-link
}
```

### Een externe website

```js
{
  id: "voorbeeld-site",
  type: "link",
  titel: "Naam van de website",
  beschrijving: "…",
  url: "https://…",
  bron: "Naam van de maker"               // optioneel: wordt onder het materiaal getoond
}
```

Sommige websites mogen niet *in* een andere site getoond worden (je ziet dan een leeg of grijs vak).
Zet in dat geval `embed: false` bij het materiaal; leerlingen krijgen dan een knop die de site in een nieuw tabblad opent.

### Groot venster

Voor uitgebreide simulaties (zoals *Bouw een atoom*) kun je `formaat: "groot"` toevoegen.
Het venster op de materiaalpagina wordt dan bijna schermvullend.

### Een PDF of ander document

Zet het bestand in de juiste `materialen/...`-map en gebruik `type: "document"` met `url: "materialen/…/bestand.pdf"`.

### Na het aanpassen van een animatie of simulatie

Browsers bewaren pagina's een tijdje in hun geheugen (cache). Verhoog daarom bovenaan `data.js` het
veld `versie` (bijvoorbeeld naar de datum van vandaag) als je een bestand in `materialen/` hebt aangepast.
Leerlingen krijgen dan meteen de nieuwe versie te zien.

### Soorten materiaal

Bovenaan `data.js` staan de soorten (`animatie`, `simulatie`, `video`, `oefening`, `document`, `link`) met hun kleur.
Je kunt daar zelf een soort toevoegen, bijvoorbeeld `quiz: { label: "Quiz", kleur: "#b03a8c" }`.
Op de hoofdstukpagina zie je de soort aan de gekleurde labels op de tegels.

### Tekeningen naast de site (per hoofdstuk)

Op brede schermen (vanaf 1600 px) staan links en rechts van de site lichte tekeningen die bij het hoofdstuk passen.
Elk hoofdstuk in `data.js` heeft daarvoor een `thema`:

| Thema | Hoofdstuk | Tekeningen |
|---|---|---|
| `atomen` | H1 Atoombouw en periodiek systeem | atoommodellen, elementtegels, isotopen |
| `stoffen` | H2 Indeling van stoffen | zoutrooster, metaalrooster, moleculen, structuurformules |
| `eigenschappen` | H3 Stofeigenschappen en scheidingsmethoden | thermometer, fasen, filtreren, destilleren, glaswerk |
| `reacties` | H4 Chemische reacties | brander, reactievergelijkingen, reageerbuis, ethanol |
| `rekenen` | H5 Chemisch rekenen | weegschaal, 1 mol, 6,02·10²³, verhoudingstabel |
| `home` | startpagina en leerjaarpagina | een combinatie uit de hoofdstukken |

De tekeningen staan in `assets/img/thema/` (`<thema>-links.svg` en `<thema>-rechts.svg`) en worden gemaakt met
`python3 assets/img/thema/maak-themas.py`. Hoofdstuk 1 (`atomen`) heeft al een uitgewerkte illustratie
(atoommodel van koolstof-12 met de tegel van koolstof, en een stukje periodiek systeem), gemaakt met `maak-atomen.py`. Een hoofdstuk zonder `thema` krijgt de tekeningen van `home`.

## Een nieuw leerjaar toevoegen

Bovenaan de lijst `leerjaren` in `data.js` staat al `2 havo-vwo` (met `actief: false`, die tegel is dan lichter en toont “Nog in ontwikkeling”).
Een ander leerjaar voeg je op dezelfde manier toe, bijvoorbeeld
`{ id: "4h", titel: "4 havo", ondertitel: "Scheikunde – 4 HAVO", actief: false, hoofdstukken: [] }`.
Vul `hoofdstukken` in, op dezelfde manier als bij 3 havo-vwo, en zet `actief: true`.
Het leerjaar verschijnt dan automatisch op de startpagina en in de menubalk.
Zet de bijbehorende bestanden in een eigen map, bijvoorbeeld `materialen/4h/`.
