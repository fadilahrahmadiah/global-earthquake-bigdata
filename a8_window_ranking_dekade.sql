WITH region_decade AS (
  SELECT
    decade,
    region,
    SUM(total_gempa) AS total_kejadian
  FROM `bigdata-earthquake.earthquake_data.earthquake_agg`
  GROUP BY decade, region
)
SELECT
  decade,
  region,
  total_kejadian,
  RANK() OVER (PARTITION BY decade ORDER BY total_kejadian DESC) AS peringkat_di_dekade,
  ROUND(
    SAFE_DIVIDE(
      total_kejadian * 100.0,
      SUM(total_kejadian) OVER (PARTITION BY decade)
    ),
    2
  ) AS pangsa_persen_dekade
FROM region_decade
QUALIFY peringkat_di_dekade <= 3
ORDER BY decade, peringkat_di_dekade;