# Traps in the public file

| Trap | What goes wrong | Figures |
|---|---|---|
| Lines that contain each other | "Total spending", "staff" and "social spending" sit side by side. Adding the column counts the same euro many times | **1,123 bn €** instead of 76.3 bn € of operating spending in 2025 |
| Paris in 2019 | The city and the department merged. The whole city budget enters the file | Spending seems to rise by **8.4%** in 2019; without Paris, by 1.3% |
| Two types of budget | Annexed budgets exchange money with the main one | Only the main budget is used here |
| Income support paid by the State | In a few departments the State took this spending back, so the line is empty | An empty line is not a saving. Do not rank departments on it |
| A tax replaced by another | A share of national VAT replaced local taxes in 2021 and 2023 | VAT income "rises" by 5.5 bn € from 2022 to 2024 without making departments richer by that amount |

The first trap is the most likely for an AI agent. Asked for "total spending in 2025", it can add the column and give a figure almost 15 times too high, in a perfect sentence. The dataset I built removes the possibility: one row per department and year, one column per measure.
