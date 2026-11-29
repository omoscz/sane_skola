# rozvrh.py — rozvrhy hodin a kroužky (Nela, Sára) + střídání kroužku 3D tisku po 14 dnech
import datetime

# ============================================================
# Konstanty
# ============================================================
DNY = ["Pondělí", "Úterý", "Středa", "Čtvrtek", "Pátek"]

HODINY = ["1 · 7:55–8:40", "2 · 8:50–9:35", "3 · 10:00–10:45", "4 · 10:55–11:40", "5 · 11:50–12:35"]

# Pondělí (datum) týdne, ve kterém 3D tisk NENÍ. Další týdny se střídají: je / není / je ...
TISK_3D_NENI_TYDEN = datetime.date(2026, 11, 30)
TISK_3D_NAZEV = "Kroužek 3D tisku"

# Každá hodina je seznam řádků v buňce: [předmět, učitel] (u dělených skupin víc dvojic).
# Prázdný seznam = volno.
ROZVRHY = {
    "Nela": {
        "trida": "1. B (Bc. Lenka Zvárová)",
        "hodiny": {
            "Pondělí": [["Čj", "Zv"], ["M", "Zv"], ["Čj", "Zv"], ["Prv", "Zv"], ["Hv", "Ja"]],
            "Úterý": [["Čj", "Zv"], ["M", "Zv"], ["Čj", "Zv"], ["Vv", "Zv"], []],
            "Středa": [["Čj", "Zv"], ["Pč", "Zv"], ["Prv", "Zv"], ["Tv (Tv 2)", "Zv"], []],
            "Čtvrtek": [["Čj", "Zv"], ["M", "Zv"], ["Aj", "Ne"], ["Čj", "Zv"], []],
            "Pátek": [["Čj", "Zv"], ["Tv (Tv 2)", "Zv"], ["Čj", "Zv"], ["M", "Zv"], []],
        },
        "krouzky": [
            ("Úterý", "15:10–15:55", "Tanec"),
        ],
    },
    "Sára": {
        "trida": "4. A (Mgr. Xenie Obšilová)",
        "hodiny": {
            "Pondělí": [["Čj", "Ob"], ["Tv (Tv 1)", "Ob"], ["M", "Ob"], ["Čj", "Ob"],
                        ["Aj1 (JaDM)", "KuR", "Aj2", "Chu"]],
            "Úterý": [["Aj1 (JaDM)", "KuR", "Aj2", "Chu"], ["Pč1", "Ob", "Inf1 (Ind)", "Jur"],
                      ["Pč2", "Ob", "Inf2 (Ind)", "Jur"], ["Čj", "Ob"], ["Vl", "Ob"]],
            "Středa": [["Čj", "Ob"], ["M", "Ob"], ["Čj", "Ob"], ["Tv (Tv 1)", "Ob"], ["Přv", "Ob"]],
            "Čtvrtek": [["Čj", "Ob"], ["M", "Ob"], ["Vl", "Ob"], ["Vv", "Ob"], ["Vv", "Ob"]],
            "Pátek": [["Čj", "Ob"], ["M", "Ob"], ["Aj1 (JaDM)", "KuR", "Aj2", "Chu"],
                      ["Hv", "Le"], ["Čj", "Ob"]],
        },
        "krouzky": [
            ("Pondělí", "13:20–14:55", "Tanec"),
            ("Pondělí", "17:30–19:00", "Atletika"),
            ("Úterý", "14:05–15:50", TISK_3D_NAZEV),
            ("Čtvrtek", "13:20–14:05", "Tanec"),
            ("Čtvrtek", "17:00–18:30", "Atletika"),
        ],
    },
}


# ============================================================
# Funkce
# ============================================================
def pondeli_tydne(den: datetime.date) -> datetime.date:
    """Vrátí pondělí týdne, který se má zobrazit.

    O víkendu (so, ne) vrací pondělí následujícího týdne — děti řeší, co je čeká.
    """
    if den.weekday() >= 5:
        den = den + datetime.timedelta(days=7 - den.weekday())
    return den - datetime.timedelta(days=den.weekday())


def je_tisk_3d(pondeli: datetime.date) -> bool:
    """True, pokud se v týdnu začínajícím daným pondělím koná kroužek 3D tisku."""
    rozdil_tydnu = (pondeli - TISK_3D_NENI_TYDEN).days // 7
    return rozdil_tydnu % 2 != 0


def popis_tydne(pondeli: datetime.date) -> str:
    """Rozsah týdne pro zobrazení, např. '30. 11. – 4. 12.'."""
    patek = pondeli + datetime.timedelta(days=4)
    return f"{pondeli.day}. {pondeli.month}. – {patek.day}. {patek.month}."
