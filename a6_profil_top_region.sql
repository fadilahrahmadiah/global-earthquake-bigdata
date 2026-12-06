WITH top_regions AS (
  SELECT region
  FROM `bigdata-earthquake.earthquake_data.earthquake_agg`
  GROUP BY region
  ORDER BY SUM(total_gempa) DESC
  LIMIT 5
)
SELECT
  a.region,
  a.depth_category,
  SUM(a.total_gempa) AS total_kejadian,
  ROUND(SAFE_DIVIDE(SUM(a.sum_depth), SUM(a.total_gempa)), 2) AS rata2_depth_km,
  ROUND(SAFE_DIVIDE(SUM(a.sum_mag), SUM(a.total_gempa)), 2) AS rata2_mag_tertimbang,
  MAX(a.max_mag) AS mag_maksimum
FROM `bigdata-earthquake.earthquake_data.earthquake_agg` AS a
JOIN top_regions AS tr
  ON a.region = tr.region
GROUP BY a.region, a.depth_category
ORDER BY a.region, total_kejadian DESC;