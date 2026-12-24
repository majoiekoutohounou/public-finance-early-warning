# Prompt to generate the dashboard

Ask for the preview of the plan first. Correct it, then generate.

---

Create an analysis from the dataset departments for an adviser who follows the finances of French departments. It must help decide which ones to review first.

Measure: saving rate = 100 * sum(gross_saving_eur) / sum(revenue_eur), 1 decimal. Compute the sums before dividing. Never average saving_rate_pct.

Sheet 1, "Is the recovery real?":
- three KPIs for 2025: saving rate, number of departments below the alert, gross saving in billion euros;
- a line chart of gross saving by year and a line chart of property_tax_eur by year, same size, side by side, titled "Savings" and "Property transfer tax";
- a bar chart of sum(below_alert) by year.

Sheet 2, "Who to review":
- a bar chart of the number of departments by status_2025, year = 2025;
- a table for 2025: department, saving rate, property tax, debt, status_2025, sorted by saving rate, lowest first.

Filters: region, area_type. One accent color. No pie chart, no map colored by "good" and "bad".

---

**Check before publishing:** 2025 shows 9.1%, 21 departments, 7.63 bn €; the bars by year read 3, 5, 1, 1, 12, 42, 21.
