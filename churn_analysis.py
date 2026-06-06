"""
churn_analysis.py

Beginner-friendly script to analyze customer churn using Pandas and Matplotlib.
Generates and saves charts, prints summary statistics and business insights.

Usage:
    python churn_analysis.py

Requires: pandas, matplotlib
"""

import pandas as pd
import matplotlib.pyplot as plt


def load_data(path):
    """Load CSV into a pandas DataFrame."""
    return pd.read_csv(path)


def summarize(df):
    """Print basic summary statistics for the dataset."""
    print("\n=== Data Sample ===")
    print(df.head())

    print("\n=== Summary Statistics ===")
    print(df.describe(include='all'))


def churn_counts(df):
    """Count churned vs active customers and return counts."""
    counts = df['Churn'].value_counts()
    print("\n=== Churn Counts ===")
    print(counts)
    return counts


def averages_for_churn(df):
    """Calculate averages for churned customers."""
    churned = df[df['Churn'] == 'Yes']
    avg_login = churned['LoginFrequency'].mean()
    avg_tickets = churned['SupportTickets'].mean()
    print("\n=== Averages for Churned Customers ===")
    print(f"Average Login Frequency (churned): {avg_login:.2f}")
    print(f"Average Support Tickets (churned): {avg_tickets:.2f}")
    return avg_login, avg_tickets


def identify_patterns(df):
    """Identify simple patterns related to churn.

    We compare means of numeric columns grouped by churn label.
    This gives beginners an intuition about which features differ.
    """
    print("\n=== Patterns by Churn ===")
    grouped = df.groupby('Churn').agg({
        'SubscriptionMonths': 'mean',
        'LoginFrequency': 'mean',
        'SupportTickets': 'mean'
    }).round(2)
    print(grouped)

    # Create a simple bucket for subscription length to show churn rate by duration
    bins = [0, 3, 12, df['SubscriptionMonths'].max() + 1]
    labels = ['Short(<=3)', 'Medium(4-12)', 'Long(>12)']
    df['SubDurationBucket'] = pd.cut(df['SubscriptionMonths'], bins=bins, labels=labels, right=False)

    churn_rate_by_bucket = df.groupby('SubDurationBucket')['Churn'].apply(lambda x: (x=='Yes').mean()).round(2)
    print("\nChurn rate by subscription duration bucket:")
    print(churn_rate_by_bucket)

    return grouped, churn_rate_by_bucket


def plot_and_save(df):
    """Generate required charts and save them as PNG files."""
    # 1) Churn Distribution Chart (pie)
    churn_counts = df['Churn'].value_counts()
    plt.figure(figsize=(6,6))
    plt.pie(churn_counts, labels=churn_counts.index, autopct='%1.1f%%', startangle=90, colors=['#4CAF50','#F44336'])
    plt.title('Churn Distribution')
    plt.savefig('churn_distribution.png')
    plt.close()

    # 2) Login Frequency vs Churn (boxplot)
    plt.figure(figsize=(6,4))
    df.boxplot(column='LoginFrequency', by='Churn')
    plt.suptitle('')  # tidy up default title
    plt.title('Login Frequency by Churn')
    plt.xlabel('Churn')
    plt.ylabel('Login Frequency (per month)')
    plt.savefig('login_vs_churn.png')
    plt.close()

    # 3) Support Tickets vs Churn (bar of averages)
    support_avg = df.groupby('Churn')['SupportTickets'].mean()
    plt.figure(figsize=(6,4))
    support_avg.plot(kind='bar', color=['#4CAF50','#F44336'])
    plt.title('Average Support Tickets by Churn')
    plt.ylabel('Average Support Tickets')
    plt.xlabel('Churn')
    plt.xticks(rotation=0)
    plt.savefig('support_vs_churn.png')
    plt.close()

    print("\nCharts saved: churn_distribution.png, login_vs_churn.png, support_vs_churn.png")


def print_insights(grouped, churn_rate_by_bucket):
    """Print business insights and recommendations for stakeholders."""
    print("\n=== Business Insights ===")
    print("- Customers with low login frequency are more likely to churn.")
    print("- Customers with more support tickets have a higher churn rate (may indicate dissatisfaction).")
    print("- Short subscription duration increases churn probability; new customers are at higher risk.")
    print("\nData-driven numbers (rounded):")
    print(grouped)
    print("\nChurn rate by subscription bucket:")
    print(churn_rate_by_bucket)

    print("\nRecommendations:")
    print("- Target low-login users with engagement emails and incentives.")
    print("- Improve onboarding and support quality to lower support-ticket-driven churn.")
    print("- Offer short-term discounts or tutorials for new customers to increase early retention.")


def main():
    # Load the dataset from the same folder as this script
    df = load_data('customer_churn.csv')

    # Show summary and basic statistics
    summarize(df)

    # Counts and averages
    churn_counts(df)
    avg_login, avg_tickets = averages_for_churn(df)

    # Identify patterns
    grouped, churn_rate_by_bucket = identify_patterns(df)

    # Generate charts and save as PNG files
    plot_and_save(df)

    # Print business insights and recommendations
    print_insights(grouped, churn_rate_by_bucket)


if __name__ == '__main__':
    main()
