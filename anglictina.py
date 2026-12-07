# anglictina.py — lokální cvičení angličtiny pro 4. třídu (bez AI)
import random
import unicodedata

# ============================================================
# 1) WH otázky — doplň tázací slovo (What / When / Where / Why / How)
#    Výslovnost podle sešitu: What [vot], When [ven], Where [vér], Why [vaj], How [hau]
# ============================================================
WH_MOZNOSTI = ["What", "When", "Where", "Why", "How"]

WH = [
    {"veta": "___ is your name?", "spravne": "What", "cesky": "Jak se jmenuješ?"},
    {"veta": "___ do you live?", "spravne": "Where", "cesky": "Kde bydlíš?"},
    {"veta": "___ is your birthday?", "spravne": "When", "cesky": "Kdy máš narozeniny?"},
    {"veta": "___ are you running?", "spravne": "Why", "cesky": "Proč běžíš?"},
    {"veta": "___ old are you?", "spravne": "How", "cesky": "Kolik ti je let?"},
    {"veta": "___ are you from?", "spravne": "Where", "cesky": "Odkud jsi?"},
    {"veta": "___ do you like?", "spravne": "What", "cesky": "Co máš rád(a)?"},
    {"veta": "___ are you today?", "spravne": "How", "cesky": "Jak se dnes máš?"},
    {"veta": "___ is your favourite colour?", "spravne": "What", "cesky": "Jaká je tvoje oblíbená barva?"},
    {"veta": "___ are you?", "spravne": "How", "cesky": "Jak se máš?"},
    {"veta": "___ is your favourite animal?", "spravne": "What", "cesky": "Jaké je tvoje oblíbené zvíře?"},
    {"veta": "___ are you crying?", "spravne": "Why", "cesky": "Proč pláčeš?"},
    {"veta": "___ is my bag?", "spravne": "Where", "cesky": "Kde je moje taška?"},
    {"veta": "___ old is your brother?", "spravne": "How", "cesky": "Kolik let je tvému bratrovi?"},
    {"veta": "___ do you get up?", "spravne": "When", "cesky": "Kdy vstáváš?"},
    {"veta": "___ is your favourite food?", "spravne": "What", "cesky": "Jaké je tvoje oblíbené jídlo?"},
    {"veta": "___ are you sad?", "spravne": "Why", "cesky": "Proč jsi smutný(á)?"},
    {"veta": "___ is the cat?", "spravne": "Where", "cesky": "Kde je ta kočka?"},
]


# ============================================================
# 2) Slovesa — to be (am/is/are), have got (have/has), can/can't
#    Každá položka má vlastní možnosti.
# ============================================================
_BE = ["am", "is", "are"]
_HAVE = ["have", "has"]
_CAN = ["can", "can't"]

# Při testu se u sloves nabízí vždy celá sada možností (ať to nenapovídá).
SLOVESA_MOZNOSTI = ["am", "is", "are", "have", "has", "can", "can't"]

SLOVESA = [
    # to be
    {"veta": "I ___ happy.", "moznosti": _BE, "spravne": "am", "cesky": "Jsem šťastný(á)."},
    {"veta": "You ___ my friend.", "moznosti": _BE, "spravne": "are", "cesky": "Jsi můj kamarád."},
    {"veta": "He ___ tall.", "moznosti": _BE, "spravne": "is", "cesky": "Je vysoký."},
    {"veta": "She ___ nice.", "moznosti": _BE, "spravne": "is", "cesky": "Je milá."},
    {"veta": "It ___ a cat.", "moznosti": _BE, "spravne": "is", "cesky": "Je to kočka."},
    {"veta": "We ___ ready.", "moznosti": _BE, "spravne": "are", "cesky": "Jsme připraveni."},
    {"veta": "They ___ at home.", "moznosti": _BE, "spravne": "are", "cesky": "Jsou doma."},
    {"veta": "I ___ nine years old.", "moznosti": _BE, "spravne": "am", "cesky": "Je mi devět let."},
    {"veta": "My name ___ Sára.", "moznosti": _BE, "spravne": "is", "cesky": "Jmenuji se Sára."},
    # have got
    {"veta": "I ___ got a dog.", "moznosti": _HAVE, "spravne": "have", "cesky": "Mám psa."},
    {"veta": "She ___ got a cat.", "moznosti": _HAVE, "spravne": "has", "cesky": "Má kočku."},
    {"veta": "He ___ got a bike.", "moznosti": _HAVE, "spravne": "has", "cesky": "Má kolo."},
    {"veta": "We ___ got a house.", "moznosti": _HAVE, "spravne": "have", "cesky": "Máme dům."},
    {"veta": "They ___ got a ball.", "moznosti": _HAVE, "spravne": "have", "cesky": "Mají míč."},
    {"veta": "It ___ got big ears.", "moznosti": _HAVE, "spravne": "has", "cesky": "Má velké uši."},
    # can / can't
    {"veta": "A bird ___ fly.", "moznosti": _CAN, "spravne": "can", "cesky": "Pták umí létat."},
    {"veta": "A fish ___ walk.", "moznosti": _CAN, "spravne": "can't", "cesky": "Ryba neumí chodit."},
    {"veta": "I ___ swim.", "moznosti": _CAN, "spravne": "can", "cesky": "Umím plavat."},
    {"veta": "A dog ___ talk.", "moznosti": _CAN, "spravne": "can't", "cesky": "Pes neumí mluvit."},
    {"veta": "She ___ sing well.", "moznosti": _CAN, "spravne": "can", "cesky": "Umí dobře zpívat."},
]


# ============================================================
# 2b) There is / There are — klad, zápor i otázky
#     Vždy celá sada možností (ať to nenapovídá).
# ============================================================
THERE_MOZNOSTI = ["is", "are", "isn't", "aren't"]

THERE = [
    # kladné věty
    {"veta": "There ___ a cat on the sofa.", "spravne": "is", "cesky": "Na pohovce je kočka."},
    {"veta": "There ___ two books on the table.", "spravne": "are", "cesky": "Na stole jsou dvě knihy."},
    {"veta": "There ___ a big tree in the garden.", "spravne": "is", "cesky": "Na zahradě je velký strom."},
    {"veta": "There ___ five apples in the basket.", "spravne": "are", "cesky": "V košíku je pět jablek."},
    {"veta": "There ___ a dog in the house.", "spravne": "is", "cesky": "V domě je pes."},
    {"veta": "There ___ many stars in the sky.", "spravne": "are", "cesky": "Na obloze je mnoho hvězd."},
    # záporné věty
    {"veta": "There ___ any milk in the fridge.", "spravne": "isn't", "cesky": "V lednici není mléko."},
    {"veta": "There ___ any children in the park.", "spravne": "aren't", "cesky": "V parku nejsou žádné děti."},
    {"veta": "There ___ a window in this room.", "spravne": "isn't", "cesky": "V tomhle pokoji není okno."},
    {"veta": "There ___ any chairs here.", "spravne": "aren't", "cesky": "Tady nejsou žádné židle."},
    {"veta": "There ___ a problem.", "spravne": "isn't", "cesky": "Není žádný problém."},
    # otázky
    {"veta": "___ there a book on the table?", "spravne": "is", "cesky": "Je na stole kniha?"},
    {"veta": "___ there any apples in the bag?", "spravne": "are", "cesky": "Jsou v tašce jablka?"},
    {"veta": "___ there a bathroom here?", "spravne": "is", "cesky": "Je tady koupelna?"},
    {"veta": "___ there two beds in the room?", "spravne": "are", "cesky": "Jsou v pokoji dvě postele?"},
]


# ============================================================
# 3) Slovíčka — podle oblastí
#    Každé slovo: en (seznam přijatelných anglických tvarů),
#    vysl (výslovnost česky), cz (seznam přijatelných českých překladů).
#    První položka v en/cz je ta hlavní (zobrazuje se).
# ============================================================
SLOVICKA = {
    "Ovoce a zelenina": [
        {"en": ["apple"], "vysl": "[epl]", "cz": ["jablko"]},
        {"en": ["banana"], "vysl": "[benána]", "cz": ["banán"]},
        {"en": ["orange"], "vysl": "[orindž]", "cz": ["pomeranč"]},
        {"en": ["pear"], "vysl": "[pér]", "cz": ["hruška"]},
        {"en": ["plum"], "vysl": "[plam]", "cz": ["švestka"]},
        {"en": ["strawberry"], "vysl": "[stróberi]", "cz": ["jahoda"]},
        {"en": ["cherry"], "vysl": "[čeri]", "cz": ["třešně", "třešeň"]},
        {"en": ["lemon"], "vysl": "[lemon]", "cz": ["citron", "citrón"]},
        {"en": ["grapes"], "vysl": "[grejps]", "cz": ["hroznové víno", "hrozny", "víno"]},
        {"en": ["watermelon"], "vysl": "[votrmelon]", "cz": ["meloun", "vodní meloun"]},
        {"en": ["pineapple"], "vysl": "[pajnepl]", "cz": ["ananas"]},
        {"en": ["carrot"], "vysl": "[kerot]", "cz": ["mrkev"]},
        {"en": ["potato"], "vysl": "[potejto]", "cz": ["brambor", "brambora", "brambory"]},
        {"en": ["tomato"], "vysl": "[tomáto]", "cz": ["rajče", "rajské jablíčko"]},
        {"en": ["onion"], "vysl": "[aňjn]", "cz": ["cibule"]},
        {"en": ["cucumber"], "vysl": "[kjúkambr]", "cz": ["okurka"]},
        {"en": ["cabbage"], "vysl": "[kebidž]", "cz": ["zelí"]},
        {"en": ["mushroom"], "vysl": "[mašrum]", "cz": ["houba", "žampion"]},
        {"en": ["pea", "peas"], "vysl": "[pí]", "cz": ["hrášek", "hrách"]},
    ],
    "Dům": [
        {"en": ["house"], "vysl": "[haus]", "cz": ["dům"]},
        {"en": ["flat"], "vysl": "[flet]", "cz": ["byt"]},
        {"en": ["room"], "vysl": "[rúm]", "cz": ["pokoj", "místnost"]},
        {"en": ["kitchen"], "vysl": "[kičn]", "cz": ["kuchyně", "kuchyň"]},
        {"en": ["bathroom"], "vysl": "[bátrúm]", "cz": ["koupelna"]},
        {"en": ["bedroom"], "vysl": "[bedrúm]", "cz": ["ložnice"]},
        {"en": ["living room"], "vysl": "[living rúm]", "cz": ["obývací pokoj", "obývák"]},
        {"en": ["hall"], "vysl": "[hól]", "cz": ["předsíň", "hala", "chodba"]},
        {"en": ["garage"], "vysl": "[geráž]", "cz": ["garáž"]},
        {"en": ["garden"], "vysl": "[gárdn]", "cz": ["zahrada"]},
        {"en": ["door"], "vysl": "[dór]", "cz": ["dveře"]},
        {"en": ["window"], "vysl": "[vindou]", "cz": ["okno"]},
        {"en": ["wall"], "vysl": "[vól]", "cz": ["zeď", "stěna"]},
        {"en": ["roof"], "vysl": "[rúf]", "cz": ["střecha"]},
        {"en": ["floor"], "vysl": "[flór]", "cz": ["podlaha", "patro"]},
        {"en": ["stairs"], "vysl": "[stérs]", "cz": ["schody"]},
        {"en": ["table"], "vysl": "[tejbl]", "cz": ["stůl"]},
        {"en": ["chair"], "vysl": "[čér]", "cz": ["židle"]},
        {"en": ["bed"], "vysl": "[bed]", "cz": ["postel"]},
        {"en": ["sofa"], "vysl": "[soufa]", "cz": ["pohovka", "gauč"]},
        {"en": ["lamp"], "vysl": "[lemp]", "cz": ["lampa"]},
        {"en": ["attic"], "vysl": "[etik]", "cz": ["půda"]},
        {"en": ["chimney"], "vysl": "[čimni]", "cz": ["komín"]},
        {"en": ["dining room"], "vysl": "[dajning rúm]", "cz": ["jídelna"]},
        {"en": ["laundry room"], "vysl": "[lóndri rúm]", "cz": ["prádelna"]},
        {"en": ["toilet"], "vysl": "[tojlet]", "cz": ["záchod", "toaleta"]},
        {"en": ["shower"], "vysl": "[šauer]", "cz": ["sprcha"]},
        {"en": ["bath"], "vysl": "[bát]", "cz": ["vana"]},
        {"en": ["pool"], "vysl": "[púl]", "cz": ["bazén"]},
        {"en": ["grass"], "vysl": "[grás]", "cz": ["tráva"]},
        {"en": ["flower"], "vysl": "[flauer]", "cz": ["květina", "kytka"]},
        {"en": ["tree"], "vysl": "[trí]", "cz": ["strom"]},
        {"en": ["light"], "vysl": "[lajt]", "cz": ["světlo"]},
        {"en": ["wardrobe"], "vysl": "[vórdroub]", "cz": ["šatní skříň", "skříň"]},
        {"en": ["shelf"], "vysl": "[šelf]", "cz": ["police", "polička"]},
        {"en": ["bookcase"], "vysl": "[bukkejs]", "cz": ["knihovna"]},
        {"en": ["pillow"], "vysl": "[pilou]", "cz": ["polštář"]},
        {"en": ["blanket"], "vysl": "[blenkit]", "cz": ["deka"]},
        {"en": ["couch"], "vysl": "[kauč]", "cz": ["gauč", "pohovka"]},
        {"en": ["television", "TV"], "vysl": "[televižn]", "cz": ["televize", "televizor"]},
        {"en": ["washing machine"], "vysl": "[vošing mašín]", "cz": ["pračka"]},
        {"en": ["car"], "vysl": "[kár]", "cz": ["auto"]},
        {"en": ["motorbike"], "vysl": "[moutrbajk]", "cz": ["motorka"]},
        {"en": ["bike"], "vysl": "[bajk]", "cz": ["kolo", "jízdní kolo"]},
    ],
    "Rodina": [
        {"en": ["mother"], "vysl": "[madr]", "cz": ["matka"]},
        {"en": ["mum", "mom"], "vysl": "[mam]", "cz": ["máma", "maminka"]},
        {"en": ["father"], "vysl": "[fádr]", "cz": ["otec"]},
        {"en": ["dad"], "vysl": "[ded]", "cz": ["táta", "tatínek"]},
        {"en": ["sister"], "vysl": "[sistr]", "cz": ["sestra"]},
        {"en": ["brother"], "vysl": "[bradr]", "cz": ["bratr"]},
        {"en": ["grandmother"], "vysl": "[grendmadr]", "cz": ["babička"]},
        {"en": ["grandma", "granny"], "vysl": "[grenma]", "cz": ["babi", "babička"]},
        {"en": ["grandfather"], "vysl": "[grendfádr]", "cz": ["dědeček"]},
        {"en": ["grandpa", "grandad"], "vysl": "[grenpa]", "cz": ["děda", "dědeček"]},
        {"en": ["parents"], "vysl": "[pérents]", "cz": ["rodiče"]},
        {"en": ["son"], "vysl": "[san]", "cz": ["syn"]},
        {"en": ["daughter"], "vysl": "[dótr]", "cz": ["dcera"]},
        {"en": ["aunt"], "vysl": "[ánt]", "cz": ["teta"]},
        {"en": ["uncle"], "vysl": "[ankl]", "cz": ["strýc", "strejda"]},
        {"en": ["cousin"], "vysl": "[kazn]", "cz": ["bratranec", "sestřenice"]},
        {"en": ["baby"], "vysl": "[bejbi]", "cz": ["miminko", "mimino", "dítě"]},
        {"en": ["family"], "vysl": "[femili]", "cz": ["rodina"]},
        {"en": ["niece"], "vysl": "[nís]", "cz": ["neteř"]},
        {"en": ["nephew"], "vysl": "[nefjú]", "cz": ["synovec"]},
        {"en": ["husband"], "vysl": "[hazbend]", "cz": ["manžel"]},
        {"en": ["wife"], "vysl": "[vajf]", "cz": ["manželka"]},
        {"en": ["twins"], "vysl": "[tvinz]", "cz": ["dvojčata"]},
        {"en": ["siblings"], "vysl": "[siblingz]", "cz": ["sourozenci"]},
    ],
    "Barvy": [
        {"en": ["red"], "vysl": "[red]", "cz": ["červená"]},
        {"en": ["blue"], "vysl": "[blú]", "cz": ["modrá"]},
        {"en": ["green"], "vysl": "[grín]", "cz": ["zelená"]},
        {"en": ["yellow"], "vysl": "[jelou]", "cz": ["žlutá"]},
        {"en": ["orange"], "vysl": "[orindž]", "cz": ["oranžová"]},
        {"en": ["purple"], "vysl": "[pérpl]", "cz": ["fialová"]},
        {"en": ["pink"], "vysl": "[pink]", "cz": ["růžová"]},
        {"en": ["brown"], "vysl": "[braun]", "cz": ["hnědá"]},
        {"en": ["black"], "vysl": "[blek]", "cz": ["černá"]},
        {"en": ["white"], "vysl": "[vajt]", "cz": ["bílá"]},
        {"en": ["grey", "gray"], "vysl": "[grej]", "cz": ["šedá", "šedivá"]},
        {"en": ["gold"], "vysl": "[gould]", "cz": ["zlatá"]},
        {"en": ["silver"], "vysl": "[silvr]", "cz": ["stříbrná"]},
    ],
    "Povaha a vzhled": [
        {"en": ["clever"], "vysl": "[klevr]", "cz": ["chytrý", "bystrý"]},
        {"en": ["selfish"], "vysl": "[selfiš]", "cz": ["sobecký"]},
        {"en": ["naughty"], "vysl": "[nóty]", "cz": ["zlobivý", "nezbedný"]},
        {"en": ["stupid"], "vysl": "[stjúpid]", "cz": ["hloupý", "blbý"]},
        {"en": ["quiet"], "vysl": "[kvajet]", "cz": ["tichý"]},
        {"en": ["beard"], "vysl": "[bírd]", "cz": ["vousy", "vousatý"]},
        {"en": ["funny"], "vysl": "[fany]", "cz": ["vtipný", "legrační", "srandovní"]},
        {"en": ["curly"], "vysl": "[kérli]", "cz": ["kudrnatý"]},
        {"en": ["straight"], "vysl": "[strejt]", "cz": ["rovné (vlasy)", "rovné", "rovné vlasy", "rovný"]},
        {"en": ["fair"], "vysl": "[fér]", "cz": ["světlovlasý", "blond", "blonďatý", "spravedlivý"]},
        {"en": ["nice"], "vysl": "[najs]", "cz": ["hodný", "milý"]},
        {"en": ["friendly"], "vysl": "[frendli]", "cz": ["přátelský"]},
        {"en": ["kind"], "vysl": "[kajnd]", "cz": ["laskavý", "hodný", "milý"]},
        {"en": ["honest"], "vysl": "[onist]", "cz": ["upřímný", "čestný", "poctivý"]},
        {"en": ["lazy"], "vysl": "[lejzi]", "cz": ["líný"]},
    ],
}


# ============================================================
# Generátory a pomocné funkce
# ============================================================

_SKUPINY = {
    "wh": (WH, WH_MOZNOSTI),
    "slovesa": (SLOVESA, SLOVESA_MOZNOSTI),
    "there": (THERE, THERE_MOZNOSTI),
}


def dopln_vygeneruj(skupina, pocet):
    zdroj, moznosti = _SKUPINY[skupina]
    zasoba = zdroj[:]
    random.shuffle(zasoba)
    vyber = zasoba[:pocet] if pocet <= len(zasoba) else [random.choice(zdroj) for _ in range(pocet)]
    polozky = []
    for p in vyber:
        polozky.append({
            "typ": "dopln",
            "veta": p["veta"],
            "moznosti": moznosti,
            "spravne": p["spravne"],
            "cesky": p["cesky"],
        })
    return polozky


def slovicka_sekce():
    return list(SLOVICKA.keys())


def _vsechna_en_pro_cz(cz_slovo: str) -> list:
    """Vrátí všechna anglická slova, která se k českému slovu hodí (napříč všemi slovníčky).

    Díky tomu se u „babička“ uzná grandmother i grandma/granny, u „hodný“ nice i kind,
    ale u „laskavý“ jen kind (to je jen u kind).
    """
    hledane = _norm_cz(cz_slovo)
    vysledek: list = []
    for polozky in SLOVICKA.values():
        for w in polozky:
            if hledane in {_norm_cz(c) for c in w["cz"]}:
                for en in w["en"]:
                    if en not in vysledek:
                        vysledek.append(en)
    return vysledek


def slovicka_test_vygeneruj(sekce_list, smer, pocet):
    zasoba = []
    for s in sekce_list:
        zasoba += SLOVICKA.get(s, [])
    if not zasoba:
        return []
    random.shuffle(zasoba)
    vyber = zasoba[:pocet] if pocet <= len(zasoba) else [random.choice(zasoba) for _ in range(pocet)]
    polozky = []
    for w in vyber:
        if smer == "cz2en":
            polozky.append({"typ": "voc", "otazka": w["cz"][0],
                            "spravne": _vsechna_en_pro_cz(w["cz"][0]),
                            "smer": smer, "vysl": w["vysl"]})
        else:
            polozky.append({"typ": "voc", "otazka": w["en"][0], "spravne": w["cz"],
                            "smer": smer, "vysl": w["vysl"]})
    return polozky


def _bez_diakritiky(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def _norm_en(s):
    s = (s or "").strip().lower()
    for pref in ("the ", "an ", "a "):
        if s.startswith(pref):
            s = s[len(pref):]
    return " ".join(s.split())


def _norm_cz(s):
    s = _bez_diakritiky((s or "").strip().lower())
    return " ".join(s.split())


def voc_ok(moje, spravne_list, smer):
    norm = _norm_en if smer == "cz2en" else _norm_cz
    m = norm(moje)
    if not m:
        return False
    return m in {norm(x) for x in spravne_list}
