import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt

st.set_page_config(page_title="🏥 Healthcare Dashboard", layout="centered")
st.title('📊 Healthcare Analytics Dashboard')

@st.cache_data
def load_data(uploaded_file):
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        df['Date of Admission'] = pd.to_datetime(df['Date of Admission'], errors='coerce')
        df['Discharge Date'] = pd.to_datetime(df['Discharge Date'], errors='coerce')
        numeric_cols = ['Age', 'Lab Results', 'Heart Rate (BPM)', 'Healthcare Cost', 'Sleep Hours']
        for col in numeric_cols:
            df[col] = pd.to_numeric(df[col], errors='coerce')
        return df
    return None

# Sidebar: Upload and Navigation
st.sidebar.header("Upload Healthcare Dataset")
uploaded_file = st.sidebar.file_uploader("Upload a CSV file", type=['csv'])

if uploaded_file:
    df = load_data(uploaded_file)
    st.sidebar.title("Navigation")
    menu = st.sidebar.radio("Go to", ["select","Patients", "Analytics"])

    if menu =="select":
        st.title("Welcome To Dashboard")

    if menu == "Patients":
        st.title("🧑‍🤝‍🧑 Patient Details")
        st.dataframe(df)

        st.subheader("Search Patient")
        patient_id = st.selectbox("Select Patient ID", options=df['Patient ID'].unique())

        if patient_id:
            patient_data = df[df['Patient ID'] == patient_id]
            st.write("### Patient Information")
            st.dataframe(patient_data)

            compare_columns = ['Age', 'Lab Results', 'Heart Rate (BPM)', 'Healthcare Cost', 'Sleep Hours']
            patient_values = patient_data[compare_columns].iloc[0]
            avg_values = df[compare_columns].mean()

            plot_df = pd.DataFrame({'Patient': patient_values, 'Average': avg_values})
            st.write("### Patient vs Average Comparison")
            fig, ax = plt.subplots(figsize=(10, 6))
            plot_df.plot(kind='bar', ax=ax)
            plt.title('Patient vs Overall Average')
            plt.xticks(rotation=45)
            st.pyplot(fig)

    elif menu == "Analytics":
        st.title("📊 Healthcare Analytics")

        st.sidebar.header("Select Visualization")
        viz = st.sidebar.radio(
            "Choose Visualization",
            [
                "Age Distribution",
                "Gender Distribution",
                "Blood Type Distribution",
                "Medical Condition Counts",
                "Vaccination Status",
                "Heart Rate Distribution",
                "Healthcare Cost Analysis",
                "Sleep Hours Distribution",
                "Correlation Heatmap",
                "Length of Stay",
                "Patients per Disease",
                "Patients per Disease by Gender"
            ]
        )

        if viz == "Age Distribution":
            fig = px.histogram(df, x="Age", nbins=20, title="Age Distribution")
            st.plotly_chart(fig, use_container_width=True)

        elif viz == "Gender Distribution":
            gender_count = df['Gender'].value_counts()
            fig = px.pie(values=gender_count.values, names=gender_count.index, title="Gender Distribution")
            st.plotly_chart(fig, use_container_width=True)

        elif viz == "Blood Type Distribution":
            blood_count = df['Blood Type'].value_counts()
            fig = px.bar(x=blood_count.index, y=blood_count.values, labels={'x': 'Blood Type', 'y': 'Count'}, title="Blood Type Distribution")
            st.plotly_chart(fig, use_container_width=True)

        elif viz == "Medical Condition Counts":
            condition_count = df['Medical Condition'].value_counts().nlargest(10)
            fig = px.bar(x=condition_count.index, y=condition_count.values, labels={'x': 'Condition', 'y': 'Count'}, title="Top 10 Medical Conditions")
            st.plotly_chart(fig, use_container_width=True)

        elif viz == "Vaccination Status":
            vacc_count = df['Vaccination Status'].value_counts()
            fig = px.pie(values=vacc_count.values, names=vacc_count.index, title="Vaccination Status")
            st.plotly_chart(fig, use_container_width=True)

        elif viz == "Heart Rate Distribution":
            fig = px.histogram(df, x="Heart Rate (BPM)", nbins=20, title="Heart Rate Distribution")
            st.plotly_chart(fig, use_container_width=True)

        elif viz == "Healthcare Cost Analysis":
            fig = px.box(df, y="Healthcare Cost", points="all", title="Healthcare Cost Distribution")
            st.plotly_chart(fig, use_container_width=True)

        elif viz == "Sleep Hours Distribution":
            fig = px.histogram(df, x="Sleep Hours", nbins=20, title="Sleep Hours Distribution")
            st.plotly_chart(fig, use_container_width=True)

        elif viz == "Correlation Heatmap":
            compare_columns = ['Age', 'Lab Results', 'Heart Rate (BPM)', 'Healthcare Cost', 'Sleep Hours']
            corr = df[compare_columns].corr()
            fig = px.imshow(corr, text_auto=True, title="Correlation Heatmap")
            st.plotly_chart(fig, use_container_width=True)

        elif viz == "Length of Stay":
            df['Length of Stay'] = (df['Discharge Date'] - df['Date of Admission']).dt.days
            fig = px.histogram(df, x="Length of Stay", nbins=20, title="Length of Stay Distribution")
            st.plotly_chart(fig, use_container_width=True)

        elif viz == "Patients per Disease":
            disease_count = df['Medical Condition'].value_counts()
            fig = px.bar(x=disease_count.index, y=disease_count.values, labels={'x': 'Disease', 'y': 'Patient Count'}, title="Patients per Disease")
            fig.update_layout(xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)

        elif viz == "Patients per Disease by Gender":
            fig = px.histogram(df, x="Medical Condition", color="Gender", barmode="group", title="Patients per Disease (Grouped by Gender)")
            fig.update_layout(xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)

    
else:
    st.warning("Please upload a valid CSV file to proceed.")










import streamlit as st
import plotly.express as px
import pandas as pd

# Assuming your dataframe is already loaded as df

selection = st.sidebar.radio("Select Role", ["Home","Doctors View" ,"High-Risk Alerts"])

if selection == "Home":
    st.title("Welcome to the  Doctor's View Dashboard")

if selection == "Doctors View":
    st.title("Doctor's Dashboard")

    # Sidebar Filters
    st.sidebar.header("Filter Options")
    gender_filter = st.sidebar.multiselect("Select Gender", df["Gender"].unique())
    disease_filter = st.sidebar.multiselect("Select Disease", df["Medical Condition"].unique())
    age_filter = st.sidebar.slider("Select Age Range", int(df["Age"].min()), int(df["Age"].max()), (20, 60))

    # Apply Filters
    filtered_df = df[
        (df["Age"] >= age_filter[0]) &
        (df["Age"] <= age_filter[1])
    ]
    if gender_filter:
        filtered_df = filtered_df[filtered_df["Gender"].isin(gender_filter)]
    if disease_filter:
        filtered_df = filtered_df[filtered_df["Medical Condition"].isin(disease_filter)]

    # Alerts
    st.sidebar.subheader("Alerts & Notifications")
    high_heart_rate = df[df["Heart Rate (BPM)"] > 100]
    if not high_heart_rate.empty:
        st.sidebar.warning(f"ALERT: {len(high_heart_rate)} patients have high heart rates (>100 BPM)!")
    
    unvaccinated_patients = df[df["Vaccination Status"] == "Not Vaccinated"]
    if not unvaccinated_patients.empty:
        st.sidebar.error(f"ALERT: {len(unvaccinated_patients)} patients are not vaccinated!")

    # Visualizations
    st.subheader("Age vs Healthcare Cost")
    fig1 = px.scatter(
        filtered_df,
        x="Age",
        y="Healthcare Cost",
        color="Gender",
        size="Healthcare Cost",
        hover_data=["Heart Rate (BPM)", "Medical Condition"]
    )
    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("Disease Outbreak Distribution")
    fig2 = px.histogram(filtered_df, x="Medical Condition", color="Gender", barmode="group")
    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("Admission Trends")
    fig3 = px.histogram(filtered_df, x="Date of Admission", color="Gender")
    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("Healthcare Cost by Blood Type")
    fig4 = px.box(filtered_df, x="Blood Type", y="Healthcare Cost", color="Blood Type")
    st.plotly_chart(fig4, use_container_width=True)

    st.subheader("Heart Rate vs Healthcare Cost")
    fig5 = px.scatter(
        filtered_df,
        x="Heart Rate (BPM)",
        y="Healthcare Cost",
        color="Medical Condition",
        size="Healthcare Cost",
        hover_data=["Age", "Blood Type"]
    )
    st.plotly_chart(fig5, use_container_width=True)

    # Statistics
    st.subheader("Additional Statistics")
    mean_age = filtered_df['Age'].mean()
    st.write(f"*Mean Age:* {mean_age:.2f}")

    readmission_count = filtered_df['Patient ID'].duplicated().sum()
    total_patients = filtered_df['Patient ID'].nunique()
    readmission_rate = (readmission_count / total_patients) * 100
    st.write(f"*Patient Readmission Rate:* {readmission_rate:.2f}%")

    filtered_df['Length of Stay'] = (filtered_df['Discharge Date'] - filtered_df['Date of Admission']).dt.days
    average_length_of_stay = filtered_df['Length of Stay'].mean()
    st.write(f"*Average Length of Hospital Stay:* {average_length_of_stay:.2f} days")




if selection == "High-Risk Alerts":
        st.title("🚨 High-Risk Alerts")

        high_heart_rate = df[df["Heart Rate (BPM)"] > 100]
        unvaccinated_patients = df[df["Vaccination Status"] == "Not Vaccinated"]

        if not high_heart_rate.empty:
            st.warning(f"⚠️ {len(high_heart_rate)} patients have high heart rates (>100 BPM).")
            st.dataframe(high_heart_rate)

        if not unvaccinated_patients.empty:
            st.error(f"🛑 {len(unvaccinated_patients)} patients are not vaccinated.")
            st.dataframe(unvaccinated_patients)





















import streamlit as st
import plotly.express as px
import pandas as pd

# Load data
df = pd.read_csv("E:/healthcare_project/healthcare_synthetic_dataset_updated.csv")

st.title("🩺 Disease Visualization Dashboard")

# Sidebar - Select Disease
st.sidebar.header("Select a Disease to Explore")
diseases = ["None"] + sorted(df["Medical Condition"].unique().tolist())
selected_disease = st.sidebar.selectbox("Choose Disease", diseases, index=0)

# Disease Filter
if selected_disease == "None":
    filtered_df = df.copy()
else:
    filtered_df = df[df["Medical Condition"] == selected_disease]

# KPIs
st.subheader("📊 Key Health Indicators")
col1, col2, col3 = st.columns(3)

with col1:
    total_patients = len(filtered_df)
    st.metric(label="🧑‍⚕️ Total Patients", value=total_patients)

with col2:
    avg_age = round(filtered_df["Age"].mean(), 1)
    st.metric(label="🎯 Average Age", value=f"{avg_age} years")

with col3:
    male_count = (filtered_df["Gender"] == "Male").sum()
    female_count = (filtered_df["Gender"] == "Female").sum()
    st.metric(label="👩‍🦰 Male / Female", value=f"{male_count} / {female_count}")

# Gender Distribution Pie Chart
st.subheader("🧑‍🤝‍🧑 Gender Distribution")
gender_counts = filtered_df["Gender"].value_counts()

fig_gender = px.pie(
    names=gender_counts.index,
    values=gender_counts.values,
    title="Gender Split",
    color_discrete_sequence=px.colors.qualitative.Set3
)
st.plotly_chart(fig_gender, use_container_width=True)

# Age Group Distribution
st.subheader("📈 Age Group Distribution")

# Define Age Groups
bins = [0, 18, 30, 50, 100]
labels = ['0-18', '19-30', '31-50', '51+']
filtered_df['Age Group'] = pd.cut(filtered_df['Age'], bins=bins, labels=labels, right=False)

age_group_counts = filtered_df['Age Group'].value_counts().sort_index()

fig_age = px.bar(
    x=age_group_counts.index,
    y=age_group_counts.values,
    labels={'x': 'Age Group', 'y': 'Number of Patients'},
    title="Patients by Age Group",
    color_discrete_sequence=["#6A5ACD"]
)
st.plotly_chart(fig_age, use_container_width=True)

# Disease-Specific Visualization
if selected_disease != "None":
    st.subheader(f"Distribution of Patients with **{selected_disease}**")
    fig = px.histogram(
        filtered_df,
        x='Age',
        color='Gender',
        nbins=20,
        title=f"Age and Gender Distribution for {selected_disease}",
        labels={'Age': 'Age of Patient'},
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    st.plotly_chart(fig, use_container_width=True)

    # Precautions
    st.subheader(f"Precautions for {selected_disease}")

    precautions = {
        "Cancer": [
            "Regular screenings and early detection.",
            "Maintain a healthy diet rich in fruits and vegetables.",
            "Avoid tobacco and limit alcohol consumption.",
            "Stay physically active and maintain a healthy weight."
        ],
        "High Blood Pressure": [
            "Reduce salt intake.",
            "Exercise regularly (30 minutes a day).",
            "Manage stress through yoga or meditation.",
            "Limit alcohol and avoid smoking."
        ],
        "Overweight": [
            "Adopt a balanced diet low in sugars and fats.",
            "Exercise daily, even light activities like walking.",
            "Stay hydrated and sleep 7–8 hours daily."
        ],
        "Asthma": [
            "Avoid allergens like dust, pollen, and smoke.",
            "Use inhalers as prescribed.",
            "Keep your environment clean and dry.",
            "Stay updated with vaccinations."
        ],
        "Diabetes Mellitus": [
            "Monitor blood sugar levels regularly.",
            "Eat fiber-rich foods and avoid processed sugar.",
            "Exercise regularly and maintain a healthy weight.",
            "Take medications as prescribed by a doctor."
        ],
        "Healthy": [
            "Continue a balanced lifestyle.",
            "Get regular check-ups to stay on track.",
            "Stay active, eat healthy, and maintain mental health."
        ]
    }

    if selected_disease in precautions:
        for tip in precautions[selected_disease]:
            st.write(f"✅ {tip}")
    else:
        st.info("General precaution: Maintain a healthy lifestyle, regular checkups, and consult doctors when necessary.")

# Overall Disease Distribution
st.subheader("🏥 Overall Disease Distribution")
disease_counts = df["Medical Condition"].value_counts()

fig2 = px.bar(
    disease_counts,
    x=disease_counts.index,
    y=disease_counts.values,
    color=disease_counts.index,
    labels={'x': 'Medical Condition', 'y': 'Number of Patients'},
    title="Most Common Diseases Overall",
    color_discrete_sequence=px.colors.qualitative.Pastel
)
st.plotly_chart(fig2, use_container_width=True)
