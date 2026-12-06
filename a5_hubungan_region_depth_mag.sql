SELECT
  region,
  depth_category,
  SUM(total_gempa) AS total_kejadian,
  ROUND(SAFE_DIVIDE(SUM(sum_depth), SUM(total_gempa)), 2) AS rata2_depth_km,
  ROUND(SAFE_DIVIDE(SUM(sum_mag), SUM(total_gempa)), 2) AS rata2_mag_tertimbang,
  MAX(max_mag) AS mag_maksimum
FROM `bigdata-earthquake.earthquake_data.earthquake_agg`
WHERE region IS NOT NULL
GROUP BY region, depth_category
ORDER BY total_kejadian DESC
LIMIT 20;