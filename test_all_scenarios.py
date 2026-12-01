import json
import ats_engine

print("====================================================")
print("PYTHON ATS & JD ENGINE — 8 SCENARIO AUDIT SUITE")
print("====================================================\n")

base_resume = """
# Nikhil Raj
nikhil.raj@email.com | +91 98765 43210 | Bangalore, India
linkedin.com/in/nikhil-raj | github.com/nikhilraj-dev

## SUMMARY
Results-driven Backend Developer with 1+ years of experience building scalable REST APIs and web services. Proficient in Python, Java, Django, Spring Boot, and Node.js. Experienced with relational and NoSQL databases, Docker containerization, and AWS cloud deployment.

## EDUCATION
**B.Tech in Information Technology**
ABC Institute of Technology, Bangalore
2020 – 2024 | CGPA: 8.6/10

## SKILLS
- Programming Languages: Python, Java, JavaScript, TypeScript
- Backend Frameworks: Django, Flask, Spring Boot, Node.js, Express.js
- Databases: MySQL, PostgreSQL, MongoDB
- Cloud & DevOps: Docker, AWS, Git, GitHub, Postman
- Concepts: RESTful APIs, OOP, Data Structures & Algorithms, JWT Authentication

## EXPERIENCE
Software Engineering Intern — CloudCraft Systems
Jan 2024 – Jun 2024
- Developed RESTful APIs using Django and PostgreSQL, reducing query latency by 25%.
- Implemented JWT-based authentication and role-based access control (RBAC).
- Containerized microservices using Docker and deployed on cloud virtual machines.
- Collaborated using Git/GitHub with branching workflows and peer code reviews.

## PROJECTS
Healthcare Patient Portal
- Built scalable backend using Spring Boot, MySQL, and Hibernate.
- Designed secure authentication with JWT and bcrypt password hashing.
- Integrated Postman automated collection test suites for CI verification.

E-Commerce Microservices
- Engineered order and product catalogs using Node.js, Express.js, and MongoDB.
- Deployed containers via Docker and managed cloud object storage buckets.

## CERTIFICATIONS
- AWS Academy Graduate - Cloud Foundations
"""

high_jd = """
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

# Scenario 1: Resume without JD
res1 = ats_engine.match_resume_to_jd(base_resume, "")
assert res1["jd_match_score"] is None
assert 80 <= res1["ats_score"] <= 90
assert len(res1["missing_skills"]) == 0
assert len(res1["quick_fixes"]) == 3
print(f"Scenario 1 Passed: ATS Score={res1['ats_score']}, JD Match=None (N/A), Missing=0")

# Scenario 2: Highly matching JD
res2 = ats_engine.match_resume_to_jd(base_resume, high_jd)
assert 70 <= res2["jd_match_score"] <= 85
assert res2["score_breakdown"]["mandatory_match_pct"] >= 90
assert res2["ats_score"] == res1["ats_score"]
print(f"Scenario 2 Passed: JD Match={res2['jd_match_score']}%, ATS Score={res2['ats_score']}%")

# Scenario 3: Moderately matching JD
mod_jd = """
### Full Stack Cloud Developer
Mandatory Requirements:
- Hands-on React frontend development
- TypeScript and Node.js backend
- GraphQL API development
- PostgreSQL database design
- Kubernetes container orchestration

Preferred Requirements:
- CI/CD automation with GitHub Actions
- Cloud deployment on AWS
- Unit testing with Jest
"""
res3 = ats_engine.match_resume_to_jd(base_resume, mod_jd)
assert 35 <= res3["jd_match_score"] <= 65
assert res3["ats_score"] == res1["ats_score"]
print(f"Scenario 3 Passed: Moderate JD Match={res3['jd_match_score']}%, Independent ATS Score={res3['ats_score']}%")

# Scenario 4: Unrelated JD
unrelated_jd = """
Mandatory Requirements:
- 5+ years experience in Textile Design, Adobe Photoshop, Adobe Illustrator and InDesign
- Brand identity design, color theory, typography and visual aesthetics
"""
res4 = ats_engine.match_resume_to_jd(base_resume, unrelated_jd)
assert res4["jd_match_score"] == 0
assert res4["ats_score"] == res1["ats_score"]
print(f"Scenario 4 Passed: Unrelated JD Match={res4['jd_match_score']}%, ATS Score={res4['ats_score']}% (True Score Independence)")

# Scenario 5: Duplicate skills
dup_resume = base_resume + "\nSkills: PYTHON, python, Python 3, py, Django, django, DRF, Docker, docker, containers."
res5 = ats_engine.match_resume_to_jd(dup_resume, high_jd)
matched_names = [s["name"] for s in res5["matched_skills"]]
assert len(matched_names) == len(set(matched_names))
print(f"Scenario 5 Passed: All {len(matched_names)} matched skills deduplicated")

# Scenario 6: Missing contact
no_contact = "# John Doe\nBangalore\n## EDUCATION\nB.Tech\n## SKILLS\nPython\n## PROJECTS\nWeb App"
res6 = ats_engine.match_resume_to_jd(no_contact, "")
assert res6["contact_check"]["phone"]["detected"] is False
assert res6["contact_check"]["email"]["detected"] is False
assert res6["ats_score"] < res1["ats_score"]
print(f"Scenario 6 Passed: Missing contact flagged, ATS Score dropped to {res6['ats_score']}%")

# Scenario 7: Few projects and no metrics
no_metrics = "# Alice\nalice@test.com | +91 98765 43210\n## EDUCATION\nB.Tech\n## SKILLS\nPython\n## PROJECTS\nSimple task app"
res7 = ats_engine.match_resume_to_jd(no_metrics, "")
assert res7["ats_score"] < 70
print(f"Scenario 7 Passed: No metrics penalized, ATS Score dropped to {res7['ats_score']}%")

# Scenario 8: Skills dump
skills_dump = "# Bob\nbob@test.com | +91 98765 43210\n## EDUCATION\nB.Tech\n## SKILLS\nPython, Java, JavaScript, TypeScript, C++, C#, Go, SQL, React, Angular, Django, Flask, FastAPI, Spring Boot, Node.js, Express.js, MySQL, PostgreSQL, MongoDB, Redis, Docker, Kubernetes, AWS, Git"
res8 = ats_engine.match_resume_to_jd(skills_dump, "")
assert res8["ats_score"] < 70
assert res8["score_breakdown"]["project_evidence_contribution"] == 0
print(f"Scenario 8 Passed: Skills dump detected with 0 project evidence, ATS Score={res8['ats_score']}%")

print("\n====================================================")
print("PYTHON ENGINE: ALL 8 SCENARIOS PASSED 100%! ✓")
print("====================================================\n")
