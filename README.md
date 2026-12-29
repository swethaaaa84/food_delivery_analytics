# Food Delivery Time Analytics

Analyses what affects food delivery time and predicts it from order, rider and road conditions.
**Live app:**
https://fooddeliveryanalytics-awuapm4cun3omztyi5pxkk.streamlit.app/
## Data
`Zomato Dataset.csv`: 45,584 orders, 20 columns. The data file is not included.

## What the notebook does
- Cleans impossible ages, ratings and coordinates
- Creates a straight-line distance feature
- Compares traffic, weather, festivals, multiple deliveries and distance
- Compares Decision Tree, Random Forest and Gradient Boosting

## Findings
- Average delivery time was about 31 min in jams and 21 min in low traffic.
- Festival orders averaged about 46 min, against 26 min on other days.
- Random Forest performed best (MAE about 3.2 min, R2 about 0.81).

## How to run
Put `Zomato Dataset.csv` beside the notebook, then:
```
pip install -r requirements.txt jupyter
jupyter notebook food_delivery_analytics.ipynb
```

## Limitations
- Findings show associations, not causes.
- Distance is straight-line, not road distance.
- Models were tested on one random split, with default or lightly set parameters.
- Delivery partner rating may not be known reliably at prediction time.
