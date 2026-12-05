CREATE OR REPLACE TABLE `bigdata-earthquake.earthquake_data.earthquake_agg` AS
SELECT
  decade,
  region,
  depth_category,
  mag_category,
  COUNT(*) AS total_gempa,
  SUM(mag) AS sum_mag,
  ROUND(SAFE_DIVIDE(SUM(mag), COUNT(*)), 2) AS avg_mag,
  MAX(mag) AS max_mag,
  MIN(mag) AS min_mag,
  SUM(depth) AS sum_depth,
  ROUND(SAFE_DIVIDE(SUM(depth), COUNT(*)), 2) AS avg_depth,
  SUM(tsunami) AS total_tsunami
FROM
  `bigdata-earthquake.earthquake_data.earthquake_analytics`
GROUP BY
  decade,
  region,
  depth_category,
  mag_category;