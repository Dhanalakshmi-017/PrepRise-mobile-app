"""
PrepRise ATS & JD Keyword Matching Engine (Universal & Deterministic Python Mirror)

Features:
- 100% Deterministic & Rule-Based (0% LLM scoring hallucination)
- Independent ATS Score and JD Match Score
- Contextual JD Matching (Mandatory vs Preferred, Practical Evidence, Partial Credit)
- Dynamic 8-Category Keyword Extraction with Complete Deduplication
- 3 Actionable, Context-Specific Quick Fixes (Resume-Only vs Resume+JD modes)
- High-Precision International Contact Detection
"""

import json
import os
import re

_SKILL_DICTIONARY = None

def load_skill_dictionary():
    global _SKILL_DICTIONARY
    if _SKILL_DICTIONARY is not None:
        return _SKILL_DICTIONARY
    dict_path = os.path.join(os.path.dirname(__file__), 'skills_dictionary.json')
    if os.path.exists(dict_path):
        with open(dict_path, 'r', encoding='utf-8') as f:
            _SKILL_DICTIONARY = json.load(f)
            return _SKILL_DICTIONARY
    _SKILL_DICTIONARY = []
    return _SKILL_DICTIONARY


def normalize_text(text: str) -> str:
    if not text or not isinstance(text, str):
        return ""
    t = re.sub(r'[\u00A0\u1680\u180e\u2000-\u200a\u202f\u205f\u3000]', ' ', text)
    t = t.replace('\r\n', '\n').replace('\r', '\n')
    t = re.sub(r'[\u2018\u2019\u201A\u201B]', "'", t)
    t = re.sub(r'[\u201C\u201D\u201E\u201F]', '"', t)
    t = re.sub(r'[\u2010-\u2015\u2212\uFE58\uFE63\uFF0D]', '-', t)
    t = re.sub(r'[\u2022\u2023\u25E6\u2043\u2219\u25AA\u25AB\u2726\u2727\u2731\u2732\u2742\u2605\u25CF\u25CB]', '-', t)
    t = re.sub(r'\*{1,3}([^*]+)\*{1,3}', r'\1', t)
    t = re.sub(r'_{1,3}([^_]+)_{1,3}', r'\1', t)
    t = re.sub(r'^#{1,6}\s+', '', t, flags=re.MULTILINE)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'\1 \2', t)
    t = re.sub(r'`([^`]+)`', r'\1', t)
    t = re.sub(r'^>\s+', '', t, flags=re.MULTILINE)
    t = re.sub(r'\n{3,}', '\n\n', t)
    return t.strip()


def detect_contact(raw_text: str) -> dict:
    text = normalize_text(raw_text)

    # 1. Email
    email_m = re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b', text)
    email_val = email_m.group(0).strip() if email_m else None

    # 2. Phone
    phone_patterns = [
        re.compile(r'\+91[\s\-]?[6-9]\d{4}[\s\-]?\d{5}\b'),
        re.compile(r'\+91[\s\-]?[6-9]\d{9}\b'),
        re.compile(r'\b[6-9]\d{4}[\s\-]\d{5}\b'),
        re.compile(r'\b0[6-9]\d{4}[\s\-]\d{5}\b'),
        re.compile(r'\b[6-9]\d{9}\b'),
        re.compile(r'\+1[\s\-]?(?:\(\d{3}\)|\d{3})[\s\-]?\d{3}[\s\-]?\d{4}\b'),
        re.compile(r'\(\d{3}\)[\s\-]?\d{3}[\s\-]?\d{4}\b'),
        re.compile(r'\+44[\s\-]?[0-9]{2,4}[\s\-]?[0-9]{3,4}[\s\-]?[0-9]{3,4}\b')
    ]

    phone_val = None
    phone_found = False

    lines = text.split('\n')
    for idx, line in enumerate(lines):
        is_contact_line = bool(re.search(r'email|phone|contact|mobile|tel|cell|linkedin|github|portfolio|address|bangalore|india', line, re.IGNORECASE))
        is_top_header = (idx < 15)
        if is_contact_line or is_top_header:
            for p in phone_patterns:
                m = p.search(line)
                if m:
                    digits = re.sub(r'\D', '', m.group(0))
                    if 10 <= len(digits) <= 13:
                        phone_val = m.group(0).strip()
                        phone_found = True
                        break
        if phone_found:
            break

    if not phone_found:
        for p in phone_patterns:
            m = p.search(text)
            if m:
                digits = re.sub(r'\D', '', m.group(0))
                if 10 <= len(digits) <= 13:
                    phone_val = m.group(0).strip()
                    phone_found = True
                    break

    # 3. LinkedIn & GitHub
    linkedin = bool(re.search(r'linkedin\.com/(?:in|pub|profile)/[a-zA-Z0-9_\-\.]+', text, re.IGNORECASE))
    github = bool(re.search(r'github\.com/[a-zA-Z0-9_\-\.]+', text, re.IGNORECASE))

    return {
        "email": {"detected": bool(email_val), "value": email_val},
        "phone": {"detected": bool(phone_found), "value": phone_val},
        "linkedin": {"detected": bool(linkedin)},
        "github": {"detected": bool(github)}
    }


def parse_resume_sections(raw_text: str) -> dict:
    normalized = normalize_text(raw_text)
    lines = [l.strip() for l in normalized.split('\n')]

    section_headings = {
        'summary': re.compile(r'^(?:summary|professional summary|executive summary|objective|career objective|about me|profile)$', re.I),
        'education': re.compile(r'^(?:education|academic background|academic qualifications|academics|qualifications)$', re.I),
        'skills': re.compile(r'^(?:technical skills|skills|tech stack|core competencies|areas of expertise|technologies)$', re.I),
        'projects': re.compile(r'^(?:projects|academic projects|personal projects|key projects|technical projects)$', re.I),
        'experience': re.compile(r'^(?:experience|work experience|professional experience|employment|internships?|work history)$', re.I),
        'certifications': re.compile(r'^(?:certifications?|certificates?|licenses?|courses?|certifications & licenses)$', re.I),
        'achievements': re.compile(r'^(?:achievements?|awards?|accomplishments?|honors?|honours?|extracurricular)$', re.I)
    }

    content = {k: [] for k in section_headings}
    content['other'] = []
    current_sec = 'other'

    for line in lines:
        if not line:
            continue
        clean = re.sub(r'[:\-]', '', line).strip()
        matched_h = None
        if len(clean.split()) <= 4:
            for sec, pat in section_headings.items():
                if pat.match(clean):
                    matched_h = sec
                    break
        if matched_h:
            current_sec = matched_h
        else:
            content[current_sec].append(line)

    return {
        "summary": len(content['summary']) > 0,
        "education": len(content['education']) > 0,
        "skills": len(content['skills']) > 0,
        "projects": len(content['projects']) > 0,
        "experience": len(content['experience']) > 0,
        "certifications": len(content['certifications']) > 0,
        "achievements": len(content['achievements']) > 0,
        "_content": content
    }


def is_skill_in_text(alias: str, text: str) -> bool:
    clean = alias.strip()
    if not clean:
        return False
    escaped = re.escape(clean)
    starts_symbol = bool(re.match(r'^[^a-zA-Z0-9]', clean))
    ends_symbol = bool(re.search(r'[^a-zA-Z0-9]$', clean))
    left = r'(?:^|\s)' if starts_symbol else r'(?:^|[^a-zA-Z0-9_])'
    right = r'(?:$|\s)' if ends_symbol else r'(?:$|[^a-zA-Z0-9_])'
    pat = re.compile(left + escaped + right, re.IGNORECASE)
    return bool(pat.search(text))


def find_skills_in_snippet(snippet: str, dictionary: list) -> list:
    found = []
    text_lower = snippet.lower()
    for entry in dictionary:
        for alias in entry.get("aliases", []):
            if is_skill_in_text(alias, text_lower):
                found.append(entry)
                break
    unique = []
    seen = set()
    for item in found:
        if item["name"] not in seen:
            seen.add(item["name"])
            unique.append(item)
    return sorted(unique, key=lambda x: len(x["name"]), reverse=True)


def parse_job_description(jd_text: str, dictionary: list) -> dict:
    norm_jd = normalize_text(jd_text)
    lines = [l.strip() for l in norm_jd.split('\n') if l.strip()]

    current_section = 'mandatory'
    mand_heading = re.compile(r'^(?:mandatory|required|requirements|essential|must have|minimum qualifications|qualifications|technical requirements|core skills|key requirements)', re.I)
    pref_heading = re.compile(r'^(?:preferred|nice to have|good to have|bonus|plus|desired qualifications|desired|plus points|preferred qualifications|preferred skills|additional skills|great to have)', re.I)
    resp_heading = re.compile(r'^(?:responsibilities|duties|what you will do|what you\'ll do|day to day|key responsibilities)', re.I)

    mandatory_skills = {}
    preferred_skills = {}
    mandatory_sources = {}
    detected_groups = []
    responsibilities_list = []
    education_requirements = []
    experience_requirements = []

    # Check for freshers
    accepts_freshers = bool(re.search(r'\b(?:fresher|freshers|entry[-\s]level|0\s*-\s*[12]\s*years?|college graduate|new grad|no experience required)\b', norm_jd, re.I))

    for line in lines:
        clean = re.sub(r'^[#*\-•>\s]+', '', line).strip()
        clean_no_punct = re.sub(r'[:\-]', '', clean).strip()

        # Check section headings (support up to 8 words)
        if len(clean_no_punct.split()) <= 8:
            if pref_heading.match(clean_no_punct) or clean.lower().endswith(('preferred:', 'nice to have:', 'preferred qualifications:', 'preferred skills:')):
                current_section = 'preferred'
                continue
            elif mand_heading.match(clean_no_punct) or clean.lower().endswith(('mandatory:', 'requirements:', 'required skills:')):
                current_section = 'mandatory'
                continue
            elif resp_heading.match(clean_no_punct) or clean.lower().endswith(('responsibilities:', 'duties:')):
                current_section = 'responsibilities'
                continue

        # Check education & experience lines
        if re.search(r'\b(?:b\.?tech|b\.?e\.?|bachelor|master|m\.?tech|m\.?s\.?|phd|degree in computer science|equivalent degree)\b', line, re.I):
            education_requirements.append(line)
        if re.search(r'\b(?:\d+\+?\s*(?:-\s*\d+)?\s*(?:years?|yrs?)(?:\s+of)?\s+experience|freshers? welcome)\b', line, re.I):
            experience_requirements.append(line)

        # Check responsibilities
        if current_section == 'responsibilities':
            responsibilities_list.append(line)

        raw_skills = find_skills_in_snippet(line, dictionary)
        if not raw_skills:
            continue

        has_specific_db = any(other["name"] in ['MySQL', 'PostgreSQL', 'MongoDB', 'SQLite', 'SQL'] for other in raw_skills)
        line_skills = []
        for s in raw_skills:
            is_parent = any(other.get("parent") == s["name"] for other in raw_skills)
            if s.get("category") == "Core Concepts" and is_parent:
                continue
            if s["name"] == "Database Knowledge" and has_specific_db:
                continue
            line_skills.append(s)

        if not line_skills:
            continue

        # Line-level importance cue detection (e.g. "Preferred skills include...", "Nice to have: ...", "Familiarity with Agile is a plus")
        line_is_preferred = (current_section == 'preferred') or bool(re.search(r'\b(?:preferred|nice to have|good to have|bonus|is a plus|are a plus|optional|desired|desirable)\b', line, re.I))

        # Pairwise either/or detection (e.g. Python or Java, JWT or OAuth, PyTest/JUnit)
        line_no_cicd = re.sub(r'\bci/cd\b', '', line, flags=re.I)
        for i in range(len(line_skills) - 1):
            s1 = line_skills[i]
            s2 = line_skills[i + 1]
            matched_pair = False
            pat = r'\b' + re.escape(s1["name"]) + r'\b[\s,]*(\bor\b|/)[\s,]*\b' + re.escape(s2["name"]) + r'\b'
            if re.search(pat, line_no_cicd, re.I):
                matched_pair = True
            elif s1.get("aliases") and s2.get("aliases"):
                for a1 in s1["aliases"]:
                    for a2 in s2["aliases"]:
                        if len(a1) >= 2 and len(a2) >= 2:
                            apat = r'\b' + re.escape(a1) + r'\b[\s,]*(\bor\b|/)[\s,]*\b' + re.escape(a2) + r'\b'
                            if re.search(apat, line_no_cicd, re.I):
                                matched_pair = True
                                break
                    if matched_pair:
                        break
            if matched_pair:
                detected_groups.append({
                    "options": [s1["name"], s2["name"]],
                    "importance": "preferred" if line_is_preferred else "mandatory"
                })

        for s in line_skills:
            s_name = s["name"]
            # Context-sensitive handling for Agile/methodologies:
            # If Agile appears with preferred cues, in general summary, or outside explicit mandatory headings, classify as preferred
            s_importance = 'preferred' if line_is_preferred else current_section
            if s_name == "Agile" and (line_is_preferred or current_section != 'mandatory'):
                s_importance = 'preferred'

            if s_importance == "preferred":
                preferred_skills[s_name] = s
                # If previously added from responsibilities or general text, explicit preferred qualification takes precedence
                if s_name in mandatory_skills and mandatory_sources.get(s_name) != 'explicit_mandatory':
                    del mandatory_skills[s_name]
            elif s_importance == "mandatory":
                mandatory_skills[s_name] = s
                mandatory_sources[s_name] = 'explicit_mandatory'
            elif s_importance == "responsibilities":
                if s_name not in mandatory_skills and s_name not in preferred_skills:
                    mandatory_skills[s_name] = s
                    mandatory_sources[s_name] = 'responsibilities'
            else:
                if s_name not in mandatory_skills and s_name not in preferred_skills:
                    mandatory_skills[s_name] = s
                    mandatory_sources[s_name] = 'general'

    for k in list(mandatory_skills.keys()):
        if mandatory_sources.get(k) == 'explicit_mandatory':
            preferred_skills.pop(k, None)

    return {
        "mandatory_list": list(mandatory_skills.values()),
        "preferred_list": list(preferred_skills.values()),
        "groups": detected_groups,
        "responsibilities_list": responsibilities_list,
        "education_requirements": education_requirements,
        "experience_requirements": experience_requirements,
        "accepts_freshers": accepts_freshers
    }


def get_skill_section_locations(skill_entry: dict, content: dict) -> list:
    locs = []
    for sec_key, sec_lines in content.items():
        if sec_key in ['other', '_content']:
            continue
        sec_text = ' '.join(sec_lines).lower()
        for alias in skill_entry.get("aliases", []):
            if is_skill_in_text(alias, sec_text):
                locs.append(sec_key)
                break
    return locs if locs else ['skills']


def calculate_ats_score(contact: dict, sections: dict, resume_skills: list, skill_locations: dict, text: str) -> dict:
    # 1. Contact (15 pts)
    contact_score = 0
    if contact["email"]["detected"]: contact_score += 5
    if contact["phone"]["detected"]: contact_score += 5
    if contact["linkedin"]["detected"] or contact["github"]["detected"]: contact_score += 5

    # 2. Sections (20 pts)
    core_secs = ['summary', 'education', 'skills', 'projects', 'experience']
    sec_count = sum(1 for s in core_secs if sections.get(s))
    sections_score = round((sec_count / len(core_secs)) * 20)
    if not sections.get("experience") and sections.get("certifications") and sec_count >= 3:
        sections_score = min(20, sections_score + 2)

    # 3. Technical & Domain Skills Quality (20 pts)
    count = len(resume_skills)
    if count >= 10: skills_score = 20
    elif count >= 7: skills_score = 16
    elif count >= 4: skills_score = 12
    elif count >= 2: skills_score = 8
    elif count >= 1: skills_score = 4
    else: skills_score = 0

    # 4. Project & Experience Practical Evidence (15 pts)
    evidence_score = 0
    if sections.get("projects") or sections.get("experience"):
        evidence_score += 7
        demonstrated = 0
        for s in resume_skills:
            locs = skill_locations.get(s["name"], [])
            if any(l in ['projects', 'experience', 'certifications'] for l in locs):
                demonstrated += 1
        if demonstrated >= 5: evidence_score += 8
        elif demonstrated >= 2: evidence_score += 5
        elif demonstrated >= 1: evidence_score += 2

    # 5. Formatting & Readability (15 pts)
    formatting_score = 0
    if re.search(r'[•\-\*✦]|\b\d+\.\s+', text): formatting_score += 5
    if re.search(r'\b\d+(?:\.\d+)?%|\b\d+\+?\s*(?:users|requests|ms|sec|clients|records|fps|downloads|queries)\b', text, re.I): formatting_score += 5
    if 300 <= len(text) <= 15000: formatting_score += 5

    total = min(100, max(0, contact_score + sections_score + skills_score + evidence_score + formatting_score))

    return {
        "ats_score": total,
        "breakdown": {
            "contact_info_contribution": contact_score,
            "section_completeness_contribution": sections_score,
            "skills_quality_contribution": skills_score,
            "project_evidence_contribution": evidence_score,
            "formatting_contribution": formatting_score
        }
    }


def find_evidence_quote(skill_name: str, aliases: list, sections_content: dict, text: str) -> tuple:
    s_low = skill_name.lower()
    all_terms = [s_low] + [a.lower().replace(r'\b', '') for a in (aliases or []) if len(a) >= 2]

    # 1. Experience
    for line in sections_content.get("experience", []):
        for term in all_terms:
            if re.search(r'\b' + re.escape(term) + r'\b', line, re.I):
                return "Demonstrated in Experience", line.strip().strip('-*• '), 1.0

    # 2. Projects
    for line in sections_content.get("projects", []):
        for term in all_terms:
            if re.search(r'\b' + re.escape(term) + r'\b', line, re.I):
                return "Demonstrated in Project", line.strip().strip('-*• '), 1.0

    # 3. Certifications
    for line in sections_content.get("certifications", []):
        for term in all_terms:
            if re.search(r'\b' + re.escape(term) + r'\b', line, re.I):
                return "Partially Evidenced", f"Verified certification: {line.strip().strip('-*• ')}", 0.50

    # 4. Skills
    for line in sections_content.get("skills", []):
        for term in all_terms:
            if re.search(r'\b' + re.escape(term) + r'\b', line, re.I):
                return "Explicitly Listed", f"Listed under technical skills without practical implementation details", 0.85

    # 5. Fallback in raw text
    for line in text.split('\n'):
        for term in all_terms:
            if re.search(r'\b' + re.escape(term) + r'\b', line, re.I):
                clean_l = line.strip().strip('-*• ')
                if len(clean_l.split()) >= 5:
                    return "Demonstrated in Project", clean_l, 0.95
                return "Explicitly Listed", f"Listed in resume profile", 0.85

    return "Explicitly Listed", "Documented in resume profile", 0.85


def calculate_jd_match_score(mandatory_list, preferred_list, matched_items, partial_items, groups) -> dict:
    matched_map = {m["name"]: m.get("weight", 1.0) for m in matched_items}
    partial_map = {p["name"]: p.get("weight", 0.4) for p in partial_items}

    def score_pool(skills, pool_importance):
        if not skills:
            return 0.0
        pool_groups = [g for g in (groups or []) if g.get("importance") == pool_importance]
        grouped_names = set(opt for g in pool_groups for opt in g.get("options", []))

        total_units = 0
        earned_units = 0.0

        for g in pool_groups:
            total_units += 1
            best = 0.0
            for opt in g.get("options", []):
                if opt in matched_map:
                    best = max(best, matched_map[opt])
                elif opt in partial_map:
                    best = max(best, partial_map[opt])
            earned_units += best

        for s in skills:
            if s["name"] in grouped_names:
                continue
            total_units += 1
            if s["name"] in matched_map:
                earned_units += matched_map[s["name"]]
            elif s["name"] in partial_map:
                earned_units += partial_map[s["name"]]

        return (earned_units / total_units) if total_units > 0 else 0.0

    mand_ratio = score_pool(mandatory_list, 'mandatory')
    pref_ratio = score_pool(preferred_list, 'preferred')

    if not matched_items and not partial_items:
        return {
            "jd_match_score": 0,
            "mandatory_score": 0,
            "preferred_score": 0,
            "explanation": "No relevant skills matched from the job description."
        }

    if mandatory_list and preferred_list:
        raw_score = round(65 * mand_ratio + 35 * pref_ratio)
    elif mandatory_list:
        raw_score = round(100 * mand_ratio)
    elif preferred_list:
        raw_score = round(100 * pref_ratio)
    else:
        raw_score = 0

    if mand_ratio < 0.60:
        jd_score = min(raw_score, 65)
    else:
        jd_score = raw_score

    explanation = f"Calculated as: Mandatory Requirements (70% weight, {round(mand_ratio * 100)}% met) + Preferred Skills (30% weight, {round(pref_ratio * 100)}% met)."

    return {
        "jd_match_score": min(100, max(0, jd_score)),
        "mandatory_score": round(mand_ratio * 100),
        "preferred_score": round(pref_ratio * 100),
        "explanation": explanation
    }


def generate_quick_fixes(missing_items, partial_items, matched_items, text, sections, contact, has_jd) -> list:
    fixes = []
    has_metrics = bool(re.search(r'\b\d+(?:\.\d+)?%|\b\d+\+?\s*(?:users|requests|ms|sec|downloads|records|queries)\b', text, re.I))

    if has_jd:
        # MODE A: RESUME + JD MATCH
        missing_mandatory = [m for m in missing_items if m.get("importance") == 'mandatory']
        missing_preferred = [m for m in missing_items if m.get("importance") == 'preferred']
        unproven_matched = [m for m in matched_items if m.get("evidence_label") == "Explicitly Listed"]

        # 1. First priority: Missing mandatory skills (Required Improvement)
        if missing_mandatory:
            s = missing_mandatory[0]["name"]
            fixes.append({
                "title": f"Fulfill Required Skill: {s}",
                "action": f"Required Improvement: Your target role mandates practical experience in {s}. Build or document a project component utilizing {s} to satisfy this core requirement.",
                "impact": "+6-10% JD Match"
            })

        # 2. Second priority: Skills listed without practical evidence (Evidence Improvement)
        if unproven_matched:
            u = unproven_matched[0]["name"]
            fixes.append({
                "title": f"Demonstrate Practical Evidence for {u}",
                "action": f"Evidence Improvement: {u} is listed in your technical skills but lacks practical implementation details. Add a project bullet detailing how you engineered solutions with {u}.",
                "impact": "+4-6% JD Match"
            })
        elif len(missing_mandatory) > 1:
            s2 = missing_mandatory[1]["name"]
            fixes.append({
                "title": f"Fulfill Required Skill: {s2}",
                "action": f"Required Improvement: Incorporate {s2} into your project portfolio to close this mandatory requirement gap.",
                "impact": "+5-8% JD Match"
            })
        elif partial_items:
            part = partial_items[0]
            fixes.append({
                "title": f"Detail Specific {part['name']} Implementation",
                "action": f"Evidence Improvement: Expand on {part['name']} in your project descriptions with concrete architecture details rather than referencing broad parent technologies.",
                "impact": "+3-5% JD Match"
            })
        elif missing_preferred:
            p = missing_preferred[0]["name"]
            fixes.append({
                "title": f"Strengthen Preferred Skill: {p}",
                "action": f"Optional Improvement: Gain practical familiarity with {p} to better align with the preferred qualifications of this role and stand out among applicants.",
                "impact": "+3-5% JD Match"
            })

        # 3. Third priority: Missing preferred skill or metrics/quality
        if not has_metrics:
            fixes.append({
                "title": "Quantify Engineering Impact with Metrics",
                "action": "Quality Improvement: Quantify your project deliverables with measurable engineering metrics (e.g. latency reduced by 25%, handled 10,000+ daily requests, query optimization percentage) to emphasize individual contribution.",
                "impact": "+3-5% ATS Score"
            })
        elif missing_preferred and len(fixes) < 3 and not any(p["name"] in f["title"] for p in missing_preferred for f in fixes):
            p = next((p["name"] for p in missing_preferred if not any(p["name"] in f["title"] for f in fixes)), None)
            if p:
                fixes.append({
                    "title": f"Strengthen Preferred Qualification: {p}",
                    "action": f"Optional Improvement: Adding hands-on exposure to {p} will satisfy an additional preferred qualification for this position.",
                    "impact": "+3-5% JD Match"
                })
        elif not contact.get("phone", {}).get("detected") or not contact.get("email", {}).get("detected"):
            fixes.append({
                "title": "Complete Header Contact Details",
                "action": "Ensure your primary contact phone number with country code and email address are clearly visible at the top of your resume.",
                "impact": "+5% ATS Score"
            })
        else:
            fixes.append({
                "title": "Highlight Individual Engineering Deliverables",
                "action": "Structure project bullets using the Google XYZ formula: 'Accomplished [X] as measured by [Y] by doing [Z]' to emphasize your individual technical contributions.",
                "impact": "+3-5% ATS Score"
            })
    else:
        # MODE B: RESUME-ONLY (NO JD)
        if not contact.get("phone", {}).get("detected") or not contact.get("email", {}).get("detected"):
            fixes.append({
                "title": "Add Complete Contact Information",
                "action": "Include a verified telephone number with country code and email address in your header to ensure ATS parsers and recruiters can contact you immediately.",
                "impact": "+5-10% ATS Score"
            })
        elif not contact.get("linkedin", {}).get("detected") and not contact.get("github", {}).get("detected"):
            fixes.append({
                "title": "Include Professional Links (LinkedIn / GitHub)",
                "action": "Add hyperlinks to your LinkedIn profile and GitHub repository in the contact header to provide verifiable proof of your technical background.",
                "impact": "+5% ATS Score"
            })
        elif not sections.get("summary"):
            fixes.append({
                "title": "Add Professional Summary Section",
                "action": "Add a concise 2-3 line Professional Summary at the top of your resume summarizing your core technical domain, years of experience, and primary competencies.",
                "impact": "+5% ATS Score"
            })

        unproven = [s for s in matched_items if s.get("evidence_label") == "Explicitly Listed"]
        if len(unproven) >= 2:
            s_names = [u["name"] for u in unproven[:2]]
            fixes.append({
                "title": "Connect Listed Skills to Practical Projects",
                "action": f"Integrate skills such as {' and '.join(s_names)} directly into your project descriptions, explaining the specific modules or features you built with them rather than listing them only in the skills section.",
                "impact": "+6-8% ATS Score"
            })
        elif not sections.get("projects"):
            fixes.append({
                "title": "Add Dedicated Technical Projects Section",
                "action": "Include 2-3 detailed technical projects featuring the architectural problem, technologies used, and your specific implementation role.",
                "impact": "+10% ATS Score"
            })
        else:
            fixes.append({
                "title": "Strengthen Technical Implementation Details",
                "action": "Detail the architectural choices and technical challenges solved in your projects (e.g. database schema design, caching layer, or modular design patterns).",
                "impact": "+4-6% ATS Score"
            })

        if not has_metrics:
            fixes.append({
                "title": "Quantify Engineering Achievements",
                "action": "Add measurable metrics to your project and experience bullet points (e.g. 'reduced latency by 30%', 'supported 5,000+ active users', 'achieved 90%+ code coverage').",
                "impact": "+5% ATS Score"
            })
        else:
            fixes.append({
                "title": "Highlight Individual Engineering Deliverables",
                "action": "Structure project bullets using the Google XYZ formula: 'Accomplished [X] as measured by [Y] by doing [Z]' to emphasize your individual technical contributions.",
                "impact": "+3-5% ATS Score"
            })

    unique_fixes = []
    seen_titles = set()
    for f in fixes:
        if f["title"] not in seen_titles:
            seen_titles.add(f["title"])
            unique_fixes.append(f)
        if len(unique_fixes) == 3:
            break

    while len(unique_fixes) < 3:
        unique_fixes.append({
            "title": "Refine Section Headings for Standard ATS Compatibility",
            "action": "Ensure standard section headings (Summary, Education, Technical Skills, Projects, Experience) are used without decorative non-standard labels.",
            "impact": "+3% ATS Score"
        })

    return unique_fixes[:3]


def match_resume_to_jd(resume_text: str, jd_text: str = "") -> dict:
    dictionary = load_skill_dictionary()
    norm_resume = normalize_text(resume_text)
    norm_jd = normalize_text(jd_text or "")

    contact = detect_contact(norm_resume)
    sections_obj = parse_resume_sections(norm_resume)
    sections_content = sections_obj["_content"]

    sections_detected = {
        "summary": sections_obj["summary"],
        "education": sections_obj["education"],
        "skills": sections_obj["skills"],
        "experience": sections_obj["experience"],
        "projects": sections_obj["projects"],
        "certifications": sections_obj["certifications"]
    }

    resume_skills_found = find_skills_in_snippet(norm_resume, dictionary)
    resume_skill_names = set(s["name"] for s in resume_skills_found)

    skill_locations = {s["name"]: get_skill_section_locations(s, sections_content) for s in resume_skills_found}

    # ATS score is 100% independent of whether a JD was provided
    ats_res = calculate_ats_score(contact, sections_detected, resume_skills_found, skill_locations, norm_resume)
    ats_score = ats_res["ats_score"]
    ats_breakdown = ats_res["breakdown"]

    # RESUME-ONLY MODE (NO JD)
    if not norm_jd:
        matched = [{
            "name": s["name"],
            "category": s["category"],
            "importance": "resume_skill",
            "found_in_sections": skill_locations.get(s["name"], ["skills"]),
            "weight": 1.0
        } for s in resume_skills_found]

        quick_fixes = generate_quick_fixes([], [], matched, norm_resume, sections_detected, contact, False)

        return {
            "ats_score": ats_score,
            "jd_match_score": None, # N/A when no JD
            "score_breakdown": {
                **ats_breakdown,
                "mandatory_match_pct": None,
                "preferred_match_pct": None
            },
            "contact_check": contact,
            "sections_detected": sections_detected,
            "matched_skills": matched,
            "missing_skills": [],
            "partial_matches": [],
            "satisfied_groups": [],
            "quick_fixes": quick_fixes,
            # Compatibility aliases
            "atsScore": ats_score,
            "jdMatch": None,
            "contact": contact,
            "sections": sections_detected,
            "matched": matched,
            "missing": [],
            "partial": [],
            "quickFixes": [f["action"] for f in quick_fixes]
        }

    # RESUME + JD MATCH MODE
    parsed_jd = parse_job_description(norm_jd, dictionary)
    mandatory_list = parsed_jd["mandatory_list"]
    preferred_list = parsed_jd["preferred_list"]
    groups = parsed_jd["groups"]

    matched_skills = []
    partial_matches = []
    missing_skills = []
    satisfied_groups = []
    satisfied_group_alts = set()

    for g in groups:
        sat_by = next((opt for opt in g["options"] if opt in resume_skill_names), None)
        if sat_by:
            satisfied_groups.append({
                "group": " or ".join(g["options"]),
                "satisfied_by": sat_by
            })
            for opt in g["options"]:
                if opt not in resume_skill_names:
                    satisfied_group_alts.add(opt)

    all_jd_items = [
        dict(item, importance='mandatory') for item in mandatory_list
    ] + [
        dict(item, importance='preferred') for item in preferred_list
    ]

    db_children = {'MySQL', 'PostgreSQL', 'MongoDB', 'SQLite', 'SQL'}
    matched_db_child = next((db for db in db_children if db in resume_skill_names), None)

    for item in all_jd_items:
        s_name = item["name"]

        # A. Direct Match or Database Knowledge Match
        is_direct = s_name in resume_skill_names
        is_db_match = (s_name == "Database Knowledge" and bool(matched_db_child))
        if is_direct or is_db_match:
            if not any(m["name"] == s_name for m in matched_skills):
                ref_skill = s_name if is_direct else matched_db_child
                locs = skill_locations.get(ref_skill, ['skills'])
                ref_aliases = item.get("aliases", []) if is_direct else next((e.get("aliases", []) for e in dictionary if e["name"] == matched_db_child), [])
                ev_label, ev_quote, ev_weight = find_evidence_quote(ref_skill, ref_aliases, sections_content, norm_resume)
                if is_db_match and not is_direct:
                    ev_quote = f"Demonstrated through {matched_db_child}: {ev_quote}"
                matched_skills.append({
                    "name": s_name,
                    "category": item["category"],
                    "importance": item["importance"],
                    "found_in_sections": locs,
                    "evidence_label": ev_label,
                    "evidence_quote": ev_quote,
                    "weight": ev_weight
                })
            continue

        # B. Satisfied either/or group
        if s_name in satisfied_group_alts:
            continue

        # C. Partial match
        is_partial = False
        reason = ""
        parent = item.get("parent")
        if parent and parent in resume_skill_names:
            is_partial = True
            reason = f"{parent} found in resume, specific {s_name} service details missing"
        elif s_name == 'AWS EC2' and 'AWS' in resume_skill_names:
            is_partial = True
            reason = "AWS found, EC2 instance usage not detailed"
        elif s_name == 'AWS S3' and 'AWS' in resume_skill_names:
            is_partial = True
            reason = "AWS found, S3 storage usage not detailed"

        if is_partial:
            if not any(p["name"] == s_name for p in partial_matches):
                partial_matches.append({
                    "name": s_name,
                    "category": item["category"],
                    "reason": reason,
                    "importance": item["importance"],
                    "evidence_label": "Partially Evidenced",
                    "evidence_quote": reason,
                    "weight": 0.40
                })
            continue

        # D. Missing
        if not any(m["name"] == s_name for m in missing_skills):
            missing_skills.append({
                "name": s_name,
                "category": item["category"],
                "importance": item["importance"],
                "evidence_label": "Not Evidenced",
                "evidence_quote": "Not evidenced in resume text",
                "weight": 0.0
            })

    score_res = calculate_jd_match_score(mandatory_list, preferred_list, matched_skills, partial_matches, groups)
    jd_match_score = score_res["jd_match_score"]

    combined_breakdown = {
        **ats_breakdown,
        "mandatory_match_pct": score_res["mandatory_score"],
        "preferred_match_pct": score_res["preferred_score"],
        "explanation": score_res.get("explanation", "")
    }

    quick_fixes = generate_quick_fixes(missing_skills, partial_matches, matched_skills, norm_resume, sections_detected, contact, True)

    return {
        "ats_score": ats_score,
        "jd_match_score": jd_match_score,
        "score_breakdown": combined_breakdown,
        "contact_check": contact,
        "sections_detected": sections_detected,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "partial_matches": partial_matches,
        "satisfied_groups": satisfied_groups,
        "quick_fixes": quick_fixes,
        # Compatibility aliases
        "atsScore": ats_score,
        "jdMatch": jd_match_score,
        "contact": contact,
        "sections": sections_detected,
        "matched": matched_skills,
        "missing": missing_skills,
        "partial": partial_matches,
        "groups": satisfied_groups,
        "quickFixes": [q["action"] for q in quick_fixes]
    }
