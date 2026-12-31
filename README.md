# AI Wardrobe

AI Wardrobe recognises clothes from photos, finds similar garments and plans seven days of outfits from the clothes the user already owns.

**Status:** Phase 1 (requirements and design), Phase 2 (dataset) and the classifier are ready. The similarity search, outfit planner and app come next.

## Team

| Member | Role |
| --- | --- |
| Ebaa Nsairat | Dataset and documentation |
| Malak Salem | Image classification |
| Aya Judeh | Visual similarity |
| TODO: name | Outfit recommendation |
| TODO: name | User interface |
| TODO: name | Storage and integration |

## Repository contents

| Path | Contents |
| --- | --- |
| `docs/` | Phase 1 document: requirements, user stories, wireframes and AI pipeline |
| `Pattern_Recognition.ipynb` | Dataset notebook: loading, selection, cropping, label corrections and test set |
| `classifier.ipynb` | Classification notebook with the evaluation |
| `classifier.py` | Function that predicts the category of one photo |
| `classifier_results.csv`, `confusion_matrix.png`, `misclassified.png` | Classification results |
| `data/wardrobe.csv` | Labels of the 155 wardrobe garments |
| `data/test_labels.csv` | Correct answers for the 232 test photos |
| `data/images/` | Cropped photos of the 155 wardrobe garments |

The original photos and the test photos stay in the team's shared Google Drive folder `AI_Wardrobe`.

## Dataset

The photos come from the Fashion Product Images dataset. We join two copies of it by `id`:

- [ashraq/fashion-product-images-small](https://huggingface.co/datasets/ashraq/fashion-product-images-small) for the labels
- [ceyda/fashion-products-small](https://huggingface.co/datasets/ceyda/fashion-products-small) for the larger photos

The original dataset is on [Kaggle](https://www.kaggle.com/datasets/paramaggarwal/fashion-product-images-small).

**License:** MIT, as shown on the Kaggle page (checked on 29 December 2026). The license is given by the person who uploaded the dataset, and brand names and logos in the photos belong to their owners. We use the photos only for this university project.

### Wardrobe: 155 garments

| Category | Casual | Formal | Sports | Total |
| --- | --- | --- | --- | --- |
| Tops | 24 | 10 | 9 | 43 |
| Bottoms | 24 | 10 | 10 | 44 |
| Outerwear | 8 | 4 | 11 | 23 |
| Footwear | 25 | 6 | 14 | 45 |
| **Total** | **81** | **30** | **44** | **155** |

| Category | All seasons | Summer | Winter |
| --- | --- | --- | --- |
| Tops | 18 | 20 | 5 |
| Bottoms | 32 | 12 | 0 |
| Outerwear | 11 | 0 | 12 |
| Footwear | 36 | 6 | 3 |

### Test set: 232 photos

None of these photos is in the wardrobe. They are used only to evaluate the classifier.

| Tops | Bottoms | Outerwear | Footwear |
| --- | --- | --- | --- |
| 58 | 60 | 54 | 60 |

Use the `category` column to measure accuracy. The `item_type` column is less reliable, because the dataset sometimes labels the same kind of shoe as heels, flats or sandals.

### Data dictionary: `wardrobe.csv`

| Column | Meaning | Values or example |
| --- | --- | --- |
| `id` | Unique garment ID, taken from the dataset | 2292 |
| `image_path` | Path of the photo inside `data/` or `AI_Wardrobe` | `images/tops/2292.jpg` |
| `category` | Main category | tops, bottoms, outerwear, footwear |
| `item_type` | Detailed type | Tshirts, Jeans, Heels |
| `color` | Main color | Black, Navy Blue |
| `season` | When the garment is worn | Summer, Winter, All |
| `usage` | Occasion | Casual, Formal, Sports |
| `available` | Whether the garment can be used in a plan | True, False |
| `dataset_season` | Original season label, kept for reference | Fall |

`test_labels.csv` has `id`, `image_path`, `category`, `item_type`, `color` and `gender`.

### Preprocessing

1. Join the two copies by `id` and keep four categories.
2. Choose the wardrobe garments by eye, for a mix of types, colors and occasions.
3. Crop the clothes photos to the garment with a pretrained segmentation model, [mattmdjaga/segformer_b2_clothes](https://huggingface.co/mattmdjaga/segformer_b2_clothes). A few photos are cropped by hand. Shoe photos are not changed.
4. Compare every label with its photo and correct the wrong ones.
5. Set the season with simple rules by garment type, plus exceptions decided from the photos.

### Data quality

- **Checks passed:** no duplicate IDs, no missing values and no missing photos.
- **Label corrections:** we corrected 40 dataset labels in the wardrobe: 19 colors, 13 item types and 8 occasions.
- **Season:** the original season labels were not reliable. For example, some winter jackets were labelled Summer, so we replaced them all.
- **Test set:** we checked 240 photos by eye and removed 8 with a wrong or unclear category.

### Known limits

- These are shop photos with clean backgrounds. Accuracy may be lower on photos taken at home.
- Some cropped photos still show hands, hair or part of another garment.
- Formal outerwear has only 4 garments, and no bottoms are marked Winter.
- Items with several colors have only one main color label.

## How to rebuild the dataset

1. Open `Pattern_Recognition.ipynb` with Google Colab.
2. Run the cells from top to bottom and allow access to Google Drive.
3. The photos and tables are saved in `MyDrive/AI_Wardrobe`.

The notebook installs `datasets`. The other libraries it uses (`transformers`, `torch`, `pandas`, `scipy`, `Pillow` and `matplotlib`) are already in Colab.

## Models

| Task | Model | Why |
| --- | --- | --- |
| Garment cropping | [SegFormer clothes](https://huggingface.co/mattmdjaga/segformer_b2_clothes) | Finds the garment in photos that show a person |
| Classification | [FashionCLIP](https://huggingface.co/patrickjohncyh/fashion-clip) | Made for fashion photos and needs no training |

## Run the app

TODO: add after the app is built.

## Evaluation results

| Part | Measure | Result |
| --- | --- | --- |
| Classification | Accuracy on 232 test photos | 95.7% (222 correct) |
| Similarity | Precision@5 | TODO |
| Outfits | Valid plans and comparison with the baseline | TODO |

### Classification details

| Category | Precision | Recall |
| --- | --- | --- |
| Tops | 0.931 | 0.931 |
| Bottoms | 0.968 | 1.000 |
| Outerwear | 0.923 | 0.889 |
| Footwear | 1.000 | 1.000 |

All 10 errors involve outerwear, for example hoodies predicted as jackets. The model can be wrong with high confidence, so the user can always correct the category.

![Confusion matrix](confusion_matrix.png)

## Screenshots

TODO: add after the app is built.
