-- Računi koji ne pokazuju ni na jednog dobavljača.
-- LEFT JOIN je važan: INNER JOIN bi ove račune izbacio iz rezultata.
SELECT r.id, r.broj_racuna, r.ukupno
FROM racuni r
LEFT JOIN dobavljaci d ON d.id = r.dobavljac_id
WHERE d.id IS NULL;
