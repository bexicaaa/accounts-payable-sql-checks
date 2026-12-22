SELECT r.id, r.broj_racuna
FROM racuni r
WHERE NOT EXISTS (
    SELECT 1 FROM stavke_racuna s WHERE s.racun_id = r.id
);