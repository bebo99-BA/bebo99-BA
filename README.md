<div align="center">

<img src="assets/hero.svg" width="100%" alt="Ahmed Mahmoud Ahmed: Data Analyst, BI Analyst and Business Analytics Specialist"/>

**I transform complex data into actionable insights, intelligent predictions, and better business decisions.**

<a href="mailto:ahmed.mo9998@gmail.com"><img src="https://img.shields.io/badge/Email-Let's_talk-3B82F6?style=for-the-badge&logo=gmail&logoColor=white" alt="Email Ahmed"/></a>
<a href="https://github.com/bebo99-BA?tab=repositories"><img src="https://img.shields.io/badge/GitHub-All_projects-1E293B?style=for-the-badge&logo=github&logoColor=white" alt="All repositories"/></a>
<a href="https://www.instagram.com/ahmed_bebo1000"><img src="https://img.shields.io/badge/Instagram-ahmed__bebo1000-1E293B?style=for-the-badge&logo=instagram&logoColor=white" alt="Instagram"/></a>

</div>

---

## `SELECT * FROM ahmed;`

```sql
SELECT 'Data Analytics & BI'              AS focus_1,
       'Predictive Analytics & ML'        AS focus_2,
       'Data Engineering & Automation'    AS focus_3
FROM   ahmed
WHERE  problem = 'real business question';
```

I study **Business Technology (Business Analytics)** at The Egyptian Russian University and have worked as a **Data Analyst at Bravo Electrical Appliances Factory**, building dashboards and ETL workflows with SQL and Python. I completed **AI and Machine Learning training at ITI**, and I like problems where a model has to turn into a decision someone can act on.

**Open to:** Data Analyst · BI Analyst · Reporting Analyst · Power BI Developer · Business Analytics

---

## Highlights

<table>
<tr>
<td align="center" width="25%"><h3>🥇 1st Place</h3>Data Analysis Datathon<br><sub>Team lead</sub></td>
<td align="center" width="25%"><h3>💼 Industry</h3>Data Analyst<br><sub>Bravo Electrical Appliances</sub></td>
<td align="center" width="25%"><h3>📊 5+</h3>Interactive Power BI<br>dashboards<br><sub>Built at Bravo</sub></td>
<td align="center" width="25%"><h3>🧠 90 hours</h3>AI & Machine Learning<br><sub>ITI training</sub></td>
</tr>
</table>

---

## Featured Projects

### 01 · Can network traffic alone reveal a cyber attack?
**Network Intrusion Detection on CICIDS2017** · Team project

Classifies each network flow as normal or one of 14 attack types, with a leakage-free pipeline and a test set used only once.

| Result | Detail |
|---|---|
| **0.927 macro-F1** | 95% CI 0.907 to 0.945, tuned XGBoost |
| **Hardest case** | Web attack types that look alike in traffic data |

`Python` `XGBoost` `LightGBM` `SMOTE` `Genetic Algorithm` `Particle Swarm Optimization`

<details>
<summary>See per-class performance across models</summary>
<br>
<img src="assets/intrusion-f1-by-class.png" width="100%" alt="Heatmap of F1 score per traffic class for each model, from cross-validation"/>
</details>

**[→ View repository](https://github.com/bebo99-BA/cicids2017-intrusion-detection)**

---

### 02 · Which product reviews deserve a second look?
**Amazon Reviews Data Mining**

Finds near-duplicate reviews and classifies 21,000 reviews, then checks what the model is really relying on.

| Result | Detail |
|---|---|
| **81.4% accuracy** | Random Forest, 4,200 test reviews |
| **89.6% recall** | Similar-review pairs found by LSH compared with brute force |
| **The catch** | `VERIFIED_PURCHASE` drives most of the accuracy |

`Python` `MinHash + LSH` `TF-IDF` `Random Forest` `Gradient Boosting` `Isomap`

<details>
<summary>See what drives the predictions</summary>
<br>
<img src="assets/reviews-feature-importance.png" width="80%" alt="Random Forest feature importance, where verified purchase dominates"/>
</details>

**[→ View repository](https://github.com/bebo99-BA/amazon-reviews-data-mining)**

---

### 03 · Can a university timetable build itself without clashes?
**AI Timetable Scheduler**

Models scheduling as a constraint satisfaction problem and solves it with backtracking search.

| Result | Detail |
|---|---|
| **160 / 160 sessions** | Scheduled with no room, instructor or break violations |
| **66 instructors** | Each keeps at least one day off |

`Python` `pandas` `Constraint Satisfaction` `Backtracking Search`

<img src="assets/timetable-sessions.svg" width="70%" alt="Sessions per day: Sunday 43, Monday 25, Tuesday 32, Wednesday 36, Thursday 24"/>

**[→ View repository](https://github.com/bebo99-BA/AI_timetable)** · **[Live app](https://eru-timetable-app.vercel.app)**

---

<details>
<summary><b>More projects</b></summary>
<br>

**Hotel Booking Demand: cancellation prediction**<br>
Who is likely to cancel? Exploratory analysis, feature engineering and three classifiers (Logistic Regression, Decision Tree, Random Forest) on 119,000+ reservations.<br>
`Python` `Pandas` `NumPy` `Scikit-learn` `Matplotlib` `Seaborn`

**Business Intelligence Analytics Dashboard**<br>
How are sales, operations and finance performing? A KPI workflow over 10,000+ business records.<br>
`Power BI` `DAX` `Power Query` `Python`

**Car Sales Regression Analysis**<br>
What drives a car's price? Linear and multiple regression with feature selection and correlation analysis.<br>
`Python` `Scikit-learn` `Seaborn`

**End-to-End Machine Learning Pipeline**<br>
Preprocessing, feature engineering, model selection, tuning and evaluation in one reproducible workflow.<br>
`Python` `Scikit-learn` `Pandas`

</details>

---

## Skills Architecture

**Programming & Data**<br>
<img src="https://skillicons.dev/icons?i=py,r,cpp" alt="Python, R and C++"/>
<img src="https://img.shields.io/badge/SQL-1E293B?style=for-the-badge" alt="SQL"/>

**Data Analysis**<br>
`Pandas` `NumPy` `Matplotlib` `Seaborn` `Exploratory Data Analysis` `Statistical Analysis`

**Business Intelligence**<br>
`Power BI` `DAX` `Power Query` `Tableau` `Looker` `Excel`

**Machine Learning**<br>
`Scikit-learn` `Logistic Regression` `Linear & Multiple Regression` `Decision Trees` `Random Forest` `Feature Engineering` `Hyperparameter Tuning` `Model Evaluation`

**Data Engineering & Automation**<br>
`ETL` `Data Cleaning` `Data Transformation` `Data Warehousing` `Data Modeling` `n8n`

---

## How I Approach a Data Problem

```mermaid
flowchart TD
    A([Business Understanding]) --> B([Data Collection])
    B --> C([Cleaning & Preparation])
    C --> D([Exploratory Data Analysis])
    D --> E([Statistical Analysis])
    E --> F([Predictive Modeling])
    F --> G([BI & Visualization])
    G --> H([Actionable Recommendations])
    classDef step fill:#1E293B,stroke:#3B82F6,color:#F8FAFC
    classDef goal fill:#0B1120,stroke:#06B6D4,color:#F8FAFC,stroke-width:3px
    class A,B,C,D,E,F,G step
    class H goal
```

---

## Journey

| When | Milestone |
|---|---|
| **Oct 2023 – Jun 2027** (expected) | B.Sc. Business Technology, Business Analytics Major · The Egyptian Russian University |
| **Jul 2025 – Oct 2025** | Data Analyst · Bravo Electrical Appliances Factory: 50,000+ records analyzed with Python and SQL, Power BI reporting, ETL pipelines |
| **Aug 2026** | AI and Machine Learning Trainee · Information Technology Institute (ITI), 90 hours |

**Certifications**<br>
DataCamp: Data Analysis in Excel · Data Visualization in Excel · Cleaning Data in Python · Data Analysis in Power BI · Introduction to Predictive Analytics in Python<br>
Academy of Scientific Research & Technology: Soft Skills

**Languages:** English (C1) · French (B1) · Russian (B1)

---

<details>
<summary><b>GitHub analytics</b></summary>
<br>
<div align="center">

<img src="https://github-readme-stats.vercel.app/api?username=bebo99-BA&show_icons=true&hide_border=true&bg_color=0B1120&title_color=3B82F6&icon_color=06B6D4&text_color=F8FAFC" height="170" alt="GitHub statistics"/>
<img src="https://github-readme-stats.vercel.app/api/top-langs/?username=bebo99-BA&layout=compact&hide_border=true&bg_color=0B1120&title_color=3B82F6&text_color=F8FAFC" height="170" alt="Most used languages"/>

<img src="https://streak-stats.demolab.com?user=bebo99-BA&hide_border=true&background=0B1120&ring=3B82F6&fire=06B6D4&currStreakNum=F8FAFC&sideNums=F8FAFC&currStreakLabel=06B6D4&sideLabels=94A3B8&dates=94A3B8" alt="GitHub contribution streak"/>

</div>
</details>

---

<div align="center">

### *"Data doesn't speak for itself. I turn it into decisions."*

**Have a question your data should answer? [Let's talk.](mailto:ahmed.mo9998@gmail.com)**

</div>
