# Power BI dashboard build (new companion guide)

1. Open Power BI Desktop → Get Data → Text/CSV → outputs/customer_clean.csv.
2. Name the table customer. Verify purchase_amount, age and previous_purchases are whole numbers and review_rating is decimal.
3. Create these measures (Modeling → New measure):

```DAX
Total Purchase Value = SUM(customer[purchase_amount])
Customer Count = DISTINCTCOUNT(customer[customer_id])
Avg Purchase Value = DIVIDE([Total Purchase Value], COUNTROWS(customer))
Subscriber Count = CALCULATE([Customer Count], customer[subscription_status] = "Yes")
Subscriber Rate = DIVIDE([Subscriber Count], [Customer Count])
Discount Rate = DIVIDE(CALCULATE(COUNTROWS(customer), customer[discount_applied] = "Yes"), COUNTROWS(customer))
```

Format value measures in USD and rates as percentages.
4. Build a page with a white background and blue/teal accents.
   - Four cards: total purchase value, customer count, average purchase value, subscriber rate.
   - Bar chart: category vs total purchase value.
   - Clustered column: age_group vs average purchase value, legend subscription_status.
   - Column chart: loyalty_segment vs subscriber rate.
   - Matrix: season rows, category columns, total purchase value values.
   - Slicers: season, category, age_group, subscription_status.
5. Validate unfiltered cards against outputs/metrics.json and save the new file as retail_customer_dashboard.pbix.

The reference/upstream_dashboard.pbix is the original author's file, not a newly built or verified report. A local Windows Power BI Desktop session is required to complete this guide and validate its visuals.
