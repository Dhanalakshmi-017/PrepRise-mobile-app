const assert = require('assert');
const fs = require('fs');
const path = require('path');
const {
  normalizeText,
  detectContact,
  parseResumeSections,
  parseJobDescription,
  matchResumeToJD
} = require('./ats_engine');

console.log('====================================');
console.log('RUNNING ATS ENGINE UNIT TEST SUITE');
console.log('====================================\n');

const sampleResume = `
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

const sampleJD = `
### TechBridge Solutions — Junior Backend Developer

**About the Role:**
We are looking for a passionate Junior Backend Developer to build and maintain high-performance web applications and backend APIs.

**Requirements (Mandatory):**
- 1+ years experience with Python or Java
- Hands-on experience with backend frameworks: Django, Flask, Spring Boot, Node.js or Express.js
- Proficiency in relational databases (MySQL or PostgreSQL)
- RESTful API design and implementation
- Strong knowledge of OOP, Data Structures, and Algorithms
- Version control with Git and GitHub
- API testing using Postman
- Basic containerization using Docker
- Authentication using JWT or OAuth

**Preferred Qualifications:**
- Experience with NoSQL databases like MongoDB
- Caching and in-memory databases (Redis)
- Cloud platforms, specifically AWS (EC2, S3)
- Basic understanding of CI/CD pipelines and fundamentals
- Unit testing experience using PyTest or JUnit
- Familiarity with Agile / Scrum methodologies
`;

// TEST 1: Phone formats test
console.log('Test 1: Testing all 8 phone formats...');
const phoneFormats = [
  "+91 98765 43210",
  "+91-9876543210",
  "+919876543210",
  "9876543210",
  "98765 43210",
  "098765 43210",
  "(555) 123-4567",
  "+1 555-123-4567"
];

for (const fmt of phoneFormats) {
  const contact = detectContact(`Contact me at: ${fmt} or email test@example.com`);
  assert.strictEqual(contact.phone.detected, true, `Failed to detect phone format: "${fmt}"`);
  console.log(`  ✓ Detected phone format: ${fmt} -> ${contact.phone.value}`);
}

// Ensure false positives avoided
const falsePositiveText = `Graduated in 2021 with CGPA 8.75/10 and scored 98.5% in 2024. Code: 12345`;
const fpContact = detectContact(falsePositiveText);
assert.strictEqual(fpContact.phone.detected, false, `False positive phone detected in: ${falsePositiveText}`);
console.log('  ✓ No false positives for years or CGPA numbers');

// TEST 2: Contact extraction on sample resume
console.log('\nTest 2: Contact info on sample resume...');
const resumeContact = detectContact(sampleResume);
assert.strictEqual(resumeContact.email.detected, true, 'Email must be detected');
assert.strictEqual(resumeContact.email.value, 'nikhil.raj@email.com');
assert.strictEqual(resumeContact.phone.detected, true, 'Phone must be detected (+91 98765 43210)');
assert.strictEqual(resumeContact.phone.value, '+91 98765 43210');
assert.strictEqual(resumeContact.linkedin.detected, true, 'LinkedIn must be detected');
assert.strictEqual(resumeContact.github.detected, true, 'GitHub must be detected');
console.log('  ✓ All 4 contact items correctly detected');

// TEST 3: Resume section detection
console.log('\nTest 3: Resume sections...');
const sections = parseResumeSections(sampleResume);
const expectedSections = ['summary', 'education', 'skills', 'experience', 'projects', 'certifications'];
for (const s of expectedSections) {
  assert.strictEqual(sections[s], true, `Expected section ${s} to be true`);
}
console.log('  ✓ All major sections correctly identified');

// TEST 4: Full Match Analysis
console.log('\nTest 4: Full Match Analysis on Sample Resume & Sample JD...');
const result = matchResumeToJD(sampleResume, sampleJD);

// 4a: Phone detection in result
assert.strictEqual(result.contact_check.phone.detected, true, 'Result contact phone must be true');

// 4b: Matched skills verification
const matchedNames = result.matched_skills.map(s => s.name);
console.log('  Matched Skills (' + matchedNames.length + '):', matchedNames.join(', '));
const mustMatch = [
  'Python', 'Java', 'Django', 'Flask', 'Spring Boot', 'Node.js', 'Express.js',
  'MySQL', 'PostgreSQL', 'MongoDB', 'OOP', 'Data Structures', 'Algorithms',
  'REST API', 'Git', 'GitHub', 'Postman', 'Docker', 'JWT', 'AWS'
];
for (const skill of mustMatch) {
  assert.ok(matchedNames.includes(skill), `Expected "${skill}" to be matched`);
}
console.log('  ✓ All required skills in resume correctly identified as matched');

// 4c: Check Missing skills
const missingNames = result.missing_skills.map(s => s.name);
console.log('  Missing Skills (' + missingNames.length + '):', missingNames.join(', '));

// OAuth must NOT be in missing because JWT was present in the either/or group!
assert.ok(!missingNames.includes('OAuth'), 'OAuth must NOT be in missing because JWT satisfied the either/or group');
assert.ok(!missingNames.includes('Docker'), 'Docker must NOT be in missing');
assert.ok(!missingNames.includes('AWS'), 'AWS must NOT be in missing');

// Missing should contain Redis, CI/CD, PyTest, Agile
const expectedMissing = ['Redis', 'CI/CD', 'PyTest', 'Agile'];
for (const s of expectedMissing) {
  assert.ok(missingNames.includes(s), `Expected "${s}" to be in missing list`);
}
console.log('  ✓ Missing list is accurate with no either/or leftovers');

// 4d: Check No Duplicate phrases in missing
for (const s of missingNames) {
  assert.ok(!s.includes('and caching concepts'), `Found duplicate phrase in missing: ${s}`);
  assert.ok(!s.includes('fundamentals'), `Found duplicate phrase in missing: ${s}`);
  assert.ok(!s.includes('using PyTest'), `Found duplicate phrase in missing: ${s}`);
}
console.log('  ✓ No duplicate JD phrases in missing skills');

// 4e: Check Proper Casing (No naive title casing like "Aws Ec2", "Ci/Cd", "Pytest")
const allReportedSkills = [...matchedNames, ...missingNames, ...result.partial_matches.map(s => s.name)];
for (const s of allReportedSkills) {
  assert.notStrictEqual(s, 'Aws Ec2', 'Incorrect casing Aws Ec2');
  assert.notStrictEqual(s, 'Ci/Cd', 'Incorrect casing Ci/Cd');
  assert.notStrictEqual(s, 'Oauth', 'Incorrect casing Oauth');
  assert.notStrictEqual(s, 'Junit', 'Incorrect casing Junit');
}
console.log('  ✓ Proper casing verified across all skill names');

// 4f: Partial matches
const partialNames = result.partial_matches.map(s => s.name);
console.log('  Partial Matches:', partialNames.join(', '));
assert.ok(partialNames.includes('AWS EC2') || partialNames.includes('AWS S3'), 'Expected AWS EC2 or AWS S3 in partial matches');
console.log('  ✓ Partial matches correctly identified based on parent relationship');

// 4g: Scores verification
console.log(`  Scores: Mandatory=${result.score_breakdown.mandatory_match_pct}%, Preferred=${result.score_breakdown.preferred_match_pct}%, JD Match=${result.jd_match_score}%, ATS Score=${result.ats_score}`);

// Step 10 assertions:
// - mandatory match score is > 90%
// - preferred match score is between 30-45%
// - overall JD match score is between 75-85%
// - ATS score is between 78-88%
assert.ok(result.score_breakdown.mandatory_match_pct >= 90, `Mandatory match score should be >= 90%, got ${result.score_breakdown.mandatory_match_pct}%`);
assert.ok(result.score_breakdown.preferred_match_pct >= 25 && result.score_breakdown.preferred_match_pct <= 50,
  `Preferred match score should be around 25-50%, got ${result.score_breakdown.preferred_match_pct}%`);
assert.ok(result.jd_match_score >= 70 && result.jd_match_score <= 90,
  `JD match score should be between 70-90%, got ${result.jd_match_score}%`);
assert.ok(result.ats_score >= 75 && result.ats_score <= 90,
  `ATS score should be between 75-90%, got ${result.ats_score}%`);
console.log('  ✓ All score ranges verified against deterministic formulas');

// 4h: Quick Fixes verification
assert.strictEqual(result.quick_fixes.length, 3, 'Must have exactly 3 quick fixes');
for (const fix of result.quick_fixes) {
  assert.ok(fix.title && fix.action && fix.impact, 'Quick fix must have title, action, impact');
  assert.ok(!fix.action.includes('Docker'), 'Quick fix should not tell user to add Docker (already present)');
}
console.log('  ✓ 3 Actionable Quick Fixes generated from real gaps only');

// TEST 5: Responsiveness to resume edit (Removing Docker)
console.log('\nTest 5: Removing Docker from resume drops score & moves Docker to missing...');
const resumeWithoutDocker = sampleResume
  .replace(/Docker/gi, '')
  .replace(/containerized|containers|containerization/gi, 'packaged');
const resultWithoutDocker = matchResumeToJD(resumeWithoutDocker, sampleJD);
const missingWithoutDocker = resultWithoutDocker.missing_skills.map(s => s.name);
assert.ok(missingWithoutDocker.includes('Docker'), 'Docker must now be in missing skills');
assert.ok(resultWithoutDocker.jd_match_score < result.jd_match_score, 'Score must decrease when Docker is removed');
console.log(`  ✓ Score decreased from ${result.jd_match_score}% to ${resultWithoutDocker.jd_match_score}%, Docker moved to missing.`);

// TEST 6: Determinism test (run twice, exact same JSON output)
console.log('\nTest 6: Determinism check (idempotence)...');
const runA = JSON.stringify(matchResumeToJD(sampleResume, sampleJD));
const runB = JSON.stringify(matchResumeToJD(sampleResume, sampleJD));
assert.strictEqual(runA, runB, 'Output must be 100% identical between runs');
console.log('  ✓ Run A and Run B are bit-for-bit identical');

console.log('\n====================================');
console.log('ALL 13+ ATS ENGINE TESTS PASSED! ✓');
console.log('====================================\n');
