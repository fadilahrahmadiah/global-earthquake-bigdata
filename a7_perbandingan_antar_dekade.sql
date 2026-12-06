WITH per_decade AS (
  SELECT
    decade,
    SUM(total_gempa) AS total_kejadian,
    SUM(
      CASE
        WHEN mag_category IN ('Major (6-7)', 'Great (7-8)', 'Massive (8+)')
        THEN total_gempa
        ELSE 0
      END
    ) AS kejadian_major_plus
  FROM `bigdata-earthquake.earthquake_data.earthquake_agg`
  GROUP BY decade
)
SELECT
  decade,
  total_kejadian,
  LAG(total_kejadian) OVER (ORDER BY decade) AS kejadian_dekade_sebelumnya,
  total_kejadian - LAG(total_kejadian) OVER (ORDER BY decade) AS selisih_kejadian,
  ROUND(
    SAFE_DIVIDE(
      (total_kejadian - LAG(total_kejadian) OVER (ORDER BY decade)) * 100.0,
      LAG(total_kejadian) OVER (ORDER BY decade)
    ),
    2
  ) AS persen_pertumbuhan,
  kejadian_major_plus
FROM per_decade
ORDER BY decade;