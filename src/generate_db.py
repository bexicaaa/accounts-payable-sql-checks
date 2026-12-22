import os
import random
import sqlite3
from datetime import date, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(ROOT, "data", "racuni.db")
random.seed(42)

SHEMA = """
CREATE TABLE dobavljaci (
    id INTEGER PRIMARY KEY,
    naziv TEXT NOT NULL,
    oib TEXT
);

CREATE TABLE racuni (
    id INTEGER PRIMARY KEY,
    broj_racuna TEXT NOT NULL,
    dobavljac_id INTEGER REFERENCES dobavljaci(id),
    datum TEXT NOT NULL,
    ukupno REAL NOT NULL
);

CREATE TABLE stavke_racuna (
    id INTEGER PRIMARY KEY,
    racun_id INTEGER NOT NULL REFERENCES racuni(id),
    opis TEXT,
    iznos REAL NOT NULL
);
"""

NAZIVI = ["Konzum d.o.o.", "HEP Opskrba", "Telemach", "Uredski Svijet", "Fina", "Metro d.o.o."]
OPISI = ["Uredski materijal", "Električna energija", "Internet", "Gorivo", "Usluge knjigovodstva"]


def generate(path: str = DB_PATH) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path):
        os.remove(path)

    conn = sqlite3.connect(path)
    conn.executescript(SHEMA)
    cur = conn.cursor()

    # Dobavljači; jedan namjerno nema OIB
    dobavljaci = []
    for i, naziv in enumerate(NAZIVI, start=1):
        oib = None if i == 4 else f"{10000000000 + i * 1111:011d}"
        cur.execute("INSERT INTO dobavljaci (id, naziv, oib) VALUES (?, ?, ?)", (i, naziv, oib))
        dobavljaci.append(i)

    # Računi i stavke
    start = date(2026, 1, 1)
    for racun_id in range(1, 41):
        dobavljac_id = random.choice(dobavljaci)
        datum = (start + timedelta(days=random.randint(0, 300))).isoformat()
        broj = f"R-2026-{racun_id:04d}"
        stavke = [round(random.uniform(20, 500), 2) for _ in range(random.randint(1, 4))]
        ukupno = round(sum(stavke), 2)

        cur.execute(
            "INSERT INTO racuni (id, broj_racuna, dobavljac_id, datum, ukupno) VALUES (?, ?, ?, ?, ?)",
            (racun_id, broj, dobavljac_id, datum, ukupno),
        )
        for iznos in stavke:
            cur.execute(
                "INSERT INTO stavke_racuna (racun_id, opis, iznos) VALUES (?, ?, ?)",
                (racun_id, random.choice(OPISI), iznos),
            )

    # Namjerne greške
    cur.execute("INSERT INTO racuni (id, broj_racuna, dobavljac_id, datum, ukupno) VALUES (41, 'R-2026-0007', 2, '2026-05-10', 300.00)")  # duplikat broja
    cur.execute("INSERT INTO racuni (id, broj_racuna, dobavljac_id, datum, ukupno) VALUES (42, 'R-2026-0042', NULL, '2026-06-02', 150.00)")  # bez dobavljača
    cur.execute("UPDATE racuni SET ukupno = ukupno + 75 WHERE id = 5")  # zbroj stavki ne odgovara
    cur.execute("INSERT INTO racuni (id, broj_racuna, dobavljac_id, datum, ukupno) VALUES (43, 'R-2026-0043', 1, '2026-06-03', 80.00)")  # bez stavki

    conn.commit()
    conn.close()


if __name__ == "__main__":
    generate()
    print(f"Baza kreirana: {DB_PATH}")