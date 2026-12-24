# AI Wardrobe - Dataset

## Data sources (CC BY 4.0)

- Clothing Dataset for Second-Hand Fashion, Farrukh Nauman (RISE), with Wargön Innovation AB and Myrorna AB
  https://zenodo.org/records/13788681
  Version used: https://huggingface.co/datasets/fnauman/fashion-second-hand-front-only-rgb
- Amazon Berkeley Objects (shoes), Amazon.com and UC Berkeley
  https://amazon-berkeley-objects.s3.amazonaws.com/index.html
- License: https://creativecommons.org/licenses/by/4.0/

## Selected images: 25,637

| Category | Women | Men |
|---|---|---|
| Tops | 11943 | 2665 |
| Bottoms | 4510 | 1030 |
| Footwear | 1884 | 2018 |
| Outerwear | 1218 | 369 |

## Changes made

Filtered to Men and Women items in four categories and removed exact duplicates.
Shoe gender is inferred from product names and shop categories.

## Files

- `dataset.csv`: list of selected images with category, gender and train/test split. Images are not stored in this repo.
- `verify_counts.py`: script that filters and counts the data.

## Known limitations

- Random samples show a few wrong labels, so more cleaning is needed.
- Many more women's than men's clothes.
- No occasion label (casual / formal).
- Shoe photos look different from clothing photos.
