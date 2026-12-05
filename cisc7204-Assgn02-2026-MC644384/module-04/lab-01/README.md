# Interactive charts with Plotly

Module 04, Lab 01. Selected results from Wang Haoyu's submitted Jupyter notebook for CISC7204 Assignment 02.

IBM Skills Network provided the lab template. This results page documents the work completed for class. The complete submitted notebook is in Moodle.

![Saved plot 1 from the submitted lab](result-1.png)

![Saved plot 6 from the submitted lab](result-2.png)

![Saved plot 12 from the submitted lab](result-3.png)

![Saved plot 17 from the submitted lab](result-4.png)

### Interpretations from the submission

- The points are the first 60 complete distance/air-time pairs in the downloaded course flight file. Distance is in miles and air time in minutes. This selected subset demonstrates chart construction and is not representative of all flights.
- The line aggregates flight records by calendar month across all years in the supplied file. It is a monthly distribution of this extract, not bicycle sales or one specific year.
- The five bars are the largest destination-state flight totals in the downloaded course extract. They are counts in this extract, not population-adjusted rates.
- The histogram shows the frequency distribution of nonmissing air-time observations. Its bars count records in the supplied extract.
- Bubble area encodes the flight count for each of the five leading destination states in this extract. These are counts rather than crime rates.
- Each sector shows the share of flights in a distance group within this downloaded dataset.
- The inner ring groups flights by calendar month; the outer ring splits each month by destination state. Sector values sum the Flights column.
- In the fixed 500-record sample, CA has 68 flights. VT has no record in this sample; several other states have one. The colored segments identify reporting airlines.
- The histogram counts observed arrival-delay values; negative values mean early arrival. Missing values are excluded and their count is printed above. Bin counts depend on the displayed bin boundaries.
- This teacher-specified exercise sums the numeric Month values within each DistanceGroup. The slices therefore encode a month-number-weighted total, not flight proportions for February or any other month. A valid count-based distance-group pie is shown in Exercise I.

### Data sources

- [Course data file 1](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/airline_data.csv)
