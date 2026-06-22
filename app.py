import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Data Cleaning & Reporting Automation",
    page_icon="🧹",
    layout="wide"
)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("🧹 Dashboard Menu")

st.sidebar.info("""
### Features

✅ Dataset Preview

✅ Dataset Information

✅ Data Types

✅ Missing Value Analysis

✅ Duplicate Detection

✅ Data Cleaning

✅ Cleaning Report

✅ Visualizations

✅ Download Cleaned Dataset
""")

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🧹 Data Cleaning & Reporting Automation")

st.markdown("### Netflix Movies and TV Shows Dataset")

# --------------------------------------------------
# LOAD DATASET
# --------------------------------------------------

df = pd.read_csv("netflix_titles.csv")

# --------------------------------------------------
# DATASET PREVIEW
# --------------------------------------------------

st.subheader("Dataset Preview")

st.dataframe(df)

# --------------------------------------------------
# DATASET SHAPE
# --------------------------------------------------

st.subheader("Dataset Shape")

col1, col2 = st.columns(2)

with col1:
    st.metric("Rows", df.shape[0])

with col2:
    st.metric("Columns", df.shape[1])

# --------------------------------------------------
# DATASET INFORMATION
# --------------------------------------------------

st.subheader("Dataset Information")

col1, col2 = st.columns(2)

with col1:
    st.write("**Number of Rows:**", df.shape[0])
    st.write("**Number of Columns:**", df.shape[1])

with col2:
    st.write("**Column Names:**")
    st.write(df.columns.tolist())

# --------------------------------------------------
# DATA TYPES
# --------------------------------------------------

st.subheader("Data Types")

st.write(df.dtypes)

# --------------------------------------------------
# MISSING VALUES
# --------------------------------------------------

st.subheader("Missing Values")

st.write(df.isnull().sum())

# --------------------------------------------------
# DUPLICATE ROWS
# --------------------------------------------------

st.subheader("Duplicate Rows")

duplicates = df.duplicated().sum()

st.write("Duplicate Rows:", duplicates)

# --------------------------------------------------
# SUMMARY STATISTICS
# --------------------------------------------------

st.subheader("Summary Statistics")

st.write(df.describe(include="all"))

# --------------------------------------------------
# DATA CLEANING
# --------------------------------------------------

st.subheader("Data Cleaning")

cleaned_df = df.copy()

# Remove duplicates
cleaned_df.drop_duplicates(inplace=True)

# Fill missing values
categorical_columns = [
    "director",
    "cast",
    "country",
    "rating"
]

for col in categorical_columns:
    if col in cleaned_df.columns:
        cleaned_df[col] = cleaned_df[col].fillna("Unknown")

if "date_added" in cleaned_df.columns:
    cleaned_df["date_added"] = cleaned_df["date_added"].fillna("Not Available")

if "duration" in cleaned_df.columns:
    cleaned_df["duration"] = cleaned_df["duration"].fillna("Unknown")

st.success("Data Cleaning Completed Successfully!")

# --------------------------------------------------
# CLEANED DATASET
# --------------------------------------------------

st.subheader("Cleaned Dataset")

st.dataframe(cleaned_df)

# --------------------------------------------------
# CLEANING REPORT
# --------------------------------------------------

st.subheader("Cleaning Report")

rows_before = df.shape[0]
rows_after = cleaned_df.shape[0]

duplicates_removed = rows_before - rows_after

missing_before = df.isnull().sum().sum()
missing_after = cleaned_df.isnull().sum().sum()

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("Rows Before", rows_before)

with c2:
    st.metric("Rows After", rows_after)

with c3:
    st.metric("Duplicates Removed", duplicates_removed)

with c4:
    st.metric("Missing Values Remaining", missing_after)

# --------------------------------------------------
# VISUALIZATION 1
# --------------------------------------------------

st.subheader("Movies vs TV Shows")

type_counts = cleaned_df["type"].value_counts()

fig, ax = plt.subplots(figsize=(6,4))

ax.bar(type_counts.index, type_counts.values)

ax.set_title("Movies vs TV Shows")

ax.set_xlabel("Content Type")

ax.set_ylabel("Count")

st.pyplot(fig)

# --------------------------------------------------
# VISUALIZATION 2
# --------------------------------------------------

st.subheader("Top 10 Countries")

country_counts = cleaned_df["country"].value_counts().head(10)

fig, ax = plt.subplots(figsize=(8,5))

ax.barh(country_counts.index, country_counts.values)

ax.set_title("Top 10 Countries")

st.pyplot(fig)

# --------------------------------------------------
# VISUALIZATION 3
# --------------------------------------------------

st.subheader("Rating Distribution")

rating_counts = cleaned_df["rating"].value_counts()

fig, ax = plt.subplots(figsize=(8,5))

ax.bar(rating_counts.index, rating_counts.values)

plt.xticks(rotation=45)

ax.set_title("Rating Distribution")

st.pyplot(fig)

# --------------------------------------------------
# VISUALIZATION 4
# --------------------------------------------------

st.subheader("Content Released by Year")

year_counts = cleaned_df["release_year"].value_counts().sort_index()

fig, ax = plt.subplots(figsize=(10,5))

ax.plot(year_counts.index, year_counts.values)

ax.set_title("Content Released Over Years")

ax.set_xlabel("Release Year")

ax.set_ylabel("Number of Titles")

st.pyplot(fig)

# --------------------------------------------------
# DOWNLOAD CLEANED DATASET
# --------------------------------------------------

st.subheader("Download Cleaned Dataset")

csv = cleaned_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Cleaned Dataset",
    data=csv,
    file_name="cleaned_netflix_dataset.csv",
    mime="text/csv"
)

# --------------------------------------------------
# AUTOMATION REPORT
# --------------------------------------------------

st.subheader("Automation Report")

st.write("### Cleaning Summary")

st.write(f"✅ Original Rows : {rows_before}")
st.write(f"✅ Rows After Cleaning : {rows_after}")
st.write(f"✅ Duplicates Removed : {duplicates_removed}")
st.write(f"✅ Missing Values Before Cleaning : {missing_before}")
st.write(f"✅ Missing Values After Cleaning : {missing_after}")

st.success("Data Cleaning and Reporting Completed Successfully!")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption("Developed using Streamlit, Pandas and Matplotlib")