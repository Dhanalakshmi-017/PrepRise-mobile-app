import urllib.request
import json
import base64

def test_text_upload():
    url = "http://localhost:8000/api/upload-resume"
    payload = {
        "filename": "sample_resume.txt",
        "resume_text": """
        John Doe
        Email: john.doe@college.edu | Phone: +91 9876543210
        LinkedIn: linkedin.com/in/johndoe | GitHub: github.com/johndoe
        
        Education:
        B.Tech in Computer Science and Engineering, National Institute of Technology (2022 - 2026) | CGPA: 8.9
        
        Technical Skills:
        Languages: Python, JavaScript, Java, C++, TypeScript
        Frameworks & Libraries: React, Node.js, Express, FastAPI, Django
        Databases: PostgreSQL, MongoDB, MySQL, Redis
        Developer Tools: Git, Docker, AWS, Postman, Linux
        
        Projects:
        1. Cloud-Based E-Commerce Platform
           - Architected full-stack microservices with React, FastAPI, and PostgreSQL.
           - Implemented Redis caching, reducing API response latency by 45%.
           - Integrated Razorpay payment gateway and Dockerized application for AWS deployment.
        
        2. Real-Time Collaborative Code Editor
           - Built real-time operational transformation engine using WebSockets and Node.js.
           - Integrated syntax highlighting, multi-cursor presence, and automated test runners.
        
        Experience:
        Software Engineering Intern - TechCorp Innovations (May 2025 - July 2025)
        - Engineered scalable RESTful microservices processing 50,000+ daily requests.
        - Optimized database queries and index schemas, improving query execution time by 30%.
        """,
        "target_role": "Software Engineering"
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(req, timeout=10) as res:
        data = json.loads(res.read().decode("utf-8"))
        print("Status Code:", res.status)
        print("Status:", data.get("status"))
        print("Filename:", data.get("filename"))
        analysis = data.get("analysis", {})
        print("ATS Score:", analysis.get("ats_score"))
        print("Score Grade:", analysis.get("score_grade"))
        print("Target Role:", analysis.get("target_role"))
        print("Role Match Pct:", analysis.get("role_match_pct"))
        print("Matched Keywords:", analysis.get("role_matching", {}).get("matched_keywords"))
        print("Missing Keywords:", analysis.get("role_matching", {}).get("missing_keywords"))
        print("Pillars:", list(analysis.get("metrics", {}).keys()))
        print("Strengths:", analysis.get("strengths"))
        print("Fixes:", analysis.get("actionable_fixes"))
        print("Candidate Name:", data.get("profile", {}).get("name"))
        assert "analysis" in data
        assert analysis.get("ats_score") > 0
        print("\nALL BACKEND ANALYSIS ASSERTIONS PASSED SUCCESSFULLY!")

if __name__ == "__main__":
    test_text_upload()
