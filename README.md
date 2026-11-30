<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=28&duration=3000&pause=800&color=FFB6C1&center=true&vCenter=true&width=700&lines=Nairobi+Matatu+Fare+Prediction;Teaching+a+machine+to+price+a+Nairobi+trip;Built+from+scratch%2C+data+and+all" alt="Typing title" />
</p>

<p align="center">
  <img src="https://media.giphy.com/media/qgQUggAC3Pfv687qPC/giphy.gif" height="180" alt="data animation" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
  <img src="https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=plotly&logoColor=white" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
</p>

<br />

<p align="center"><b>🚐 &nbsp; The question</b></p>

<p align="center">
Anyone who has boarded a matatu in Nairobi knows the fare is never fixed.<br />
It moves with the hour, the traffic, the route and the day.<br />
So can a machine learn to predict it? That is what this project sets out to answer.
</p>

<hr />

<p align="left"><b>🧩 &nbsp; The data I had to build first</b></p>

There is no public dataset of matatu fares, so before any machine learning I built one myself. Rather than inventing numbers, I designed a synthetic dataset calibrated to real Nairobi fares I gathered route by route. The generator encodes how fares actually behave:

- every route carries its own realistic base fare and distance
- rush hour adds a premium
- heavy traffic costs more
- a layer of random noise mimics the messiness of the real world

The data is not real, but it is honest, consistent and realistic enough for a model to learn a true pattern from.

<p align="left"><b>📊 &nbsp; What the model learns from</b></p>

- **route** one of 16 Nairobi routes, CBD bound and cross town
- **distance_km** the length of the route
- **hour_of_day** when the trip happens, on a 24 hour clock
- **day** the day of the week
- **traffic** light or heavy

It predicts **fare_kes**, the fare in shillings. Because the answer is a number, this is a regression problem.

<hr />

<p align="left"><b>🚦 &nbsp; Where the project stands</b></p>

- [x] Designing and generating the dataset
- [x] Exploratory data analysis
- [x] Preprocessing the features
- [x] Training the model
- [x] Evaluating the model
- [ ] Saving, loading and predicting on new trips
- [ ] Serving predictions through an API

<p align="left"><b>🗂️ &nbsp; Project layout</b></p>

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

<p align="left"><b>▶️ &nbsp; Running it</b></p>

The current work lives in the notebook under `notebooks/`. Open it in Google Colab or Jupyter and run the cells top to bottom. The dataset is generated inside the notebook, so there is nothing to download.

<hr />

<p align="center"><i>Part of a self-directed machine learning portfolio, learning by building something real.</i></p>
