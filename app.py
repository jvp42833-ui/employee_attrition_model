import streamlit as st
import pandas as pd
import pickle

# Load Model
with open("employee_attrition_model.pkl","rb") as f:
    model = pickle.load(f)
st.set_page_config(page_title="Employee Attrition predictior")
st.title("Employee Attrition predictior")


"""'Monthly_Income',
             'Job_Satisfaction',
             'Work_Life_Balance',
             'Performance_Rating',
             'Employee_Engagement_Score',
             'Savings_Ratio',
             'work_stress_score',
             'Job_Hopping_Count',
             'Absenteeism_Days',
             'Salary_Hike_Percentage',"""

Monthly_Income=st.number_input(
    "Monthly Income",
    min_value=0.0
)
#Ratings
rating_map={
    "Very Low":1,
    "Low":2,
    "Medium":3,
    "High":4,
    "Very High":5
}
job_satisfaction = rating_map[
    st.selectbox(
        "Job Satisfaction",
        list(rating_map.keys())
    )
]
work_life_balance = rating_map[
    st.selectbox(
            "work life balance",
            list(rating_map.keys())
        )
]

performance_Rating = rating_map[st.selectbox(
        "performance Rating",
        list(rating_map.keys())
    )]

Employee_Engagement_Score = rating_map[st.selectbox(
        "Employee Engagement Score",
        list(rating_map.keys())
    )]

Savings_Ratio= rating_map[st.selectbox(
        "Savings_Ratio",
        list(rating_map.keys())
    )]
work_stress_score= rating_map[st.select_slider(
        "work stress score",
        list(rating_map.keys())
    )]
Job_Hopping_Count=rating_map[st.selectbox(
        "Job Hopping Count",
        list(rating_map.keys())
    )]
Absenteeism_Days= rating_map[st.selectbox(
        "Absenteeism Days",
        list(rating_map.keys())
    )]
Salary_Hike_Percentage=rating_map[st.selectbox(
        "Salary Hike Percentage",
        list(rating_map.keys())
    )

]
#prediction
if st.button("predict Attrition"):
    input_data=pd.DataFrame({
             'Monthly_Income':[Monthly_Income],
             'Job_Satisfaction':[job_satisfaction],
             'Work_Life_Balance':[work_life_balance],
             'Performance_Rating':[performance_Rating],
             'Employee_Engagement_Score':[Employee_Engagement_Score],
             'Savings_Ratio':[Savings_Ratio],
             'Work_Stress_Score':[work_stress_score],
             'Job_Hopping_Count':[Job_Hopping_Count],
             'Absenteeism_Days':[Absenteeism_Days],
             'Salary_Hike_Percentage':[Salary_Hike_Percentage],
    })
    prediction = model.predict(input_data)[0]

    st.subheader("Prediction Result")
    if prediction ==1:
        st.error(
            "Employee Likely To Leave"
        )
    else:
        st.success(
            "Employee Likely To Stay"
        )