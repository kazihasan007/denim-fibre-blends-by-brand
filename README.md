# What are jeans made of? Fibre blends across 20 brands

Reads the fibre labels of 80 pairs of jeans from 20 brands, including H&M, Levi's, Gap, Uniqlo and Calvin Klein, and compares the fabrics used for men and women.

## Main findings

- **Women's jeans contain less cotton.** Within the same brand, men's jeans average 12.5 percentage points more cotton (95% interval 5.3 to 19.7). This holds in 16 of the 20 brands.
- **Women's jeans mix more fibres.** 33 of 40 women's pairs contain three or more types of fibre, against 14 of 40 men's.
- **Few women's jeans are nearly all cotton.** 7 of 40 women's pairs are at least 98% cotton, against 26 of 40 men's.
- **Price is no guide.** There is no evidence here that dearer jeans contain more cotton.

![Cotton share by brand, men's and women's](figures/cotton_gap_by_brand.png)

![Average fibre mix](figures/fibre_mix.png)

## Why it matters

Fabrics that mix several fibres are harder to recycle into new fibre than fabrics made almost entirely of one. For a brand's sourcing or sustainability team, these labels are a quick first check on which products may be difficult to recycle.

## How it was done

1. **Read the labels.** Free text such as `78% cotton, 20% poly, 2% spandex` becomes numbers. Different names for one fibre are joined (spandex and elastane), and misspellings are fixed. A label that cannot be read stops the run.
2. **Ask questions in SQL.** Four queries in DuckDB, using CTEs and window functions.
3. **Test the gap fairly.** The four pairs from one brand are not independent, so the test compares each brand with itself (Wilcoxon signed-rank test, p = 0.003, and a bootstrap interval).
4. **Check the choices.** The "nearly all cotton" count is repeated at four cut-offs.

## Limits

- 80 pairs, one waist size, US stores, summer 2018. Ranges have changed since.
- There are only two pairs per brand and range, so **do not use this to rank single brands**.
- Labels show fibre content only, not dyes, trims or coatings.
- One label in the source adds up to 99%. It is kept as printed.

## Files

| File | Contents |
| --- | --- |
| `denim_fibre_blends.ipynb` | Full analysis with outputs |
| `fibres.py` | Reads the fibre labels |
| `sql/questions.sql` | The four SQL queries |
| `tests/` | Checks on the label reader and the data |
| `data/` | Source data and its licence |

## Run it

```bash
pip install -r requirements.txt
pytest
jupyter notebook denim_fibre_blends.ipynb
```

## Data source

Jan Diehm and Amber Thomas, [Women's Pockets are Inferior](https://pudding.cool/2018/08/pockets/), The Pudding, 2018. [Original files](https://github.com/the-pudding/data/tree/master/pockets), MIT licence. They collected the data to compare pocket sizes; the fibre analysis here is separate work. This project is not connected to any of the brands.

## Author

**Kazi Md Hasanul Hoque**, MSc Textile Science & Engineering · [GitHub profile](https://github.com/kazihasan007)
