const assert = require('assert');
const {
  matchResumeToJD,
  parseJobDescription
} = require('./ats_engine');
const skillsDictionary = require('./skills_dictionary');

const RESUME_BASE = `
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
`;

const JAVA_FULLSTACK_JD = `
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
`;

const UNRELATED_JD = `
Job Title: Senior Fashion Designer & Creative Stylist
Location: New York, NY

Key Requirements:
- 5+ years experience in apparel sketching, garment construction, and haute couture textiles.
- Mastery of fabric draping, pattern making, color palette styling, and runway model coordination.
- Deep expertise in vintage sewing techniques and fashion exhibition curation.
`;

console.log('Testing JS User 6 Scenarios...');

// 1. Scenario 1: Resume text without JD
const resNoJd = matchResumeToJD(RESUME_BASE, '');
assert(resNoJd.ats_score >= 70, 'ATS Score should be >= 70');
assert.strictEqual(resNoJd.jd_match_score, null, 'JD match should be null when no JD');
assert.strictEqual(resNoJd.missing_skills.length, 0, 'Missing skills should be empty when no JD');
assert.strictEqual(resNoJd.quick_fixes.length, 3, 'Must have 3 quick fixes');
console.log('✓ Scenario 1 Passed (Resume-only mode, score independent, 0 missing)');

// 2. Scenario 2: High Match & Identical ATS Score
const resWithJd = matchResumeToJD(RESUME_BASE, JAVA_FULLSTACK_JD);
assert.strictEqual(resNoJd.ats_score, resWithJd.ats_score, 'ATS score must be identical with or without JD');
assert(resWithJd.jd_match_score >= 70, 'JD match score should be >= 70');
const matchedNames = new Set(resWithJd.matched_skills.map(m => m.name));
assert(matchedNames.has('Java'), 'Java matched');
assert(matchedNames.has('Spring Boot'), 'Spring Boot matched');
assert(matchedNames.has('React'), 'React matched');
assert(matchedNames.has('MySQL'), 'MySQL matched');
console.log('✓ Scenario 2 Passed (Java Full Stack match, identical ATS score, evidence quotes)');

// 3. Scenario 3: Unrelated JD Match
const resUnrelated = matchResumeToJD(RESUME_BASE, UNRELATED_JD);
assert.strictEqual(resUnrelated.jd_match_score, 0, 'Unrelated JD must yield 0% match');
assert.strictEqual(resUnrelated.matched_skills.length, 0, '0 matched skills on unrelated JD');
assert.strictEqual(resNoJd.ats_score, resUnrelated.ats_score, 'ATS score remains identical on unrelated JD');
console.log('✓ Scenario 3 Passed (Unrelated JD 0% match, ATS score unchanged)');

// 4. Scenario 4: Deduplication & Canonical representation
const resumeWithDups = `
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
`;
const resDups = matchResumeToJD(resumeWithDups, '');
const dupMatched = resDups.matched_skills.map(m => m.name);
const jsCount = dupMatched.filter(n => n === 'JavaScript').length;
const reactCount = dupMatched.filter(n => n === 'React').length;
const restCount = dupMatched.filter(n => n === 'REST API').length;
const springCount = dupMatched.filter(n => n === 'Spring Boot').length;
assert.strictEqual(jsCount, 1, 'JavaScript appears exactly once');
assert.strictEqual(reactCount, 1, 'React appears exactly once');
assert.strictEqual(restCount, 1, 'REST API appears exactly once');
assert.strictEqual(springCount, 1, 'Spring Boot appears exactly once');
console.log('✓ Scenario 4 Passed (Deduplication of variations and canonical casing)');

// 5. Scenario 5: Explicitly Listed vs Demonstrated Evidence
const resumeUnproven = `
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
`;
const jdUnproven = `
Required:
- Java
- Spring Boot
- Python
`;
const resUnproven = matchResumeToJD(resumeUnproven, jdUnproven);
const matchedMap = new Map();
resUnproven.matched_skills.forEach(m => matchedMap.set(m.name, m));
assert.strictEqual(matchedMap.get('Python').evidence_label, 'Demonstrated in Project');
assert.strictEqual(matchedMap.get('Python').weight, 1.0);
assert.strictEqual(matchedMap.get('Java').evidence_label, 'Explicitly Listed');
assert.strictEqual(matchedMap.get('Java').weight, 0.85);
assert.strictEqual(matchedMap.get('Spring Boot').evidence_label, 'Explicitly Listed');
assert(resUnproven.quick_fixes.some(f => f.action.includes('Evidence Improvement')), 'Must include Evidence Improvement fix');
console.log('✓ Scenario 5 Passed (Explicitly Listed vs Demonstrated in Projects & Evidence fixes)');

// 6. Scenario 6: Mandatory vs Preferred Classification & Agile Context
const parsedJd = parseJobDescription(JAVA_FULLSTACK_JD, skillsDictionary);
const mandNames = new Set(parsedJd.mandatoryList.map(s => s.name));
const prefNames = new Set(parsedJd.preferredList.map(s => s.name));
assert(mandNames.has('Java'), 'Java is mandatory');
assert(mandNames.has('Spring Boot'), 'Spring Boot is mandatory');
assert(mandNames.has('React'), 'React is mandatory');
assert(mandNames.has('REST API'), 'REST API is mandatory');
assert(prefNames.has('Docker'), 'Docker is preferred');
assert(prefNames.has('Kubernetes'), 'Kubernetes is preferred');
assert(prefNames.has('CI/CD'), 'CI/CD is preferred');
assert(prefNames.has('AWS'), 'AWS is preferred');
assert(prefNames.has('Microservices'), 'Microservices is preferred');
assert(prefNames.has('Agile'), 'Agile is classified as preferred');
assert(!mandNames.has('Agile'), 'Agile is NOT mandatory');
console.log('✓ Scenario 6 Passed (Mandatory vs Preferred classification, Agile context respected)');

console.log('ALL 6 USER SCENARIOS PASSED WITH NODE.JS! ✓');
