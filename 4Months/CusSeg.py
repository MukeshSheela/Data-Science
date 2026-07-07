"""
=========================================================
PROJECT: Customer Segmentation using Machine Learning
=========================================================
"""

# ======================================================
# IMPORT LIBRARIES
# ======================================================

import os
import warnings
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler

from sklearn.cluster import (
    KMeans,
    AgglomerativeClustering,
    DBSCAN
)

from sklearn.metrics import silhouette_score

warnings.filterwarnings("ignore")

# ======================================================
# CREATE OUTPUT FOLDER
# ======================================================

os.makedirs("outputs", exist_ok=True)

# ======================================================
# DATASET GENERATION
# ======================================================

def generate_dataset(records=5000):

    np.random.seed(42)

    cities = [
        "Delhi",
        "Mumbai",
        "Jaipur",
        "Pune",
        "Bangalore",
        "Hyderabad",
        "Chennai",
        "Kolkata",
        "Ahmedabad",
        "Lucknow"
    ]

    categories = [
        "Electronics",
        "Fashion",
        "Groceries",
        "Home Decor",
        "Sports"
    ]

    genders = ["Male", "Female"]

    marital_status = [
        "Single",
        "Married",
        "Divorced"
    ]

    df = pd.DataFrame({

        "Customer_ID":
            range(10001, 10001 + records),

        "Age":
            np.random.randint(18, 70, records),

        "Gender":
            np.random.choice(
                genders,
                records
            ),

        "Annual_Income":
            np.random.randint(
                20000,
                200000,
                records
            ),

        "Spending_Score":
            np.random.randint(
                1,
                101,
                records
            ),

        "Purchase_Frequency":
            np.random.randint(
                1,
                50,
                records
            ),

        "Product_Category":
            np.random.choice(
                categories,
                records
            ),

        "City":
            np.random.choice(
                cities,
                records
            ),

        "Marital_Status":
            np.random.choice(
                marital_status,
                records
            ),

        "Customer_Tenure":
            np.random.randint(
                1,
                15,
                records
            ),

        "Online_Purchase_Percentage":
            np.random.randint(
                1,
                101,
                records
            )

    })

    df.to_csv(
        "customer_data.csv",
        index=False
    )

    print("Dataset Created Successfully")

    return df


# ======================================================
# DATA CLEANING
# ======================================================

def clean_data(df):

    print("\nRemoving Duplicates...")
    df.drop_duplicates(inplace=True)

    print("\nHandling Missing Values...")

    for col in df.columns:

        if df[col].dtype == "object":

            df[col].fillna(
                df[col].mode()[0],
                inplace=True
            )

        else:

            df[col].fillna(
                df[col].median(),
                inplace=True
            )

    return df


# ======================================================
# OUTLIER REMOVAL
# ======================================================

def remove_outliers(df):

    numeric_cols = df.select_dtypes(
        include=np.number
    ).columns

    for col in numeric_cols:

        if col == "Customer_ID":
            continue

        q1 = df[col].quantile(0.25)
        q3 = df[col].quantile(0.75)

        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        df = df[
            (df[col] >= lower)
            &
            (df[col] <= upper)
        ]

    return df


# ======================================================
# FEATURE ENGINEERING
# ======================================================

def feature_engineering(df):

    df["Income_Per_Purchase"] = (
        df["Annual_Income"] /
        (df["Purchase_Frequency"] + 1)
    )

    df["Customer_Value"] = (
        df["Annual_Income"] *
        df["Spending_Score"]
    )

    return df


# ======================================================
# ENCODING
# ======================================================

def encode_features(df):

    encoder = LabelEncoder()

    categorical_cols = [

        "Gender",
        "Product_Category",
        "City",
        "Marital_Status"

    ]

    for col in categorical_cols:

        df[col] = encoder.fit_transform(
            df[col]
        )

    return df


# ======================================================
# EDA VISUALIZATIONS
# ======================================================

def create_visualizations(df):

    sns.histplot(
        df["Annual_Income"],
        kde=True
    )

    plt.title(
        "Income Distribution"
    )

    plt.savefig(
        "outputs/histogram_income.png"
    )

    plt.close()

    sns.boxplot(
        x=df["Annual_Income"]
    )

    plt.title(
        "Income Boxplot"
    )

    plt.savefig(
        "outputs/boxplot_income.png"
    )

    plt.close()

    sns.scatterplot(
        x="Annual_Income",
        y="Spending_Score",
        data=df
    )

    plt.savefig(
        "outputs/income_vs_spending.png"
    )

    plt.close()

    sns.scatterplot(
        x="Age",
        y="Spending_Score",
        data=df
    )

    plt.savefig(
        "outputs/age_vs_spending.png"
    )

    plt.close()

    plt.figure(
        figsize=(12, 8)
    )

    sns.heatmap(
        df.corr(
            numeric_only=True
        ),
        annot=True,
        cmap="coolwarm"
    )

    plt.title(
        "Correlation Heatmap"
    )

    plt.savefig(
        "outputs/heatmap.png"
    )

    plt.close()

    pair_cols = [

        "Age",
        "Annual_Income",
        "Spending_Score",
        "Purchase_Frequency"

    ]

    sns.pairplot(
        df[pair_cols]
    )

    plt.savefig(
        "outputs/pairplot.png"
    )

    plt.close()


# ======================================================
# SCALING
# ======================================================

def scale_data(df):

    scaler = StandardScaler()

    X = scaler.fit_transform(

        df.drop(
            "Customer_ID",
            axis=1
        )

    )

    return X


# ======================================================
# ELBOW METHOD
# ======================================================

def elbow_method(X):

    wcss = []

    for i in range(2, 11):

        model = KMeans(
            n_clusters=i,
            random_state=42
        )

        model.fit(X)

        wcss.append(
            model.inertia_
        )

    plt.plot(
        range(2, 11),
        wcss,
        marker="o"
    )

    plt.xlabel("Clusters")
    plt.ylabel("WCSS")
    plt.title("Elbow Method")

    plt.savefig(
        "outputs/elbow_method.png"
    )

    plt.close()


# ======================================================
# SILHOUETTE SCORE
# ======================================================

def silhouette_analysis(X):

    scores = []

    for i in range(2, 11):

        model = KMeans(
            n_clusters=i,
            random_state=42
        )

        labels = model.fit_predict(X)

        score = silhouette_score(
            X,
            labels
        )

        scores.append(score)

    plt.plot(
        range(2, 11),
        scores,
        marker="o"
    )

    plt.title(
        "Silhouette Score"
    )

    plt.savefig(
        "outputs/silhouette_score.png"
    )

    plt.close()


# ======================================================
# KMEANS
# ======================================================

def apply_kmeans(df, X):

    model = KMeans(
        n_clusters=4,
        random_state=42
    )

    labels = model.fit_predict(X)

    df["KMeans_Cluster"] = labels

    return df


# ======================================================
# HIERARCHICAL
# ======================================================

def apply_hierarchical(df, X):

    model = AgglomerativeClustering(
        n_clusters=4
    )

    labels = model.fit_predict(X)

    df["Hierarchical_Cluster"] = labels

    return df


# ======================================================
# DBSCAN
# ======================================================

def apply_dbscan(df, X):

    model = DBSCAN(
        eps=1.5,
        min_samples=10
    )

    labels = model.fit_predict(X)

    df["DBSCAN_Cluster"] = labels

    return df


# ======================================================
# CLUSTER VISUALIZATION
# ======================================================

def cluster_plot(df):

    sns.scatterplot(
        x="Annual_Income",
        y="Spending_Score",
        hue="KMeans_Cluster",
        palette="Set1",
        data=df
    )

    plt.title(
        "Customer Segments"
    )

    plt.savefig(
        "outputs/kmeans_clusters.png"
    )

    plt.close()


# ======================================================
# CUSTOMER PERSONAS
# ======================================================

def customer_personas():

    print("\nCUSTOMER PERSONAS")

    print("""
1. Premium Customers
   - High Income
   - High Spending
   - Frequent Purchases

2. Budget Buyers
   - Low Income
   - Low Spending

3. Frequent Shoppers
   - High Purchase Frequency

4. Occasional Customers
   - Rare Purchases
    """)


# ======================================================
# BUSINESS INSIGHTS
# ======================================================

def business_insights():

    print("\nBUSINESS INSIGHTS")

    print("""
1. Launch VIP Memberships

2. Provide Discount Coupons

3. Use Cross-Selling Campaigns

4. Increase Retention
   through Loyalty Programs

5. Personalized Marketing
   for each segment

6. Revenue Growth
   through Upselling
    """)


# ======================================================
# MAIN FUNCTION
# ======================================================

def main():

    print("="*60)
    print("CUSTOMER SEGMENTATION PROJECT")
    print("="*60)

    df = generate_dataset()

    df = clean_data(df)

    df = remove_outliers(df)

    df = feature_engineering(df)

    create_visualizations(df)

    df = encode_features(df)

    X = scale_data(df)

    elbow_method(X)

    silhouette_analysis(X)

    df = apply_kmeans(df, X)

    df = apply_hierarchical(df, X)

    df = apply_dbscan(df, X)

    cluster_plot(df)

    df.to_csv(
        "customer_segmented_data.csv",
        index=False
    )

    print(
        "\nSegmented Dataset Saved."
    )

    print(
        "\nKMeans Silhouette Score:"
    )

    print(
        silhouette_score(
            X,
            df["KMeans_Cluster"]
        )
    )

    customer_personas()

    business_insights()

    print(
        "\nProject Completed Successfully"
    )


# ======================================================
# EXECUTION
# ======================================================

if __name__ == "__main__":
    main()