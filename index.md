---
layout: default
---

[LinkedIn](https://www.linkedin.com/in/raju-saravanan) · [GitHub](https://github.com/Sarlike) · [Email](mailto:saravananraju678@gmail.com)

**Resume:** [Data Analyst](assets/resume/Saravanan_Raju_Data_Analyst.pdf) · [ML / AI Engineer](assets/resume/Saravanan_Raju_ML_AI_Engineer.pdf)

## About

I work with data and computer vision. At the Center for Advanced Public Safety I built pipelines that pulled 5M+ records from public APIs. Now, as a research assistant at The University of Alabama, I train deep-learning models on satellite imagery.

I'm looking for **Data Analyst**, **Data Engineer**, and **ML / AI Engineer** roles.

---

## Projects

### Same Problem, Different Wait: NYC 311 Service Equity
**Data analysis** · [Live dashboard](https://nyc-311-equity.streamlit.app/) · [Code](https://github.com/Sarlike/nyc-311-service-equity)

Does New York fix the same problem just as fast in every neighborhood? I analyzed 7.4 million 311 service requests to find out.

- Built a pipeline from the NYC Open Data API into a dbt + DuckDB warehouse, with 30+ data-quality tests and a weekly automatic refresh.
- Compared each ticket with the citywide median for the same complaint type. The slowest 10% of neighborhoods wait **1.6×** as long for the same problems.
- The Bronx gap comes from police-handled complaints (1.33× the city median), not housing.
- Streamlit dashboard with neighborhood clustering and a 13-week demand forecast (5.7% error).

![Map of NYC ZIP areas colored by wait time compared with the city](assets/img/equity_map.png)

*Python, SQL, dbt, DuckDB, Streamlit, Plotly, scikit-learn*

---

### SAR and Optical Satellite Image Enhancement
**ML / AI research** · The University of Alabama

- Aligned Sentinel-1 radar (SAR) and PlanetScope optical images to sub-pixel accuracy (Lee filtering, CLAHE, RANSAC).
- Designed a dual-encoder model that uses optical images to sharpen SAR detail at 3 m, trained with student-teacher distillation.
- Ran segmentation pipelines with SAM2 over 2,000+ lakes and reservoirs in 10 regions.

*PyTorch, OpenCV, Google Earth Engine, SAM2, ArcGIS Pro*

---

### AlphaEvolve Replication
**ML / AI** · Presented at the Alabama AI Exchange

Replicated Google's AlphaEvolve framework, where an LLM proposes code and an evaluator scores it in a loop. Showed how this feedback reduces errors and converges on correct algorithms.

*Python, LLMs*

---

### Virtual Hand Gesture Calculator
**Computer vision**

A calculator you control with hand gestures through a webcam. Tracks 21 hand landmarks per frame for basic and scientific operations.

*Python, OpenCV, MediaPipe*

---

### Object Detection for Blind People
**Computer vision** · Team lead (4 people)

A TensorFlow model that spots nearby obstacles in real time, trained on real street data, to help visually impaired people move around safely.

*Python, TensorFlow*

---

## Experience

**Research Assistant**, The University of Alabama · *Jan 2026 – Present*  
Satellite image processing and deep learning for SAR enhancement.

**Graduate Student Assistant**, Center for Advanced Public Safety (CAPS) · *Mar 2024 – Dec 2025*  
C# and SQL pipelines for public-safety data (5M+ records, 90% less manual work); 360° road-video tool for disaster assessment.

## Education

- **MS, Computer Science**, The University of Alabama · *Dec 2025*
- **BS, Computer Science**, Sri Ramakrishna College of Arts & Science · *May 2023*
- IBM Specialization in Artificial Intelligence & Machine Learning

## Skills

- **Data:** SQL, Python, pandas, dbt, DuckDB, Streamlit, Plotly, statsmodels
- **ML / AI:** PyTorch, TensorFlow, scikit-learn, Transformers, OpenCV, MediaPipe, SAM
- **Tools:** C#, Git, GitHub Actions, Docker, AWS, Google Earth Engine, ArcGIS Pro, QGIS
