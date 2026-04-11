# ABSTRACT

**LAB UNIVERSITY OF APPLIED SCIENCES**
Information and Communication Technology

**Author:** Mette Nissen

**ML-based Service Demand Forecasting for Specialized Healthcare**

Bachelor's Thesis 2024 | 45 pages, 6 appendix pages

---

The objective of this thesis was to develop a machine learning model for forecasting specialized healthcare service demand for wellbeing services counties in Finland. The study addressed the question of how specialized healthcare demand can be predicted using machine learning methods with publicly available health and population data.

The research data was obtained from the Finnish Institute for Health and Welfare's Sotkanet database, covering the years 2015–2023. A balanced panel dataset was constructed at the municipality level (396 municipalities × 9 years = 3,564 observations) using 7 explanatory indicators, from which 8 modeling features were derived through feature engineering, including lag, time series, population structure, and mortality features. The target variable was somatic specialized healthcare treatment periods per thousand inhabitants (Sotkanet ID 1257).

Ten different models were compared: two baseline models (Mean, Naive Regional), a linear model (Ridge regression), four tree-based models (Random Forest, XGBoost, LightGBM, WeightedEnsemble), a SARIMAX time series model, Prophet, and an LSTM deep learning model. Model performance was evaluated using year-based panel time series cross-validation (5-fold, test years 2018–2022) with RMSE, MAE, and R² metrics.

The most interesting finding was that the simplest model performed best. Ridge regression with a single lag feature (Lag1) achieved R² = 0.498, outperforming more complex full-feature models such as LSTM (R² = 0.426) and Random Forest (R² = 0.416). This result highlights Occam's Razor principle: the simplest explanation is often the best. Validation was confirmed with a global shuffle placebo test (R² = -0.0015), demonstrating no data leakage. The Friedman test showed a statistically significant difference between models (χ² = 17.73, p = 0.038).

Additionally, four surprising variables were identified that improved predictive accuracy: long-term unemployment, youth outside education, psychiatric outpatient visits, and proportion of families with children. These variables were selected through consensus of LASSO, Boruta, and Mutual Information methods, along with partial correlation analysis controlling for Lag1. Adding these surprising variables improved model performance from R² = 0.498 to R² = 0.510 (+2.4%).

Regional forecasts for 2024–2026 indicate significant differences between wellbeing services counties. Forecasts are indicative, as HVA-level aggregation is based on partial municipality mapping (237/396 municipalities, 60% coverage).

The study demonstrates that specialized healthcare service utilization can be predicted with reasonable accuracy using annual aggregated data (R² = 0.50). Reliable forecasting does not require complex AI systems – quality historical data and a robust statistical baseline model are sufficient.

---

**Keywords:** specialized healthcare, machine learning, Ridge regression, parsimony, wellbeing services counties, service demand, feature selection
