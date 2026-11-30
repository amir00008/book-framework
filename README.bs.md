# Book Framework

[English](README.md) · Bosanski

Metoda i struktura foldera za pisanje knjige uz AI partnera, od prve ideje do završenog, pregledanog rukopisa spremnog za slanje.

Nastala je iz stvarnih knjiga pisanih na ovaj način, na više od jednog jezika. Jedna publicistička knjiga prošla je deset krugova uređivanja. Jedan književni roman prošao je dvadeset i jedan, s hladnim čitanjima koja je radio AI i s kontrolnim čitanjima nakon izmjena. Jedan historijski roman, pisan rekonstruisanim jezikom 19. stoljeća, prošao je profesionalnu lekturu. Svako pravilo ovdje postoji zato što je bez njega nešto pošlo naopako.

Folder je sistem. Obični Markdown fajlovi čuvaju stanje svake knjige, mali fajlovi za usmjeravanje govore svakom AI asistentu gdje da gleda, a svaki folder ima `CONTEXT.md` koji kaže šta u njega spada. Nema aplikacije i nema baze podataka. Pisac može otvoriti bilo koji fajl i tačno vidjeti gdje knjiga stoji. Struktura slijedi Interpretable Context Methodology ([icm-architect](https://github.com/RinDig/icm-architect)). Numerisani fajlovi nose redoslijed, folderi određuju šta asistent čita, a metoda je odvojena od djela koje nastaje.

**Asistent, a ne pisac u sjeni.** AI pomaže u smišljanju ideja, istražuje, uređuje, provjerava, vodi računa o kontinuitetu, trijažira tuđe primjedbe i pokreće gradnju rukopisa. Prozu piše samo kad to tražite, označava je kao svoju i nikad ne mijenja rečenicu bez najave. Koliko će pisati, vaš je izbor, i okvir ne zabranjuje više. Taj izbor ostaje zabilježen, pa uvijek možete pošteno reći kako je knjiga nastala. Nije ni aplikacija. Sve je fajl koji možete otvoriti.

Pisci kojima treba dokaz o tome kako je knjiga nastala mogu raditi u **režimu dokaza**: svoje izmjene unose u Wordu s uključenim praćenjem promjena (Track Changes) pod svojim imenom, izmjene koje predloži AI stižu kao praćene promjene pod imenom koje kaže da su od AI-ja, a svaki pregledani fajl se arhivira prije nego što se išta prihvati (`process/BOOK-WORKFLOW.md`, faza 7).

## Brzi početak

Želite prvo vidjeti knjigu nakon jednog kruga? Otvorite [`examples/the-keepers-ledger/`](examples/).

Treba vam AI asistent koji može čitati i pisati fajlove u folderu (Claude s pristupom folderu, Claude Code, Codex, Cursor, Gemini CLI ili slično), Python 3.8 ili noviji i Node.js 16 ili noviji za izvoz u Word. Git nije obavezan.

**Na Windowsu** komande počinjite s `py` umjesto `python3`. Tamo `python3` obično ne pokreće Python, nego otvara Microsoft Store. Ako `py --version` ne ispiše verziju, Python nije instaliran. Instalirajte ga s python.org (označite „Add python.exe to PATH”) ili komandom `winget install Python.Python.3.12`, pa otvorite novi terminal.

**1. Napravite svoj writer-space i stavite okvir u njega.** Napravite prazan folder `writer-space` gdje god želite (u Finderu, File Exploreru ili terminalu), pa u njega stavite okvir kao `book-framework`:

```bash
mkdir writer-space && cd writer-space
git clone https://github.com/amir00008/book-framework.git book-framework
cd book-framework && npm install && cd ..
```

Nemate git? Preuzmite posljednje izdanje kao zip, raspakujte ga, preimenujte folder u `book-framework` i stavite ga u prazan folder `writer-space`.

**2. Postavljanje.** Otvorite folder `writer-space` sa svojim AI asistentom i recite:

> Read book-framework/AGENTS.md and onboard my writer space.

Može i na bosanskom: „Pročitaj book-framework/AGENTS.md i postavi moj writer space.” Asistent pravi osnovne fajlove, vaš lični folder `_writer/` i folder `books/`, a onda vas intervjuiše za autorski profil, pitanje po pitanje. Bez asistenta pokrenite `python3 book-framework/tools/init_writer_space.py` i sami popunite `_writer/author.md`.

Kako otvoriti folder u nekoliko asistenata:

| Asistent | Otvaranje writer-spacea | Nakon postavljanja |
|---|---|---|
| **Claude, desktop aplikacija** | Pokrenite projekat (ili razgovor), dodajte mu folder `writer-space` i recite gornju rečenicu. Učitajte skillove za komande od jedne riječi. | Jedan projekat po knjizi, vidi niže. |
| **Claude Code** | `cd writer-space && claude`, pa gornja rečenica. | Čita `CLAUDE.md`, koji upućuje na `AGENTS.md`. |
| **Google Antigravity** | Otvorite folder `writer-space` kao radni prostor i agentu dajte gornju rečenicu. | Sam čita `AGENTS.md` (i `GEMINI.md`, koji upućuje na njega). |
| **Gemini CLI** | `cd writer-space && gemini`, pa gornja rečenica. | Čita `GEMINI.md`, koji upućuje na `AGENTS.md`. |
| **Codex, Cursor, Copilot** | Otvorite folder, pa gornja rečenica. | Svaki čita `AGENTS.md`. |

Radi svaki asistent koji može čitati i pisati fajlove u folderu. Ako vaš ne čita `AGENTS.md` sam od sebe, svaku sesiju počnite s „Pročitaj AGENTS.md”.

**3. Počnite knjigu.** Recite **„start a new book”** (ili „počni novu knjigu”). Dovoljan je radni naslov. Ubacite sve što već imate (bilješke, prepis glasovne poruke, nacrte poglavlja, cijeli rukopis) u `_inbox/` nove knjige i recite **„onboard this book”**.

**4. Radite.** Od tada: **„run a round”** (krug uređivanja), **„compile”** (gradnja rukopisa), **„triage this feedback”** (trijaža primjedbi), **„cold read”** (hladno čitanje), **„bring in my manuscript”** (uvoz rukopisa), **„end of book”** (kraj knjige).

**Skillovi (samo Claude, nisu obavezni).** Preuzmite četiri `.skill` fajla iz posljednjeg [izdanja](https://github.com/amir00008/book-framework/releases) i dodajte ih u Claude aplikaciji pod Customize, Skills. U Claude Codeu kopirajte svaki folder `book-framework/skills/<ime>/` u `~/.claude/skills/`. Sve radi i bez njih: skillovi samo automatizuju ono što opisuje `process/BOOK-WORKFLOW.md`.

**Jedan projekat po knjizi (Claude aplikacija).** Povežite folder writer-space s projektom i dajte mu jedan red uputa, `Book: books/<slug>. Read books/<slug>/AGENTS.md after the root.` Svaki razgovor u tom projektu tada radi na toj knjizi i samo na njoj.

## Kako je složeno

Okvir živi unutar **writer-spacea**: jedan folder po piscu, sa zajedničkom metodom, piščevim profilom i njegovim knjigama.

```
writer-space/
├── AGENTS.md            ulaz za svakog AI asistenta: početak sesije, opseg, redoslijed čitanja, komande
├── CLAUDE.md, GEMINI.md   upućuju na AGENTS.md (da svaki alat nađe isti fajl)
├── CONTEXT.md           šta je ovaj folder
├── _writer/             PISAC, jedini lični folder
│   ├── author.md        ko ste, vaše knjige, vaš glas, stalni nalozi, zadane postavke, lekcije
│   ├── manuscript-style.json   izgled vašeg rukopisa, preko standardnog formata
│   ├── registers/       prenosivi jezički ugovori, po jedan za jezik ili registar
│   ├── voice-samples/   odlomci koji zvuče kao vi
│   └── worlds/          činjenice koje dijeli više knjiga (razdoblje, mjesto, izmišljeni svijet)
├── book-framework/      METODA, ovaj repozitorij, isti za svakog pisca
│   ├── process/         AI-COLLABORATION (ugovor), BOOK-WORKFLOW (faze), GITHUB-SETUP
│   ├── tools/           gradnja, Word izvoz, izvlačenje izmjena, provjera lekture, uvoz, zamrzavanje, provjera novije verzije
│   ├── templates/       kosturi writer-spacea i knjige, i obrasci koje knjiga popunjava
│   ├── skills/          AI skillovi koji automatizuju metodu
│   └── VERSION, CHANGELOG.md, upstream.json
└── books/
    └── <slug>/          JEDNA KNJIGA, samo njen sadržaj
        ├── AGENTS.md            ova knjiga: gdje stoji, njeni vlastiti stalni nalozi
        ├── book.config.json     naslov, redoslijed poglavlja, provjere, izgled, zaštićeni termini
        ├── 01-VISION.md         šta je knjiga, za koga, šta odbija raditi
        ├── 02-BRAINSTORM.md     otvorena pitanja, ideje, neprovjerene činjenice, izbačeni materijal
        ├── 03-OUTLINE.md        mapa poglavlja, status, obećanja i njihova ispunjenja
        ├── 04-STYLE.md          ugovor o glasu: provjere, budžeti za stilska sredstva, zaštićeni termini
        ├── 05-CONTINUITY.md     likovi, kanonski kalendar, motivi, kanon, FLAGS
        ├── 06-REVIEWS.md        hladna čitanja, trijaža, odluke, kontrolna čitanja, lektura
        ├── 07-PUBLISHING.md     pozicioniranje, slanje izdavačima, produkcija
        ├── chapters/            jedan fajl po poglavlju: IZVOR ISTINE
        ├── research/  frameworks/  front-matter/  back-matter/  scripts/  library/
        ├── archive/             ništa se ne briše, sve se arhivira
        └── _inbox/              ubacite bilo šta, biće razvrstano
```

U korijenu ne živi ništa drugo. Svaki fajl koji sesija napravi za knjigu ostaje u folderu te knjige.

Izgled rukopisa je složen na isti način. Polazište je standardni format rukopisa, preko njega ide piščev `_writer/manuscript-style.json`, a preko toga postavke same knjige. Word fajl nosi imenovane stilove pasusa, pa ih program za prijelom poput InDesigna može preslikati na svoje stilove kad se knjiga priprema za štampu.

Tri ideje drže sve zajedno.

1. **Jedna metoda, mnogo knjiga.** Svaka knjiga koristi isti `book-framework/`. Ništa se ne kopira u knjigu, pa se ništa ne razilazi. Knjiga čuva samo svoj sadržaj i svoje postavke.
2. **Pisac je odvojen od knjige.** `_writer/` nosi ko ste i šta ste naučili, od knjige do knjige, i raste dok radite. `04-STYLE.md` knjige je ugovor te knjige i unutar nje ima prednost.
3. **Završena knjiga se više ne pomjera.** Pri zaključavanju knjiga dobija zamrznutu kopiju alata za gradnju, pa kasnija poboljšanja okvira nikad je ne mogu promijeniti.

## Tri zakona

Ugovor u `process/AI-COLLABORATION.md` je jedini dom pravila. Ukratko, fajlovi poglavlja su izvor istine, po jedan za svako poglavlje, i mijenjaju se na mjestu. Ništa se ne mijenja bez najave. I nijedna tuđa primjedba ne ulazi u rukopis dok nije provjerena prema tekstu i dok o njoj ne odluči pisac. Otprilike trećina tuđih prijedloga to preživi. Knjiga ostaje vaša.

## Gradnja rukopisa

```bash
python3 book-framework/tools/compile.py books/<slug>  # chapters/ -> MANUSCRIPT.md (+ provjere)
node book-framework/tools/make_docx.js books/<slug>   # MANUSCRIPT.md -> MANUSCRIPT.docx
```

Sve postavke su u `book.config.json` knjige. Puni popis alata je u `tools/CONTEXT.md`. Na Windowsu koristite `py` umjesto `python3` (vidi Brzi početak).

## Jezici

Svaki jezik je **jezički paket**: naslovi poglavlja riječima („Chapter Twenty-One”, „Poglavlje dvadeset prvo”, „Capítulo veintiuno”), prefiksi radnih bilješki koje kompajler uklanja, zadane postavke nove knjige i obrasci za AI tragove u Testu 7. Paketi postoje za **engleski**, **bosanski** i **španski**. Paket su podaci, a ne kod: to je ključ u `tools/languages.json` i `tools/ai_tells.json`, i dodavanje paketa ne mijenja nijedan alat. Knjiga na bilo kojem drugom jeziku također radi, s engleskim naslovima dok njen paket ne postoji. Vidi `CONTRIBUTING.md`.

## Ostati u toku

Okvir se mijenja, a `VERSION` i `CHANGELOG.md` kažu kako. Svaki unos završava s **What a book must do** (šta knjiga mora uraditi, obično ništa) i, gdje treba, šta mora uraditi postojeći writer-space.

Vaš writer-space to saznaje sam. Najviše jednom sedmično `compile.py` i početak svake AI sesije provjere `upstream.json` za noviju verziju i jave vam. Provjera bez interneta šuti i nikad ništa ne mijenja. Pokrenite je sami s `python3 book-framework/tools/check_update.py`, ili je isključite s `--off`.

1. **Preuzmite novi okvir.** `git pull` unutar `book-framework/`, ili zamijenite folder novim izdanjem. Nikad ga ne mijenjajte zbog jedne knjige. Vaše stvari žive u `_writer/` i u knjigama, a nova kopija ih ne dira.
2. **Pročitajte CHANGELOG** od svoje stare verzije naviše. Uradite korake za writer-space koje navodi (red u `.gitignore`, odjeljak kopiran iz `templates/writer-space/`), ili zamolite AI: „update my writer space to the new framework”. `python3 book-framework/tools/init_writer_space.py` dodaje svaki novi fajl ili folder u korijenu i nikad ništa ne prepisuje.
3. **Knjige se ažuriraju jedna po jedna.** U knjizi se ništa ne mijenja dok se ne izgradi. Tada `compile.py` javi da je okvir noviji, a AI slijedi `AGENTS.md` writer-spacea. Pročita unose u CHANGELOG-u između verzija, kaže vam šta se odnosi na knjigu, uradi to na vaše „da”, postavi `framework_version`, ponovo izgradi i napravi commit. Ili tražite sve odjednom: „update framework on my books”. Zamrznuta (zaključana) knjiga se nikad ne ažurira.
4. **Osvježite skillove** kad CHANGELOG kaže da su se promijenili. Preuzmite ih iz izdanja, ili pokrenite `python3 book-framework/tools/package_skills.py` i učitajte fajlove iz `skills/dist/`. U Claude Codeu ponovo kopirajte `skills/<ime>/` u `~/.claude/skills/` (provjera novije verzije imenuje zastarjele). Zastarjeli skill i dalje radi. Svaki skill se povinuje fajlovima samog okvira i kaže kad ga treba osvježiti.

## Vaše djelo je vaše

Okvir je pod MIT licencom (`LICENSE`). Licenca pokriva metodu, alate i obrasce. Knjige, profili i sve drugo što s njim napišete pripadaju vama. Držite `_writer/` i `books/` u privatnim repozitorijima, ili ni u kakvim.

**Privatnost.** Sam okvir ne šalje ništa nikome. Jedini mrežni poziv je sedmična provjera novije verzije, koja s ovog repozitorija preuzima jedan mali fajl (`VERSION`) i ne šalje nikakve podatke o vama ni o vašim knjigama. Vaš AI asistent je druga priča: sve što pročita, šalje svom pružaocu usluge. Provjerite uslove tog pružaoca prije nego što mu date da čita neobjavljeni rukopis, i držite sve što ne biste podijelili izvan foldera koji otvarate.

## Kuda ide

`ROADMAP.md` navodi šta slijedi, između ostalog potvrdu o učešću AI-ja koju pisac može objaviti uz knjigu.

## Doprinos

Prijedlozi su dobrodošli, a procjenjuju se po istom pravilu kao i sve ovdje: šta je bez toga pošlo naopako. Vidi `CONTRIBUTING.md`. Jezički paketi su najlakše mjesto za početak.

## Zasluge

Struktura po uzoru na [icm-architect](https://github.com/RinDig/icm-architect). Porodice AI tragova u Testu 7 prilagođene su iz [blader/humanizer](https://github.com/blader/humanizer) (MIT) i Wikipedijine stranice „Signs of AI writing”. Napomene su u `THIRD_PARTY_NOTICES.md`.
