import streamlit as st
from PIL import Image  # For handling images

# Set page config
st.set_page_config(
    page_title="Subbarayudu's Portfolio",
    page_icon="👨‍💻",
    layout="wide",
    initial_sidebar_state="expanded",
)


# Custom CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


# Load CSS
local_css("style.css")

# Profile Data
PROFILE = {
    "name": "Subbarayudu C.",
    "title": "Python Developer | Data Scientist",
    "about": """
    Hi, I'm Subbarayudu C.! I'm a passionate Python developer with expertise in web development,
    data science, and machine learning. I love solving complex problems and building innovative solutions.
    """,
    "email": "raayudu.civil.1997@gmail.com",
    "social_media": {
        "GitHub": "[GitHub](https://github.com/SubbarayuduC)",
        "LinkedIn": "[LinkedIn](https://linkedin.com/in/subbarayudu-chittiboina-76526b25b)",
    },
}


# Education
EDUCATION = """
- **Bachelor's in Civil Engineering**  
  Chaitanya Bharathi Institute of Technology → Civil Engineering Graduate

- **Data Scientist Certification**  
  Ava Intern, 2025
"""

# Skills
SKILLS = {
    "Programming Languages": ["Python", "JavaScript", "SQL"],
    "Web Development": ["Flask", "Streamlit", "HTML/CSS"],
    "Data Science": ["Pandas", "NumPy", "Matplotlib", "Scikit-learn"],
    "Tools & Technologies": ["Git", "Docker", "AWS"],
}

# Projects
PROJECTS = [
    {
        "title": "Customer User Behavior Analysis",
        "description": """
        Analysis of customer interactions to derive behavioral insights.  
        Includes exploratory data analysis, trend detection, and segmentation.
        """,
        "technologies": "Python, Pandas, Matplotlib, Seaborn",
        "image": "https://via.placeholder.com/400x200?text=Customer+Behavior+Analysis",
        "link": "https://github.com/SubbarayuduC/Customer_user_behavior_analysis",
    },
    {
        "title": "Health Project",
        "description": """
        ✅ Heart Disease Prediction (Streamlit Web App)  
        ✅ Diabetes Prediction using ML model  
        ✅ Symptom-based Disease Prediction  
        ✅ Hospital Management System (Add/Edit/Delete Patients)  
        ✅ Patient Readmission Risk Prediction  
        ✅ Tkinter & Streamlit UI with SQLite database
        """,
        "technologies": "Python, Pandas, NumPy, Scikit-learn, Tkinter, SQLite",
        "image": "https://via.placeholder.com/400x200?text=Health+Project",
        "link": "https://github.com/SubbarayuduC/DS_Practice_projects",
    },
    {
        "title": "Database Projects & SQL Utilities",
        "description": """
        MySQL + Python scripts for data management, CRUD,  
        customer and health data dashboards, live data analysis.
        """,
        "technologies": "Python, MySQL, Streamlit, Pandas, Plotly",
        "image": "https://via.placeholder.com/400x200?text=Database+Projects",
        "link": "https://github.com/SubbarayuduC/DS_Practice_projects",
    },
    {
        "title": "Face Mask Guard AI",
        "description": """
        Real-time mask detection with CNN + OpenCV + Keras + TTS.  
        Alerts for mask status with timestamps and haarcascade face detection.
        """,
        "technologies": "Python, OpenCV, CNN, Keras, pyttsx3",
        "image": "https://via.placeholder.com/400x200?text=Mask+Detection",
        "link": "https://github.com/SubbarayuduC/Face_Mask_Guard_AI",
    },
    {
        "title": "Stock Price Analysis & Forecasting with AI",
        "description": """
        LSTM, ARIMA, Linear Regression models for stock forecasting.  
        Real-time sentiment analysis, buy/sell signal detection, Yahoo Finance integration.
        """,
        "technologies": "Python, Streamlit, LSTM, ARIMA, TextBlob",
        "image": "https://via.placeholder.com/400x200?text=Stock+AI",
        "link": "https://github.com/SubbarayuduC/Stock_price_analysis",
    },
]

# Experience
EXPERIENCE = [
    {
        "role": "Python Developer & Data Scientist",
        "company": "Ava Intern (Projects)",
        "period": "2025 jan  - Present",
        "description": """
        - Developed ML-powered web apps using Streamlit & Flask  
        - Built database-driven applications with MySQL & SQLite  
        - Created AI-based computer vision apps with OpenCV & CNN
        """,
    },
    {
        "role": "Site Engineer",
        "company": "SSC construction company",
        "period": "Aug 2023- Dec 2024",
        "description": """
       
"Worked on various road development projects involving site preparation, laying foundations, asphalt/concrete surfacing, and quality control. 
Coordinated with engineers, surveyors, and labor teams to ensure timely project completion while adhering to safety regulations and government standards. 
Gained hands-on experience in operating construction equipment, interpreting blueprints, and implementing cost-effective construction practices."
        """,
    },
    {
        "role": "Flutter Junior App Developer",
        "company": "Matricaal Technologies",
        "period": "Aug 2021 – Jul 2023,",
        "description": """
        - Built mobile applications using Flutter & Firebase  
        - Integrated REST APIs for dynamic content  
        - Designed UI/UX for smooth user experience  
        - Worked on cross-platform deployment (Android & iOS)
        """,
    },
]


# Skill meter
def skill_meter(skill_name, level):
    st.markdown(
        f"""
    <div class="skill-container">
        <p>{skill_name}</p>
        <div class="skill-bar">
            <div class="skill-level" style="width: {level}%"></div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )


# Header Section
col1, col2 = st.columns([1, 2])
with col1:
    st.image(
        r"I:\AVA Intern\Data Science\Data Science Project by AVa Intern\Portfolio\passport size photo.jpg",
        width=200,
    )

with col2:
    st.title(PROFILE["name"])
    st.write(f"### {PROFILE['title']}")
    st.write(PROFILE["about"])
    cols = st.columns(len(PROFILE["social_media"]))
    for index, (platform, link) in enumerate(PROFILE["social_media"].items()):
        cols[index].write(f"[{platform}]({link})")

# Navigation
st.markdown("---")
page = st.radio(
    "Navigate:",
    ["About", "Skills", "Projects", "Experience", "Contact"],
    horizontal=True,
)
st.markdown("---")

# Page content
if page == "About":
    st.header("About Me")
    st.write(PROFILE["about"])
    st.subheader("Education")
    st.write(EDUCATION)

elif page == "Skills":
    st.header("My Skills")
    for category, skills in SKILLS.items():
        st.subheader(category)
        cols = st.columns(4)
        for i, skill in enumerate(skills):
            with cols[i % 4]:
                skill_meter(skill, (i + 1) * 20)

elif page == "Projects":
    st.header("My Projects")
    for project in PROJECTS:
        with st.container():
            col1, col2 = st.columns([1, 2])
            with col1:
                st.image(project["image"])
            with col2:
                st.subheader(project["title"])
                st.write(project["description"])
                st.write(f"**Technologies:** {project['technologies']}")
                st.write(f"[View Project]({project['link']})")
        st.markdown("---")

elif page == "Experience":
    st.header("Work Experience")
    for job in EXPERIENCE:
        with st.container():
            st.subheader(f"{job['role']} at {job['company']}")
            st.write(f"*{job['period']}*")
            st.write(job["description"])
        st.markdown("---")

elif page == "Contact":
    st.header("Get In Touch")
    contact_form = """
    <form action="https://formsubmit.co/raayudu.civil.1997@gmail.com" method="POST">
        <input type="hidden" name="_captcha" value="false">
        <input type="text" name="name" placeholder="Your name" required>
        <input type="email" name="email" placeholder="Your email" required>
        <textarea name="message" placeholder="Your message" required></textarea>
        <button type="submit">Send</button>
    </form>
    """
    st.markdown(contact_form, unsafe_allow_html=True)
    st.markdown(
        """
    <style>
    input[type=text], input[type=email], textarea {
        width: 100%;
        padding: 12px;
        border: 1px solid #ccc;
        border-radius: 4px;
        margin-top: 6px;
        margin-bottom: 16px;
    }
    button[type=submit] {
        background-color: #04AA6D;
        color: white;
        padding: 12px 20px;
        border: none;
        border-radius: 4px;
        cursor: pointer;
    }
    button[type=submit]:hover {
        background-color: #45a049;
    }
    </style>
    """,
        unsafe_allow_html=True,
    )

# Footer
st.markdown("---")
st.markdown(
    """
<div style="text-align: center;">
    <p>© 2025 Subbarayudu C. Portfolio. All rights reserved.</p>
</div>
""",
    unsafe_allow_html=True,
)
