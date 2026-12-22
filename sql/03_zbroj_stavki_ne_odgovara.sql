WITH zbroj_stavki AS (
    SELECT racun_id, SUM(iznos) AS suma
    FROM stavke_racuna
    GROUP BY racun_id
)
SELECT r.id, r.broj_racuna, r.ukupno, z.suma
FROM racuni r
JOIN zbroj_stavki z ON z.racun_id = r.id
WHERE ABS(r.ukupno - z.suma) > 0.01;