# anglictina.py — lokální cvičení angličtiny pro 4. třídu (bez AI)
import random
import re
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
        {"en": ["downstairs"], "vysl": "[daunstérs]", "cz": ["dole", "dolů", "v přízemí"]},
        {"en": ["upstairs"], "vysl": "[apstérs]", "cz": ["nahoře", "nahoru", "v patře"]},
        {"en": ["floors"], "vysl": "[flórz]", "cz": ["patra", "podlahy"]},
        {"en": ["balcony"], "vysl": "[belkoni]", "cz": ["balkon"]},
        {"en": ["village"], "vysl": "[vilidž]", "cz": ["vesnice"]},
        {"en": ["street"], "vysl": "[strít]", "cz": ["ulice"]},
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
    "Vánoce": [
        {"en": ["angel"], "vysl": "[ejndžl]", "cz": ["anděl", "andílek"]},
        {"en": ["snowman"], "vysl": "[snoumen]", "cz": ["sněhulák"]},
        {"en": ["star"], "vysl": "[stár]", "cz": ["hvězda"]},
        {"en": ["comet"], "vysl": "[komit]", "cz": ["kometa"]},
        {"en": ["mistletoe"], "vysl": "[misltou]", "cz": ["jmelí"]},
        {"en": ["Christmas calendar", "advent calendar"], "vysl": "[krismas kelendr]",
         "cz": ["vánoční kalendář", "adventní kalendář"]},
        {"en": ["reindeer"], "vysl": "[rejndír]", "cz": ["sob"]},
        {"en": ["Christmas lights"], "vysl": "[krismas lajts]", "cz": ["vánoční světla", "světýlka"]},
        {"en": ["bell"], "vysl": "[bel]", "cz": ["zvon", "zvonek"]},
        {"en": ["Christmas tree"], "vysl": "[krismas trí]", "cz": ["vánoční strom", "vánoční stromeček", "stromeček"]},
        {"en": ["Santa Claus", "Santa"], "vysl": "[senta klóz]", "cz": ["Santa Claus", "Santa", "Ježíšek"]},
        {"en": ["present", "gift"], "vysl": "[preznt]", "cz": ["dárek"]},
        {"en": ["snowflake"], "vysl": "[snouflejk]", "cz": ["sněhová vločka", "vločka"]},
        {"en": ["candle"], "vysl": "[kendl]", "cz": ["svíčka"]},
        {"en": ["sleigh"], "vysl": "[slej]", "cz": ["sáně", "saně"]},
        {"en": ["stocking"], "vysl": "[stoking]", "cz": ["punčocha", "vánoční punčocha"]},
        {"en": ["gingerbread"], "vysl": "[džindžrbred]", "cz": ["perník", "perníček"]},
        {"en": ["carol"], "vysl": "[kerol]", "cz": ["koleda", "vánoční koleda"]},
        {"en": ["wreath"], "vysl": "[vríth]", "cz": ["věnec", "adventní věnec"]},
        {"en": ["Christmas card"], "vysl": "[krismas kárd]", "cz": ["vánoční přání", "vánoční pohlednice"]},
    ],
    "Číslovky": [
        {"en": ["zero"], "vysl": "[zíro]", "cz": ["nula", "0"]},
        {"en": ["one"], "vysl": "[van]", "cz": ["jedna", "1"]},
        {"en": ["two"], "vysl": "[tú]", "cz": ["dva", "dvě", "2"]},
        {"en": ["three"], "vysl": "[thrí]", "cz": ["tři", "3"]},
        {"en": ["four"], "vysl": "[fór]", "cz": ["čtyři", "4"]},
        {"en": ["five"], "vysl": "[fajv]", "cz": ["pět", "5"]},
        {"en": ["six"], "vysl": "[siks]", "cz": ["šest", "6"]},
        {"en": ["seven"], "vysl": "[sevn]", "cz": ["sedm", "7"]},
        {"en": ["eight"], "vysl": "[ejt]", "cz": ["osm", "8"]},
        {"en": ["nine"], "vysl": "[najn]", "cz": ["devět", "9"]},
        {"en": ["ten"], "vysl": "[ten]", "cz": ["deset", "10"]},
        {"en": ["eleven"], "vysl": "[ilevn]", "cz": ["jedenáct", "11"]},
        {"en": ["twelve"], "vysl": "[tvelv]", "cz": ["dvanáct", "12"]},
        {"en": ["thirteen"], "vysl": "[thértín]", "cz": ["třináct", "13"]},
        {"en": ["fourteen"], "vysl": "[fórtín]", "cz": ["čtrnáct", "14"]},
        {"en": ["fifteen"], "vysl": "[fiftín]", "cz": ["patnáct", "15"]},
        {"en": ["sixteen"], "vysl": "[sikstín]", "cz": ["šestnáct", "16"]},
        {"en": ["seventeen"], "vysl": "[sevntín]", "cz": ["sedmnáct", "17"]},
        {"en": ["eighteen"], "vysl": "[ejtín]", "cz": ["osmnáct", "18"]},
        {"en": ["nineteen"], "vysl": "[najntín]", "cz": ["devatenáct", "19"]},
        {"en": ["twenty"], "vysl": "[tventy]", "cz": ["dvacet", "20"]},
        {"en": ["thirty"], "vysl": "[thérty]", "cz": ["třicet", "30"]},
        {"en": ["forty"], "vysl": "[fórty]", "cz": ["čtyřicet", "40"]},
        {"en": ["fifty"], "vysl": "[fifty]", "cz": ["padesát", "50"]},
        {"en": ["sixty"], "vysl": "[siksty]", "cz": ["šedesát", "60"]},
        {"en": ["seventy"], "vysl": "[sevnty]", "cz": ["sedmdesát", "70"]},
        {"en": ["eighty"], "vysl": "[ejty]", "cz": ["osmdesát", "80"]},
        {"en": ["ninety"], "vysl": "[najnty]", "cz": ["devadesát", "90"]},
        {"en": ["one hundred", "hundred"], "vysl": "[van handred]", "cz": ["sto", "100"]},
    ],
}

NAZEV_CISLOVKY = "Číslovky"

_EN_DO_19 = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
             "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen",
             "eighteen", "nineteen"]
_EN_DESITKY = {2: "twenty", 3: "thirty", 4: "forty", 5: "fifty", 6: "sixty", 7: "seventy",
               8: "eighty", 9: "ninety"}
_CZ_DO_19 = ["nula", "jedna", "dva", "tři", "čtyři", "pět", "šest", "sedm", "osm", "devět", "deset",
             "jedenáct", "dvanáct", "třináct", "čtrnáct", "patnáct", "šestnáct", "sedmnáct",
             "osmnáct", "devatenáct"]
_CZ_DESITKY = {2: "dvacet", 3: "třicet", 4: "čtyřicet", 5: "padesát", 6: "šedesát", 7: "sedmdesát",
               8: "osmdesát", 9: "devadesát"}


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


def cislo_en_varianty(n: int) -> list:
    """Uznané anglické zápisy čísla 0–100: 'twenty-two', 'twenty two', 'twentytwo' (u 100 i 'a hundred')."""
    if n == 100:
        return ["one hundred", "a hundred", "hundred", "onehundred", "ahundred"]
    if n < 20:
        return [_EN_DO_19[n]]
    desitky, jednotky = divmod(n, 10)
    if jednotky == 0:
        return [_EN_DESITKY[desitky]]
    d, j = _EN_DESITKY[desitky], _EN_DO_19[jednotky]
    return [f"{d}-{j}", f"{d} {j}", f"{d}{j}"]


def cislo_cz(n: int) -> str:
    """České slovo pro číslo 0–100, např. 'dvacet dva'."""
    if n == 100:
        return "sto"
    if n < 20:
        return _CZ_DO_19[n]
    desitky, jednotky = divmod(n, 10)
    return _CZ_DESITKY[desitky] + (f" {_CZ_DO_19[jednotky]}" if jednotky else "")


def _cislo_polozka(n: int, smer: str) -> dict:
    """Jedna položka testu s číslem: česky -> napiš číslo anglicky, anglicky -> napiš číslo (číslicí nebo slovem)."""
    en = cislo_en_varianty(n)
    if smer == "cz2en":
        return {"typ": "voc", "otazka": str(n), "spravne": en, "ukazka": en[0],
                "smer": smer, "vysl": ""}
    cz = cislo_cz(n)
    return {"typ": "voc", "otazka": en[0], "spravne": [str(n), cz], "ukazka": f"{n} ({cz})",
            "smer": smer, "vysl": ""}


def slovicka_test_vygeneruj(sekce_list, smer, pocet):
    zasoba = []
    for s in sekce_list:
        if s != NAZEV_CISLOVKY:
            zasoba += SLOVICKA.get(s, [])
    if NAZEV_CISLOVKY in sekce_list:
        # Číslovky se negenerují z pevného seznamu, ale jako libovolné číslo 0–100 (None = zástupce).
        ostatni_sekce = len(sekce_list) - 1
        zasoba += [None] * (round(len(zasoba) / ostatni_sekce) if ostatni_sekce else pocet)
    if not zasoba:
        return []
    random.shuffle(zasoba)
    vyber = zasoba[:pocet] if pocet <= len(zasoba) else [random.choice(zasoba) for _ in range(pocet)]
    cisla = random.sample(range(101), min(vyber.count(None), 101))
    polozky = []
    for w in vyber:
        if w is None:
            polozky.append(_cislo_polozka(cisla.pop() if cisla else random.randint(0, 100), smer))
        elif smer == "cz2en":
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


# ============================================================
# 4) Předložky (in / on / under / next to, by) a překlad vět s There is / There are
#    Věty se skládají z míst (kde něco je) a věcí (co tam je). U každého místa je
#    u každé předložky seznam věcí, které tam dávají smysl (ať nevznikají nesmysly
#    typu "postel v koupelně na stole").
# ============================================================

# Anglické předložky; "next" = next to / by (obojí se uznává).
PREDLOZKY_EN = {"in": ["in"], "on": ["on"], "under": ["under"], "next": ["next to", "by"]}

# Věci: anglicky (jednotné číslo) -> (česky 1. p. j. č., česky 1. p. mn. č., rod, anglicky mn. č.)
VECI = {
    "apple": ("jablko", "jablka", "n", "apples"),
    "banana": ("banán", "banány", "m", "bananas"),
    "orange": ("pomeranč", "pomeranče", "m", "oranges"),
    "pear": ("hruška", "hrušky", "f", "pears"),
    "strawberry": ("jahoda", "jahody", "f", "strawberries"),
    "lemon": ("citron", "citrony", "m", "lemons"),
    "carrot": ("mrkev", "mrkve", "f", "carrots"),
    "tomato": ("rajče", "rajčata", "n", "tomatoes"),
    "cucumber": ("okurka", "okurky", "f", "cucumbers"),
    "onion": ("cibule", "cibule", "f", "onions"),
    "watermelon": ("meloun", "melouny", "m", "watermelons"),
    "lamp": ("lampa", "lampy", "f", "lamps"),
    "flower": ("kytka", "kytky", "f", "flowers"),
    "book": ("kniha", "knihy", "f", "books"),
    "box": ("krabice", "krabice", "f", "boxes"),
    "bag": ("taška", "tašky", "f", "bags"),
    "ball": ("míč", "míče", "m", "balls"),
    "pillow": ("polštář", "polštáře", "m", "pillows"),
    "blanket": ("deka", "deky", "f", "blankets"),
    "cat": ("kočka", "kočky", "f", "cats"),
    "dog": ("pes", "psi", "m", "dogs"),
    "chair": ("židle", "židle", "f", "chairs"),
    "table": ("stůl", "stoly", "m", "tables"),
    "bed": ("postel", "postele", "f", "beds"),
    "car": ("auto", "auta", "n", "cars"),
    "bike": ("kolo", "kola", "n", "bikes"),
    "tree": ("strom", "stromy", "m", "trees"),
}

_JIDLO = ["apple", "banana", "orange", "pear", "strawberry", "lemon", "carrot", "tomato",
          "cucumber", "onion", "watermelon"]
_ZVIRATA = ["cat", "dog"]

# Místa: en = přijatelné anglické názvy, kde = {předložka: (česká fráze, věci, které tam smí být)}
MISTA = [
    {"en": ["kitchen"], "kde": {"in": ("v kuchyni", _JIDLO + _ZVIRATA + [
        "lamp", "flower", "book", "box", "bag", "ball", "chair", "table"])}},
    {"en": ["living room"], "kde": {"in": ("v obýváku", _ZVIRATA + [
        "lamp", "flower", "book", "box", "ball", "chair", "table", "pillow", "blanket", "bag"])}},
    {"en": ["bedroom"], "kde": {"in": ("v ložnici", _ZVIRATA + [
        "bed", "lamp", "pillow", "blanket", "book", "box", "bag", "chair", "table", "flower"])}},
    {"en": ["bathroom"], "kde": {"in": ("v koupelně", ["lamp", "flower", "box", "bag", "ball", "cat"])}},
    {"en": ["garage"], "kde": {"in": ("v garáži", ["car", "bike", "box", "bag", "ball", "dog", "cat"])}},
    {"en": ["garden"], "kde": {"in": ("v zahradě", [
        "tree", "flower", "bike", "ball", "chair", "table", "dog", "cat"])}},
    {"en": ["room"], "kde": {"in": ("v pokoji", _ZVIRATA + [
        "chair", "table", "bed", "lamp", "flower", "book", "box", "bag", "ball", "pillow", "blanket"])}},
    {"en": ["attic"], "kde": {"in": ("na půdě", ["box", "bag", "book", "lamp", "chair", "table"])}},
    {"en": ["bag"], "kde": {"in": ("v tašce", ["book", "ball", "apple", "banana", "orange", "pear", "lemon"])}},
    {"en": ["box"], "kde": {"in": ("v krabici", [
        "ball", "book", "cat", "apple", "pear", "pillow", "blanket"])}},
    {"en": ["wardrobe"], "kde": {
        "in": ("ve skříni", ["bag", "box", "pillow", "blanket", "ball"]),
        "next": ("vedle skříně", ["chair", "table", "bed", "lamp", "bag"])}},
    {"en": ["car"], "kde": {
        "in": ("v autě", ["bag", "box", "ball", "dog", "cat", "pillow"]),
        "next": ("vedle auta", ["bike", "dog", "tree", "box", "cat"])}},
    {"en": ["pool"], "kde": {
        "in": ("v bazénu", ["ball", "dog"]),
        "next": ("vedle bazénu", ["chair", "table", "flower", "dog", "cat", "tree", "ball"])}},
    {"en": ["table"], "kde": {
        "on": ("na stole", _JIDLO + ["lamp", "flower", "book", "box", "bag", "ball", "cat"]),
        "under": ("pod stolem", ["bag", "box", "ball", "cat", "dog", "chair"]),
        "next": ("vedle stolu", ["chair", "lamp", "flower", "bag", "dog", "cat"])}},
    {"en": ["sofa", "couch"], "kde": {
        "on": ("na gauči", ["pillow", "blanket", "book", "bag", "cat", "dog"]),
        "under": ("pod gaučem", ["ball", "box", "bag", "cat"]),
        "next": ("vedle gauče", ["lamp", "table", "chair", "flower", "bag", "dog"])}},
    {"en": ["bed"], "kde": {
        "on": ("na posteli", ["pillow", "blanket", "book", "bag", "cat", "dog"]),
        "under": ("pod postelí", ["box", "bag", "ball", "cat", "dog", "book"]),
        "next": ("vedle postele", ["lamp", "table", "chair", "bag", "dog", "cat", "box"])}},
    {"en": ["chair"], "kde": {
        "on": ("na židli", ["bag", "pillow", "blanket", "cat", "book"]),
        "under": ("pod židlí", ["bag", "ball", "cat", "box", "dog"]),
        "next": ("vedle židle", ["table", "lamp", "bag", "dog", "flower", "cat"])}},
    {"en": ["shelf"], "kde": {
        "on": ("na poličce", ["book", "flower", "lamp", "box", "ball", "apple", "banana", "orange", "pear"]),
        "under": ("pod poličkou", ["box", "bag", "ball", "cat", "dog"]),
        "next": ("vedle poličky", ["chair", "table", "lamp", "flower", "bag", "box", "dog"])}},
    {"en": ["window"], "kde": {
        "on": ("na okně", ["flower", "cat", "lamp"]),
        "under": ("pod oknem", ["table", "chair", "bed", "flower"]),
        "next": ("vedle okna", ["chair", "table", "bed", "lamp", "flower"])}},
    {"en": ["door"], "kde": {
        "next": ("vedle dveří", ["chair", "table", "lamp", "flower", "bag", "dog", "cat", "bike"])}},
    {"en": ["tree"], "kde": {
        "on": ("na stromě", ["cat"]),
        "under": ("pod stromem", ["chair", "table", "dog", "cat", "ball", "bike", "flower"]),
        "next": ("vedle stromu", ["chair", "table", "dog", "cat", "bike", "flower"])}},
    {"en": ["bookcase"], "kde": {
        "next": ("vedle knihovny", ["chair", "table", "lamp", "flower", "bag", "dog", "cat"])}},
]

# Číslovky pro "jsou": počet -> (anglicky, česky pro rod m, česky pro rod ž/s)
_CISLOVKY = {2: ("two", "dva", "dvě"), 3: ("three", "tři", "tři"), 4: ("four", "čtyři", "čtyři")}


def _znama_slova() -> set:
    """Všechna anglická slova ze slovníčků (malými písmeny) — ke slovům mimo ně se přidá nápověda."""
    return {en.lower() for polozky in SLOVICKA.values() for w in polozky for en in w["en"]}


def _napoveda(*slova: str) -> str:
    """Nápověda v závorce pro slova, která ve slovníčcích ještě nejsou, např. ' (box)'."""
    znama = _znama_slova()
    chybi = [s for s in slova if s not in znama]
    return f" ({', '.join(chybi)})" if chybi else ""


def _norm_veta(s: str) -> str:
    """Zjednoduší větu pro porovnání: malá písmena, bez interpunkce, jedna mezera."""
    s = (s or "").lower().replace("’", "'")
    s = re.sub(r"[.,!?;:]", " ", s)
    return " ".join(s.split())


def _bez_clenu(s: str) -> str:
    """Odstraní členy (the / a / an) z už zjednodušené věty."""
    return " ".join(w for w in s.split() if w not in ("the", "a", "an"))


def preklad_vysledek(moje: str, spravne_list: list) -> str:
    """Vyhodnotí odpověď: 'ok' (přesně), 'bez_clenu' (jen se liší členem) nebo 'spatne'.

    Chybějící nebo prohozený člen (the / a / an) se nepočítá jako chyba, ale vrací
    'bez_clenu', aby na to aplikace mohla upozornit.
    """
    m = _norm_veta(moje)
    if not m:
        return "spatne"
    if m in spravne_list:
        return "ok"
    if _bez_clenu(m) in {_bez_clenu(s) for s in spravne_list}:
        return "bez_clenu"
    return "spatne"


def preklad_ok(moje: str, spravne_list: list) -> bool:
    """Je odpověď uznaná? (na velikost písmen, čárky ani členy nezáleží)"""
    return preklad_vysledek(moje, spravne_list) != "spatne"


def _clen(slovo: str) -> str:
    """Neurčitý člen: 'an' před samohláskou, jinak 'a'."""
    return "an" if slovo[0] in "aeiou" else "a"


def _cap(text: str) -> str:
    """První písmeno velké (zbytek beze změny)."""
    return text[:1].upper() + text[1:]


def _vyber_kde() -> tuple:
    """Náhodně vybere (místo, předložka, česká fráze, věc) — vždy smysluplnou kombinaci."""
    misto = random.choice(MISTA)
    prep = random.choice(list(misto["kde"].keys()))
    cz_fraze, veci = misto["kde"][prep]
    vec = random.choice([v for v in veci if v not in misto["en"]])
    return misto, prep, cz_fraze, vec


def _pp_varianty(misto: dict, prep: str) -> list:
    """Všechny uznané anglické předložkové fráze, např. ['on the sofa', 'on the couch']."""
    return [f"{p} the {n}" for p in PREDLOZKY_EN[prep] for n in misto["en"]]


def predlozky_vygeneruj(pocet: int) -> list:
    """Cvičení na předložky: česká fráze (např. 'na gauči') -> anglicky ('on the sofa')."""
    polozky: list = []
    videno: set = set()
    pokusy = 0
    while len(polozky) < pocet and pokusy < pocet * 30:
        pokusy += 1
        misto, prep, cz_fraze, _ = _vyber_kde()
        if cz_fraze in videno and len(videno) < 20:
            continue
        videno.add(cz_fraze)
        varianty = _pp_varianty(misto, prep)
        polozky.append({
            "typ": "preklad",
            "cz": cz_fraze + _napoveda(misto["en"][0]),
            "spravne": [_norm_veta(v) for v in varianty],
            "ukazka": " / ".join(varianty),
        })
    return polozky


def _there_veta(misto: dict, prep: str, cz_fraze: str, vec: str) -> dict:
    """Složí jednu větu s There is / There are (nebo 'The X is ...') česky i anglicky."""
    cz_sg, cz_pl, rod, en_pl = VECI[vec]
    pp = _pp_varianty(misto, prep)
    hint = _napoveda(vec, misto["en"][0])

    if random.random() < 0.2:  # určitá věc: "Stůl je v pokoji." -> The table is in the room.
        mnozne = random.random() < 0.4
        cz = f"{_cap(cz_pl if mnozne else cz_sg)} {'jsou' if mnozne else 'je'} {cz_fraze}."
        podmet = f"the {en_pl if mnozne else vec}"
        sloveso = "are" if mnozne else "is"
        spravne = [f"{podmet} {sloveso} {p}" for p in pp]
        ukazka = f"{_cap(podmet)} {sloveso} {pp[0]}."
        return {"typ": "preklad", "cz": cz + hint, "spravne": [_norm_veta(s) for s in spravne],
                "ukazka": ukazka}

    pocet = random.choice([1, 1, 1, 2, 3, 4])  # jednotné číslo je nejčastější
    if pocet == 1:
        cz_vec, en_vec, be, cz_be = cz_sg, f"{_clen(vec)} {vec}", "is", "je"
        zacatky = ["there is", "there's"]
    else:
        en_cisl, cz_m, cz_fn = _CISLOVKY[pocet]
        cz_vec = f"{cz_m if rod == 'm' else cz_fn} {cz_pl}"
        en_vec, be, cz_be = f"{en_cisl} {en_pl}", "are", "jsou"
        zacatky = ["there are"]
    cz = f"{_cap(cz_fraze)} {cz_be} {cz_vec}."
    spravne: list = []
    for p in pp:
        for t in zacatky:
            spravne.append(f"{t} {en_vec} {p}")   # There is a sofa in the room.
            spravne.append(f"{p} {t} {en_vec}")   # In the room, there is a sofa.
    ukazka = f"There {be} {en_vec} {pp[0]}. / {_cap(pp[0])}, there {be} {en_vec}."
    return {"typ": "preklad", "cz": cz + hint, "spravne": [_norm_veta(s) for s in spravne],
            "ukazka": ukazka}


def there_preklad_vygeneruj(pocet: int) -> list:
    """Překlad vět: česká věta s 'je/jsou' + předložka + slovíčko -> anglicky (There is/are ...)."""
    polozky: list = []
    videno: set = set()
    pokusy = 0
    while len(polozky) < pocet and pokusy < pocet * 30:
        pokusy += 1
        misto, prep, cz_fraze, vec = _vyber_kde()
        veta = _there_veta(misto, prep, cz_fraze, vec)
        if veta["cz"] in videno and len(videno) < 40:
            continue
        videno.add(veta["cz"])
        polozky.append(veta)
    return polozky
