import re

SKILLS = {
    "Python": ["python"],
    "SQL": ["sql", "t-sql"],
    "R": ["r programming", "tidyverse", "ggplot2"],
    "Power BI": ["power bi", "powerbi"],
    "Tableau": ["tableau"],
    "Looker": ["looker"],
    "Excel": ["excel"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "Machine Learning": ["machine learning"],
    "NLP": ["nlp", "natural language processing"],
    "Deep Learning": ["deep learning"],
    "Generative AI": ["generative ai", "genai"],
    "RAG": ["rag", "retrieval-augmented generation"],
    "LLMs": ["llm", "llms", "large language models"],
    "Snowflake": ["snowflake"],
    "Databricks": ["databricks"],
    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure"],
    "GCP": ["gcp", "google cloud"],
    "ETL": ["etl", "elt"],
    "Airflow": ["airflow"],
    "Spark": ["spark", "pyspark"],
    "Statistics": ["statistics", "statistical analysis"],
    "Predictive Modeling": ["predictive modeling"],
    "Forecasting": ["forecasting"],
    "Data Visualization": ["data visualization"],
    "Data Modeling": ["data modeling"],
    "Data Quality": ["data quality", "data validation"],
    "Dashboards": ["dashboard", "dashboards"],
    "Business Intelligence": ["business intelligence", "bi tools"],
    "Stakeholder Collaboration": ["stakeholders", "stakeholder"],
    "Communication": ["communication"],
    "Git": ["git", "github"],
    "Docker": ["docker"],
    "FastAPI": ["fastapi"],
    "MLflow": ["mlflow"]
}


def extract_skills(text):
    text = " ".join(text.lower().split())
    found = set()

    for skill, aliases in SKILLS.items():
        for alias in aliases:
            pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

            if re.search(pattern, text):
                found.add(skill)
                break

    return found