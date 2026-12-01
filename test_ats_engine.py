import json
import ats_engine

print("Running Python ATS Engine verification...")

with open('skills_dictionary.json', 'r', encoding='utf-8') as f:
    d = json.load(f)
assert len(d) >= 50

# Test phone formats
phone_formats = [
    "+91 98765 43210",
    "+91-9876543210",
    "+919876543210",
    "9876543210",
    "98765 43210",
    "098765 43210",
    "(555) 123-4567",
    "+1 555-123-4567"
]

for fmt in phone_formats:
    c = ats_engine.detect_contact(f"Call me at {fmt}")
    assert c["phone"]["detected"] is True, f"Failed for {fmt}"

sample_resume = """
# Nikhil Raj
nikhil.raj@email.com | +91 98765 43210 | Bangalore, India
linkedin.com/in/nikhil-raj | github.com/nikhilraj-dev

## SUMMARY
Results-driven Backend Developer with 1+ years experience...
## EDUCATION
B.Tech in Information Technology
## SKILLS
- Programming Languages: Python, Java, JavaScript, TypeScript
- Backend Frameworks: Django, Flask, Spring Boot, Node.js, Express.js
- Databases: MySQL, PostgreSQL, MongoDB
- Cloud & DevOps: Docker, AWS, Git, GitHub, Postman
- Concepts: RESTful APIs, OOP, Data Structures & Algorithms, JWT Authentication
## EXPERIENCE
Software Engineering Intern — CloudCraft Systems
- Developed RESTful APIs using Django and PostgreSQL.
- Implemented JWT-based authentication.
- Containerized microservices using Docker.
## PROJECTS
Healthcare Patient Portal
- Built backend using Spring Boot, MySQL.
- Postman test suites.
E-Commerce Microservices
- Node.js, Express.js, MongoDB.
## CERTIFICATIONS
- AWS Academy Graduate - Cloud Foundations
"""

sample_jd = """
Requirements (Mandatory):
- 1+ years experience with Python or Java
- Backend frameworks: Django, Flask, Spring Boot, Node.js or Express.js
- Relational databases (MySQL or PostgreSQL)
- RESTful API design and implementation
- Strong knowledge of OOP, Data Structures, and Algorithms
- Version control with Git and GitHub
- API testing using Postman
- Basic containerization using Docker
- Authentication using JWT or OAuth

Preferred Qualifications:
- Experience with NoSQL databases like MongoDB
- Caching and in-memory databases (Redis)
- Cloud platforms, specifically AWS (EC2, S3)
- Basic understanding of CI/CD pipelines
- Unit testing experience using PyTest or JUnit
- Familiarity with Agile / Scrum methodologies
"""

res = ats_engine.match_resume_to_jd(sample_resume, sample_jd)
assert res["contact_check"]["phone"]["detected"] is True
assert res["contact_check"]["email"]["detected"] is True
assert res["ats_score"] >= 75
assert res["jd_match_score"] >= 70
matched = [m["name"] for m in res["matched_skills"]]
missing = [m["name"] for m in res["missing_skills"]]
assert "Python" in matched
assert "Java" in matched
assert "JWT" in matched
assert "OAuth" not in missing
assert "Redis" in missing
assert "Docker" not in missing
assert len(res["quick_fixes"]) == 3

print("Python ATS Engine test passed 100% successfully!")
