"""
Unit Test Suite for the 6 User Scenarios:
1. ATS Score Independence (same score with or without JD)
2. Accurate JD Match & Evidence Mapping (Mandatory vs Preferred)
3. Unrelated JD Match (0% JD match, ATS score untouched)
4. Duplicate Keyword & Casing Deduplication (canonical single representation)
5. Evidence-based distinction (Explicitly Listed vs Demonstrated in Projects)
6. JD Requirement Classification (Mandatory vs Preferred weighting & Agile context)
"""

import unittest
from ats_engine import (
    match_resume_to_jd,
    parse_job_description,
    load_skill_dictionary,
    normalize_text,
    calculate_ats_score
)

RESUME_BASE = """
Alex Morgan
alex.morgan@example.com | +91 98765 43210
linkedin.com/in/alexmorgan | github.com/alexmorgan

PROFESSIONAL SUMMARY
Dynamic Software Engineer with over 2 years of experience in Java, Spring Boot, React.js, REST APIs, and SQL database systems.

TECHNICAL SKILLS
- Programming Languages: Java, Python, JavaScript, TypeScript, SQL
- Frameworks & Libraries: Spring Boot, React.js, Node.js, Express.js
- Databases: MySQL, PostgreSQL
- Tools & Cloud: Git, GitHub, Docker, Postman

PROJECTS
E-Commerce Microservices Platform | Java, Spring Boot, MySQL, REST API, Docker
- Architected and deployed microservices backend handling 15,000+ daily orders using Spring Boot and MySQL.
- Implemented secure RESTful APIs with JWT authentication and optimized SQL query execution by 35%.
- Containerized services with Docker and streamlined local developer setup.

Interactive Analytics Dashboard | React.js, JavaScript, Node.js
- Developed dynamic responsive dashboards using React.js and TypeScript, serving 5,000+ active users.
- Reduced initial page load latency by 40% through component memoization and efficient state management.

EDUCATION
Bachelor of Technology in Computer Science - CGPA: 8.8 / 10.0
"""

JAVA_FULLSTACK_JD = """
Job Title: Java Full Stack Developer
Location: Remote

Responsibilities:
- Build and maintain enterprise web applications using modern full-stack technologies.
- Design high-performance REST APIs and scalable backend microservices.

Required Qualifications (Mandatory):
- Strong proficiency in Java, Spring Boot, and REST APIs.
- Hands-on experience with React.js and modern frontend architecture.
- Solid database knowledge with relational databases such as MySQL or PostgreSQL.

Preferred Qualifications (Bonus):
- Familiarity with Docker, Kubernetes, CI/CD pipelines, and AWS.
- Experience working in an Agile/Scrum sprint environment.
- Knowledge of Microservices architecture.
"""

UNRELATED_JD = """
Job Title: Senior Fashion Designer & Creative Stylist
Location: New York, NY

Key Requirements:
- 5+ years experience in apparel sketching, garment construction, and haute couture textiles.
- Mastery of fabric draping, pattern making, color palette styling, and runway model coordination.
- Deep expertise in vintage sewing techniques and fashion exhibition curation.
"""

class TestUser6Scenarios(unittest.TestCase):

    def test_scenario_1_ats_score_independence_no_jd(self):
        """Scenario 1: Resume text without a JD produces independent ATS score, N/A JD match, and 0 missing."""
        result = match_resume_to_jd(RESUME_BASE, "")
        ats_score = result["ats_score"]
        
        self.assertGreaterEqual(ats_score, 70, "Base resume should achieve solid ATS score")
        self.assertIsNone(result["jd_match_score"], "JD match must be None (N/A) when no JD is provided")
        self.assertEqual(len(result["missing_skills"]), 0, "Missing skills list must be empty when no JD is provided")
        self.assertEqual(len(result["quick_fixes"]), 3, "Must generate exactly 3 Quick Fixes")
        # Ensure none of the quick fixes ask for unrequested JD skills
        for fix in result["quick_fixes"]:
            self.assertNotIn("Required Improvement", fix["action"], "Should not require JD improvements without JD")

    def test_scenario_2_accurate_jd_match_and_score_independence(self):
        """Scenario 2: Resume with Java Full Stack JD produces high match and IDENTICAL ATS score to Scenario 1."""
        res_no_jd = match_resume_to_jd(RESUME_BASE, "")
        res_with_jd = match_resume_to_jd(RESUME_BASE, JAVA_FULLSTACK_JD)

        # ATS Score Independence Check: Bit-for-bit identical ATS score
        self.assertEqual(
            res_no_jd["ats_score"],
            res_with_jd["ats_score"],
            f"ATS score must remain identical with or without JD! ({res_no_jd['ats_score']} vs {res_with_jd['ats_score']})"
        )

        # High JD match
        self.assertIsNotNone(res_with_jd["jd_match_score"])
        self.assertGreaterEqual(res_with_jd["jd_match_score"], 70, "Strong candidate should score >= 70% JD match")
        self.assertGreaterEqual(res_with_jd["score_breakdown"]["mandatory_match_pct"], 85, "Mandatory requirements should be >= 85% met")

        # Check evidence labels on matched skills
        matched_names = {m["name"]: m for m in res_with_jd["matched_skills"]}
        self.assertIn("Java", matched_names)
        self.assertIn("Spring Boot", matched_names)
        self.assertIn("React", matched_names)
        self.assertIn("MySQL", matched_names)
        self.assertEqual(matched_names["Java"]["evidence_label"], "Demonstrated in Project")

    def test_scenario_3_unrelated_jd_yields_zero_match_and_preserved_ats_score(self):
        """Scenario 3: Resume with unrelated JD gives 0% JD match while keeping ATS score identical."""
        res_no_jd = match_resume_to_jd(RESUME_BASE, "")
        res_unrelated = match_resume_to_jd(RESUME_BASE, UNRELATED_JD)

        # JD match must be 0%
        self.assertEqual(res_unrelated["jd_match_score"], 0, "Unrelated JD must yield 0% JD match")
        self.assertEqual(len(res_unrelated["matched_skills"]), 0, "No skills should match unrelated JD")

        # ATS score must still be identical
        self.assertEqual(
            res_no_jd["ats_score"],
            res_unrelated["ats_score"],
            "ATS score must not change even when JD is completely unrelated"
        )

    def test_scenario_4_duplicate_keywords_and_casing_deduplication(self):
        """Scenario 4: Resume with duplicates (javascript/JavaScript, React/React.js, REST API/REST APIs)."""
        resume_with_dups = """
John Doe | john@example.com | 9876543210
linkedin.com/in/johndoe | github.com/johndoe

Summary:
Developer experienced with JavaScript, javascript, REACT, React.js, rest api, REST APIs, spring, and Spring Boot.

Skills:
- JavaScript, JS, React, React.js
- REST API, REST APIs, Restful APIs
- Spring, Spring Boot

Projects:
Full Stack Web Portal | React, Node.js, Spring Boot
- Developed features with JavaScript and REST APIs for 1000 users.
"""
        result = match_resume_to_jd(resume_with_dups, "")
        matched_names = [m["name"] for m in result["matched_skills"]]

        # Check that canonical names appear only once
        js_count = sum(1 for name in matched_names if name == "JavaScript")
        react_count = sum(1 for name in matched_names if name == "React")
        rest_count = sum(1 for name in matched_names if name == "REST API")
        spring_count = sum(1 for name in matched_names if name == "Spring Boot")

        self.assertEqual(js_count, 1, "JavaScript should appear exactly once")
        self.assertEqual(react_count, 1, "React should appear exactly once")
        self.assertEqual(rest_count, 1, "REST API should appear exactly once")
        self.assertEqual(spring_count, 1, "Spring Boot should appear exactly once")

    def test_scenario_5_explicitly_listed_vs_demonstrated_evidence(self):
        """Scenario 5: Skill listed only in skills section gets lower evidence weight and Evidence Improvement fix."""
        resume_unproven = """
Alice Smith
alice@example.com | +91 91234 56789
linkedin.com/in/alicesmith | github.com/alicesmith

Summary:
Full Stack Developer with 1 year experience.

Technical Skills:
- Programming: Java, Python, Go, Rust, Ruby
- Frameworks: Spring Boot, React.js

Projects:
Simple Blog Engine | Python
- Built a personal blog with Python and SQLite.
"""
        jd = """
Required:
- Java
- Spring Boot
- Python
"""
        result = match_resume_to_jd(resume_unproven, jd)
        matched_map = {m["name"]: m for m in result["matched_skills"]}

        # Python is in project -> Demonstrated in Project, weight 1.0
        self.assertEqual(matched_map["Python"]["evidence_label"], "Demonstrated in Project")
        self.assertEqual(matched_map["Python"]["weight"], 1.0)

        # Java & Spring Boot are only in Skills section -> Explicitly Listed, weight 0.85
        self.assertEqual(matched_map["Java"]["evidence_label"], "Explicitly Listed")
        self.assertEqual(matched_map["Java"]["weight"], 0.85)
        self.assertEqual(matched_map["Spring Boot"]["evidence_label"], "Explicitly Listed")

        # Quick fixes should recommend practical evidence for Java or Spring Boot
        evidence_fixes = [f for f in result["quick_fixes"] if "Evidence Improvement" in f["action"]]
        self.assertGreaterEqual(len(evidence_fixes), 1, "Should generate an Evidence Improvement fix for listed skills")

    def test_scenario_6_jd_mandatory_vs_preferred_weighting_and_agile(self):
        """Scenario 6: Mandatory requirements are weighted heavier than preferred, and Agile context is respected."""
        dictionary = load_skill_dictionary()
        parsed = parse_job_description(JAVA_FULLSTACK_JD, dictionary)
        mand_names = {s["name"] for s in parsed["mandatory_list"]}
        pref_names = {s["name"] for s in parsed["preferred_list"]}

        # Java, Spring Boot, React, REST API should be mandatory
        self.assertIn("Java", mand_names)
        self.assertIn("Spring Boot", mand_names)
        self.assertIn("React", mand_names)
        self.assertIn("REST API", mand_names)

        # Docker, Kubernetes, CI/CD, AWS, Microservices should be preferred
        self.assertIn("Docker", pref_names)
        self.assertIn("Kubernetes", pref_names)
        self.assertIn("CI/CD", pref_names)
        self.assertIn("AWS", pref_names)
        self.assertIn("Microservices", pref_names)

        # Agile should be preferred, NOT mandatory
        self.assertIn("Agile", pref_names, "Agile should be classified as preferred per JD context")
        self.assertNotIn("Agile", mand_names, "Agile must not be forced to mandatory")


if __name__ == '__main__':
    unittest.main()
