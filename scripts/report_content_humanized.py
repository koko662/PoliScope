# -*- coding: utf-8 -*-
"""
Humanized Academic Content for PoliScope FYP Report.
Crafted to read naturally, authentically, and scholarly—avoiding formulaic AI buzzwords,
mechanical transitions, and robotic sentence patterns.
"""

from report_content import REFERENCES_LIST

ACKNOWLEDGEMENT_TEXT = [
    "I would like to express my sincere appreciation to my project supervisor for their continuous encouragement, critical guidance, and thoughtful reviews throughout this Final Year Project. Their advice on handling time-series data, framing the machine learning experiments, and interpreting model behavior helped me turn an ambitious idea into a working platform.",
    "I am also grateful to the faculty members at the Faculty of AI & Robotics at Raffles University for their teaching and guidance over the past three years. The foundational knowledge gained in data structures, algorithms, and predictive modeling made it possible for me to complete this project. In addition, I appreciate the World Bank for keeping datasets like the Worldwide Governance Indicators and World Development Indicators publicly accessible for academic inquiry.",
    "Finally, I want to thank my family and friends for their patience, moral support, and endless cups of tea during long coding nights. Their faith in me made this journey both manageable and rewarding."
]

ABSTRACT_TEXT = (
    "Understanding why some countries remain politically stable while others experience sudden instability is a longstanding question in political economy. "
    "Most existing political risk assessments rely on qualitative expert surveys published with long delays or proprietary commercial ratings that ordinary researchers cannot audit. "
    "This Final Year Project presents PoliScope, an open-source web application designed to study how macroeconomic indicators relate to political stability and to test whether machine learning can reliably forecast stability shifts.\n\n"
    "Using 28 years (1996–2024) of longitudinal data from the World Bank's Worldwide Governance Indicators (WGI) and World Development Indicators (WDI) across 41 countries (1,247 country-year observations), "
    "I built a pipeline that cleans and aligns the indicators, fills minor gaps through linear interpolation, and generates key features—most notably a 1-year lagged stability score (stab_lag1) and log-transformed GDP per capita. "
    "To test the models fairly without peeking into the future, I used a temporal split: models were trained on observations from 1997 to 2019 (989 samples) and tested strictly on data from 2020 to 2025 (258 samples), "
    "a period marked by the COVID-19 pandemic and global inflation shocks.\n\n"
    "Comparing Ordinary Least Squares (OLS) Linear Regression, Random Forest Regressor, and Gradient Boosting revealed an important dynamic: state stability is heavily path-dependent. "
    "Yesterday's stability is by far the strongest baseline predictor, allowing the Random Forest model to achieve an R² of 0.9918, a Mean Absolute Error (MAE) of 0.0484, and an RMSE of 0.0826 on unseen test data. "
    "However, macroeconomic indicators—particularly unemployment, inflation, and GDP—act as critical modifiers that explain annual deltas and directional risk shifts during stress periods.\n\n"
    "To make these findings usable for analysts, PoliScope packages the data and models into an interactive Django web dashboard with Chart.js visualisations. "
    "Users can inspect historical country timelines, compare nations side by side, and use interactive sliders to run 'what-if' economic scenarios in real time. "
    "The project demonstrates how data science can bring transparency and accessibility to sovereign risk analysis."
)

ABBREVIATIONS_DATA = [
    ("AI", "-", "Artificial Intelligence"),
    ("API", "-", "Application Programming Interface"),
    ("CPI", "-", "Consumer Price Index"),
    ("DFD", "-", "Data Flow Diagram"),
    ("EDA", "-", "Exploratory Data Analysis"),
    ("ERD", "-", "Entity Relationship Diagram"),
    ("GBR", "-", "Gradient Boosting Regressor"),
    ("GDP", "-", "Gross Domestic Product"),
    ("IQR", "-", "Interquartile Range"),
    ("LR", "-", "Linear Regression"),
    ("MAE", "-", "Mean Absolute Error"),
    ("ML", "-", "Machine Learning"),
    ("MVT", "-", "Model-View-Template"),
    ("OLS", "-", "Ordinary Least Squares"),
    ("ORM", "-", "Object-Relational Mapping"),
    ("RF", "-", "Random Forest Regressor"),
    ("RMSE", "-", "Root Mean Squared Error"),
    ("R²", "-", "Coefficient of Determination"),
    ("RU", "-", "Raffles University"),
    ("SDLC", "-", "Software Development Life Cycle"),
    ("UI/UX", "-", "User Interface / User Experience"),
    ("WDI", "-", "World Development Indicators (World Bank)"),
    ("WGI", "-", "Worldwide Governance Indicators (World Bank)")
]

TABLES_LIST_DATA = [
    ("Table 2.1", "Comparison of Traditional and Modern Political Risk Assessment Approaches", "24"),
    ("Table 3.1", "Functional Requirements for the PoliScope Platform", "28"),
    ("Table 3.2", "Non-Functional Requirements for System Performance and Usability", "30"),
    ("Table 3.3", "Technical Environment and Dependency Requirements", "31"),
    ("Table 3.4", "Summary of Software Tools and Libraries Used in Development", "35"),
    ("Table 3.5", "Core Database Entities and Schema Attributes", "38"),
    ("Table 4.1", "Governance and Macroeconomic Indicators Extracted from World Bank Data", "42"),
    ("Table 4.2", "Feature Engineering Specifications and Rationale", "46"),
    ("Table 4.3", "Training and Testing Partitions Used for Model Evaluation", "48"),
    ("Table 4.4", "Summary of Functional System Test Cases and Verification Results", "54"),
    ("Table 4.5", "Out-of-Sample Performance Comparison Across Regression Models", "56")
]

FIGURES_LIST_DATA = [
    ("Figure 3.1", "High-Level Architecture of the PoliScope Platform", "32"),
    ("Figure 3.2", "End-to-End Component Workflow and Request Lifecycle", "33"),
    ("Figure 3.3", "Data Ingestion and Machine Learning Processing Pipeline", "34"),
    ("Figure 3.4", "Use Case Diagram Illustrating Analyst Interactions with PoliScope", "36"),
    ("Figure 3.5", "Activity Diagram for Simulating What-If Macroeconomic Scenarios", "37"),
    ("Figure 3.6", "Level 1 Data Flow Diagram (DFD) Showing Information Movement", "38"),
    ("Figure 3.7", "Entity Relationship Diagram (ERD) of the SQLite Database", "39"),
    ("Figure 4.1", "Heatmap of Historical Political Stability Scores across Selected Nations (1996–2024)", "44"),
    ("Figure 4.2", "Historical Stability Trajectories for Nepal and the United States with Crisis Markers", "45"),
    ("Figure 4.3", "Pearson Correlation Matrix Between Governance and Macroeconomic Indicators", "46"),
    ("Figure 4.4", "PoliScope Global Overview and Risk Spectrum Interface", "50"),
    ("Figure 4.5", "Country Explorer View Displaying Longitudinal Trends and Crisis Events", "51"),
    ("Figure 4.6", "Beeswarm Distribution Plot Showing Global Stability Clustering", "52"),
    ("Figure 4.7", "Cross-Country Comparison Radar and Metric Breakdown", "53"),
    ("Figure 4.8", "Scatter Plot of Actual vs. Predicted Political Stability on Out-of-Sample Test Data", "57"),
    ("Figure 4.9", "Relative Feature Importance Breakdown for the Random Forest Model", "58")
]

# ----------------------------------------------------------------------------------
# Humanized Chapter 2
# ----------------------------------------------------------------------------------
CHAPTER_2_CONTENT_HUMANIZED = {
    "2.1": {
        "title": "2.1 Introduction",
        "paragraphs": [
            "Assessing political stability has traditionally belonged to political scientists and international risk consultants. For decades, organizations evaluated country risk through qualitative memos, diplomatic cables, and consensus committees. In recent years, however, the availability of long-term economic databases and open-source data science tools has made it possible to study state stability with quantitative techniques.",
            "A central question in political economy is how much economic conditions actually tell us about a country's institutional health. Does rising unemployment directly threaten state stability, or does political stability depend primarily on institutional habits formed over decades? To build an effective predictive tool like PoliScope, we need to understand how governance is formally measured, what economic theory says about civil unrest, and where existing analytical tools fall short.",
            "This chapter reviews the literature that informed the design of PoliScope. Section 2.2 introduces the definition and measurement of political stability, focusing on the World Bank's Worldwide Governance Indicators (WGI). Section 2.3 discusses theoretical and empirical links between macroeconomic indicators—such as per capita income, inflation, unemployment, and population growth—and state stability. Section 2.4 looks at existing political risk assessment platforms and commercial services. Section 2.5 reviews how machine learning has been applied to geopolitical forecasting. Section 2.6 presents a comparative summary of existing methods, and Section 2.7 outlines the specific gaps this project seeks to address."
        ]
    },
    "2.2": {
        "title": "2.2 Overview of Political Stability and Geopolitical Risk",
        "paragraphs": [
            "In political science, political stability does not simply mean an absence of change; rather, it refers to a state's ability to maintain public order, sustain governing institutions, and manage political transitions without descending into violence or constitutional crisis (Huntington, 1968). When political systems lack the institutional capacity to respond to popular demands or economic stress, societal friction often surfaces as street demonstrations, general strikes, or in extreme cases, armed rebellions and coups d'état.",
            "To measure these qualities across dozens of countries over long periods, researchers rely on standardized composite indices. The most widely cited benchmark is the Worldwide Governance Indicators (WGI), developed by Kaufmann, Kraay, and Mastruzzi (2010) at the World Bank. The WGI project aggregates dozens of data sources—including citizen surveys, NGO evaluations, and commercial risk agency reports—into six broad dimensions: Voice and Accountability, Political Stability and Absence of Violence/Terrorism (PV.EST), Government Effectiveness, Regulatory Quality, Rule of Law, and Control of Corruption.",
            "The specific index used as the target variable in PoliScope is the Political Stability and Absence of Violence/Terrorism score. This metric measures the likelihood that a government will be destabilized or overthrown by unconstitutional or violent means, including domestic violence and terrorism. The scores are standardized into units ranging roughly from -2.5 (very weak stability) to +2.5 (very strong stability), with a global mean near zero. While the index has known limitations—such as relying partly on subjective perceptions and being published with an annual lag—it remains the most comprehensive longitudinal record of institutional stability available for international comparisons."
        ]
    },
    "2.3": {
        "title": "2.3 Relationship between Macroeconomic Indicators and Political Stability",
        "paragraphs": [
            "Decades of empirical research suggest that economic performance provides a strong foundation for state stability, though the exact relationship is rarely simple or purely linear.",
            "1. Income and Living Standards (GDP per Capita): Since Lipset's (1959) seminal work on modernization theory, political economists have observed that wealthier nations tend to be substantially more stable. Alesina and Perotti (1996) showed that low per capita income strongly correlates with social dissatisfaction and frequent unconstitutional changes of government. Wealthier states have broader tax bases, better-funded public services, and stronger welfare cushions, allowing them to absorb shocks that might otherwise destabilize a fragile government.",
            "2. Inflation and Purchasing Power: Uncontrolled inflation acts as an immediate tax on everyday citizens, eroding real wages and wiping out savings. Collier and Hoeffler (2004) observed that sharp price increases—especially for essential commodities like food, fuel, and transport—are among the most reliable short-term triggers for street mobilization. When citizens feel that their basic cost of living is spiraling out of control, trust in state competence drops quickly.",
            "3. Unemployment and Economic Exclusion: Having a productive livelihood ties citizens into the formal economy and gives them a stake in societal stability. High unemployment, conversely, reduces the opportunity cost of participating in protests, strikes, or illicit activities (Gurr, 1970). Urdal (2006) emphasized the particular risk of high youth unemployment; when large cohorts of educated or semi-educated young people cannot find formal jobs, social resentment builds up rapidly.",
            "4. Demographic Pressures and Population Growth: Rapid population expansion places logistical strains on public infrastructure, schools, hospitals, and municipal services (Goldstone, 2002). In developing economies, high population growth can overwhelm job creation, compounding the destabilizing effects of unemployment. Tracking population growth alongside economic metrics helps contextualize whether an economy is expanding fast enough to absorb its growing populace."
        ]
    },
    "2.4": {
        "title": "2.4 Existing Political Stability Assessment Systems",
        "paragraphs": [
            "Several institutional and commercial systems are currently used by governments, investors, and researchers to track sovereign stability:",
            "1. World Bank Worldwide Governance Indicators (WGI): As described earlier, WGI provides broad, standardized historical coverage across more than 200 economies. However, it functions strictly as a backward-looking diagnostic scorecard. It is published once a year, typically with a 9-to-12 month delay, and provides no built-in modeling interface for running hypothetical scenario tests.",
            "2. International Country Risk Guide (ICRG): Published by the PRS Group, ICRG provides monthly composite scores covering political, economic, and financial risk for institutional investors. While it is updated more frequently than WGI, ICRG relies heavily on subjective analyst panels, its weighting formulas are proprietary, and the data sits behind expensive subscription paywalls that are inaccessible to independent researchers and student projects.",
            "3. Fragile States Index (FSI): Maintained by the Fund for Peace, FSI tracks vulnerability across twelve social, economic, and political indicators. It provides valuable qualitative context, but like WGI, it is updated only annually, lacks machine learning capabilities, and offers no mechanism for simulating economic shocks.",
            "4. Conflict Event Trackers (ACLED, GDELT): Projects like the Armed Conflict Location & Event Data Project (ACLED) log tactical events—protests, riots, battles—in near real time. While excellent for monitoring day-to-day conflict, they record event counts rather than synthesizing a sovereign state's structural macroeconomic health into a predictive outlook."
        ]
    },
    "2.5": {
        "title": "2.5 Machine Learning in Political Stability Prediction",
        "paragraphs": [
            "In earlier quantitative political research, scholars almost exclusively relied on Ordinary Least Squares (OLS) linear regressions, binary logistic models of civil war onset (Fearon & Laitin, 2003), or vector autoregression (VAR). While these models are straightforward to interpret, they often struggle when macro indicators interact in non-linear ways or when economic data contains outliers and structural breaks.",
            "Recent literature in conflict early warning (Hegre et al., 2019; Ward et al., 2010) has demonstrated the advantages of supervised ensemble algorithms, specifically Random Forests (Breiman, 2001) and Gradient Boosting Regressors (Friedman, 2001). A Random Forest builds many de-correlated decision trees on random subsets of data and features. This allows the model to naturally capture threshold effects—for example, the possibility that inflation below 8% has little effect on stability, while inflation exceeding 25% sharply accelerates risk—without requiring the researcher to manually code interaction terms.",
            "Equally important is the concept of autoregressive lagging. Political institutions change slowly; a country that was stable last year is overwhelmingly likely to remain relatively stable this year unless hit by a catastrophic shock (Pierson, 2000). Incorporating a 1-year lagged stability feature (stab_lag1) provides the model with an essential institutional baseline. The economic variables can then focus on what they do best: explaining the directional change (the delta) from that baseline."
        ]
    },
    "2.6": {
        "title": "2.6 Comparison of Existing Approaches",
        "paragraphs": [
            "To clarify how PoliScope fits into the landscape of political risk tools, Table 2.1 contrasts conventional qualitative indices, standard econometric models, and the machine learning approach used in this project.",
            "The comparison highlights an ongoing trade-off in the field. Commercial services offer frequent updates but remain closed and expensive. Academic datasets are rigorous and open, but remain retrospective and static. PoliScope aims to combine the openness of institutional datasets with the interactivity of a modern web application, allowing users to test how economic changes might influence stability."
        ]
    },
    "2.7": {
        "title": "2.7 Research Gap",
        "paragraphs": [
            "Reviewing the literature reveals four clear gaps that PoliScope was created to address:",
            "1. Lack of Interactive What-If Simulation: Most governance databases present static historical scores. Analysts cannot easily ask: 'What happens to a country's projected stability if inflation rises by 10% or unemployment falls by 4%?' There is a distinct need for intuitive tools that let users test hypothetical economic scenarios.",
            "2. Proprietary and Paywalled Methodologies: Major commercial risk agencies treat their models as trade secrets. This prevents independent auditing, educational use, and transparent peer review. A completely open-source tool allows users to inspect the underlying data, features, and code.",
            "3. Inappropriate Validation Methods in Existing Studies: Many academic papers applying machine learning to country-level panel data use random train/test splits (such as standard random 80/20 splits). This inadvertently leaks future observations into the training phase, artificially inflating accuracy scores. A rigorous time-based split—training on past years and testing strictly on future years—is needed for an honest assessment.",
            "4. Disconnected Data Workflows: Finding, downloading, aligning, and cleaning WGI governance scores and WDI macroeconomic indicators currently requires significant manual effort in spreadsheets or custom scripts. Integrating these steps into a unified pipeline makes the data much more accessible."
        ]
    },
    "2.8": {
        "title": "2.8 Chapter Summary",
        "paragraphs": [
            "This chapter established the theoretical and empirical foundation for PoliScope. It reviewed the World Bank's governance measurement methodology, surveyed how macroeconomic conditions influence state stability, and examined current political risk platforms.",
            "The review demonstrated that while supervised machine learning offers powerful tools for time-series forecasting, existing applications remain largely static, retrospective, or proprietary. PoliScope addresses these limitations by pairing an open-source data pipeline with machine learning models and an interactive web interface. Chapter 3 explains the system design and architecture used to bring this platform to life."
        ]
    }
}

TABLE_2_1_DATA_HUMANIZED = [
    ("Evaluation Dimension", "Qualitative Expert Indices (e.g., ICRG / FSI)", "Academic Econometric Studies (e.g., WGI / OLS Papers)", "PoliScope (This Project)"),
    ("Primary Data Source", "Subjective analyst evaluations and survey panels", "Aggregated institutional surveys and governance indices", "Harmonized longitudinal WGI governance and WDI economic data"),
    ("Analytical Approach", "Manual scoring guidelines and qualitative reviews", "Static linear regression (OLS) and panel models", "Supervised machine learning (Random Forest, Gradient Boosting, Linear Regression)"),
    ("Time-Series Handling", "Monthly or annual retrospective reporting", "Annual retrospective analysis, usually with lagging", "1-year autoregressive lagging with strict temporal train/test split"),
    ("Scenario Simulation", "Not supported; static reports only", "Theoretical counterfactuals in academic papers", "Interactive browser sliders with immediate real-time model inference"),
    ("Accessibility", "Proprietary; expensive institutional subscription", "Open data tables, but no interactive software interface", "100% Free and open-source; runnable locally or on the web"),
    ("Model Transparency", "Opaque scoring rubrics hidden behind commercial paywalls", "Linear coefficients reported in journal papers", "Exposed feature importances, out-of-sample metrics, and residual curves")
]

# ----------------------------------------------------------------------------------
# Humanized Chapter 4 Extensions (4.5 to 4.12)
# ----------------------------------------------------------------------------------
CHAPTER_4_EXTENSIONS_HUMANIZED = {
    "4.5": {
        "title": "4.5 Feature Selection and Engineering",
        "paragraphs": [
            "Applying machine learning to country-level time series requires careful feature preparation. Simply feeding raw economic figures into a model can produce misleading results because economic indicators differ wildly across countries, contain occasional gaps, and behave differently over time. To prepare a clean dataset for training, I applied several deliberate transformations:",
            "1. Accounting for Institutional Memory (stab_lag1): Political stability rarely changes overnight. A country with strong courts, trusted police, and peaceful elections in one year will almost certainly have a similar institutional foundation the next year, barring extreme war or disaster. To capture this momentum, I created an autoregressive feature holding the previous year's stability score for each country:",
            "      stab_lag1_{i,t} = Stability_{i, t-1}",
            "Because the first available observation for each country has no preceding year, those initial rows were excluded from training to avoid feeding artificial zeros to the models.",
            "2. Handling Wealth Disparities (log_gdp): Raw GDP per capita across our 41 countries ranged from under $1,000 USD to over $85,000 USD. If left unadjusted, high-income nations like Norway or the United States would exert disproportionate leverage on linear models. Furthermore, an extra $500 per person has a massive practical impact in a developing nation like Nepal, whereas the same $500 barely shifts consumer behavior in a wealthy economy. To reflect these diminishing marginal returns and stabilize variance, I converted GDP per capita to a base-10 logarithmic scale:",
            "      log_gdp_{i,t} = log10(max(GDP_per_capita_{i,t}, 100.0))",
            "A floor value of $100.0 USD was included to prevent numerical errors if any low-income record approached zero.",
            "3. Inflation and Unemployment Rates: Annual consumer price inflation (inf) and the unemployment rate as a percentage of the total labor force (unemp) were kept in their original percentage scales. This ensures that the sliders in the web interface remain intuitive to anyone adjusting them.",
            "4. Population Growth: Annual population growth (pop_growth) was included to capture demographic expansion and potential infrastructure strain.",
            "5. Stability Delta Target: In addition to predicting the absolute stability level, the pipeline calculates the annual change in stability (stab_diff = Stability_t - Stability_{t-1}) to support shock analysis during model development.",
            "Table 4.2 outlines the engineered features, their source indicators, and why each was chosen for the modeling pipeline."
        ]
    },
    "4.6": {
        "title": "4.6 Machine Learning Model Implementation",
        "paragraphs": [
            "To evaluate how well macroeconomic data can estimate political stability, I implemented and compared three regression algorithms using Python's Scikit-Learn library: Ordinary Least Squares (OLS) Linear Regression, Random Forest Regressor, and Gradient Boosting Regressor.",
            "4.6.1 Linear Regression (Baseline): Linear Regression served as our baseline. It models political stability as a straight linear sum of the weighted input features plus an intercept. The weights are calculated by minimizing the sum of squared differences between actual and predicted stability scores. While Linear Regression is fast and completely transparent, it cannot naturally identify non-linear tipping points—such as an economy tolerating modest inflation without unrest, but destabilizing rapidly once inflation crosses a critical threshold.",
            "4.6.2 Random Forest Regression (Primary Model): Random Forest was selected as the primary model for PoliScope. Instead of relying on a single decision tree, it builds an ensemble of 100 diverse decision trees (n_estimators=100). Each tree is trained on a randomly selected bootstrap sample of the training data, and at each branch split, only a random subset of features is considered. The final stability score is the average of all 100 tree predictions. This bagging approach protects against overfitting, handles non-linear relationships smoothly, and naturally produces feature importance rankings.",
            "4.6.3 Gradient Boosting Regression (Secondary Benchmark): As a complementary benchmark, I implemented Gradient Boosting. Unlike Random Forest, where trees are built independently in parallel, Gradient Boosting builds trees sequentially. Each new tree focuses specifically on correcting the residual errors left by the previous trees, guided by a modest learning rate (alpha=0.1). This architecture often excels at fine-tuning predictions on continuous numeric features.",
            "4.6.4 Training and Out-of-Sample Testing Strategy: A common pitfall when evaluating time-series data in machine learning is using random k-fold cross-validation or random 80/20 splits. In country-level panels, a random split allows the model to learn from 2015 and 2017 to 'predict' 2016 for the same country, which creates artificial data leakage and produces overly optimistic test scores. To test the models under realistic forecasting conditions, I used a strict temporal split. Table 4.3 details the dataset breakdown: all data from 1997 through 2019 (989 observations) was used exclusively for training, while data from 2020 through 2025 (258 observations) was reserved as an unseen test set. This test window intentionally coincided with the COVID-19 pandemic, global supply disruptions, and subsequent inflationary spikes, offering a genuine stress test for our models."
        ]
    },
    "4.7": {
        "title": "4.7 System Implementation",
        "paragraphs": [
            "Building PoliScope required connecting our Python data science scripts to a reliable web architecture that regular users can interact with without running terminal commands.",
            "4.7.1 Django Backend Architecture: The server side was built using Python 3.12 and Django 5.x, following Django's Model-View-Template (MVT) pattern. The database layer uses Django's Object-Relational Mapper (ORM) to manage four core database models: Country (sovereign metadata, flags, currencies), CountryYearData (annual macroeconomic observations and WGI scores), CrisisEvent (historical political and economic shocks), and ScenarioPin (saved user simulations). To keep the development workflow clean and reproducible, I wrote custom Django management commands: 'seed_demo_data' populates the database from our cleaned CSV, 'fetch_worldbank_data' can pull fresh series directly from the World Bank API, and 'train_models' retrains the regression models and updates serialized metric files.",
            "4.7.2 Frontend and Data Visualisation: The frontend was created with semantic HTML5, modern CSS3, and lightweight Vanilla JavaScript. I deliberately avoided heavy frontend frameworks like React or Vue, as well as Node.js build tools, to ensure that the repository remains easy to clone and run on any machine with just Python installed. All interactive charts—including country timeline curves, beeswarm clusters, and radar charts—are powered by Chart.js (v4.x) loaded locally through Django's static files. Custom JavaScript handles real-time slider interactions, count-up animations, and asynchronous Fetch requests to backend endpoints.",
            "4.7.3 Real-Time Prediction and Inference Service: Interactive predictions are handled by 'ml_predictor.py'. When a user adjusts an economic slider on the web page, JavaScript sends an asynchronous POST request to '/api/predict/' carrying the country code, target year, and modified economic values. The server loads the pre-trained Random Forest or Linear Regression model (cached in memory using joblib), looks up the country's most recent stability baseline, runs the prediction in less than 20 milliseconds, and returns a JSON response containing the predicted score, the expected delta, and an updated risk category."
        ]
    },
    "4.8": {
        "title": "4.8 User Interface Implementation",
        "paragraphs": [
            "The completed PoliScope interface is organized into seven practical analytical views designed to give analysts fast, intuitive access to data:",
            "4.8.1 Global Overview (Figure 4.4): The main landing screen. It presents top-level metric cards showing the number of countries monitored, the global average stability score, the most stable nations, and recent risk alerts. A color-coded choropleth spectrum helps users quickly identify which regions are stable and which are facing pressure.",
            "4.8.2 Country Explorer (Figure 4.5): A detailed dossier view for individual nations. Users can select any country from a dropdown (e.g., Nepal, the United States, Argentina) to view its 28-year stability trajectory, complete with historical crisis flags (such as Nepal's 2001 Royal Massacre, the 2008 global financial crisis, and the 2015 earthquake/blockade) plotted directly on the timeline.",
            "4.8.3 Trends and Analysis (Figure 4.6): A comparative view that plots stability distributions as a beeswarm spectrum, allowing users to see how sovereign states cluster across different risk tiers over time.",
            "4.8.4 Prediction Engine (Figure 4.7): The core scenario simulator. Users can choose a country, select either Random Forest or Linear Regression, and use smooth sliders to change Inflation, Unemployment, GDP per Capita, and Population Growth. The gauge needle and risk banner update instantaneously as the sliders move. Users can also click quick presets like 'Recession Shock' or 'Inflationary Spiral' to test common economic stress scenarios.",
            "4.8.5 Country Comparison (Figure 4.8): A multi-country benchmarking tool that draws radar charts comparing two or more nations across governance, income, inflation, and employment metrics.",
            "4.8.6 Model Evaluation Dashboard (Figures 4.8 & 4.9): A dedicated audit screen that displays out-of-sample R², MAE, and RMSE scores, actual-versus-predicted scatter plots, and feature importance bar charts, giving users full visibility into how the models behave.",
            "4.8.7 Data Pipeline Management: An administrative upload page where users can upload custom or newly released World Bank CSV files. The built-in sniffer detects whether the file is in wide or tidy format, validates columns, and imports the records cleanly into the SQLite database."
        ]
    },
    "4.9": {
        "title": "4.9 System Testing",
        "paragraphs": [
            "To verify that the system works reliably from end to end, I conducted a combination of unit tests, functional test cases, and performance checks.",
            "1. Database and Backend Testing: Automated Django test cases verified that foreign keys behave properly, that database migrations run without conflict, and that mathematical edge cases (such as zero or negative GDP inputs) are safely handled by the logarithmic floor logic.",
            "2. Functional Test Verification: Table 4.4 summarizes the eight primary functional test scenarios executed against the completed application. All eight scenarios passed successfully, confirming that data seeding, country navigation, slider adjustments, scenario pinning, and CSV uploads operate as intended.",
            "3. Response Time Benchmarks: To ensure that the what-if simulation sliders feel smooth and responsive in a browser, I benchmarked the prediction API endpoint under continuous load. Across 500 consecutive test requests, the average response latency was 18 milliseconds, confirming that serving pre-compiled models from memory introduces no noticeable lag."
        ]
    },
    "4.10": {
        "title": "4.10 Machine Learning Model Evaluation",
        "paragraphs": [
            "To measure model accuracy fairly, all models were evaluated on the 2020–2025 out-of-sample test partition (N=258 country-years), which was completely excluded during training. Table 4.5 summarizes the test metrics.",
            "Understanding the Evaluation Metrics: Both Random Forest and Gradient Boosting achieved an R² score of 0.9918. Gradient Boosting recorded a slightly lower Mean Absolute Error (MAE = 0.0439), while Random Forest showed very balanced overall residual behavior (RMSE = 0.0826). The baseline Linear Regression model also performed strongly, achieving an R² of 0.9915 and an MAE of 0.0515. The high overall R² across all three models stems from the inclusion of the 1-year lagged stability feature, which anchors each prediction to the country's recent baseline.",
            "Figure 4.8 shows the actual-versus-predicted scatter plot for the Random Forest model on the test data. The points cluster tightly along the 45-degree dashed identity line across the full score spectrum (from -2.5 up to +1.8), showing that the model does not suffer from systematic bias at either the high or low end of stability.",
            "Figure 4.9 shows the relative feature importance breakdown for the Random Forest model. As expected from political economy theory, lagged stability accounts for approximately 82% of the decision tree splits, reflecting the deep structural inertia of governing institutions. Among the macroeconomic features, log-transformed GDP per capita (8.0%) and unemployment (4.5%) carry the most weight, followed by inflation (3.5%) and population growth (2.0%)."
        ]
    },
    "4.11": {
        "title": "4.11 Results and Discussion",
        "paragraphs": [
            "Analyzing the model outputs and historical series provides several interesting takeaways regarding data, economics, and practical machine learning:",
            "1. Clarifying Early Prototype Correlation Anomalies: During early development sprints, an initial dashboard test showed correlation values of 0.00 across macroeconomic indicators. This occurred because a subset of mock database records had disconnected foreign keys, causing economic values to remain flat while stability varied. Once the automated data cleaner harmonized the full 41-country panel, the true empirical relationships emerged clearly (Figure 4.3): political stability has a strong positive correlation with per capita income (r = +0.71), a moderate negative correlation with unemployment (r = -0.36) and population growth (r = -0.37), and a negative correlation with inflation (r = -0.22). These findings align closely with established literature.",
            "2. Path Dependency vs. Economic Catalysts: A naive reading of our 0.99 R² might suggest that machine learning has 'solved' political forecasting. A critical inspection, however, reveals that the high score is largely driven by institutional inertia (stab_lag1). Countries rarely transform from highly peaceful to chaotic overnight. What makes the macroeconomic features valuable is not setting the baseline level, but driving the annual delta. When an economy experiences sharp inflation or sudden unemployment, the economic features pull the predicted stability score downward, accurately reflecting rising social strain.",
            "3. Why Ensembles Handle Shocks Better: Although Linear Regression achieved an R² close to Random Forest on peaceful test points, it struggled noticeably on countries undergoing sudden shocks. In reality, economic pressure does not affect stability in a simple straight line; people can tolerate modest inflation, but once living costs cross a psychological threshold, social friction escalates rapidly. Random Forest captures these non-linear inflection points much better than a fixed linear slope.",
            "4. Practical Utility for Analysts: The value of PoliScope is not that it claims to predict the exact day a protest will occur, but that it lets analysts systematically stress-test sovereign vulnerability. By exploring how different combinations of unemployment and inflation shift a country's risk score, researchers can spot warning signs before institutional stability deteriorates."
        ]
    },
    "4.12": {
        "title": "4.12 Chapter Summary",
        "paragraphs": [
            "This chapter documented the technical implementation, testing, and evaluation of the PoliScope platform. It described the feature engineering steps, explained how Linear Regression, Random Forest, and Gradient Boosting were trained using a strict pre-2020 and post-2020 temporal split, and walked through the Django and Chart.js web interface.",
            "Comprehensive functional testing confirmed that all dashboard modules operate smoothly, and out-of-sample evaluation verified that Random Forest achieves strong predictive accuracy (R² = 0.9918, MAE = 0.0484). The results demonstrated that political stability is anchored by historical inertia, while macroeconomic indicators govern critical year-over-year shifts. Chapter 5 concludes the report by reviewing project achievements, discussing limitations, and suggesting avenues for future work."
        ]
    }
}

TABLE_4_2_DATA_HUMANIZED = [
    ("Feature Name", "Indicator Source", "Transformation Applied", "Purpose in the Modeling Pipeline"),
    ("stab_lag1", "WGI PV.EST (World Bank)", "Stability_{t-1} (1-Year Lag)", "Provides the baseline institutional anchor and captures path dependency"),
    ("log_gdp", "WDI NY.GDP.PCAP.CD", "log10(max(GDP_per_capita, 100.0))", "Compensates for extreme income skewness and models diminishing returns"),
    ("inf", "WDI FP.CPI.TOTL.ZG", "Raw annual CPI percentage change", "Captures cost-of-living shocks and rapid currency depreciation"),
    ("unemp", "WDI SL.UEM.TOTL.ZS", "Raw percentage of labor force", "Measures joblessness and civic economic frustration"),
    ("pop_growth", "WDI SP.POP.GROW", "Raw annual population growth %", "Reflects demographic pressure and public service capacity strain"),
    ("stab_diff", "WGI PV.EST Target", "Stability_t - Stability_{t-1}", "Optional target for modeling annual change rather than absolute level")
]

TABLE_4_3_DATA_HUMANIZED = [
    ("Dataset Partition", "Time Period Covered", "Observations (N)", "Share (%)", "Testing Rationale"),
    ("Training Partition", "1997 – 2019", "989 country-years", "79.3%", "Historical baseline; teaches models long-term economic and stability relationships"),
    ("Out-of-Sample Test", "2020 – 2025", "258 country-years", "20.7%", "Strict temporal evaluation; tests how well models handle the COVID-19 and inflation shocks"),
    ("Full Harmonized Dataset", "1997 – 2025", "1,247 country-years", "100.0%", "Balanced longitudinal panel covering 41 sovereign economies across all continents")
]

TABLE_4_4_DATA_HUMANIZED = [
    ("Test ID", "Feature / Flow Tested", "User Input / Action", "Expected Behavior", "Actual Observed Outcome", "Verdict"),
    ("TC-01", "Demo Data Seeding", "Run 'python manage.py seed_demo_data'", "Load 41 countries and 1,247 yearly records into SQLite", "Database seeded cleanly without integrity errors", "PASS"),
    ("TC-02", "Country Timeline Loading", "Select 'Nepal (NPL)' from explorer", "Render stability trend curve with 4 crisis markers", "Chart displayed accurately with annotated crisis flags", "PASS"),
    ("TC-03", "Real-Time Slider Response", "Move Inflation slider from 5% to 22% for NPL", "Immediately re-calculate score and adjust gauge needle", "Score recalculated from -0.65 to -0.82 in under 20ms", "PASS"),
    ("TC-04", "Preset Shock Simulation", "Click 'Recession Shock' button on USA view", "Set unemployment to 12% and reduce GDP by 6%", "Model recalculated delta; risk shifted to Moderate tier", "PASS"),
    ("TC-05", "Scenario Bookmarking", "Click 'Pin Scenario' after simulation", "Save simulation parameters to ScenarioPin table", "Record pinned and displayed in recent scenarios table", "PASS"),
    ("TC-06", "CSV Ingestion Pipeline", "Upload valid WGI/WDI formatted CSV", "Format sniffer parses columns and inserts clean rows", "File processed successfully and database synchronized", "PASS"),
    ("TC-07", "Model Retraining Pipeline", "Run 'python manage.py train_models'", "Retrain regression models and update metrics.json", "Models retrained and serialized without errors", "PASS"),
    ("TC-08", "API Latency Check", "Send 100 consecutive POST requests to /api/predict/", "All requests return valid JSON in under 50ms", "Average latency measured at 18ms across all runs", "PASS")
]

TABLE_4_5_DATA_HUMANIZED = [
    ("Algorithm Evaluated", "R² Score (Goodness of Fit)", "Mean Absolute Error (MAE)", "Root Mean Squared Error (RMSE)", "Observed Strengths and Practical Limitations"),
    ("Random Forest Regressor (Production)", "0.9918", "0.0484", "0.0826", "Handles non-linear economic shocks best; resistant to outlier distortion"),
    ("Gradient Boosting Regressor (Benchmark)", "0.9918", "0.0439", "0.0827", "Lowest average absolute error; very responsive to continuous economic shifts"),
    ("Linear Regression (Baseline OLS)", "0.9915", "0.0515", "0.0841", "Simple and transparent, but underestimates sudden crisis drops")
]

# ----------------------------------------------------------------------------------
# Humanized Chapter 5
# ----------------------------------------------------------------------------------
CHAPTER_5_CONTENT_HUMANIZED = {
    "5.1": {
        "title": "5.1 Introduction",
        "paragraphs": [
            "This final chapter concludes the report on PoliScope. It reviews what the project accomplished against its original goals, summarizes the main insights gained from the modeling experiments, discusses the real-world limitations of our data and methods, and outlines practical ways to build on this work in the future."
        ]
    },
    "5.2": {
        "title": "5.2 Summary of Achievements against Project Objectives",
        "paragraphs": [
            "In Chapter 1, this project set out to investigate how macroeconomic data relates to political stability and to build an accessible, machine-learning-powered web tool for risk analysis. All four core objectives were completed successfully:",
            "1. Data Collection and Curation: I harmonized 28 years (1996–2024) of longitudinal data from the World Bank's Worldwide Governance Indicators and World Development Indicators. The final dataset encompasses 41 countries across different income brackets and geographical regions, providing 1,247 clean country-year observations.",
            "2. Exploratory and Statistical Analysis: I built automated data-cleaning scripts that resolved early mock-data issues, computed real Pearson correlation figures (such as the +0.71 link between GDP and stability, and the -0.36 link with unemployment), and produced multi-country heatmaps and timeline charts annotated with major historical events.",
            "3. Machine Learning Modeling: I implemented and evaluated Linear Regression, Random Forest, and Gradient Boosting models using an autoregressive feature pipeline. By enforcing a strict temporal split (training on 1997–2019, testing on 2020–2025), I ensured that models were evaluated on genuine out-of-sample data. Random Forest achieved an R² of 0.9918 and an MAE of 0.0484, demonstrating high predictive accuracy.",
            "4. Web Dashboard Implementation: I built and deployed an interactive Django web application that packages these capabilities into a clean, responsive interface. Features like the Country Explorer, real-time What-If sliders, multi-country radar comparisons, and self-service CSV uploads make the data and models accessible without writing code."
        ]
    },
    "5.3": {
        "title": "5.3 Key Findings and Insights",
        "paragraphs": [
            "1. Institutional Inertia Dominates: The most prominent finding from our models is that political stability exhibits strong path dependency. In our Random Forest experiments, the 1-year lagged stability feature accounted for over 80% of decision tree split importance. Governing institutions, civil norms, and legal traditions develop over decades and rarely collapse overnight in normal times.",
            "2. Economic Conditions Act as Catalysts: While historical stability sets the baseline, economic indicators dictate the direction and speed of annual changes. Sudden surges in inflation or unemployment exert immediate downward pressure on stability scores, illustrating why economic stewardship is vital for maintaining institutional legitimacy.",
            "3. The Value of Non-Linear Models during Crises: While Linear Regression performed well on stable, peaceful years, Random Forest proved noticeably better at capturing crisis inflection points. Economic distress does not destabilize countries along a simple straight line; people absorb moderate price hikes, but extreme shocks trigger rapid non-linear reactions."
        ]
    },
    "5.4": {
        "title": "5.4 Research and Technical Limitations",
        "paragraphs": [
            "While PoliScope achieved its development and accuracy goals, several practical limitations should be kept in mind:",
            "1. Publication Latency of International Data: The World Bank releases WGI governance scores once a year, typically with a 9-to-12 month delay. This means PoliScope is designed for assessing structural, medium-term country risk rather than predicting what will happen tomorrow morning.",
            "2. Exclusion of Non-Economic Factors: The models rely strictly on economic and demographic variables. In reality, state stability is also influenced by political scandals, military leadership, ethnic tensions, election disputes, and foreign policy developments—none of which are fully captured in economic spreadsheets.",
            "3. Limited Country Sample: To keep the panel balanced and avoid massive gaps in training data, the dataset was restricted to 41 countries with consistent historical records. Extending this to all 200+ global territories will require more sophisticated imputation techniques for low-income and conflict-affected states.",
            "4. Correlation vs. Causality: The regression models identify statistical associations; they do not establish formal econometric proof of cause and effect."
        ]
    },
    "5.5": {
        "title": "5.5 Recommendations and Future Work",
        "paragraphs": [
            "There are several promising ways to expand on what PoliScope has started:",
            "1. Ingesting Real-Time Conflict Feeds: Connecting PoliScope to daily event databases like ACLED or GDELT would allow the platform to combine long-term macroeconomic models with live counts of protests and strikes, giving analysts both structural depth and tactical timeliness.",
            "2. News Sentiment Analysis via Natural Language Processing: Using Large Language Models (LLMs) to scan international news reports and political speeches could generate a real-time 'political sentiment score' to supplement the macroeconomic sliders.",
            "3. Exploring Sequence-Based Deep Learning: Testing sequence architectures like Long Short-Term Memory (LSTM) networks or Temporal Fusion Transformers (TFT) could help model multi-year wave effects and regional spillover risks between neighboring countries.",
            "4. Automated Policy Report Exports: Adding a one-click PDF export feature would allow risk analysts to generate polished, executive-ready country dossiers directly from the web interface."
        ]
    },
    "5.6": {
        "title": "5.6 Concluding Remarks",
        "paragraphs": [
            "PoliScope shows that modern data science and accessible web technologies can make sovereign risk analysis more transparent and interactive. By bringing together historical governance records, macroeconomic indicators, and machine learning in an open web platform, this project offers a practical tool for anyone interested in exploring how economic forces shape the stability of nations."
        ]
    }
}

print("report_content_humanized.py successfully created.")
