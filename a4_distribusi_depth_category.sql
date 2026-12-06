WITH total_all AS (
  SELECT SUM(total_gempa) AS grand_total
  FROM `bigdata-earthquake.earthquake_data.earthquake_agg`
)
SELECT
  a.depth_category,
  SUM(a.total_gempa) AS total_kejadian,
  ROUND(SAFE_DIVIDE(SUM(a.total_gempa) * 100.0, t.grand_total), 2) AS persen_kejadian,
  ROUND(SAFE_DIVIDE(SUM(a.sum_depth), SUM(a.total_gempa)), 2) AS rata2_depth_km,
  ROUND(SAFE_DIVIDE(SUM(a.sum_mag), SUM(a.total_gempa)), 2) AS rata2_mag_tertimbang,
  MAX(a.max_mag) AS mag_maksimum
FROM `bigdata-earthquake.earthquake_data.earthquake_agg` AS a
CROSS JOIN total_all AS t
GROUP BY a.depth_category, t.grand_total
ORDER BY total_kejadian DESC;