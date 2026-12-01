<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=27&duration=3000&pause=800&color=FFB6C1&center=true&vCenter=true&width=800&lines=Matatu+Fare+Prediction;Nairobi+fares%2C+predicted+by+ML;Live+and+deployed" alt="Typing title" />
</p>

<!-- After you record a short screen clip of the live app, save it as assets/demo.gif, then DELETE this comment and the two lines around it to show it:
<p align="center"><img src="assets/demo.gif" width="440" alt="App demo" /></p>
-->

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=white" />
</p>

<p align="center">
  <a href="https://joywalukaya.github.io/Nairobi-matatu-fare-prediction/"><b>🚐 Live app</b></a>
  &nbsp; • &nbsp;
  <a href="https://nairobi-matatu-fare-prediction.onrender.com/docs"><b>API docs</b></a>
</p>

<br />

<p align="center"><b>The question</b></p>

<p align="center">
Anyone who has boarded a matatu in Nairobi knows the fare is never fixed.<br />
It moves with the hour, the traffic, the route and the day.<br />
So can a machine learn to predict it? This project answers that, end to end.
</p>

<hr />

<p align="left"><b>🧩 &nbsp; The data I built first</b></p>

There is no public dataset of matatu fares, so I built one. Rather than inventing numbers, I designed a synthetic dataset calibrated to real Nairobi fares I gathered route by route. The generator encodes how fares actually behave:

- each of 16 routes carries its own realistic base fare and distance
- rush hour adds a premium
- heavy traffic costs more
- random noise mimics the messiness of the real world

<p align="left"><b>📊 &nbsp; What the model learns from</b></p>

- **route** one of 16 Nairobi routes, CBD bound and cross town
- **distance_km** the length of the route
- **hour_of_day** on a 24 hour clock
- **day** the day of the week
- **traffic** light or heavy

It predicts **fare_kes**, the fare in shillings. The answer is a number, so this is a regression problem.

<p align="left"><b>⚙️ &nbsp; How it works</b></p>

Synthetic data to a trained model to a live API to a web app:

1. The dataset is generated and explored in the notebook.
2. A Random Forest is trained and compared against a linear baseline.
3. The model is saved and served by a FastAPI backend on Render.
4. A web page lets anyone pick a trip and get a fare.

<p align="left"><b>🎯 &nbsp; Results</b></p>

The Random Forest reaches an average error of about **7 KES** and an **R-squared of about 0.94** on trips it never saw during training.

<hr />

<p align="left"><b>✅ &nbsp; Where the project stands</b></p>

- [x] Designing and generating the dataset
- [x] Exploratory data analysis
- [x] Preprocessing the features
- [x] Training and comparing models
- [x] Evaluating the model
- [x] Saving, loading and predicting on new trips
- [x] Serving predictions through a deployed API
- [x] A web app anyone can use

<p align="left"><b>🗂️ &nbsp; Project layout</b></p>

```
Nairobi-matatu-fare-prediction/
├── api/            FastAPI backend (main.py)
├── assets/         3D matatu model
├── models/         saved model and column order
├── notebooks/      Colab notebook: data, training, evaluation
├── index.html      the web app
├── README.md
└── requirements.txt
```

<p align="left"><b>▶️ &nbsp; Running it</b></p>

- Open the **Live app** link above to use it in the browser.
- The notebook under `notebooks/` holds the full data and model work.
- The API runs on Render, with an interactive page at the **API docs** link.

<hr />

<p align="left"><b>🙏 &nbsp; Credits</b></p>

3D model: "Isuzu Erga Mio bus" (https://skfb.ly/6WQWp) by own.guest, licensed under Creative Commons Attribution 4.0 (http://creativecommons.org/licenses/by/4.0/).
