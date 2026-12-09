# Data-Visualization
Restaurant Tips Data Visualization using Matplotlib and Seaborn
# Restaurant Tips - Data Visualization

InternCircle Internship | Data Science & AI | Project 02

## Objective
To analyse restaurant billing and tipping patterns using Matplotlib and Seaborn.

## Dataset
Seaborn Tips Dataset containing 244 records and 7 columns.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- VS Code

## Research Questions
1. How are restaurant bills distributed?
2. How do tips vary across different days?
3. Are larger bills associated with larger tips?
4. Which numerical variables are strongly correlated?
5. Which day has the highest average tip?

## Visualizations and Findings

### Histogram
The middle 50% of restaurant bills range from $13.35 to $24.13.

![Histogram](charts/histogram.png)

### Box Plot
Sunday has the highest median tip of $3.15.

![Box Plot](charts/boxplot.png)

### Scatter Plot
Larger bills tend to be associated with larger tips.

![Scatter Plot](charts/scatterplot.png)

### Correlation Heatmap
Total bill and tip amount have the strongest correlation among different numerical variables at 0.68.

![Heatmap](charts/heatmap.png)

### Bar Chart
Sunday has the highest average tip of $3.26, while Friday has the lowest at $2.73.

![Bar Chart](charts/bar_chart.png)

## Combined Dashboard

![Dashboard](charts/tips_dashboard.png)

## How to Run

```bash
pip install -r requirements.txt
python main.py
```

## Conclusion
The analysis demonstrates restaurant billing and tipping patterns through statistical visualization. Positive correlation indicates an association but does not establish causation.
