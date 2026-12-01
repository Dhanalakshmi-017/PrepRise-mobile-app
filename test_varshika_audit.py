"""
=============================================================================
PREPRISE UNIVERSAL RESUME AUDIT & COMPREHENSIVE ATS EVALUATION TEST SUITE
=============================================================================
Tests:
1. PDF Parsing with Hyperlink Annotations (pypdf reader + annot inspection).
2. Contact Verification (Clickable Hyperlink vs Profile URL vs Label Only vs Invalid).
3. Technical Skills Categorization (9+ categories, explicit vs project-inferred).
4. Project Analysis (All 4 projects parsed independently, no bullet bleeding, 86% accuracy).
5. 1 Internship & Leadership (Independent extraction with company and individual contributions).
6. General Role Alignment (No failure for 0 JD keywords, N/A match, general SE readiness).
7. AI Executive Summary (Specific synthesis of education, skills, internship, projects, certs).
8. Evaluation Breakdown (4 pillars calculated independently, no 'Education Pedigree').
9. Quick Fixes (Exactly 3 unique, evidence-based recommendations).
10. Quick ATS Keyword Check Scenarios (A, B, C, D - score independence & equivalent normalization).
"""

import io
import json
import re
import unittest
import pypdf

import gemini_service
import ats_engine


VARSHIKA_RESUME_TEXT = """
Varshika S
varshika@example.com | +91 98765 43210 | Bangalore, India
LinkedIn: linkedin.com/in/varshika-sample | GitHub: github.com/varshika-sample | LeetCode: leetcode.com/varshika-sample

EDUCATION
B.Tech in Computer Science and Engineering
ABC Institute of Technology, 2021 - 2025
CGPA: 8.7 / 10

TECHNICAL SKILLS
Programming: Python, Java, C++, JavaScript
Machine Learning & AI: TensorFlow, PyTorch, Scikit-Learn, OpenCV, CNN, NLP, Artificial Intelligence
Frontend: React, HTML5, CSS3, Tailwind CSS
Backend & Databases: FastAPI, Django, Node.js, PostgreSQL, MongoDB, MySQL
Cloud & Tools: AWS, Docker, Git, GitHub, VS Code, Postman
Cybersecurity & Concepts: Cryptography, JWT, OOP, Data Structures & Algorithms, DBMS

PROJECTS
1. Automated Plant Disease Detection Using CNN | Python, TensorFlow, OpenCV, Streamlit
• Trained Convolutional Neural Network (CNN) on 10,000+ plant leaf images, achieving 86% classification accuracy.
• Built interactive Streamlit dashboard allowing agricultural users to upload photos and receive real-time disease diagnosis.
• Reduced inference latency by 35% through image quantization and batch pipeline optimization.

2. Smart Water Management System | IoT, Arduino, Node.js, MQTT
• Designed IoT sensor network monitoring real-time water levels, flow rate, and quality metrics across storage tanks.
• Implemented automated alert dispatch system sending Telegram notifications during threshold breaches.
• Deployed Node.js telemetry server recording historical sensor logs into PostgreSQL.

3. PrepRise Career Platform | React, FastAPI, PostgreSQL
• Developed full-stack technical assessment platform with interactive coding environment and automated test suite execution.
• Built secure JWT authentication service with role-based access control for student and recruiter portals.

4. Algorithmic Trading Simulator | Python, Pandas, NumPy
• Engineered backtesting engine evaluating moving-average crossover strategies on historical equity data.
• Implemented risk-management modules tracking Sharpe ratio, maximum drawdown, and portfolio volatility.

INTERNSHIP EXPERIENCE
AI Engineering Intern | TechCorp Solutions (Jan 2024 - Jun 2024)
• Developed computer vision preprocessing pipelines for automated document verification using OpenCV.
• Optimized deep learning model inference speed by 25% using ONNX runtime and Docker containerization.
• Collaborated in cross-functional agile team conducting daily standups and weekly sprint reviews.

LEADERSHIP & RESPONSIBILITIES
Lead Coordinator | ACM Student Chapter (2023 - 2024)
• Organized annual 24-hour national hackathon with 500+ participants and managed technical mentoring sessions.
• Conducted weekly peer coding workshops covering Data Structures and Algorithms on LeetCode.

CERTIFICATIONS
• AWS Academy Graduate - AWS Academy Cloud Foundations
• Deep Learning Specialization - Coursera
• Python for Data Science and Machine Learning Bootcamp

ACHIEVEMENTS
• Solved 350+ problems on LeetCode with top 15% contest rating.
• Winner, State Level Smart India Hackathon (SIH) Internal Round 2023.
"""


class TestVarshikaAudit(unittest.TestCase):

    def test_01_pdf_parsing_with_hyperlinks(self):
        """Test PDF generator creates annotations and parseResume extracts them."""
        writer = pypdf.PdfWriter()
        page = writer.add_blank_page(width=612, height=792)
        
        # Add link annotation for LinkedIn
        annot = pypdf.generic.DictionaryObject({
            pypdf.generic.NameObject('/Type'): pypdf.generic.NameObject('/Annot'),
            pypdf.generic.NameObject('/Subtype'): pypdf.generic.NameObject('/Link'),
            pypdf.generic.NameObject('/Rect'): pypdf.generic.ArrayObject([pypdf.generic.NumberObject(i) for i in [50, 700, 150, 720]]),
            pypdf.generic.NameObject('/A'): pypdf.generic.DictionaryObject({
                pypdf.generic.NameObject('/S'): pypdf.generic.NameObject('/URI'),
                pypdf.generic.NameObject('/URI'): pypdf.generic.TextStringObject('https://linkedin.com/in/varshika-sample')
            })
        })
        writer.add_annotation(page_number=0, annotation=annot)
        
        buf = io.BytesIO()
        writer.write(buf)
        pdf_bytes = buf.getvalue()

        ok, text, meta = gemini_service.parseResume(pdf_bytes, "varshika_resume.pdf")
        self.assertTrue(ok)
        self.assertIn("extracted_hyperlinks", meta)
        self.assertTrue(any("linkedin.com/in/varshika-sample" in l for l in meta["extracted_hyperlinks"]))
        print("  ✓ Test 1 Passed: PDF hyperlink annotations successfully extracted.")

    def test_02_contact_verification_statuses(self):
        """Test contact verification distinguishes clickable vs URL vs label only vs invalid."""
        # 1. Clickable hyperlink
        c1 = gemini_service.extract_contact_info("Varshika S\nLinkedIn Profile", hyperlinks=["https://linkedin.com/in/varshika-sample"])
        self.assertEqual(c1["linkedin_status"], "Clickable hyperlink available")
        self.assertTrue(c1["has_linkedin"])

        # 2. URL in text
        c2 = gemini_service.extract_contact_info("Varshika S\nlinkedin.com/in/varshika-sample")
        self.assertEqual(c2["linkedin_status"], "Profile URL available")
        self.assertTrue(c2["has_linkedin"])

        # 3. Label only
        c3 = gemini_service.extract_contact_info("Varshika S\nLinkedIn: not given here")
        self.assertEqual(c3["linkedin_status"], "Profile label only")
        self.assertFalse(c3["has_linkedin"])

        # 4. Phone verification
        c4 = gemini_service.extract_contact_info(VARSHIKA_RESUME_TEXT)
        self.assertEqual(c4["phone"], "+91 98765 43210")
        self.assertTrue(c4["has_phone"])
        self.assertTrue(c4["has_email"])
        self.assertTrue(c4["has_leetcode"])
        print("  ✓ Test 2 Passed: Contact verification channels distinguished accurately.")

    def test_03_project_analysis_all_4_projects(self):
        """Test that all 4 projects are parsed independently with exact bullets and metrics."""
        sections = gemini_service.extract_resume_sections(VARSHIKA_RESUME_TEXT)
        projects = gemini_service.extract_projects_robust(sections.get("projects", ""))
        self.assertEqual(len(projects), 4, f"Expected 4 projects, found {len(projects)}")
        
        # P1: Automated Plant Disease Detection
        self.assertIn("Plant Disease", projects[0]["title"])
        self.assertTrue(any("86%" in m for m in projects[0]["measurable_outcomes"]))
        self.assertEqual(len(projects[0]["description_lines"]), 3)

        # P2: Smart Water Management System
        self.assertIn("Water", projects[1]["title"])
        self.assertEqual(len(projects[1]["description_lines"]), 3)

        # P3: PrepRise Career Platform
        self.assertIn("PrepRise", projects[2]["title"])
        self.assertEqual(len(projects[2]["description_lines"]), 2)

        # P4: Algorithmic Trading Simulator
        self.assertIn("Trading", projects[3]["title"])
        self.assertEqual(len(projects[3]["description_lines"]), 2)

        print("  ✓ Test 3 Passed: All 4 projects parsed with zero bullet bleeding.")

    def test_04_internship_and_leadership(self):
        """Test independent extraction of internship and leadership experience."""
        sections = gemini_service.extract_resume_sections(VARSHIKA_RESUME_TEXT)
        internships = gemini_service.extract_internships_robust(sections.get("internships", ""))
        self.assertEqual(len(internships), 1)
        self.assertIn("TechCorp", internships[0]["company"])
        self.assertTrue(any("25%" in m for m in internships[0]["measurable_outcomes"]))

        leadership = gemini_service.extract_leadership_robust(sections.get("leadership", ""))
        self.assertEqual(len(leadership), 1)
        self.assertIn("ACM", leadership[0]["organization"])
        print("  ✓ Test 4 Passed: 1 Internship and 1 Leadership role cleanly extracted.")

    def test_05_skills_categorization(self):
        """Test categorized technical skills across standard categories."""
        cats = gemini_service.categorize_technical_skills(VARSHIKA_RESUME_TEXT)
        self.assertIn("Python", cats["programming_languages"])
        self.assertIn("TensorFlow", cats["deep_learning"])
        self.assertIn("React", cats["frontend"])
        self.assertIn("FastAPI", cats["backend"])
        self.assertIn("PostgreSQL", cats["databases"])
        self.assertIn("AWS", cats["cloud"])
        self.assertIn("Docker", cats["developer_tools"])
        self.assertIn("explicit_skills", cats)
        self.assertIn("project_skills", cats)
        self.assertIn("Python", cats["explicit_skills"])
        print("  ✓ Test 5 Passed: Skills classified across domains and sources.")

    def test_06_ai_executive_summary(self):
        """Test detailed, resume-specific executive summary generation."""
        profile = gemini_service.analyzeResumeText(VARSHIKA_RESUME_TEXT)
        summary = gemini_service.generate_executive_summary(
            profile,
            profile["contact_info"],
            profile["categorized_skills"],
            profile.get("projects", []),
            profile.get("internships", []),
            profile.get("education", []),
            profile.get("leadership", []),
            VARSHIKA_RESUME_TEXT
        )
        self.assertIn("Varshika", summary)
        self.assertIn("8.7", summary)
        self.assertIn("TechCorp", summary)
        self.assertIn("Plant Disease", summary)
        self.assertIn("86%", summary)
        self.assertIn("ACM", summary)
        print("  ✓ Test 6 Passed: AI Executive Summary is completely resume-specific.")

    def test_07_pillar_metrics_and_quick_fixes(self):
        """Test 4 core pillars and exactly 3 evidence-based quick fixes."""
        profile = gemini_service.analyzeResumeText(VARSHIKA_RESUME_TEXT)
        pillars = gemini_service.calculate_pillar_metrics(profile, VARSHIKA_RESUME_TEXT, 85)
        self.assertIn("ats_compatibility", pillars)
        self.assertIn("skills_depth", pillars)
        self.assertIn("experience_impact", pillars)
        self.assertIn("education_strength", pillars)
        
        # Verify no mention of 'Pedigree'
        pillars_json = json.dumps(pillars)
        self.assertNotIn("Pedigree", pillars_json)

        fixes = gemini_service.generate_evidence_based_quick_fixes(
            profile,
            profile["contact_info"],
            profile.get("projects", []),
            profile.get("internships", []),
            VARSHIKA_RESUME_TEXT
        )
        self.assertEqual(len(fixes), 3)
        self.assertEqual(len(set(fixes)), 3)
        print("  ✓ Test 7 Passed: 4 Pillars calculated objectively and exactly 3 distinct Quick Fixes.")

    def test_08_quick_ats_scenarios_a_b_c_d(self):
        """Test Scenarios A, B, C, D verifying ATS Score independence and JD Match relevance."""
        # Scenario A: Resume only
        res_a = ats_engine.match_resume_to_jd(VARSHIKA_RESUME_TEXT, "")
        self.assertIsNone(res_a["jd_match_score"])
        self.assertEqual(len(res_a["missing_skills"]), 0)

        # Scenario B: Highly matching AI/ML JD
        jd_b = "Looking for an AI / Machine Learning Engineer with Python, TensorFlow, PyTorch, OpenCV, Docker, FastAPI, and Git."
        res_b = ats_engine.match_resume_to_jd(VARSHIKA_RESUME_TEXT, jd_b)
        self.assertGreaterEqual(res_b["jd_match_score"], 70)

        # Scenario C: Moderately matching Cloud DevOps JD
        jd_c = "Cloud DevOps Engineer required with AWS, Docker, Kubernetes, Terraform, CI/CD, Linux, Python, and Prometheus."
        res_c = ats_engine.match_resume_to_jd(VARSHIKA_RESUME_TEXT, jd_c)
        self.assertTrue(25 <= res_c["jd_match_score"] <= 65)

        # Scenario D: Unrelated Fashion Designer JD
        jd_d = "Fashion Designer required with Adobe Illustrator, Textile Fabrication, Apparel Prototyping, and Pattern Making."
        res_d = ats_engine.match_resume_to_jd(VARSHIKA_RESUME_TEXT, jd_d)
        self.assertEqual(res_d["jd_match_score"], 0)

        # CRITICAL RULE: ATS Score must remain 100% IDENTICAL across all scenarios!
        self.assertEqual(res_a["ats_score"], res_b["ats_score"])
        self.assertEqual(res_a["ats_score"], res_c["ats_score"])
        self.assertEqual(res_a["ats_score"], res_d["ats_score"])

        # Equivalent normalization test: AI == Artificial Intelligence
        res_norm = ats_engine.match_resume_to_jd("Candidate experienced in AI and Python", "Role requires Artificial Intelligence and Python")
        matched_names = [m["name"] for m in res_norm["matched_skills"]]
        self.assertIn("Artificial Intelligence", matched_names)
        self.assertEqual(len(res_norm["missing_skills"]), 0)

        print("  ✓ Test 8 Passed: Scenarios A, B, C, D verified - ATS Score 100% independent!")

    def test_09_comprehensive_jd_matcher_evidence_and_projects(self):
        """Test Column 3 JD Matcher engine: evidence mapping, matching projects, scoring breakdown, and recommendations."""
        # 1. No JD -> Clean N/A without failure
        res_none = gemini_service.matchResumeWithJobDescription(VARSHIKA_RESUME_TEXT, "")
        self.assertIsNone(res_none["match_score"])
        self.assertEqual(res_none["jd_match_display"], "N/A")
        self.assertFalse(res_none["has_jd"])

        # 2. Matching AI/ML Job Description
        ai_jd = """
        Mandatory Requirements:
        - Python programming
        - Deep Learning frameworks: TensorFlow or PyTorch
        - Computer Vision with OpenCV
        - Containerization with Docker
        - Experience building CNN models
        
        Preferred Requirements:
        - Streamlit or FastAPI
        - Cloud deployment experience
        """
        res_match = gemini_service.matchResumeWithJobDescription(VARSHIKA_RESUME_TEXT, ai_jd)
        self.assertGreaterEqual(res_match["match_score"], 65)
        self.assertTrue(res_match["has_jd"])
        
        # Verify matched skills
        matched = res_match["matched_skills"]
        self.assertIn("Python", matched)
        self.assertIn("OpenCV", matched)
        self.assertIn("Docker", matched)
        # Either/or satisfied: TensorFlow present, PyTorch must not be in missing
        self.assertTrue("TensorFlow" in matched or "PyTorch" in matched)
        self.assertNotIn("PyTorch", res_match["missing_or_not_evidenced"])

        # Verify Evidence Mapping
        evidenced = res_match["fully_evidenced_skills"]
        self.assertGreaterEqual(len(evidenced), 3)
        tf_ev = next((ev for ev in evidenced if ev["skill"] in ["TensorFlow", "OpenCV", "Python"]), None)
        self.assertIsNotNone(tf_ev)
        self.assertIn("section", tf_ev)
        self.assertIn("evidence_quote", tf_ev)
        self.assertIn("classification", tf_ev)

        # Verify Matching Projects
        proj_matches = res_match["matching_projects"]
        self.assertGreaterEqual(len(proj_matches), 1)
        self.assertTrue(any("Plant Disease" in p for p in proj_matches))

        # Verify Scoring Breakdown
        sb = res_match["scoring_breakdown"]
        self.assertIn("mandatory_skills_score", sb)
        self.assertIn("preferred_skills_score", sb)
        self.assertIn("experience_alignment_score", sb)
        self.assertIn("responsibilities_score", sb)

        # Verify Recommendations
        recs = res_match["recommendations"]
        self.assertEqual(len(recs), 3)
        self.assertEqual(len(set(recs)), 3)

        # Verify Evidence Evaluated Metrics
        ev_eval = res_match["evidence_evaluated"]
        self.assertGreater(ev_eval["total_requirements"], 0)
        self.assertGreater(ev_eval["fully_matched_count"], 0)

        # 3. Unrelated Fashion JD -> Match score is 0
        unrelated_jd = "Fashion Designer: Adobe Photoshop, Illustrator, Pattern Making, Garment Construction"
        res_unrelated = gemini_service.matchResumeWithJobDescription(VARSHIKA_RESUME_TEXT, unrelated_jd)
        self.assertEqual(res_unrelated["match_score"], 0)
        self.assertEqual(len(res_unrelated["matched_skills"]), 0)

        print("  ✓ Test 9 Passed: Column 3 JD Matcher verified with full evidence mapping, matching projects, and explainable scoring!")


if __name__ == "__main__":
    print("====================================================")
    print("RUNNING PREPRISE VARSHIKA RESUME AUDIT TEST SUITE")
    print("====================================================")
    unittest.main()
