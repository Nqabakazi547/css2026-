# -*- coding: utf-8 -*-
"""
Created on Mon Feb  2 10:10:16 2026

@author: 223187844
"""

import streamlit as st
import pandas as pd

# --------------------------------------------------
# Page configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Academic Profile | Mathematical Sciences",
    layout="wide"
)

# --------------------------------------------------
# Sidebar navigation
# --------------------------------------------------
st.sidebar.title("Navigation")
menu = st.sidebar.radio(
    "Go to:",
    ["Academic Profile", "Research Interests", "Data Analytics & Insights", "Contact"]
)

# --------------------------------------------------
# Data aligned with Institutional Planning & Analytics
# --------------------------------------------------
institutional_data = pd.DataFrame({
    "Year": [2021, 2022, 2023, 2024, 2025],
    "Student Enrollment": [1200, 1350, 1420, 1500, 1580],
    "Graduation Rate (%)": [68, 70, 72, 74, 76]
})

# --------------------------------------------------
# Academic Profile
# --------------------------------------------------
if menu == "Academic Profile":
    st.title("Academic Profile")

    st.write("**Name:** Nqabakazi Dyantyi")
    st.write("**Field:** Mathematical Sciences")
    st.write("**Institution:** Cape Peninsula University of Technology (CPUT)")

    st.markdown("""
    I am a Mathematical Sciences student with a strong interest in applied mathematics
    and statistics, currently transitioning into a data analysis–focused phase of my
    academic development. My academic journey is centered on understanding how
    mathematical and statistical methods can be used to analyse real-world data and
    support informed decision-making for stakeholders.

    Through my studies and my internship within the Institutional Planning Directorate,
    I am developing practical skills in data exploration, data visualization, and
    analytical thinking, particularly within higher education and broader institutional
    contexts. My work is motivated by the use of data as a strategic tool to inform
    planning, policy, and evidence-based decisions.
    """)

    st.image(
        r"https://th.bing.com/th/id/R.fe89bb8bf8f590d5aa5ac7e71dfbdac3?rik=QijB%2bEYKQXjQIg&riu=http%3a%2f%2fscoop.market.us%2fwp-content%2fuploads%2f2023%2f07%2fData-Science-Statistics.jpg&ehk=vRIFxQQ%2fjkL3wawQRfj%2fe9K2dws8NeYFvzTFjdtilTE%3d&risl=&pid=ImgRaw&r=0",
        caption="Conceptual illustration representing data analytics and mathematical research (source: public stock image)",
        
    )

# --------------------------------------------------
# Research Interests
# --------------------------------------------------
elif menu == "Research Interests":
    st.title("Research Interests & Academic Development")

    st.markdown("""
    ### Research Interests
    - Applied Mathematics and Statistics  
    - Data Analysis and Data Visualization  
    - Institutional and Educational Data Analytics  

    ### Current Academic Focus
    My current academic interests are shaped by advanced coursework in:
    - Advanced Programming for Data Science  
    - Bayesian Statistics  
    - Convex Optimization  
    - Mathematical Learning  
    - Computational Methods  
    - Data Engineering and Visualization  
    - Machine Learning  
    - Mathematical Modelling  

    These modules contribute to my developing interest in mathematical modelling,
    statistical inference, and data-driven problem solving within applied and
    institutional contexts.
    """)

# --------------------------------------------------
# Data Analytics & Insights
# --------------------------------------------------
elif menu == "Data Analytics & Insights":
    st.title("Data Analytics & Insights")

    st.subheader("Institutional Student Data")
    st.dataframe(institutional_data)

    year_range = st.slider(
        "Select year range:",
        min_value=2021,
        max_value=2025,
        value=(2021, 2025)
    )

    filtered_data = institutional_data[
        institutional_data["Year"].between(year_range[0], year_range[1])
    ]

    st.line_chart(
        filtered_data.set_index("Year")
    )

    st.markdown("""
    This section demonstrates how institutional data can be explored and visualized
    to support strategic planning and evidence-based decision-making within higher
    education contexts.
    """)

# --------------------------------------------------
# Contact
# --------------------------------------------------
elif menu == "Contact":
    st.title("Contact")

    st.write("📧 **Email:** 223187844@mycput.ac.za")
    st.write("🏫 **Institution:** Cape Peninsula University of Technology")

    st.markdown("""
    This academic profile reflects my current stage of development within
    Mathematical Sciences, with a growing focus on applied statistics, data analysis,
    and institutional research.
    """)