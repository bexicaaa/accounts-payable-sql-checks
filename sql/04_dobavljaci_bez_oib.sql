SELECT id, naziv
FROM dobavljaci
WHERE oib IS NULL OR TRIM(oib) = '';