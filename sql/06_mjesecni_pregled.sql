SELECT
    substr(datum, 1, 7) AS mjesec,
    SUM(ukupno) AS ukupno_mjesec,
    SUM(SUM(ukupno)) OVER (ORDER BY substr(datum, 1, 7)) AS kumulativno
FROM racuni
GROUP BY mjesec
ORDER BY mjesec;