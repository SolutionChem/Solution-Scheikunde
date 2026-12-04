/* =====================================================================
   SOLUTION – inhoud van de website
   ---------------------------------------------------------------------
   Dit is het ENIGE bestand dat je hoeft aan te passen om leerjaren,
   hoofdstukken, paragrafen en digitale materialen toe te voegen.
   Materialen staan per hoofdstuk: één blok per tool. Kan een tool meer
   dingen, beschrijf die dan als 'onderdelen' (zie README.md).
   Zie README.md voor uitleg en voorbeelden.
   ===================================================================== */

window.SOLUTION = {

  /* Versie van de materialen. Verhoog dit (bijv. de datum) als je een animatie of
     simulatie in materialen/ hebt aangepast: browsers laden dan zeker de nieuwe versie
     in plaats van een oude uit hun geheugen (cache). */
  versie: "2026-12-04b",

  /* Soorten materiaal. Je kunt hier zelf soorten aan toevoegen. */
  typen: {
    animatie:  { label: "Animatie",  kleur: "#2f6fb5" },
    simulatie: { label: "Simulatie", kleur: "#1f8a70" },
    video:     { label: "Video",     kleur: "#c0392b" },
    oefening:  { label: "Oefening",  kleur: "#c27c0e" },
    document:  { label: "Document",  kleur: "#6c4fc4" },
    link:      { label: "Link",      kleur: "#5b6b7c" }
  },

  leerjaren: [
    /* Leerjaren in ontwikkeling: zet 'actief' op true zodra
       er hoofdstukken zijn toegevoegd. */
    { id: "2hv", titel: "2 havo-vwo", ondertitel: "Scheikunde – 2 HAVO-VWO", actief: false, hoofdstukken: [] },

    {
      id: "3hv",
      titel: "3 havo-vwo",
      ondertitel: "Scheikunde – 3 HAVO-VWO",
      actief: true,
      hoofdstukken: [
        {
          nr: 1,
          titel: "Atoombouw en periodiek systeem",
          pagina: 4,
          paragrafen: [
            { nr: 1, titel: "Atoombouw", pagina: 5 },
            { nr: 2, titel: "Massagetal, atoomnummer en isotopen", pagina: 10 },
            { nr: 3, titel: "Het Periodiek Systeem", pagina: 15 }
          ],
          materialen: [
            {
              id: "atoommodel",
              type: "animatie",
              paragrafen: [1],
              titel: "Het atoommodel van Bohr",
              beschrijving: "Kies een element en bekijk hoe protonen, neutronen en elektronen in het atoom zijn verdeeld.",
              url: "materialen/3hv/h1/atoommodel/index.html"
            },
            {
              id: "bouw-een-atoom",
              type: ["simulatie", "oefening"],
              paragrafen: [2],
              titel: "Bouw een atoom",
              beschrijving: "Bouw zelf atomen en oefen daarna met drie spellen over atoomnummer, massagetal en het symbool van een atoom.",
              url: "materialen/3hv/h1/bouw-een-atoom/index.html",
              formaat: "groot",
              onderdelen: [
                {
                  id: "bouw-een-atoom-bouwen",
                  titel: "Bouwen",
                  tekst: "Voeg protonen, neutronen en elektronen toe. Je ziet welk element het wordt, het atoomnummer, het massagetal en of de kern stabiel is."
                },
                {
                  id: "spellen-atoombouw",
                  type: "oefening",
                  titel: "Drie spellen",
                  tekst: "Welk element is het? Vul het symbool aan. Maak zelf het symbool met atoomnummer en massagetal.",
                  url: "materialen/3hv/h1/bouw-een-atoom/index.html?spel=1"
                }
              ]
            },
            {
              id: "periodiek-systeem",
              type: "simulatie",
              paragrafen: [3],
              titel: "Interactief periodiek systeem",
              beschrijving: "Ontdek de metalen, niet-metalen, metalloïden en de groepen in het periodiek systeem. Beweeg over een element en lees de fase, waar het voorkomt en waarvoor het wordt gebruikt.",
              url: "materialen/3hv/h1/periodiek-systeem/index.html",
              formaat: "groot"
            }
          ]
        },
        {
          nr: 2,
          titel: "Indeling van stoffen",
          pagina: 25,
          paragrafen: [
            { nr: 1, titel: "Zouten", pagina: 26 },
            { nr: 2, titel: "Verhoudingsformules en naamgeving van zouten", pagina: 33 },
            { nr: 3, titel: "Metalen", pagina: 40 },
            { nr: 4, titel: "Moleculaire stoffen", pagina: 44 },
            { nr: 5, titel: "Naamgeving van moleculaire stoffen", pagina: 51 }
          ],
          materialen: [
            {
              id: "bouw-een-ion",
              type: ["simulatie", "oefening"],
              paragrafen: [1],
              titel: "Bouw een ion",
              beschrijving: "Bouw atomen en ionen en ontdek wat er met de lading gebeurt als je elektronen toevoegt of weghaalt. Met drie spellen.",
              url: "materialen/3hv/h1/bouw-een-atoom/index.html?ionen=1",
              formaat: "groot",
              onderdelen: [
                {
                  id: "bouw-een-ion-bouwen",
                  titel: "Bouwen",
                  tekst: "Voeg protonen, neutronen en elektronen toe. Je ziet welk element het is, het massagetal en de lading van het deeltje."
                },
                {
                  id: "spellen-ionen",
                  type: "oefening",
                  titel: "Drie spellen",
                  tekst: "Met atomen én ionen: welk element is het, vul het symbool aan en maak zelf het symbool met atoomnummer, massagetal en lading.",
                  url: "materialen/3hv/h1/bouw-een-atoom/index.html?spel=1&ionen=1"
                }
              ]
            },
            {
              id: "bindingen",
              type: ["simulatie", "oefening"],
              paragrafen: [2, 3, 4],
              titel: "Bindingen: zouten, metalen en moleculen",
              beschrijving: "Eén simulatie voor de drie soorten binding: ionbinding (zouten), metaalbinding (metalen) en atoombinding (moleculaire stoffen). Met een spel waarin je zelf moleculen bouwt.",
              url: "materialen/3hv/h2/bindingen/index.html",
              formaat: "groot",
              onderdelen: [
                {
                  id: "uitleg-bindingen",
                  paragraaf: [2, 3, 4],
                  titel: "Uitleg: ionbinding, metaalbinding en atoombinding",
                  tekst: "Kies bovenin een tabblad: ionbinding (zo ontstaat een zout), metaalbinding (vrije elektronen vormen een elektronenzee) of atoombinding (niet-metaalatomen delen elektronen; van atoommodel naar structuurformule)."
                },
                /* verborgen: niet op de tegel, alleen zodat oude links (?m=metaalbinding) blijven werken */
                { id: "ionbinding", verborgen: true, titel: "Ionbinding" },
                { id: "metaalbinding", verborgen: true, titel: "Metaalbinding", url: "materialen/3hv/h2/bindingen/index.html?tab=metaal" },
                { id: "atoombinding", verborgen: true, titel: "Atoombinding", url: "materialen/3hv/h2/bindingen/index.html?tab=covalent" },
                {
                  id: "bouw-een-molecuul",
                  type: "oefening",
                  paragraaf: 4,
                  titel: "Spel: bouw een molecuul",
                  tekst: "Sleep losse atomen uit de bak naar het bouwveld en maak zelf de structuurformule, met enkele, dubbele en drievoudige bindingen. Vijf moleculen per ronde.",
                  url: "materialen/3hv/h2/bindingen/index.html?tab=spel"
                }
              ]
            }
          ]
        },
        {
          nr: 3,
          titel: "Stofeigenschappen en scheidingsmethoden",
          pagina: 60,
          paragrafen: [
            { nr: 1, titel: "Stofeigenschappen", pagina: 61 },
            { nr: 2, titel: "Stofeigenschappen op microniveau", pagina: 72 },
            { nr: 3, titel: "Zuivere stoffen en mengsels", pagina: 80 },
            { nr: 4, titel: "Scheidingsmethoden", pagina: 91 }
          ],
          materialen: [
            {
              id: "stofeigenschappen",
              type: ["simulatie", "oefening"],
              paragrafen: [1, 2],
              titel: "Stofeigenschappen van zouten, metalen en moleculaire stoffen",
              beschrijving: "Bekijk op microniveau waarom zouten, metalen en moleculaire stoffen verschillende eigenschappen hebben.",
              url: "materialen/3hv/h3/stofeigenschappen/index.html",
              formaat: "groot",
              onderdelen: [
                {
                  id: "eigenschappen-zouten",
                  titel: "Zouten",
                  tekst: "Ionrooster en smeltpunt, waarom een zout bros is, en stroomgeleiding: vast, gesmolten en opgelost in water.",
                  url: "materialen/3hv/h3/stofeigenschappen/index.html?tab=zout"
                },
                {
                  id: "eigenschappen-metalen",
                  titel: "Metalen",
                  tekst: "Stroom en warmte geleiden met vrije elektronen, vervormbaar zonder te breken, en waarom een legering harder is.",
                  url: "materialen/3hv/h3/stofeigenschappen/index.html?tab=metaal"
                },
                {
                  id: "eigenschappen-moleculair",
                  titel: "Moleculaire stoffen",
                  tekst: "Lage smelt- en kookpunten en geen stroomgeleiding. Met verdieping: vanderwaalsbinding, dipool-dipoolbinding en waterstofbruggen.",
                  url: "materialen/3hv/h3/stofeigenschappen/index.html?tab=moleculair"
                },
                {
                  id: "eigenschappen-vergelijken",
                  titel: "Vergelijken",
                  tekst: "Alle stofeigenschappen van zouten, metalen en moleculaire stoffen naast elkaar, met de verklaring op microniveau.",
                  url: "materialen/3hv/h3/stofeigenschappen/index.html?tab=vergelijk"
                },
                {
                  id: "spel-soort-stof",
                  type: "oefening",
                  titel: "Spel: wat voor stof is het?",
                  tekst: "Sleep stofkaarten naar zout, metaal of moleculaire stof en kies de goede verklaring. Vijf vragen per ronde; moleculaire stoffen kun je met verdieping spelen.",
                  url: "materialen/3hv/h3/stofeigenschappen/index.html?tab=spel"
                }
              ]
            },
            {
              id: "faseovergangen",
              type: "simulatie",
              paragrafen: [2, 3],
              titel: "Deeltjesmodel: faseovergangen",
              beschrijving: "Verwarm of koel water, ethanol of koolstofdioxide. Vergelijk met het mengsel water met ethanol: een zuivere stof heeft een kookpunt, een mengsel een kooktraject.",
              url: "materialen/3hv/h3/faseovergangen/index.html",
              formaat: "groot"
            },
            {
              id: "scheidingsmethoden",
              type: ["simulatie", "oefening"],
              paragrafen: [4],
              titel: "Scheidingsmethoden",
              beschrijving: "Zeven scheidingsmethoden, elk met een voorbeeld uit het dagelijks leven en een model op microniveau: op welk verschil in stofeigenschap berust de methode, en waarom gebruik je hem?",
              url: "materialen/3hv/h3/scheidingsmethoden/index.html",
              formaat: "groot",
              onderdelen: [
                {
                  id: "scheiden-macro-micro",
                  titel: "Macro en micro",
                  tekst: "Filtreren, bezinken, centrifugeren, destilleren, extraheren, adsorberen en indampen: bekijk het voorbeeld (bijv. thee zetten) naast de deeltjes, met de uitleg waarom je de methode gebruikt."
                },
                {
                  id: "scheiden-overzicht",
                  titel: "Overzicht",
                  tekst: "Alle methoden naast elkaar: het verschil in stofeigenschap, wat er op microniveau gebeurt en waarvoor je de methode gebruikt.",
                  url: "materialen/3hv/h3/scheidingsmethoden/index.html?tab=overzicht"
                },
                {
                  id: "spel-scheid-het-mengsel",
                  type: "oefening",
                  titel: "Spel: scheid het mengsel",
                  tekst: "Kies bij een mengsel en een doel de goede scheidingsmethode en zet daarna de deeltjes op de plek waar ze terechtkomen. Sommige mengsels scheid je in meer stappen.",
                  url: "materialen/3hv/h3/scheidingsmethoden/index.html?tab=spel"
                }
              ]
            }
          ]
        },
        {
          nr: 4,
          titel: "Chemische reacties",
          pagina: 106,
          paragrafen: [
            { nr: 1, titel: "Reactievergelijkingen", pagina: 107 },
            { nr: 2, titel: "Ontleding", pagina: 114 },
            { nr: 3, titel: "Verbranding", pagina: 121 },
            { nr: 4, titel: "Organische chemie", pagina: 129 }
          ],
          materialen: [
            {
              id: "reactievergelijkingen",
              type: ["simulatie", "oefening"],
              paragrafen: [1],
              titel: "Reactievergelijkingen kloppend maken",
              beschrijving: "Van zin naar reactieschema naar kloppende reactievergelijking. Je ziet de moleculen en de telling van de atomen meeveranderen met de coëfficiënten: de wet van behoud van massa.",
              url: "materialen/3hv/h4/reactievergelijkingen/index.html",
              formaat: "groot",
              onderdelen: [
                {
                  id: "reactievergelijking-stap-voor-stap",
                  titel: "Stap voor stap",
                  tekst: "Acht voorbeelden (o.a. ijzer roest, methaan en propaan verbranden): reactieschema met toestanden, formules met deeltjes, atomen tellen en de coëfficiënten één voor één aanpassen, met een weegschaal voor de massa."
                },
                {
                  id: "spel-reactievergelijking",
                  type: "oefening",
                  titel: "Spel: stel de reactievergelijking op",
                  tekst: "Bouw zelf het reactieschema, kies de formules en maak de vergelijking kloppend met ▲ en ▼. Vijf reacties per ronde, gekozen uit ruim vijftig. Met een schakelaar telt het spel de atomen voor je.",
                  url: "materialen/3hv/h4/reactievergelijkingen/index.html?tab=spel"
                }
              ]
            }
          ]
        },
        {
          nr: 5,
          titel: "Chemisch rekenen",
          pagina: 144,
          paragrafen: [
            { nr: 1, titel: "Relatieve massa's", pagina: 145 },
            { nr: 2, titel: "De mol", pagina: 149 },
            { nr: 3, titel: "Rekenen aan reacties", pagina: 155 }
          ],
          materialen: []
        }
      ]
    }
  ]
};
