import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Telco Churn Dashboard")

df = pd.read_csv("telco_churn.csv")
df["Churn_num"] = df["Churn"].map({"Yes": 1, "No": 0})

# ----- Filter (yahan, cards se pehle) -----
contract_options = sorted(df["Contract"].unique())
selected = st.sidebar.multiselect("Contract Type", options=contract_options, default=contract_options)

df = df[df["Contract"].isin(selected)].copy()

if df.empty:
    st.warning("Please select at least one contract type.")
    st.stop()

total_customers = len(df)
churn_rate = df["Churn_num"].mean() * 100

col1, col2 = st.columns(2)
col1.metric("Total Customers", total_customers)
col2.metric("Churn Rate", f"{churn_rate:.1f}%")

st.subheader("Churn Rate by Contract Type")

contract_churn = (df.groupby("Contract")["Churn_num"].mean() * 100).round(1).reset_index()
fig_contract = px.bar(
    contract_churn,
    x="Contract",
    y="Churn_num",
    text_auto=True,
    labels={"Contract": "Contract Type", "Churn_num": "Churn Rate (%)"}
)
st.plotly_chart(fig_contract)


st.subheader("Churn Rate by Tenure Group")

df["tenure_group"]=pd.cut(df["tenure"], bins=[0,12,24,48,72], include_lowest=True)
tenure_churn=(df.groupby("tenure_group", observed=True)["Churn_num"].mean() * 100).round(1).reset_index()
tenure_churn["tenure_group"] = tenure_churn["tenure_group"].astype(str)
fig_tenure=px.bar(tenure_churn, x="tenure_group", y="Churn_num",  text_auto=True,
    labels={"tenure_group": "Tenure (months)", "Churn_num": "Churn Rate (%)"})
st.plotly_chart(fig_tenure)

st.subheader("Churn Rate by Internet Service")

internet_churn=(df.groupby("InternetService", observed=True)["Churn_num"].mean() * 100).round(1).reset_index()
fig_internet=px.bar(internet_churn, x="InternetService" , y="Churn_num" ,text_auto=True,
                    labels={"InternetService":"Internet Service","Churn_num":"Churn Rate(%)"}
                   )
st.plotly_chart(fig_internet)

st.subheader("Churn Rate by Monthly Bill Group")

df["charges_group"]=pd.cut(df["MonthlyCharges"] , bins=[0,35,70,90,120] , labels=["Low","Medium","High","Very High"])

charges_churn=(df.groupby("charges_group",observed=True)["Churn_num"].mean()*100).round(1).reset_index()
fig_charges=px.bar(charges_churn, x="charges_group" , y="Churn_num",text_auto=True,
labels={"charges_group": "Monthly Bill Group", "Churn_num": "Churn Rate (%)"}
)
st.plotly_chart(fig_charges)


