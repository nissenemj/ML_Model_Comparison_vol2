# ABSTRACT

**LAB UNIVERSITY OF APPLIED SCIENCES**
Information and Communication Technology

**Author:** [Author's name]

**ML-based Service Demand Forecasting for Specialized Healthcare**

Bachelor's Thesis 2024 | 45 pages, 3 appendix pages

---

The objective of this thesis was to develop a machine learning model for forecasting specialized healthcare service demand for wellbeing services counties in Finland. The study addressed the question of how specialized healthcare demand can be predicted using machine learning methods with publicly available health and population data.

The research data was obtained from the Finnish Institute for Health and Welfare's Sotkanet database, covering the years 2015–2023. The dataset contained 3,713 observations from 469 regions with 27 variables, including population structure, morbidity, and primary healthcare utilization indicators. The target variable was somatic specialized healthcare treatment periods per thousand inhabitants.

Ten different models were compared: two baseline models (Mean, Naive), a linear model (Ridge regression), three tree-based models (Random Forest, XGBoost, LightGBM), two time series models (SARIMAX, Prophet), a deep learning model (LSTM), and an ensemble model. Model performance was evaluated using 5-fold TimeSeriesSplit cross-validation with RMSE, MAE, MAPE, and R² metrics.

Ridge regression emerged as the best-performing model, achieving an R² of 0.45 and RMSE of 0.15 in time series cross-validation. The Friedman test confirmed statistical significance of performance differences between models (χ² = 18.6, p = 0.002). The most important predictors were previous years' treatment periods (lag features), dependency ratio, and mortality.

Regional forecasts for 2024–2026 indicate significant differences between wellbeing services counties. Eastern and Northern Finland show the highest growth forecasts (+7–8%), while Southern Finland remains more stable (+3–4%).

The study demonstrates that specialized healthcare service demand can be forecasted with moderate accuracy using a simple, interpretable model. Ridge regression proved to be the most robust option compared to more complex machine learning models, which suffered from overfitting with limited data.

---

**Keywords:** specialized healthcare, machine learning, Ridge regression, wellbeing services counties, service demand, SHAP
