<div align="center">

<img src="assets/animations/signature-hero.svg" width="100%" alt="Ahmed Mahmoud: Data Scientist | Machine Learning and Predictive Analytics"/>

<br/><br/>

<a href="mailto:ahmed.mo9998@gmail.com"><img src="assets/visuals/sig-link-email.svg" height="46" alt="Email"/></a><img src="assets/visuals/sig-bus-sm.svg" height="46" alt=""/><a href="https://github.com/bebo99-BA?tab=repositories"><img src="assets/visuals/sig-link-projects.svg" height="46" alt="All projects"/></a><img src="assets/visuals/sig-bus-sm.svg" height="46" alt=""/><a href="https://www.instagram.com/ahmed_bebo1000"><img src="assets/visuals/sig-link-instagram.svg" height="46" alt="Instagram"/></a><img src="assets/visuals/sig-bus-sm.svg" height="46" alt=""/><a href="https://www.linkedin.com/in/ahmed-mahmoud-099a77349"><img src="assets/visuals/sig-link-linkedin.svg" height="46" alt="LinkedIn"/></a><img src="assets/visuals/sig-bus-sm.svg" height="46" alt=""/><a href="https://www.kaggle.com"><img src="assets/visuals/sig-link-kaggle.svg" height="46" alt="Kaggle"/></a>

<br/><br/>

<img src="assets/visuals/signature-skills.svg" width="100%" alt="Programming and data: Python, SQL, R, Pandas, NumPy, SciPy. Machine learning: Scikit-learn, XGBoost, LightGBM, TensorFlow, Keras. Predictive analytics: forecasting, time series, feature engineering, model tuning. Data science: anomaly detection, NLP, data mining, statistical analysis. Business intelligence: Power BI, DAX, Power Query, Tableau, Excel. Data engineering: ETL, data warehousing, n8n."/>

<br/><br/>

<img src="assets/animations/signature-kpis.svg" width="100%" alt="1st place in a Data Analysis Datathon; 50,000+ records analyzed; 5+ Power BI dashboards; about 40% less manual reporting (estimated); 90 hours of AI and ML training at ITI; 5 featured projects"/>

</div>

<br/>

<img src="assets/headings/about.svg" width="100%" alt="About me"/>

<img src="assets/branding/ahmed-logo-animated.gif" align="right" width="170" alt="Animated Data Analytics logo of Ahmed Mahmoud"/>

**I transform complex data into intelligent predictions, actionable insights, and data-driven business decisions.**

I'm a Data Scientist studying **Business Technology (Business Analytics)** at The Egyptian Russian University. At **Bravo Electrical Appliances Factory** I turned operational and sales data into dashboards and reporting that management used. My machine learning projects cover intrusion detection, anomaly detection, NLP and computer vision.

- 🟢 **Start from the decision.** What should change once we know the answer?
- 🟢 **Evaluate honestly.** Leakage-free pipelines, baselines and stated limitations.
- 🟢 **Explain clearly.** A model is useful when people can act on it.

<br clear="all"/>

<img src="assets/animations/section-divider.svg" width="100%" alt=""/>

<img src="assets/headings/projects.svg" width="100%" alt="Featured projects"/>

<a href="https://github.com/bebo99-BA/cicids2017-intrusion-detection"><img src="assets/visuals/p1.svg" width="100%" alt="Network Intrusion Detection on CICIDS2017"/></a>

**Problem:** spot 14 kinds of attack among normal network traffic, under 606:1 class imbalance.<br>
**Approach:** leakage-free pipeline on 61,000+ flows and 15 classes, SMOTE on training data only, XGBoost tuned with Particle Swarm Optimization. A Genetic Algorithm written from scratch cut features from 60 to 26; the final model keeps all 60 because the gain did not hold on validation data.<br>
**Result:** **0.93 test macro-F1** (95% CI 0.907 to 0.945).<br>
`Python` `XGBoost` `LightGBM` `Scikit-learn` `SMOTE` · **[View repository →](https://github.com/bebo99-BA/cicids2017-intrusion-detection)**

<details>
<summary>Per-class performance across models</summary>
<br>
<img src="intrusion-f1-by-class.png" width="100%" alt="Heatmap of F1 score per traffic class for each model, from cross-validation"/>
</details>

<br>

<a href="https://github.com/bebo99-BA/industrial-digital-twin-predictive-maintenance"><img src="assets/visuals/p2.svg" width="100%" alt="Industrial Digital Twin for Predictive Maintenance"/></a>

**Problem:** find abnormal machine behaviour when there are no failure labels.<br>
**Approach:** 4-model unsupervised anomaly ensemble, time-series forecasting, a heuristic health score and a browser-based what-if simulator.<br>
**Result:** on 112,000+ readings, 3 or more of the 4 models flagged **0.26%**, with median vibration **98 vs 21** for the rest.<br>
`Python` `Scikit-learn` `Statsmodels` `Plotly` · **[View repository →](https://github.com/bebo99-BA/industrial-digital-twin-predictive-maintenance)**

<br>

<a href="https://github.com/bebo99-BA/brighton-tactical-os"><img src="assets/visuals/p3.svg" width="100%" alt="Brighton Tactical OS: team selection analytics"/></a>

**Problem:** who should start, in which formation, and with what workload risk?<br>
**Approach:** injury-window classification, workload forecasting and Hungarian-algorithm lineup optimization in an interactive dashboard. Academic group project using proxy and synthetic player data.<br>
**Result:** on synthetic test data, **0.81 ROC-AUC**; flagging the riskiest 10% of days caught **54%** of injury windows.<br>
`Python` `Scikit-learn` `SciPy` `React` · **[View repository →](https://github.com/bebo99-BA/brighton-tactical-os)**

<br>

<a href="https://github.com/bebo99-BA/amazon-reviews-data-mining"><img src="assets/visuals/p4.svg" width="100%" alt="Amazon Review Mining"/></a>

**Problem:** which product reviews deserve a second look?<br>
**Approach:** MinHash and LSH for near-duplicate reviews, then tree and ensemble classifiers on 21,000 reviews.<br>
**Result:** **81% accuracy** vs a 50% baseline. Verified-purchase status drives much of that performance.<br>
`Python` `MinHash / LSH` `TF-IDF` `Random Forest` · **[View repository →](https://github.com/bebo99-BA/amazon-reviews-data-mining)**

<details>
<summary>What drives the predictions</summary>
<br>
<img src="reviews-feature-importance.png" width="80%" alt="Random Forest feature importance, where verified purchase dominates"/>
</details>

<br>

<a href="https://github.com/bebo99-BA/Retail-Product-Recognition-System-main"><img src="assets/visuals/p5.svg" width="100%" alt="Retail Product Recognition"/></a>

**Problem:** recognize fruit and vegetable products in images, including real-world photos.<br>
**Approach:** MobileNetV2 transfer learning with class weighting and rejection of low-confidence predictions.<br>
**Scope:** **92 product classes**.<br>
`Python` `TensorFlow` `Keras` `Scikit-learn` · **[View repository →](https://github.com/bebo99-BA/Retail-Product-Recognition-System-main)**

<details>
<summary><b>More projects</b></summary>
<br>

**[AI Timetable Scheduler](https://github.com/bebo99-BA/AI_timetable)** · [Live app](https://eru-timetable-app.vercel.app)<br>
Constraint satisfaction with backtracking search: 160 of 160 sessions scheduled with no room, instructor or break violations.

<img src="timetable-sessions.svg" width="70%" alt="Sessions per day: Sunday 43, Monday 25, Tuesday 32, Wednesday 36, Thursday 24"/>

<br/><br/>

**Hotel booking cancellation prediction**: three classifiers on 119,000+ reservations.<br>
**Business intelligence dashboard**: KPI workflow over 10,000+ records with Power BI, DAX and Python.<br>
**Car sales regression analysis**: linear and multiple regression with feature selection.<br>
**End-to-end machine learning pipeline**: preprocessing to evaluation in one reproducible workflow.

</details>

<img src="assets/animations/section-divider.svg" width="100%" alt=""/>

<img src="assets/headings/experience.svg" width="100%" alt="Professional experience"/>

### Data Analyst · Bravo Electrical Appliances Factory
**Cairo, Egypt · July 2025 – October 2025**

- Built **5+ interactive Power BI dashboards** and KPI reports for senior management, reducing manual reporting effort by an estimated **40%**.
- Analyzed **50,000+ operational and sales records** with Python and SQL to surface performance trends.
- Built and maintained **ETL pipelines** that improved data quality for BI reporting.
- Applied descriptive and diagnostic analytics to production and inventory data to identify process inefficiencies.
- Worked with operations and management stakeholders to turn business requirements into analytical solutions.

<img src="assets/animations/section-divider.svg" width="100%" alt=""/>

<img src="assets/headings/education.svg" width="100%" alt="Education and training"/>

### 🎓 BSc Business Technology, Business Analytics Major
**The Egyptian Russian University, Cairo · October 2023 – June 2027 (expected)**<br>
Coursework: Predictive Analytics, Artificial Intelligence, Data Warehousing, Database Systems & SQL.

### 🧠 AI and Machine Learning Trainee
**Information Technology Institute (ITI) · August 2026**<br>
90-hour program in neural networks and deep learning, data preparation, probability and statistics, linear algebra and optimization, including an 18-hour practical project.

<img src="assets/animations/section-divider.svg" width="100%" alt=""/>

<img src="assets/headings/achievements.svg" width="100%" alt="Achievements and certifications"/>

**🥇 1st Place, Data Analysis Datathon.** Led a team through data cleaning, exploratory analysis, visualization and presentation of business insights.

**DataCamp:** Predictive Analytics in Python · Cleaning Data in Python · Data Analysis in Power BI · Data Analysis in Excel · Data Visualization in Excel<br>
**Academy of Scientific Research & Technology:** Soft Skills<br>
**Languages:** English (C1) · French (B1) · Russian (B1)

<img src="assets/animations/section-divider.svg" width="100%" alt=""/>

<img src="assets/headings/analytics.svg" width="100%" alt="GitHub analytics"/>

<img src="assets/visuals/analytics.svg" width="100%" alt="GitHub statistics, most used languages and weekly activity"/>

<img src="assets/animations/section-divider.svg" width="100%" alt=""/>

<img src="assets/headings/connect.svg" width="100%" alt="Connect with me"/>

<div align="center">

<b>Have a question your data should answer? Let's talk.</b><br/><br/>

<a href="mailto:ahmed.mo9998@gmail.com"><img src="assets/visuals/link-email.svg" height="44" alt="Email"/></a>
&nbsp;&nbsp;
<a href="https://github.com/bebo99-BA"><img src="assets/visuals/link-github.svg" height="44" alt="GitHub"/></a>
&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/ahmed-mahmoud-099a77349"><img src="assets/visuals/link-linkedin.svg" height="44" alt="LinkedIn"/></a>
&nbsp;&nbsp;
<a href="https://www.kaggle.com"><img src="assets/visuals/link-kaggle.svg" height="44" alt="Kaggle"/></a>
&nbsp;&nbsp;
<a href="https://www.instagram.com/ahmed_bebo1000"><img src="assets/visuals/link-instagram.svg" height="44" alt="Instagram"/></a>

<br/><br/>

<sub>ahmed.mo9998@gmail.com</sub>

<!-- Add when available:
<a href="YOUR_LINKEDIN_URL">LinkedIn</a> · <a href="YOUR_PORTFOLIO_URL">Portfolio</a>
-->

<img src="assets/animations/section-divider.svg" width="100%" alt=""/>

<img src="assets/branding/ahmed-logo-animation.svg" width="360" alt="Data Analytics, Ahmed Mahmoud"/>

<img src="assets/animations/footer-wave.svg" width="100%" alt="Turning data into decisions."/>

</div>
