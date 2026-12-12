import requests

CAREER_SOURCES = {
    "Google": "https://www.google.com/about/careers/applications/",
    "Microsoft": "https://jobs.careers.microsoft.com/",
    "Amazon": "https://www.amazon.jobs/",
    "NVIDIA": "https://www.nvidia.com/en-us/about-nvidia/careers/",
    "OpenAI": "https://openai.com/careers/",
    "Meta": "https://www.metacareers.com/",
    "Apple": "https://jobs.apple.com/",
    "Adobe": "https://careers.adobe.com/",
    "Infosys": "https://www.infosys.com/careers/",
    "TCS": "https://www.tcs.com/careers",
    "Accenture": "https://www.accenture.com/in-en/careers",
    "Zoho": "https://www.zoho.com/careers/"
}


def get_career_sources():
    return CAREER_SOURCES
def get_internship_categories():
    return {
        "AI / ML Internships": [
            "Machine Learning Intern",
            "Artificial Intelligence Intern",
            "Data Science Intern",
            "Generative AI Intern"
        ],
        "Software Internships": [
            "Python Developer Intern",
            "Software Developer Intern",
            "Web Developer Intern",
            "Backend Developer Intern"
        ]
    }