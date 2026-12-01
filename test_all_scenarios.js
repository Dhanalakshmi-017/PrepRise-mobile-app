const assert = require('assert');
const {
  normalizeText,
  detectContact,
  parseResumeSections,
  parseJobDescription,
  matchResumeToJD
} = require('./ats_engine');

console.log('====================================================');
console.log('PREPRISE ATS & JD ENGINE — 8 SCENARIO AUDIT SUITE');
console.log('====================================================\n');

// Base high-quality resume (Nikhil Raj)
const baseResume = `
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
- **Programming Languages:** Python, Java, JavaScript, TypeScript
- **Backend Frameworks:** Django, Flask, Spring Boot, Node.js, Express.js
- **Databases:** MySQL, PostgreSQL, MongoDB
- **Cloud & DevOps:** Docker, AWS, Git, GitHub, Postman
- **Concepts:** RESTful APIs, OOP, Data Structures & Algorithms, JWT Authentication

## EXPERIENCE
**Software Engineering Intern** — CloudCraft Systems
*Jan 2024 – Jun 2024*
- Developed RESTful APIs using Django and PostgreSQL, reducing query latency by 25%.
- Implemented JWT-based authentication and role-based access control (RBAC).
- Containerized microservices using Docker and deployed on cloud virtual machines.
- Collaborated using Git/GitHub with branching workflows and peer code reviews.

## PROJECTS
**Healthcare Patient Portal**
- Built scalable backend using Spring Boot, MySQL, and Hibernate.
- Designed secure authentication with JWT and bcrypt password hashing.
- Integrated Postman automated collection test suites for CI verification.

**E-Commerce Microservices**
- Engineered order and product catalogs using Node.js, Express.js, and MongoDB.
- Deployed containers via Docker and managed cloud object storage buckets.

## CERTIFICATIONS
- AWS Academy Graduate - Cloud Foundations
- HackerRank Python (Basic) Certificate
`;

// ====================================================================
// SCENARIO 1: Resume text without a JD
// ====================================================================
console.log('Scenario 1: Resume text without a JD...');
const res1 = matchResumeToJD(baseResume, '');
assert.strictEqual(res1.jd_match_score, null, 'JD Match score must be null (N/A) when no JD is provided');
assert.strictEqual(res1.jdMatch, null, 'Compatibility alias jdMatch must also be null');
assert.ok(res1.ats_score >= 80 && res1.ats_score <= 90, `Expected ATS score 80-90, got ${res1.ats_score}`);
assert.strictEqual(res1.missing_skills.length, 0, 'No JD-specific missing skills should be generated');
assert.strictEqual(res1.quick_fixes.length, 3, 'Must provide exactly 3 quick fixes');
// Quick fixes must focus purely on resume quality without mentioning JD terms
for (const fix of res1.quick_fixes) {
  assert.ok(!fix.action.toLowerCase().includes('job description'), 'Quick fix in resume-only mode should not mention job description');
  assert.ok(!fix.action.toLowerCase().includes('candidate profile for this role'), 'Quick fix should not mention specific role requirements');
}
console.log(`  ✓ ATS Score: ${res1.ats_score}, JD Match: N/A, Missing Skills: 0, 3 Quality-focused Quick Fixes.`);

// ====================================================================
// SCENARIO 2: Resume with a highly matching JD
// ====================================================================
console.log('\nScenario 2: Resume with a highly matching JD...');
const highlyMatchingJD = `
### Backend Developer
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
`;

const res2 = matchResumeToJD(baseResume, highlyMatchingJD);
assert.ok(res2.jd_match_score >= 70 && res2.jd_match_score <= 85, `Expected high JD match 70-85%, got ${res2.jd_match_score}%`);
assert.ok(res2.score_breakdown.mandatory_match_pct >= 90, `Mandatory match should be >= 90%, got ${res2.score_breakdown.mandatory_match_pct}%`);
assert.strictEqual(res2.ats_score, res1.ats_score, 'ATS Score must remain identical regardless of whether JD is supplied or not (Score Independence!)');
assert.ok(res2.matched_skills.some(s => s.name === 'Python'), 'Python must be matched');
assert.ok(res2.matched_skills.some(s => s.name === 'Docker'), 'Docker must be matched');
assert.ok(res2.missing_skills.some(s => s.name === 'Redis'), 'Redis must be missing');
assert.ok(!res2.missing_skills.some(s => s.name === 'OAuth'), 'OAuth must NOT be missing (satisfied by JWT)');
console.log(`  ✓ JD Match: ${res2.jd_match_score}%, Mandatory: ${res2.score_breakdown.mandatory_match_pct}%, ATS Score: ${res2.ats_score} (matches Scenario 1!).`);

// ====================================================================
// SCENARIO 3: Resume with a moderately matching JD
// ====================================================================
console.log('\nScenario 3: Resume with a moderately matching JD (Full Stack / Cloud DevOps)...');
const moderateJD = `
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
`;

const res3 = matchResumeToJD(baseResume, moderateJD);
assert.ok(res3.jd_match_score >= 35 && res3.jd_match_score <= 65, `Expected moderate JD match 35-65%, got ${res3.jd_match_score}%`);
assert.strictEqual(res3.ats_score, res1.ats_score, 'ATS Score must be strictly independent of JD Match score');
console.log(`  ✓ Moderate JD Match: ${res3.jd_match_score}%, ATS Score remains independently ${res3.ats_score}%.`);

// ====================================================================
// SCENARIO 4: Resume with a completely unrelated JD
// ====================================================================
console.log('\nScenario 4: Resume with a completely unrelated JD (Graphic & Fashion Designer)...');
const unrelatedJD = `
### Lead Creative Fashion & Graphic Designer
Mandatory Requirements:
- 5+ years experience in Textile Design, Adobe Photoshop, Adobe Illustrator and InDesign
- Brand identity design, color theory, typography and visual aesthetics
- Fashion apparel sketching and 3D modeling

Preferred Requirements:
- Fashion show coordination and runway styling
- Photography lighting and photo editing
`;

const res4 = matchResumeToJD(baseResume, unrelatedJD);
assert.strictEqual(res4.jd_match_score, 0, `Expected 0% JD match for completely unrelated JD, got ${res4.jd_match_score}%`);
assert.strictEqual(res4.score_breakdown.mandatory_match_pct, 0, 'Mandatory match must be 0%');
assert.strictEqual(res4.score_breakdown.preferred_match_pct, 0, 'Preferred match must be 0%');
assert.strictEqual(res4.ats_score, res1.ats_score, 'Resume ATS structural score must NOT be corrupted by an unrelated JD');
console.log(`  ✓ Unrelated JD Match: 0%, ATS Score: ${res4.ats_score} (proves true score independence).`);

// ====================================================================
// SCENARIO 5: Resume containing duplicate skills
// ====================================================================
console.log('\nScenario 5: Resume containing duplicate skills and casing variations...');
const duplicateResume = baseResume + `
## ADDITIONAL NOTES
Skills: PYTHON, python, Python 3, py, Django, django, DRF, django rest framework, Docker, docker, containers, containerization.
`;

const res5 = matchResumeToJD(duplicateResume, highlyMatchingJD);
const matchedSkillNames = res5.matched_skills.map(s => s.name);
const uniqueMatchedSet = new Set(matchedSkillNames);
assert.strictEqual(matchedSkillNames.length, uniqueMatchedSet.size, 'Matched skills must contain NO duplicate entries');
assert.ok(matchedSkillNames.includes('Python'), 'Canonical Python must be present once');
assert.ok(matchedSkillNames.includes('Django'), 'Canonical Django must be present once');
assert.ok(!matchedSkillNames.includes('PYTHON'), 'No raw uppercase casing allowed');
console.log(`  ✓ All ${matchedSkillNames.length} matched skills completely deduplicated with strict canonical casing.`);

// ====================================================================
// SCENARIO 6: Resume with missing contact details
// ====================================================================
console.log('\nScenario 6: Resume with missing contact details (no phone, no email)...');
const noContactResume = `
# John Doe
Bangalore, India

## SUMMARY
Software developer with passion for building web applications.
## EDUCATION
B.Tech Computer Science, 2024
## SKILLS
Python, Java, MySQL, Git
## PROJECTS
Personal Blog with Django and MySQL.
## EXPERIENCE
Intern at Tech Corp building APIs.
`;

const res6 = matchResumeToJD(noContactResume, '');
assert.strictEqual(res6.contact_check.phone.detected, false, 'Phone must be detected as false');
assert.strictEqual(res6.contact_check.email.detected, false, 'Email must be detected as false');
assert.ok(res6.ats_score < res1.ats_score, `ATS score must be lower for missing contact info (got ${res6.ats_score} vs ${res1.ats_score})`);
const fixTitles6 = res6.quick_fixes.map(f => f.title);
assert.ok(fixTitles6.some(t => t.includes('Contact Information') || t.includes('Phone')), 'Quick Fixes must recommend adding contact information');
console.log(`  ✓ Phone & Email missing flagged, ATS Score dropped to ${res6.ats_score}, Quick Fixes recommended contact details.`);

// ====================================================================
// SCENARIO 7: Resume with very few projects and no measurable achievements
// ====================================================================
console.log('\nScenario 7: Resume with few projects and no measurable metrics...');
const noMetricsResume = `
# Alice Smith
alice@example.com | +91 98765 43210
linkedin.com/in/alicesmith

## SUMMARY
Junior developer seeking software engineering opportunities.
## EDUCATION
B.Tech IT, 2024
## SKILLS
Python, Django, PostgreSQL
## EXPERIENCE
Junior Intern:
- Assisted team with bug fixes.
- Attended daily meetings.
## PROJECTS
Simple Web Application:
- Created a basic task manager website.
`;

const res7 = matchResumeToJD(noMetricsResume, '');
assert.ok(res7.ats_score < 75, `Expected ATS score < 75 due to missing metrics and project depth, got ${res7.ats_score}`);
const fixActions7 = res7.quick_fixes.map(f => f.action);
assert.ok(fixActions7.some(a => a.toLowerCase().includes('measurable') || a.toLowerCase().includes('metric')), 'Quick Fixes must recommend adding measurable metrics');
console.log(`  ✓ ATS Score correctly penalized for lack of metrics/depth (${res7.ats_score}%), Quick Fixes recommended metrics.`);

// ====================================================================
// SCENARIO 8: Resume with many skills but no practical project experience
// ====================================================================
console.log('\nScenario 8: Resume with many skills but no practical project experience (skills dump)...');
const skillsDumpResume = `
# Bob Johnson
bob@example.com | +91 98765 43210
linkedin.com/in/bobjohnson

## SUMMARY
Technologist with broad knowledge across full stack and cloud tools.
## EDUCATION
B.Tech Computer Science, 2024
## SKILLS
Python, Java, JavaScript, TypeScript, C++, C#, Go, SQL, React, Angular, Django, Flask, FastAPI, Spring Boot, Node.js, Express.js, MySQL, PostgreSQL, MongoDB, Redis, Docker, Kubernetes, AWS, Git
`;

const res8 = matchResumeToJD(skillsDumpResume, '');
assert.ok(res8.ats_score < 75, `Skills-dump resume with 0 projects should score < 75, got ${res8.ats_score}`);
assert.strictEqual(res8.score_breakdown.project_evidence_contribution, 0, 'Project evidence score must be 0 when no projects exist');
const fixTitles8 = res8.quick_fixes.map(f => f.title);
assert.ok(fixTitles8.some(t => t.includes('Projects') || t.includes('Practical')), 'Quick Fixes must recommend adding practical projects');
console.log(`  ✓ Skills dump detected: Project evidence is 0, ATS Score: ${res8.ats_score}%, Quick Fixes recommended practical projects.`);

console.log('\n====================================================');
console.log('ALL 8 VALIDATION SCENARIOS TESTED AND VERIFIED! ✓');
console.log('====================================================\n');
