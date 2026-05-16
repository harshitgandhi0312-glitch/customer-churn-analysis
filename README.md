# Customer Churn Analytics Dashboard

## Project Overview

This project analyzes customer churn behavior using Python and Power BI. The goal was to identify customer retention patterns, revenue impact, and churn risk factors through exploratory data analysis and interactive dashboard visualizations.

## Business Problem

Customer churn is a major challenge for subscription-based businesses. This project helps identify:

- Which customers are more likely to churn
- Revenue impact of churn
- High-risk customer segments
- Contract and payment behavior patterns
- Regional churn trends

## Tools & Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Power BI
- VS Code
- GitHub

## Dataset Features

The dataset includes:

- Customer demographics
- Contract types
- Payment methods
- Monthly charges
- Total charges
- Satisfaction scores
- Number of complaints
- Late payments
- Customer churn status

## Key KPIs

- Total Customers
- Churn Rate %
- Total Revenue
- Average Satisfaction Score

## Dashboard Features

The Power BI dashboard includes:

- KPI summary cards
- Contract type churn analysis
- Customer segment analysis
- Region-wise churn insights
- Payment method distribution
- Interactive slicers and filters

## Key Insights

- Month-to-month contracts showed the highest churn rate
- Long-term contracts had better customer retention
- High-value customers contributed significantly to revenue
- Certain regions experienced higher churn patterns
- Customer segmentation helped identify risky customer groups

## Dashboard Preview

![Dashboard Screenshot](screenshots/dashboard_preview.png)

## Project Structure

customer-churn-analysis/
│
├── data/
├── powerbi/
├── screenshots/
├── main.py
├── README.md
└── requirements.txt

## How to Run

1. Clone the repository
2. Install required Python libraries
3. Run the Python analysis script
4. Open the Power BI dashboard file

```bash
pip install -r requirements.txt
python main.py


## Future Improvements

- Add machine learning churn prediction
- Deploy dashboard using Power BI Service
- Build interactive Streamlit web application
- Add advanced customer retention analytics