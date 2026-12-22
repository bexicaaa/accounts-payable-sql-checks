import glob
import os
import sqlite3

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(ROOT, "data", "racuni.db")
SQL_DIR = os.path.join(ROOT, "sql")
IZLAZ = os.path.join(ROOT, "output", "sql_provjere.xlsx")


def run_checks() -> None:
    os.makedirs(os.path.dirname(IZLAZ), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    datoteke = sorted(glob.glob(os.path.join(SQL_DIR, "*.sql")))

    with pd.ExcelWriter(IZLAZ, engine="openpyxl") as writer:
        for put in datoteke:
            naziv = os.path.splitext(os.path.basename(put))[0][:31]
            with open(put, encoding="utf-8") as f:
                upit = f.read()
            df = pd.read_sql_query(upit, conn)
            df.to_excel(writer, sheet_name=naziv, index=False)
            print(f"{naziv}: {len(df)} redaka")

    conn.close()
    print(f"Izvješće spremljeno: {IZLAZ}")


if __name__ == "__main__":
    run_checks()