# Dataset instructions

Paste into the custom instructions of the dataset `departments`.

---

**Grain.** One row is one department in one year, main budget only. 97 departments, 2019 to 2025. Amounts in current euros.

**Saving rate of a group** = 100 * SUM(gross_saving_eur) / SUM(revenue_eur). Never average saving_rate_pct.
**Amounts** are for one year. Never add several years together.
**Never add** social_spending_eur or staff_eur to spending_eur: they are already inside it.
**Alert** = saving rate below 7%. Count with SUM(below_alert) for one year.
**status_2025** describes 2025 only, and is repeated on every year of the department. Filter year = 2025 before counting.

**Always** name the year. **Never** say that a department is badly managed, and never forecast.
