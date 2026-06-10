import streamlit as st
import pandas as pd

from modules.domain_generator import generate_domains
from modules.dns_checker import check_domain
from modules.whois_checker import get_domain_age
from modules.risk_engine import calculate_risk

st.set_page_config(page_title="Brand Monitoring Dashboard")

st.title("Brand Monitoring Dashboard")

brand = st.text_input("Enter Brand Name")

if st.button("Scan"):

    results = []

    domains = generate_domains(brand)

    for domain in domains:

        status, ips = check_domain(domain)

        age_days = get_domain_age(domain)

        score, level = calculate_risk(
            domain,
            status,
            age_days
        )

        results.append({
            "Domain": domain,
            "Status": status,
            "Risk Score": score,
            "Risk Level": level,
            "Age (Days)": age_days if age_days else "Unknown",
            "IP Address": ", ".join(ips) if ips else "N/A"
        })

    df = pd.DataFrame(results)

    st.subheader("Scan Results")
    st.dataframe(df, use_container_width=True)

    high_risk = df[df["Risk Level"] == "High"]

    if not high_risk.empty:
        st.error("⚠ High Risk Domains Detected")
        st.dataframe(high_risk, use_container_width=True)

    csv = df.to_csv(index=False)

    st.download_button(
        label="📥 Download Report",
        data=csv,
        file_name="brand_monitor_report.csv",
        mime="text/csv"
    )