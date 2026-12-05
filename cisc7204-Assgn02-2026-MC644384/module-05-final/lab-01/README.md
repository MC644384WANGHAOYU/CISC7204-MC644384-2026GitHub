# Automobile sales and recessions

Module 05-FINAL, Lab 01. Selected results from Wang Haoyu's submitted Jupyter notebook for CISC7204 Assignment 02.

IBM Skills Network provided the lab template. This results page documents the work completed for class. The complete submitted notebook is in Moodle.

![Saved plot 1 from the submitted lab](result-1.png)

![Saved plot 5 from the submitted lab](result-2.png)

![Saved plot 8 from the submitted lab](result-3.png)

![Saved plot 12 from the submitted lab](result-4.png)

### Interpretations from the submission

- Across non-recession annual means in the downloaded teaching dataset, sales and advertising have a Pearson correlation of approximately -0.069. This weak linear association does not establish an advertising effect.
- Mean sales are lower in recession rows for every vehicle type in this teaching dataset. Relative declines are about 76.3% for Sports and 74.7% for ExecutiveCar; these are descriptive comparisons, not estimated causal effects.
- Mean GDP values in the supplied file are approximately 39.96 in recession rows and 40.28 otherwise. The corresponding standard deviations are approximately 15.12 and 16.62; this file does not support the claim that recession GDP is more volatile. The source describes the variable as GDP per capita in USD, but the teaching values should not be treated as verified national accounts.
- Average non-recession sales are highest in December (about 9,729) and lowest in January (about 1,254) in this course dataset. April is not the second-highest month. The bubble plot illustrates the supplied seasonality-weight field; it does not identify a causal seasonal effect.
- Within recession rows, Pearson correlation with sales is about -0.050 for the synthetic Consumer_Confidence index and -0.167 for price. These weak negative associations do not support a strong positive confidence effect or a causal explanation of purchasing behavior.
- The pie compares aggregate advertising totals over groups with unequal numbers of observations. It does not by itself establish company budget policy or expenditure per month.
- SmallFamilyCar has the largest aggregate advertising expenditure in recession rows (264,394.9), followed by MediumFamilyCar (256,663.4) and SuperMiniCar (235,221.0). The chart describes the downloaded teaching file; it cannot establish the wisdom or motivation of a real company decision.
- The lines summarize average sales at each recorded unemployment rate by vehicle type. They do not establish a universal threshold at 3% or a causal consumer-priority mechanism.

### Data sources

- [Course data file 1](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/us-states.json)
- [Course data file 2](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/d51iMGfp_t0QpO30Lym-dw/automobile-sales.csv)
