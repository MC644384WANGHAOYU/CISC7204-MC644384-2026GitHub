# Folium markers and choropleth maps

Module 03, Lab 02. Selected results from Wang Haoyu's submitted Jupyter notebook for CISC7204 Assignment 02.

IBM Skills Network provided the lab template. This results page documents the work completed for class. The complete submitted notebook is in Moodle.

### Saved table preview

```text
          Country Continent           Region             DevName  1980  1981  \
0     Afghanistan      Asia    Southern Asia  Developing regions    16    39
1         Albania    Europe  Southern Europe   Developed regions     1     0
2         Algeria    Africa  Northern Africa  Developing regions    80    67
3  American Samoa   Oceania        Polynesia  Developing regions     0     1
4         Andorra    Europe  Southern Europe   Developed regions     0     0

   1982  1983  1984  1985  ...  2005  2006  2007  2008  2009  2010  2011  \
0    39    47    71   340  ...  3436  3009  2652  2111  1746  1758  2203
1     0     0     0     0  ...  1223   856   702   560   716   561   539
2    71    69    63    44  ...  3626  4807  3623  4005  5393  4752  4325
3     0     0     0     0  ...     0     1     0     0     0     0     0
4     0     0     0     0  ...     0     1     1     0     0     0     0

   2012  2013  Total
0  2635  2004  58639
1   620   603  15699
2  3774  4331  69439
3     0     0      6
4     1     1     15

[5 rows x 39 columns]
```

The lab builds a base map, overlays geocoded incident markers and uses country boundaries for a choropleth of immigration to Canada. Download the saved map and open it in a browser to inspect the choropleth.

[Saved interactive map](canada-immigration-map.html)

### Data sources

- [Course data file 1](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/Canada.csv)
- [Course data file 2](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/Police_Department_Incidents_-_Previous_Year__2016_.csv)
- [Course data file 3](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/world_countries.json)
