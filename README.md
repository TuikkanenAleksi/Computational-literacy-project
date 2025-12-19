# Birthrate Discourse and Fertility Decline in Finland (1910–1930)

This project examines the relationship between demographic change and public discourse in Finland between 1910 and 1930 by combining historical fertility statistics with normalized newspaper word frequencies.

The goal is to explore whether declining fertility rates are accompanied by increased discussion of birth and fertility-related concepts in printed media.

---

## Research Question

Does the decline in Finnish fertility rates during 1910–1930 coincide with an increase in newspaper mentions related to birth and fertility?

This project does **not** claim causality. It is an exploratory, descriptive analysis of parallel historical trends.

---

## Data Sources

### 1. Newspaper Word Frequencies
- Source:  [Korp](https://www.kielipankki.fi/korp/#?cqp=%5B%5D&corpus=)
- Corpus called "Kansalliskirjaston lehtikokoelman (KLK) suomenkieliset lehdet, versio 2 (225)"
- Words used: 3 different queries were done in Korp for the words that were of interest.
  - First the "laajenettu haku" option was used and by word (sana). to with search terms of *Syntyväisyys* AND *syntyväisyys* AND *Syntyneisyys* and *syntyneisyys*. The result of this query is the file old_words.py
  - Then a more sophisticated search was carried out by using the CQP-query.
1.
```
       [word="syntyneisyy.*"
 & (int(_.text_datefrom) >= 19100101)
 & (int(_.text_dateto) <= 19301231)]
 
```
2.
```
[word="syntyväis.*"
 & (int(_.text_datefrom) >= 19100101)
 & (int(_.text_dateto) <= 19301231)]

```
- The results of the 2 queries are called syntyneisyy.csv and syntyväis.csv 
- Data aggregated yearly
- Counts normalized using total token counts per year 
- Lemmatization of "Syntyväisyys" gave only one variant "syntyväisyys" but lemmatization
of "Syntyneisyys" gave 27 variants in Korp. Word based search starting with "syntyväis" resulted in more variants.
and therefore that was the chosen method.

### 2. Total Token Counts
- Source: [Korp](https://www.kielipankki.fi/korp/#?cqp=%5B%5D&corpus=)
- Used to normalize word frequencies per million tokens
- Obtained by searching from the same corpus year by year with only a restriction being time.

### 3. Fertility Data
- Source: [Tilastokeskus](https://pxdata.stat.fi/PxWeb/pxweb/fi/StatFin/StatFin__synt/statfin_synt_pxt_12dt.px/)
- Variable: *Kokonaishedelmällisyysluku* (Total Fertility Rate)
- Interpretation: Estimated number of children per woman over her lifetime

---

## Project Structure

```
Computational_literacy_project/
│
├── code/
│   ├── analysis.py        # Data processing script
│   └── plotter.py         # Plotting script
│
├── data/
│   ├── wordcount.csv      # Original word counts
│   ├── syntyneisyy.csv    # New dataset (expanded word forms)
│   ├── syntyväis.csv      # New dataset (expanded word forms)
│   ├── fertility.csv      # Fertility rate data
│   ├── tokens_per_year.csv # Total token counts per year
│   └── final_data_normalized_1910_1930_separate_old_new.csv # Processed merged data
│
├── plots/                 # Output folder for generated plots
└── README.md

```

---

## Data Processing Pipeline

### Steps

1. Aggregate word frequencies across all texts per year for **old** and **new** datasets separately (`wordcount.csv` for old, `syntyneisyy.csv` + `syntyväis.csv` for new combined).  
2. Filter all data to the period **1910–1930**.  
3. Merge fertility statistics by year (`fertility.csv`).  
4. Merge total token counts by year (`tokens_per_year.csv`).  
5. Normalize word frequencies per million tokens **separately** for old and new datasets.  
6. Export final analytical dataset to `final_data_normalized_1910_1930_separate_old_new.csv`.  

### Final Dataset Structure

The exported dataset contains the following columns:

- `year` — Year of publication  
- `fertility_rate` — Fertility rate for that year  
- `freq_old` — Normalized word frequency (per million tokens) from the original dataset  
- `freq_new` — Normalized word frequency (per million tokens) from the combined new datasets (`syntyneisyy` + `syntyväis`)


---

## Visualizations

4 plots were reproduced by the plotter.py from the cleaned and normalized data created by analysis.py:

1. **Single-axis plot**
   - Fertility rate over time (1910–1930)

2. **Dual-axis plot**
   - Fertility rate (left axis)
   - Normalized word frequency (right axis)
   - There are 2 versions of this plot, one with the normalized frequency from the simple Korp search and another from the more sophisticated one
3. **Comparison between the 2 frequencies plot**
   - Normalized word frequency for the y-axis
   - Compares the old vs new frequency results

Historical reference markers are included:
- Finnish Civil War (1918)

Additional historical events (e.g. surveys, economic shifts) may be discussed in interpretation but are not overplotted to avoid visual overload.
### Observations
#### Civil war of 1918
An explicit question of interest was whether discussion of natality increased during periods of social stress, particularly immediately following the 1918 Civil War, when national vitality and recovery were pressing concerns. 

The analysis shows a slight **downturn in birthrate-related vocabulary in newspaper coverage during the
immediate post-war years**, suggesting that public discourse did not intensify around natality at this time.
This finding indicates that the initial hypothesis, that discussion would increase during demographic or societal stress,
was not supported. It highlights the importance of empirical investigation even when historical intuition might suggest otherwise.
#### Regex variants
The two different ways of querying data from Korp resulted in a roughly similar graph with a clear partition
at the tail-end of the observed timeperiod. 

---

## Methodological Notes

- Word frequencies are normalized to account for corpus growth over time
- Dual-axis plots are used cautiously for comparison of trends, not absolute values
- No causal claims are made
- Temporal alignment is strictly yearly

---

## Limitations

- Newspaper language reflects editorial and institutional voices, not private opinion
- Semantic drift of terms is not modeled
- No lag analysis is included
- Results are descriptive, not inferential
- Swedish language not incorporated into the analysis.
- Newspapers were sometimes refering to birthrates in other nations
- OCR-limitations affect the noisiness of the data and make the earlier years especially prone to error  


## Requirements

- Python 3.x
- pandas
- matplotlib
- seaborn
- 

---

## Author Notes

This project was developed as part of a computational humanities / computational literacy context, emphasizing transparency, reproducibility, and methodological caution.

All scripts are designed to be run from the `code/` directory.
First run the analysis.py and then the plotter.py to get the plots in plots directory.
ChatGPT GPT-5 model was used to aid in the analysis and Pycharm was used as the IDE for Python

---