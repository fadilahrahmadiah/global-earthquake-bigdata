WITH total_all AS (
  SELECT SUM(total_gempa) AS grand_total
  FROM `bigdata-earthquake.earthquake_data.earthquake_agg`
)
SELECT
  a.mag_category,
  SUM(a.total_gempa) AS jumlah_kejadian,
  ROUND(SAFE_DIVIDE(SUM(a.total_gempa) * 100.0, t.grand_total), 2) AS persen_kejadian,
  MAX(a.max_mag) AS mag_maksimum
FROM `bigdata-earthquake.earthquake_data.earthquake_agg` AS a
CROSS JOIN total_all AS t
GROUP BY a.mag_category, t.grand_total
ORDER BY jumlah_kejadian DESC;