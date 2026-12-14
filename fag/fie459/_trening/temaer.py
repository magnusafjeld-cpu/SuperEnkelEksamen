# -*- coding: utf-8 -*-
"""Temaene i eksamenstreningen for FIE459 Sustainable Finance.

   Ett tema per forelesning, som eksamen («concepts and frameworks learned in
   class»), pluss ett for gjesteforelesningene som ikke er dekket i en
   forelesning: Folketrygdfondet, Fondsfinans og Heidelberg Materials. PwC hører
   til forelesning 7 og DNB til forelesning 11, som i manualen.

   Det finnes ingen tidligere eksamener, så `vekt` (1–5) bygger på syllabusens
   læringsmål og hvor mye forelesningene og kjernepensum vektlegger temaet.
   `mal` er hvor mange spørsmål temaet skal ha. `kap` er manualkapitlet og
   `kjerne` kjernepensumdelen, som gjennomgangen lenker til.

   id-ene er lagringsnøkler for valgene dine. De må aldri endres.

   Oppsettet gjelder hele faget (se tools/bygg-trening.py):
     SPRAK      engelsk, som eksamen
     POENG      ingen minuspoeng: ingenting i kildene sier at feil svar trekker
                (samme valg som wrongFactor: 0 i manifestet)
     REGN_SELV  på (10. desember 2026): regneoppgavene (-rNN) viser tallfeltet først. Gjelder bare spørsmål med tall

   Hurtiginnføringene (INTRO) skrives av skribentene i _intro_<del>.py, én fil
   per skribent, og flettes inn her. Filer som starter med _ lastes ikke som
   spørsmålsmoduler av byggeren.
"""
import glob as _glob
import importlib.util as _ilu
import os as _os

SPRAK = "en"
POENG = {"rett": 1, "feil": 0, "blank": 0}
REGN_SELV = True

TEMAER = [
    dict(id="sf", navn="Sustainable finance and ESG: what it is", kort="SF and ESG", vekt=5, kap=[1], kjerne="kj1", mal=30,
         beskrivelse="CSR, SRI and ESG, value against values, Starks' spectrum and the ladder from finance as usual to SF 3.0."),
    dict(id="etikk", navn="Business ethics", kort="Ethics", vekt=4, kap=[2], kjerne="kj2", mal=30,
         beskrivelse="Ethical theories, ethical decision-making, moral intensity, rationalisations and CSR motives."),
    dict(id="eksternaliteter", navn="Externalities", kort="Externalities", vekt=4, kap=[3], kjerne="kj2", mal=30,
         beskrivelse="Negative and positive externalities, the social optimum, internalisation and its limits."),
    dict(id="stakeholder", navn="Shareholder against stakeholder theory", kort="Stakeholder", vekt=5, kap=[4], kjerne="kj3", mal=30,
         beskrivelse="Friedman, the Business Roundtable, Hart and Zingales, codetermination and the critiques of stakeholderism."),
    dict(id="governance", navn="Governance and behaviour", kort="Governance", vekt=4, kap=[5], kjerne="kj3", mal=30,
         beskrivelse="Agency, boards, ESG-linked pay, investor behaviour and the shareholder and stakeholder models."),
    dict(id="forretningsmodell", navn="Business models and materiality", kort="Business models", vekt=4, kap=[6], kjerne="kj4", mal=30,
         beskrivelse="Integrated value, materiality, the impact criteria and the Oatly case."),
    dict(id="rapportering", navn="Metrics and reporting", kort="Reporting", vekt=5, kap=[7], kjerne="kj4", mal=30,
         beskrivelse="ESG ratings, Integrated Reporting, TCFD, the EU taxonomy, CSRD and SFDR, and the PwC guest lecture."),
    dict(id="investering", navn="Investing for long-term value creation", kort="LTVC investing", vekt=5, kap=[8], kjerne="kj5", mal=30,
         beskrivelse="Investment strategies from exclusion to impact, engagement, active and passive investors."),
    dict(id="esg-priser", navn="ESG integration and asset prices", kort="ESG and prices", vekt=5, kap=[9], kjerne="kj5", mal=30,
         beskrivelse="Risk against mispricing, alpha, the greenium, repricing and the ESG strategies."),
    dict(id="obligasjoner", navn="Non-equity asset classes", kort="Bonds", vekt=4, kap=[10], kjerne="kj6", mal=30,
         beskrivelse="Bond pricing and ratings, green and sustainability-linked bonds, ICMA, Flammer, real estate and derivatives."),
    dict(id="bank", navn="Sustainability in banking", kort="Banking", vekt=4, kap=[11], kjerne="kj6", mal=30,
         beskrivelse="Risk-based against value-based banking, GABV, green and sustainability-linked loans, Pillar 3 and DNB."),
    dict(id="forsikring", navn="Sustainability in insurance", kort="Insurance", vekt=3, kap=[12], kjerne="kj6", mal=30,
         beskrivelse="Pooling, provisions and capital, catastrophe models, VaR, cat bonds, PSI and regulation."),
    dict(id="koalisjoner", navn="Coalitions, governments and transition management", kort="Coalitions", vekt=4, kap=[13], kjerne="kj7", mal=30,
         beskrivelse="Why firms join coalitions, free riding, Ostrom's principles, the role of government and backcasting."),
    dict(id="gjest", navn="Guest lectures: PwC, Folketrygdfondet, Fondsfinans, DNB and Heidelberg Materials", kort="Guest lectures", vekt=4, kap=[], kjerne=None, mal=45,
         beskrivelse="Reporting in practice (PwC), the pension fund as an owner, an asset manager's view, sustainable lending at DNB and carbon capture in cement (Brevik)."),
    # Lagt til 6. desember 2026 for pakke E i eksamensuka: artiklene i pensum.
    dict(id="artikler", navn="The articles: Starks (2023) and Hart and Zingales", kort="Articles", vekt=3, kap=[1, 4], kjerne=None, mal=35,
         beskrivelse="Value against values, shareholder welfare against shareholder value, and the other papers the lectures lean on."),
]

INTRO = {}
for _p in sorted(_glob.glob(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "_intro_*.py"))):
    _spec = _ilu.spec_from_file_location("fie459_" + _os.path.basename(_p)[:-3], _p)
    _mod = _ilu.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    INTRO.update(getattr(_mod, "INTRO", {}))
for _t in TEMAER:
    if _t["id"] in INTRO:
        _t["intro"] = INTRO[_t["id"]]


# ---------------------------------------------------------------- eksamensuka
# Rundene i eksamensuka (6. desember 2026). Studieplanen (data.js) lenker rett
# til dem med #/trening?sjekk=<id>. Hver pakke er én dag i gameplanen: først alle
# sant/usant-spørsmålene i pakka, så alle flervalgene, ett tema om gangen.
# Rekkefølgen stokkes fast (samme seed gir samme rekkefølge), så gamle og nye
# spørsmål blandes. Lages av byggeren når hele banken er lest (SJEKKER kan være
# en funksjon, se tools/bygg-trening.py).
PAKKER = [
    ("a", "Pakke A", [("sf", "F1 SF og ESG"), ("etikk", "F2 Etikk"), ("eksternaliteter", "F3 Eksternaliteter")]),
    ("b", "Pakke B", [("stakeholder", "F4 Shareholder og stakeholder"), ("governance", "F5 Governance"),
                      ("forretningsmodell", "F6 Forretningsmodeller")]),
    ("c", "Pakke C", [("rapportering", "F7 Rapportering"), ("investering", "F8 Investering for LTVC"),
                      ("esg-priser", "F9 ESG og priser")]),
    ("d", "Pakke D", [("obligasjoner", "F10 Obligasjoner"), ("bank", "F11 Bank"), ("forsikring", "F12 Forsikring"),
                      ("koalisjoner", "F13 Koalisjoner")]),
    ("e", "Pakke E", [("gjest", "Gjesteforelesningene"), ("artikler", "Artiklene")]),
]


# Antall spørsmål i repetisjonsrunden på dagen for hver pakke (fra pakke B).
REPETISJON = {"b": 20, "c": 25, "d": 30, "e": 30}

# Sant/usant er kortet ned (9. desember 2026): de gir bare 10 av 100 poeng på
# eksamen, og Magnus hadde 44 av 45 i pakke A. Pakke A beholder alle 45 (runden er
# tatt), B–E får 20 per pakke, likt fordelt på temaene, og siste dag 25 påstander
# som helst ikke har vært med i en pakkerunde.
TF_PER_PAKKE = 20
TF_SLUTT = 25
TF_HELE = {"a"}


def _jevnt(køer, n):
    """Trekker n id-er på rundgang fra listene i køer (tema -> liste)."""
    kø = {t: list(v) for t, v in køer.items()}
    ut = []
    while len(ut) < n and any(kø.values()):
        for t in sorted(kø):
            if kø[t] and len(ut) < n:
                ut.append(kø[t].pop(0))
    return ut


def _er_tf(sp):
    return len(sp["options"]) == 2


# Eksamensstil (7. desember 2026): korte spørsmål etter foreleserens eksempler.
# id-ene slutter på -kNN (flervalg), -jNN (ja/nei) eller -xNN (foreleserens egne
# åtte, eksempel.py). De får sin egen runde per pakke og holdes utenfor de andre
# rundene, så ingen spørsmål kommer to ganger samme dag. Foreleserens åtte er
# bare i runden «foreleser» (8. desember: Magnus vil ha dem etter hele pensum,
# så de står først på dag 7, før prøveeksamen 1).
import re as _re
_KORT = _re.compile(r"-[kjxd]\d+$")   # d: del III-stil (10. desember 2026)
_EKSEMPEL = _re.compile(r"-x\d+$")


def _er_kort(sp):
    return bool(_KORT.search(sp["id"]))


def _stokk(ider, seed):
    import random as _r
    ider = list(ider)
    _r.Random(seed).shuffle(ider)
    return ider


_REGN = _re.compile(r"-r\d+$")   # regneoppgaver (10. desember 2026), egen runde
# Nye formuleringer av samme begrep (10. desember 2026): -vjNN ja/nei, -vkNN flervalg,
# -vdNN del III-stil. Bare i Flyt, så rundene i studieplanen ikke endrer seg.
_VARIANT = _re.compile(r"-v[jkd]\d+$")


def SJEKKER(bank):
    liste = []
    # Regneoppgavene kom etter at pakkerundene var tatt. De holdes utenfor dem, så
    # rundene ikke endrer seg, og får sin egen runde sist.
    regn = [sp["id"] for sp in bank if _REGN.search(sp["id"])]
    bank = [sp for sp in bank if not _REGN.search(sp["id"]) and not _VARIANT.search(sp["id"])]
    temaet = {sp["id"]: sp["tema"] for sp in bank}
    tf_brukt = set()
    for kode, navn, temaer in PAKKER:
        ids = {t for t, _ in temaer}
        kort = [sp["id"] for sp in bank if sp["tema"] in ids and _er_kort(sp)
                and not _EKSEMPEL.search(sp["id"])]
        if kort:
            rekke = _stokk(kort, f"{kode}-kort")
            if kode in ("d", "e"):  # pakke E kortet på samme måte samme dag
                # Pakke D kortes (11. desember 2026): Magnus vil raskere over til Flyt. Først ett
                # spørsmål per begrep, så resten, så «d-kort-topp<N>» dekker hvert begrep én gang.
                sett, først, resten = set(), [], []
                for i in rekke:
                    b = (temaet[i], _BEGREPER.get(i))
                    (resten if b in sett else først).append(i)
                    sett.add(b)
                rekke = først + resten
            liste.append(dict(id=f"{kode}-kort", navn=f"{navn} · eksamensstil", kort=f"{len(kort)} spørsmål",
                              tekst="Korte spørsmål som foreleserens eksempler: én linje, korte alternativer, "
                                    "ja/nei med nektelser. Ta denne først.",
                              ids=rekke))
        tf = [sp["id"] for sp in bank if sp["tema"] in ids and _er_tf(sp) and not _er_kort(sp)]
        if tf and kode not in TF_HELE:
            køer = {t: _stokk([i for i in tf if temaet[i] == t], f"{kode}-tf-{t}") for t in ids}
            tf = _jevnt(køer, TF_PER_PAKKE)
        tf_brukt.update(tf)
        if tf:
            liste.append(dict(id=f"{kode}-tf", navn=f"{navn} · sant/usant", kort=f"{len(tf)} spørsmål",
                              tekst=("Alle sant/usant-påstandene i pakka." if kode in TF_HELE else
                                     "Et utvalg av sant/usant-påstandene, likt fra hvert tema.")
                                    + " Raskt, og viser hvilke skiller som sitter.",
                              ids=_stokk(tf, f"{kode}-tf")))
        for tema, tittel in temaer:
            mc = [sp["id"] for sp in bank if sp["tema"] == tema and not _er_tf(sp) and not _er_kort(sp)]
            if mc:
                liste.append(dict(id=f"{kode}-{tema}", navn=f"{navn} · {tittel}", kort=f"{len(mc)} flervalg",
                                  tekst="Alle flervalgene i temaet, også de fra det hun sa i timen.",
                                  ids=_stokk(mc, f"{kode}-{tema}")))
    # Repetisjon (8. desember 2026): sist på hver pakkedag fra B en blandet runde fra
    # pakkene før, med alle spørsmålstyper og også det du svarte riktig på. Hver
    # runde trekker andre spørsmål enn de forrige, likt fra hver tidligere pakke og
    # jevnt over temaene i pakka. Foreleserens åtte (-x) er holdt utenfor: dem vil
    # Magnus ikke se før dag 7.
    brukt = set()
    for i, (kode, _navn, _t) in enumerate(PAKKER[1:], start=1):
        tidligere = PAKKER[:i]
        totalt = REPETISJON[kode]
        valgt = []
        for j, (pk, _pn, temaer) in enumerate(tidligere):
            n = totalt // len(tidligere) + (1 if j < totalt % len(tidligere) else 0)
            kø = {t: [sp["id"] for sp in _stokk(bank, f"rep-{kode}-{t}")
                      if sp["tema"] == t and not _EKSEMPEL.search(sp["id"]) and sp["id"] not in brukt]
                  for t, _ in temaer}
            fra_pakke = []
            while len(fra_pakke) < n and any(kø.values()):
                for t, _ in temaer:
                    if kø[t] and len(fra_pakke) < n:
                        fra_pakke.append(kø[t].pop(0))
            valgt += fra_pakke
        brukt.update(valgt)
        fra = ", ".join(pk.upper() for pk, _, _ in tidligere[:-1]) + (" og " if len(tidligere) > 1 else "") + tidligere[-1][0].upper()
        liste.append(dict(id=f"rep-{kode}", navn=f"Repetisjon · pakke {fra}", kort=f"{len(valgt)} spørsmål",
                          tekst=f"Blandet fra pakke {fra}, også det du svarte riktig på, så det gamle "
                                f"holdes varmt. Hører til dagen med pakke {kode.upper()}.",
                          ids=_stokk(valgt, f"rep-{kode}")))
    # Siste dag: TF_SLUTT sant/usant på tvers av hele kurset, like mange fra hvert
    # tema. Påstander som ikke var med i en pakkerunde kommer først.
    per_tema = {}
    for sp in bank:
        if _er_tf(sp) and not _er_kort(sp):
            per_tema.setdefault(sp["tema"], []).append(sp["id"])
    køer = {}
    for t, v in per_tema.items():
        stokket = _stokk(v, "slutt-" + t)
        køer[t] = [i for i in stokket if i not in tf_brukt] + [i for i in stokket if i in tf_brukt]
    blanding = _jevnt(køer, TF_SLUTT)
    if blanding:
        liste.append(dict(id="slutt-tf", navn="Siste dag · sant/usant fra hele kurset", kort=f"{len(blanding)} spørsmål",
                          tekst="Et utvalg fra alle temaene. Tar 10 minutter og varmer opp før eksamen.",
                          ids=_stokk(blanding, "slutt-tf")))
    # Foreleserens egne åtte eksempelspørsmål, ordrett (eksempel.py), og alle de
    # korte ja/nei-spørsmålene fra hele kurset til siste dag.
    eks = [sp["id"] for sp in bank if _EKSEMPEL.search(sp["id"])]
    if eks:
        liste.insert(0, dict(id="foreleser", navn="Foreleserens eksempelspørsmål", kort=f"{len(eks)} spørsmål",
                             tekst="De åtte spørsmålene hun viste i timen, ordrett og med hennes fasit. "
                                   "Slik ser eksamen ut.",
                             ids=sorted(eks, key=lambda i: (0 if _er_tf(next(sp for sp in bank if sp["id"] == i)) else 1, i))))
    janei = [sp["id"] for sp in bank if _er_tf(sp) and _er_kort(sp)]
    if janei:
        liste.append(dict(id="slutt-janei", navn="Siste dag · ja/nei fra hele kurset", kort=f"{len(janei)} spørsmål",
                          tekst="Alle ja/nei-spørsmålene i eksamensstil. Les hvert ord: nektelsene avgjør.",
                          ids=_stokk(janei, "slutt-janei")))
    if regn:
        liste.append(dict(id="regn", navn="Regneoppgaver fra hele kurset", kort=f"{len(regn)} spørsmål",
                          tekst="Enkle utregninger med tall fra foilene. Foreleseren: «Simple calculation may "
                                "be required». Ta med kalkulator, og regn før du ser på alternativene.",
                          ids=_stokk(regn, "regn")))
    return dict(tittel="Rundene i eksamensuka",
                tekst="Studieplanen sier hvilke runder du tar hver dag. Du kan også starte dem herfra.",
                liste=liste)


# Flyt (10. desember 2026): endeløs, adaptiv øving i Eksamenstrening. Pakkene er
# valgene i Flyt. STIL sier hvor eksamenslikt hvert spørsmål er, og bare stil 1–3
# er med i Flyt (se _trening/STIL.md):
#   1  sant/usant (-tfNN) og ja/nei i eksamensstil (-jNN): del I
#   2  korte flervalg i eksamensstil (-kNN): del II
#   3  del III-stil (-dNN): kort scenario eller skille mellom nære begreper
#   3  også regneoppgavene (-rNN): enkle utregninger med tall fra foilene
#   0  casespørsmålene (-sNN, -lNN, -nNN) og UTENFOR_FLYT
#   1/2 foreleserens egne åtte (-xNN): ja/nei er stil 1, flervalg stil 2. Med i Flyt fra
#       11. desember 2026 (Magnus ville ha dem der), koblet til begrepene i _begrep_x.json.
FLYT = dict(pakker=[dict(id=kode, navn=navn, temaer=[t for t, _ in temaer]) for kode, navn, temaer in PAKKER])

_STIL = ((_re.compile(r"-vj\d+$"), 1), (_re.compile(r"-vk\d+$"), 2), (_re.compile(r"-vd\d+$"), 3),
         (_re.compile(r"-(tf|j)\d+$"), 1), (_re.compile(r"-k\d+$"), 2), (_re.compile(r"-d\d+$"), 3), (_re.compile(r"-r\d+$"), 3))

# Holdt utenfor Flyt (10. desember 2026): spørsmål der svaret bare er et
# forfatternavn. Foreleseren på Canvas 8.12: «Memorising is not recommended,
# understanding the concepts is a must». De står fortsatt i de vanlige rundene.
UTENFOR_FLYT = {
    "eti-k09", "eti-k20", "eti-k26", "ext-k23", "stk-k01", "stk-k03", "stk-k10", "stk-d01",
    "gov-k05", "bm-k03", "bm-k13", "bm-d05", "inv-k01", "coa-k06", "gst-k06", "art-k02",
    # Nye formuleringer (10. desember, kveld) som er rene tall eller allmennkunnskap,
    # ikke forståelse: PRI-tallene per aktivaklasse og hvem som ansetter CEO.
    "bnd-vj16", "bnd-vj17", "bnd-vk24", "bnd-vk25", "bnd-vk26", "bnd-vd12", "gst-vj06",
    # Dekningskontrollen 11. desember: foil 13 i forelesning 5 definerer moral hazard med
    # «misleading information about ... credit capacity», mens hun i timen skiller på før
    # og etter kontrakten. Spørsmålet kan forsvares begge veier.
    "gov-vj06",
    # Hullrunden 11. desember: rene tall (US$100 trillion, antall prinsipper) og ett
    # spørsmål som bare bygger på en uklar passasje i opptaket (kakao).
    "inv-vk82", "inv-vk83", "bnd-vk81",
    # Blindløserne 11. desember: svaret røpes av ordlyden, bygger på en slutning som
    # ikke står i kildene, eller kan forsvares på to måter.
    # 13. desember: viser til et lysbildeeksempel uten kontekst, og svaret er trivielt med kontekst.
    "ext-k16",
    "bm-vj82", "bm-vd81", "bm-vj83", "gst-vk88", "gst-vk89", "esg-vd81", "esg-vk85", "coa-vj81",
}


def STIL(sp):
    if sp["id"] in UTENFOR_FLYT:
        return 0
    if _EKSEMPEL.search(sp["id"]):
        return 1 if len(sp["options"]) == 2 else 2
    for mønster, st in _STIL:
        if mønster.search(sp["id"]):
            return st
    return 0


# Kjernespørsmål (11. desember 2026): de aller viktigste, som Magnus må kunne før eksamen.
# _kjerne.json er en liste med id-er: ett flervalg per kjernebegrep, ja/nei i tillegg der
# foreleseren la mest vekt, hennes egne åtte og seks regneoppgaver. Egen side i appen.
import json as _json0, os as _os0
_KJERNE = set(_json0.load(open(_os0.path.join(_os0.path.dirname(_os0.path.abspath(__file__)), "_kjerne.json"), encoding="utf-8")))


def KJERNE(sp):
    return sp["id"] in _KJERNE


# Tyngst vekt i Flyts tilfeldige trekk (13. desember 2026, Magnus' ønske): det foreleseren
# pekte på i timene (dobbel vesentlighet, kognitiv moralsk utvikling, obligasjonstypene) og
# begrepene i hennes egne åtte eksempelspørsmål. Vekt 3, resten av kjernen 2, alt annet 1.
_TOPP = {
    ("sf", "double materiality"), ("forretningsmodell", "double materiality"),
    ("rapportering", "double materiality"), ("gjest", "double materiality"),
    ("etikk", "cognitive moral development"), ("etikk", "consequentialist vs non-consequentialist"),
    ("obligasjoner", "use of proceeds vs sustainability-linked bonds"),
    ("obligasjoner", "Green Bond Principles components"),
    ("koalisjoner", "backcasting"), ("governance", "EMH vs AMH"), ("governance", "principal-agent problem"),
    ("stakeholder", "Friedman (1970) shareholder theory"),
    ("eksternaliteter", "scenario analysis and stress testing"),
    ("esg-priser", "value drivers and DCF"), ("esg-priser", "cash flow channel"),
}


def TOPP(sp):
    return (sp.get("tema"), sp.get("begrep")) in _TOPP


# Begrepet hvert spørsmål tester (_begrep_<pakke>.json: id → begrep, én fil per
# pakke så skribentene ikke skriver i samme fil). Flyt tar et annet spørsmål om
# samme begrep når du har bommet, så du ikke bare husker svaret.
import json as _json, os as _os, glob as _glob
_BEGREPER = {}
for _f in sorted(_glob.glob(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "_begrep_*.json"))):
    _BEGREPER.update(_json.load(open(_f, encoding="utf-8")))


def BEGREP(sp):
    return _BEGREPER.get(sp["id"])


# Delemner (10. desember 2026): ett hakk under forelesningen, for eksempel
# rapporteringsrammeverkene. _deler.json: tema → [{id, navn, begreper}]. Flyt
# trekker mer fra delemnene du er svak i, og dekningskartet viser dem.
_DELER_FIL = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "_deler.json")
_DELER = _json.load(open(_DELER_FIL, encoding="utf-8")) if _os.path.exists(_DELER_FIL) else {}
_DEL_AV = {(t, b): d["id"] for t, liste in _DELER.items() for d in liste for b in d["begreper"]}
FLYT["deler"] = {t: [dict(id=d["id"], navn=d["navn"]) for d in liste] for t, liste in _DELER.items()}


def DEL(sp):
    return _DEL_AV.get((sp["tema"], _BEGREPER.get(sp["id"])))


# Forelesningsoppgaver (14. desember 2026, Magnus' ønske): foreleseren tar rundt fire
# spørsmål fra hver forelesning, så de mest sannsynlige er få. Én runde per forelesning
# med de 20 mest sannsynlige: ett spørsmål per begrep i Flyt (begrepene er det hun la
# vekt på), de viktigste begrepene to eller tre ganger i et annet format til det er 20.
# Viktigst er begrepene fra hennes egne åtte eksempelspørsmål, så TOPP, så kjernen.
# Rekkefølgen følger delemnene, altså forelesningen. Kjøres etter STIL, BEGREP, DEL,
# KJERNE og TOPP (se tools/bygg-trening.py).
FORELESNING_ANTALL = 20


def _format(sp):
    i = sp["id"]
    if _EKSEMPEL.search(i): return "x"
    for f, m in (("tf", r"-tf\d+$"), ("j", r"-j\d+$"), ("k", r"-k\d+$"), ("d", r"-d\d+$"), ("r", r"-r\d+$"),
                 ("vj", r"-vj\d+$"), ("vk", r"-vk\d+$"), ("vd", r"-vd\d+$")):
        if _re.search(m, i): return f
    return "?"


# Rangering av formuleringene til ett begrep: kjernespørsmålet og hennes egne først,
# så originale flervalg, del III-spørsmål og sant/usant, til slutt de nye formuleringene.
_FORMAT_RANG = {"x": 0, "k": 1, "d": 2, "tf": 3, "j": 4, "r": 5, "vk": 6, "vd": 7, "vj": 8, "?": 9}
_TO_VALG = {"tf", "j", "vj"}


def FORELESNING(bank):
    liste = []
    for kode, navn, temaer in PAKKER:
        for tema, tittel in temaer:
            sp = [s for s in bank if s["tema"] == tema and s.get("stil") and s.get("begrep")]
            per = {}
            for s in sp: per.setdefault(s["begrep"], []).append(s)
            delrekke = [b for d in _DELER.get(tema, []) for b in d["begreper"]]
            orden = {b: i for i, b in enumerate(delrekke)}

            def vekt(b):
                l = per[b]
                return (3 if any(_format(s) == "x" for s in l) else 0) + (2 if any(s.get("topp") for s in l) else 0) \
                    + (1 if any(s.get("kjerne") for s in l) else 0)
            # Viktigst først; likt: flest formuleringer (det forelesningen brukte mest tid på).
            rang = sorted(per, key=lambda b: (-vekt(b), -len(per[b]), orden.get(b, 999), b))

            def beste(l, unngå_to=None, brukt=()):
                kand = [s for s in l if s["id"] not in brukt]
                if unngå_to is not None:
                    andre = [s for s in kand if (_format(s) in _TO_VALG) != unngå_to]
                    kand = andre or kand
                return sorted(kand, key=lambda s: (0 if s.get("kjerne") else 1, _FORMAT_RANG[_format(s)], s["id"]))[0] if kand else None

            valgt = {b: [beste(per[b])] for b in rang[:FORELESNING_ANTALL]}
            n = len(valgt)
            runde = 0
            while n < FORELESNING_ANTALL and runde < 3:
                for b in rang:
                    if n >= FORELESNING_ANTALL: break
                    if b not in valgt or len(valgt[b]) != runde + 1: continue
                    brukt = {s["id"] for s in valgt[b]}
                    to = _format(valgt[b][-1]) in _TO_VALG
                    s = beste(per[b], unngå_to=to, brukt=brukt)
                    if s: valgt[b].append(s); n += 1
                runde += 1
            # Forelesningens rekkefølge; innen et begrep flervalg før sant/usant.
            ids = [s["id"] for b in sorted(valgt, key=lambda b: (orden.get(b, 999), rang.index(b)))
                   for s in sorted(valgt[b], key=lambda s: _format(s) in _TO_VALG)]
            liste.append(dict(id=f"fo-{tema}", navn=tittel, kort=f"{len(ids)} spørsmål",
                              tekst=f"De {len(ids)} mest sannsynlige spørsmålene, i forelesningens rekkefølge.",
                              ids=ids))
    return dict(tittel="Forelesningsoppgaver",
                tekst="De mest sannsynlige spørsmålene fra hver forelesning. Hun tar rundt fire fra hver, og "
                      "da er det dette hun velger blant: ett spørsmål per begrep hun la vekt på, de viktigste "
                      "to ganger i et annet format. Hennes egne eksempelspørsmål er med.",
                liste=liste)
