# Matatu Fare Prediction

Anyone who has boarded a matatu in Nairobi knows the fare is never quite fixed. It shifts with the hour, the traffic, the route, sometimes the weather and the mood of the conductor. This project asks a straightforward question: can a machine learn to predict it?

## The data problem I had to solve first

There is no public dataset of matatu fares. Nobody has logged thousands of real trips into a clean table, so before any machine learning could happen I had to build the dataset myself.

Rather than inventing numbers, I designed a synthetic dataset calibrated to real Nairobi fares I gathered route by route. The generator encodes the actual logic of how fares work:

- each route carries its own realistic base fare and distance
- rush hour adds a premium
- heavy traffic costs more
- a layer of random noise mimics the messiness of the real world

The result is data that is not real, but is honest, consistent and realistic enough for a model to learn a genuine pattern from.

## What the model learns from

Each trip is described by these features:

- **route** one of 16 Nairobi routes, both CBD-bound and cross-town
- **distance_km** the length of the route
- **hour_of_day** when the trip happens, on a 24-hour clock
- **day** the day of the week
- **traffic** light or heavy

The target it predicts is **fare_kes**, the fare in Kenyan shillings. Because the answer is a number, this is a regression problem.

## Where the project stands

- [x] Designing and generating the dataset
- [x] Exploratory data analysis
- [ ] Preprocessing the features
- [ ] Training the model
- [ ] Evaluating the model
- [ ] Saving, loading and predicting on new trips
- [ ] Serving predictions through an API

## Tools

- Python
- pandas and NumPy for the data
- Matplotlib for the charts
- scikit-learn for the model (coming)
- FastAPI for serving predictions (coming)

## Project layout

```
matatu-fare-prediction/
├── data/           raw and processed datasets
├── notebooks/      Colab exploration and model building
├── src/            reusable Python modules
├── models/         saved trained models
├── api/            FastAPI backend
├── README.md
├── requirements.txt
└── .gitignore
```

## Running it

The current work lives in the notebook under `notebooks/`. Open it in Google Colab or Jupyter and run the cells top to bottom. The dataset is generated in-notebook, so there is nothing to download.

## About

Built by TJAY as part of a self-directed machine learning portfolio, learning each concept by building something real rather than following a tutorial.
