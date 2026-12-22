SELECT broj_racuna, COUNT(*) AS broj_pojavljivanja
FROM racuni
GROUP BY broj_racuna
HAVING COUNT(*) > 1