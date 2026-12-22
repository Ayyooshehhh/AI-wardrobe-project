# WARDROBE AI

Most of us have a closet full of clothes and still struggle to decide what to wear. With WARDROBE AI, we're trying to build something that can help. The goal is to recognize clothing in images, find items that look alike, and suggest outfits from what you already own.

This is a university project built by a team of five students.

**Where we are now:** we've collected the dataset and we're still doing the initial cleaning.

## The data

We're using Alexey Grigorev's **Clothing Dataset (Full)**, available on [GitHub](https://github.com/alexeygrigorev/clothing-dataset) and [Kaggle](https://www.kaggle.com/datasets/agrigorev/clothing-dataset-full) under the CC0 1.0 Universal license. We picked it because its images are already labeled and it covers the four categories we need.

| Category | What's in it | Images |
|---|---|---:|
| Tops | T-shirts, shirts, blouses and similar | 2,296 |
| Bottoms | Pants, shorts and skirts | 1,037 |
| Footwear | Shoes | 371 |
| Outerwear | Jackets, blazers, hoodies and similar | 481 |
| **Total** | | **4,185** |

These numbers come from our first pass at grouping the labels, so they may change once we've checked everything.

## Preparing the data

So far, the plan for the initial preparation has been to drop unlabeled images and children's clothing, keep only what fits our four categories, and map the original labels to those categories. Everything is tracked in a CSV file with each image's filename, ID, original label and new category.

For cleaning, we're working on:

- finding missing or corrupted files
- catching exact duplicates
- double-checking labels and metadata
- sorting the valid images into category folders
- producing some statistics and sample images, so we can see what we're working with

## Roadmap

1. Collect and verify the dataset
2. Clean and validate it
3. Map and label the categories
4. Preprocess and resize the images
5. Extract colors and analyze the data
6. Extract features and train a classifier
7. Build visual similarity search and outfit recommendations

## Tools

Python, OpenCV, Pillow, NumPy, Pandas, Scikit-learn, PyTorch and Streamlit.
