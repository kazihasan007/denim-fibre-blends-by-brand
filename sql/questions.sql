-- Q1. How do the fibre blends of men's and women's jeans compare?
SELECT range,
       COUNT(*)                                         AS jeans,
       ROUND(AVG(cotton), 1)                            AS avg_cotton,
       ROUND(AVG(polyester), 1)                         AS avg_polyester,
       ROUND(AVG(cellulosic), 1)                        AS avg_cellulosic,
       ROUND(AVG(elastane), 1)                          AS avg_elastane,
       COUNT(*) FILTER (WHERE cotton >= 98)             AS nearly_all_cotton,
       COUNT(*) FILTER (WHERE fibre_groups >= 3)        AS three_or_more_fibres
FROM jeans
GROUP BY range
ORDER BY range;

-- Q2. Within each brand, how much more cotton do the men's jeans have?
WITH by_range AS (
    SELECT brand,
           AVG(cotton) FILTER (WHERE range = 'men')   AS men,
           AVG(cotton) FILTER (WHERE range = 'women') AS women
    FROM jeans
    GROUP BY brand
)
SELECT brand, men, women, men - women AS gap,
       RANK() OVER (ORDER BY men - women DESC) AS gap_rank
FROM by_range
ORDER BY gap DESC, brand;

-- Q3. Which jeans have the most mixed blends?
SELECT brand, range, cut, label, fibre_groups, cotton
FROM jeans
WHERE fibre_groups >= 4
ORDER BY cotton, brand;

-- Q4. Do dearer jeans contain more cotton? (price thirds within each range)
WITH priced AS (
    SELECT *, NTILE(3) OVER (PARTITION BY range ORDER BY price_usd, brand, cut) AS price_third
    FROM jeans
)
SELECT range, price_third,
       MIN(price_usd) AS from_usd, MAX(price_usd) AS to_usd,
       ROUND(AVG(cotton), 1) AS avg_cotton
FROM priced
GROUP BY range, price_third
ORDER BY range, price_third;
