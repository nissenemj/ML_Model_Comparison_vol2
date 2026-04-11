# ABSTRACT

**LAB UNIVERSITY OF APPLIED SCIENCES**
Information and Communication Technology

**Author:** Mette Nissen

**ML-based Service Demand Forecasting for Specialized Healthcare**

Bachelor's Thesis 2024 | 45 pages, 3 appendix pages

---

The objective of this thesis was to develop a machine learning model for forecasting specialized healthcare service demand for wellbeing services counties in Finland. The study addressed the question of how specialized healthcare demand can be predicted using machine learning methods with publicly available health and population data.

The research data was obtained from the Finnish Institute for Health and Welfare's Sotkanet database, covering the years 2015–2023. The dataset was restricted to municipality level (398 municipalities), resulting in 3,149 observations with 27 variables including population structure, morbidity, and primary healthcare utilization indicators. The target variable was somatic specialized healthcare inpatient treatment periods per thousand inhabitants (Sotkanet ID 1257).

Nine different models were compared: two baseline models (Mean, Regional Naive), a linear model (Ridge regression), four tree-based models (Random Forest, XGBoost, LightGBM), a SARIMAX time series model, and an LSTM deep learning model. Model performance was evaluated using year-based panel time series cross-validation (5-fold) with RMSE, MAE, and R² metrics.

The most interesting finding was that the simplest model performed best. Ridge regression with a single lag feature (Lag1) achieved R² = 0.50, outperforming more complex models such as LSTM (R² = 0.43) and Random Forest (R² = 0.42). This result highlights Occam's Razor principle: the simplest explanation is often the best. Validation was confirmed with a global shuffle placebo test (R² ≈ 0), demonstrating no data leakage.

Regional forecasts for 2024–2026 indicate significant differences between wellbeing services counties, ranging from -16.5% (Ahvenanmaa) to +29.9% (Itä-Uusimaa).

The study demonstrates that specialized healthcare service utilization can be predicted with reasonable accuracy. Reliable forecasting does not require complex AI systems – quality historical data and a robust statistical baseline model are sufficient.

---

**Keywords:** specialized healthcare, machine learning, Ridge regression, parsimony, wellbeing services counties, service demand
