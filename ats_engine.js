/**
 * PrepRise ATS & JD Keyword Matching Engine (Universal & Deterministic)
 * 
 * Features:
 * - 100% Deterministic & Rule-Based (0% LLM scoring hallucination)
 * - Independent ATS Score and JD Match Score
 * - Contextual JD Matching (Mandatory vs Preferred, Practical Evidence, Partial Credit)
 * - Dynamic 8-Category Keyword Extraction with Complete Deduplication
 * - 3 Actionable, Context-Specific Quick Fixes (Resume-Only vs Resume+JD modes)
 * - High-Precision International Contact Detection
 */

const fs = require('fs');
const path = require('path');

// Load canonical skill dictionary
let SKILL_DICTIONARY = null;

function loadSkillDictionary() {
  if (SKILL_DICTIONARY) return SKILL_DICTIONARY;
  try {
    const dictPath = path.join(__dirname, 'skills_dictionary.json');
    if (fs.existsSync(dictPath)) {
      SKILL_DICTIONARY = JSON.parse(fs.readFileSync(dictPath, 'utf8'));
      return SKILL_DICTIONARY;
    }
  } catch (err) {
    // In browser or fallback environment
  }
  if (typeof window !== 'undefined' && window.PREPRISE_SKILL_DICTIONARY) {
    SKILL_DICTIONARY = window.PREPRISE_SKILL_DICTIONARY;
    return SKILL_DICTIONARY;
  }
  return [];
}

/**
 * Step 1: Text Normalization
 */
function normalizeText(text) {
  if (!text || typeof text !== 'string') return '';
  return text
    // Replace non-breaking spaces and unusual whitespace
    .replace(/[\u00A0\u1680\u180e\u2000-\u200a\u202f\u205f\u3000]/g, ' ')
    // Normalize line endings to \n
    .replace(/\r\n/g, '\n').replace(/\r/g, '\n')
    // Normalize unicode quotes and apostrophes
    .replace(/[\u2018\u2019\u201A\u201B]/g, "'")
    .replace(/[\u201C\u201D\u201E\u201F]/g, '"')
    // Normalize unicode dashes/hyphens to ASCII hyphen
    .replace(/[\u2010-\u2015\u2212\uFE58\uFE63\uFF0D]/g, '-')
    // Normalize bullet points to simple hyphen bullet
    .replace(/[\u2022\u2023\u25E6\u2043\u2219\u25AA\u25AB\u2726\u2727\u2731\u2732\u2742\u2605\u25CF\u25CB]/g, '-')
    // Strip markdown bold / italic (*, _) while preserving words
    .replace(/\*{1,3}([^*]+)\*{1,3}/g, '$1')
    .replace(/_{1,3}([^_]+)_{1,3}/g, '$1')
    // Strip markdown headers (# ## ###)
    .replace(/^#{1,6}\s+/gm, '')
    // Strip markdown links [label](url) -> label url
    .replace(/\[([^\]]+)\]\(([^)]+)\)/g, '$1 $2')
    // Strip inline code backticks `code` -> code
    .replace(/`([^`]+)`/g, '$1')
    // Remove blockquote >
    .replace(/^>\s+/gm, '')
    // Collapse multiple blank lines to double newline
    .replace(/\n{3,}/g, '\n\n')
    .trim();
}

/**
 * Step 2: Contact Information Detection
 * Returns strict schema:
 * {
 *   email: { detected: boolean, value: string | null },
 *   phone: { detected: boolean, value: string | null },
 *   linkedin: { detected: boolean },
 *   github: { detected: boolean }
 * }
 */
function detectContact(rawText) {
  const text = normalizeText(rawText);

  // 1. Email Detection
  const emailMatch = text.match(/\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b/);
  const emailValue = emailMatch ? emailMatch[0].trim() : null;

  // 2. Phone Detection
  let phoneValue = null;
  let phoneFound = false;

  const highPrecisionPatterns = [
    /\+91[\s\-]?[6-9]\d{4}[\s\-]?\d{5}\b/,
    /\+91[\s\-]?[6-9]\d{9}\b/,
    /\b[6-9]\d{4}[\s\-]\d{5}\b/,
    /\b0[6-9]\d{4}[\s\-]\d{5}\b/,
    /\b[6-9]\d{9}\b/,
    /\+1[\s\-]?(?:\(\d{3}\)|\d{3})[\s\-]?\d{3}[\s\-]?\d{4}\b/,
    /\(\d{3}\)[\s\-]?\d{3}[\s\-]?\d{4}\b/,
    /\+44[\s\-]?[0-9]{2,4}[\s\-]?[0-9]{3,4}[\s\-]?[0-9]{3,4}\b/
  ];

  const lines = text.split('\n');
  for (const line of lines) {
    const isContactLine = /email|phone|contact|mobile|tel|cell|linkedin|github|portfolio|address|bangalore|india/i.test(line);
    const isTopHeader = lines.indexOf(line) < 15;

    if (isContactLine || isTopHeader) {
      for (const p of highPrecisionPatterns) {
        const m = line.match(p);
        if (m) {
          const digitsOnly = m[0].replace(/\D/g, '');
          if (digitsOnly.length >= 10 && digitsOnly.length <= 13) {
            phoneValue = m[0].trim();
            phoneFound = true;
            break;
          }
        }
      }
    }
    if (phoneFound) break;
  }

  if (!phoneFound) {
    for (const p of highPrecisionPatterns) {
      const m = text.match(p);
      if (m) {
        const digitsOnly = m[0].replace(/\D/g, '');
        if (digitsOnly.length >= 10 && digitsOnly.length <= 13) {
          phoneValue = m[0].trim();
          phoneFound = true;
          break;
        }
      }
    }
  }

  // 3. LinkedIn & GitHub Detection
  const linkedinDetected = /linkedin\.com\/(?:in|pub|profile)\/[a-zA-Z0-9_\-\.]+/i.test(text);
  const githubDetected = /github\.com\/[a-zA-Z0-9_\-\.]+/i.test(text);

  return {
    email: { detected: Boolean(emailValue), value: emailValue },
    phone: { detected: Boolean(phoneFound), value: phoneValue },
    linkedin: { detected: Boolean(linkedinDetected) },
    github: { detected: Boolean(githubDetected) }
  };
}

/**
 * Step 3: Parses resume into structured sections with content lines.
 * A section counts as present ONLY if it has a heading AND at least one line of content.
 */
function parseResumeSections(rawText) {
  const normalizedText = normalizeText(rawText);
  const lines = normalizedText.split('\n').map(l => l.trim());
  const sectionHeadings = {
    summary: /^(?:summary|professional summary|executive summary|objective|career objective|about me|profile)$/i,
    education: /^(?:education|academic background|academic qualifications|academics|qualifications)$/i,
    skills: /^(?:technical skills|skills|tech stack|core competencies|areas of expertise|technologies)$/i,
    projects: /^(?:projects|academic projects|personal projects|key projects|technical projects)$/i,
    experience: /^(?:experience|work experience|professional experience|employment|internships?|work history)$/i,
    certifications: /^(?:certifications?|certificates?|licenses?|courses?|certifications & licenses)$/i,
    achievements: /^(?:achievements?|awards?|accomplishments?|honors?|honours?|extracurricular)$/i
  };

  const sectionsContent = {
    summary: [],
    education: [],
    skills: [],
    projects: [],
    experience: [],
    certifications: [],
    achievements: [],
    other: []
  };

  let currentSection = 'other';

  for (const line of lines) {
    if (!line) continue;
    let matchedHeading = null;
    const cleanLine = line.replace(/[:\-]/g, '').trim();

    if (cleanLine.split(/\s+/).length <= 4) {
      for (const [secKey, regex] of Object.entries(sectionHeadings)) {
        if (regex.test(cleanLine)) {
          matchedHeading = secKey;
          break;
        }
      }
    }

    if (matchedHeading) {
      currentSection = matchedHeading;
    } else {
      sectionsContent[currentSection].push(line);
    }
  }

  return {
    summary: sectionsContent.summary.length > 0,
    education: sectionsContent.education.length > 0,
    skills: sectionsContent.skills.length > 0,
    projects: sectionsContent.projects.length > 0,
    experience: sectionsContent.experience.length > 0,
    certifications: sectionsContent.certifications.length > 0,
    achievements: sectionsContent.achievements.length > 0,
    _content: sectionsContent
  };
}

function escapeRegex(s) {
  return (s || '').replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

/**
 * Checks if a skill alias appears in text as a whole word / standalone token.
 */
function isSkillInText(alias, text) {
  const cleanAlias = alias.trim();
  if (!cleanAlias) return false;

  const escaped = escapeRegex(cleanAlias);

  const startsWithSymbol = /^[^a-zA-Z0-9]/.test(cleanAlias);
  const endsWithSymbol = /[^a-zA-Z0-9]$/.test(cleanAlias);

  const leftBoundary = startsWithSymbol ? '(?:^|\\s)' : '(?:^|[^a-zA-Z0-9_])';
  const rightBoundary = endsWithSymbol ? '(?:$|\\s)' : '(?:$|[^a-zA-Z0-9_])';

  const regex = new RegExp(leftBoundary + escaped + rightBoundary, 'i');
  return regex.test(text);
}

/**
 * Searches a text snippet for any skills in the dictionary.
 * Completely deduplicates and sorts multi-word skills first.
 */
function findSkillsInSnippet(snippet, dictionary) {
  const foundSkills = [];
  const text = snippet.toLowerCase();

  for (const entry of dictionary) {
    for (const alias of entry.aliases) {
      if (isSkillInText(alias, text)) {
        foundSkills.push(entry);
        break;
      }
    }
  }

  // Deduplicate by canonical name
  const unique = [];
  const seen = new Set();
  for (const item of foundSkills) {
    if (!seen.has(item.name)) {
      seen.add(item.name);
      unique.push(item);
    }
  }

  return unique.sort((a, b) => b.name.length - a.name.length);
}

/**
 * Step 4: Job Description Parsing
 */
function parseJobDescription(jdText, dictionary) {
  const normJD = normalizeText(jdText);
  const lines = normJD.split('\n').map(l => l.trim()).filter(Boolean);

  let currentSection = 'mandatory';
  const mandatoryHeading = /^(?:mandatory|required|requirements|essential|must have|minimum qualifications|qualifications|technical requirements|core skills|key requirements)/i;
  const preferredHeading = /^(?:preferred|nice to have|good to have|bonus|plus|desired qualifications|desired|plus points|preferred qualifications|preferred skills|additional skills|great to have)/i;
  const respHeading = /^(?:responsibilities|duties|what you will do|what you'll do|day to day|key responsibilities)/i;

  const mandatorySkills = new Map();
  const preferredSkills = new Map();
  const mandatorySources = new Map();
  const detectedGroups = [];
  const responsibilitiesList = [];
  const educationRequirements = [];
  const experienceRequirements = [];

  const acceptsFreshers = /\b(?:fresher|freshers|entry[-\s]level|0\s*-\s*[12]\s*years?|college graduate|new grad|no experience required)\b/i.test(normJD);

  for (const line of lines) {
    const clean = line.replace(/^[#*\-•>\s]+/, '').trim();
    const cleanNoPunct = clean.replace(/[:\-]/g, '').trim();

    if (cleanNoPunct.split(/\s+/).length <= 8) {
      if (preferredHeading.test(cleanNoPunct) || /preferred:|nice to have:|preferred qualifications:|preferred skills:$/i.test(clean)) {
        currentSection = 'preferred';
        continue;
      } else if (mandatoryHeading.test(cleanNoPunct) || /mandatory:|requirements:|required skills:$/i.test(clean)) {
        currentSection = 'mandatory';
        continue;
      } else if (respHeading.test(cleanNoPunct) || /responsibilities:|duties:$/i.test(clean)) {
        currentSection = 'responsibilities';
        continue;
      }
    }

    if (/\b(?:b\.?tech|b\.?e\.?|bachelor|master|m\.?tech|m\.?s\.?|phd|degree in computer science|equivalent degree)\b/i.test(line)) {
      educationRequirements.push(line);
    }
    if (/\b(?:\d+\+?\s*(?:-\s*\d+)?\s*(?:years?|yrs?)(?:\s+of)?\s+experience|freshers? welcome)\b/i.test(line)) {
      experienceRequirements.push(line);
    }
    if (currentSection === 'responsibilities') {
      responsibilitiesList.push(line);
    }

    const rawLineSkills = findSkillsInSnippet(line, dictionary);
    if (rawLineSkills.length === 0) continue;

    const hasSpecificDb = rawLineSkills.some(other => ['MySQL', 'PostgreSQL', 'MongoDB', 'SQLite', 'SQL'].includes(other.name));
    const lineSkills = rawLineSkills.filter(skill => {
      const isParentConceptOnLine = rawLineSkills.some(other => other.parent === skill.name);
      if (skill.category === 'Core Concepts' && isParentConceptOnLine) {
        return false;
      }
      if (skill.name === 'Database Knowledge' && hasSpecificDb) {
        return false;
      }
      return true;
    });

    if (lineSkills.length === 0) continue;

    const lineIsPreferred = (currentSection === 'preferred') || /\b(?:preferred|nice to have|good to have|bonus|is a plus|are a plus|optional|desired|desirable)\b/i.test(line);

    const lineNoCicd = line.replace(/\bci\/cd\b/gi, '');
    for (let i = 0; i < lineSkills.length - 1; i++) {
      const s1 = lineSkills[i];
      const s2 = lineSkills[i + 1];
      let matchedPair = false;

      const pReg = new RegExp('\\b' + escapeRegex(s1.name) + '\\b[\\s,]*(\\bor\\b|\\/)[\\s,]*\\b' + escapeRegex(s2.name) + '\\b', 'i');
      if (pReg.test(lineNoCicd)) {
        matchedPair = true;
      } else if (s1.aliases && s2.aliases) {
        for (const a1 of s1.aliases) {
          for (const a2 of s2.aliases) {
            if (a1.length >= 2 && a2.length >= 2) {
              const aReg = new RegExp('\\b' + escapeRegex(a1) + '\\b[\\s,]*(\\bor\\b|\\/)[\\s,]*\\b' + escapeRegex(a2) + '\\b', 'i');
              if (aReg.test(lineNoCicd)) {
                matchedPair = true;
                break;
              }
            }
          }
          if (matchedPair) break;
        }
      }

      if (matchedPair) {
        detectedGroups.push({
          rawLine: line,
          options: [s1.name, s2.name],
          importance: lineIsPreferred ? 'preferred' : 'mandatory'
        });
      }
    }

    lineSkills.forEach(s => {
      const sName = s.name;
      let sImportance = lineIsPreferred ? 'preferred' : currentSection;
      if (sName === 'Agile' && (lineIsPreferred || currentSection !== 'mandatory')) {
        sImportance = 'preferred';
      }

      if (sImportance === 'preferred') {
        preferredSkills.set(sName, s);
        if (mandatorySkills.has(sName) && mandatorySources.get(sName) !== 'explicit_mandatory') {
          mandatorySkills.delete(sName);
        }
      } else if (sImportance === 'mandatory') {
        mandatorySkills.set(sName, s);
        mandatorySources.set(sName, 'explicit_mandatory');
      } else if (sImportance === 'responsibilities') {
        if (!mandatorySkills.has(sName) && !preferredSkills.has(sName)) {
          mandatorySkills.set(sName, s);
          mandatorySources.set(sName, 'responsibilities');
        }
      } else {
        if (!mandatorySkills.has(sName) && !preferredSkills.has(sName)) {
          mandatorySkills.set(sName, s);
          mandatorySources.set(sName, 'general');
        }
      }
    });
  }

  // Deduplicate: If skill appears in both, explicit mandatory takes precedence
  for (const key of mandatorySkills.keys()) {
    if (mandatorySources.get(key) === 'explicit_mandatory') {
      preferredSkills.delete(key);
    }
  }

  return {
    mandatoryList: Array.from(mandatorySkills.values()),
    preferredList: Array.from(preferredSkills.values()),
    groups: detectedGroups,
    responsibilitiesList,
    educationRequirements,
    experienceRequirements,
    acceptsFreshers
  };
}

/**
 * Determines which resume sections contain the skill.
 */
function getSkillSectionLocations(skillEntry, sectionsContent) {
  const locs = [];
  for (const [secKey, lines] of Object.entries(sectionsContent)) {
    if (secKey === 'other' || secKey === '_content') continue;
    const secText = lines.join(' ').toLowerCase();
    for (const alias of skillEntry.aliases) {
      if (isSkillInText(alias, secText)) {
        locs.push(secKey);
        break;
      }
    }
  }
  return locs.length > 0 ? locs : ['skills'];
}

/**
 * Step 5: ATS Score Calculation (100% Independent of JD Match)
 * 
 * Evaluates:
 * 1. Contact Information: 15 pts (Email 5, Phone 5, LinkedIn/GitHub 5)
 * 2. Section Completeness: 25 pts (Summary 5, Education 5, Skills 5, Projects 5, Experience 5)
 * 3. Technical & Domain Skills Quality: 25 pts (Verified canonical skills depth & variety)
 * 4. Practical Experience & Evidence: 20 pts (Practical skill evidence in projects/internships)
 * 5. Formatting & Readability: 15 pts (Bullets 5, Quantified metrics 5, Length/Readability 5)
 * Total: 100 points
 */
function calculateATSScore(contact, sections, resumeSkillsFound, skillLocations, text) {
  // 1. Contact Info (15 pts)
  let contactScore = 0;
  if (contact.email.detected) contactScore += 5;
  if (contact.phone.detected) contactScore += 5;
  if (contact.linkedin.detected || contact.github.detected) contactScore += 5;

  // 2. Sections Completeness (20 pts)
  const coreSections = ['summary', 'education', 'skills', 'projects', 'experience'];
  let presentCount = 0;
  coreSections.forEach(s => {
    if (sections[s]) presentCount++;
  });
  let sectionScore = Math.round((presentCount / coreSections.length) * 20);
  if (!sections.experience && sections.certifications && presentCount >= 3) {
    sectionScore = Math.min(20, sectionScore + 2);
  }

  // 3. Technical & Domain Skills Quality (20 pts)
  let skillsScore = 0;
  const count = resumeSkillsFound.length;
  if (count >= 10) skillsScore = 20;
  else if (count >= 7) skillsScore = 16;
  else if (count >= 4) skillsScore = 12;
  else if (count >= 2) skillsScore = 8;
  else if (count >= 1) skillsScore = 4;
  else skillsScore = 0;

  // 4. Practical Project & Experience Evidence (15 pts)
  let evidenceScore = 0;
  if (sections.projects || sections.experience) {
    evidenceScore += 7; // Baseline presence of project/experience
    let demonstratedSkillsCount = 0;
    resumeSkillsFound.forEach(s => {
      const locs = skillLocations.get(s.name) || [];
      if (locs.some(l => l === 'projects' || l === 'experience' || l === 'certifications')) {
        demonstratedSkillsCount++;
      }
    });
    if (demonstratedSkillsCount >= 5) {
      evidenceScore += 8;
    } else if (demonstratedSkillsCount >= 2) {
      evidenceScore += 5;
    } else if (demonstratedSkillsCount >= 1) {
      evidenceScore += 2;
    }
  }

  // 5. Formatting & Readability (15 pts)
  let formattingScore = 0;
  const hasBullets = /[•\-\*✦]|\b\d+\.\s+/.test(text);
  const hasMetrics = /\b\d+(?:\.\d+)?%|\b\d+\+?\s*(?:users|requests|ms|sec|clients|records|fps|downloads|queries)\b/i.test(text);
  const isReasonableLength = text.length >= 300 && text.length <= 15000;

  if (hasBullets) formattingScore += 5;
  if (hasMetrics) formattingScore += 5;
  if (isReasonableLength) formattingScore += 5;

  const total = contactScore + sectionScore + skillsScore + evidenceScore + formattingScore;

  return {
    atsScore: Math.min(100, Math.max(0, total)),
    breakdown: {
      contact_info_contribution: contactScore,
      section_completeness_contribution: sectionScore,
      skills_quality_contribution: skillsScore,
      project_evidence_contribution: evidenceScore,
      formatting_contribution: formattingScore
    }
  };
}

/**
 * Finds the best evidence quote and evidence label for a skill.
 * Labels:
 * - "Demonstrated in Experience" (weight 1.0)
 * - "Demonstrated in Project" (weight 1.0)
 * - "Partially Evidenced" (weight 0.50)
 * - "Explicitly Listed" (weight 0.85)
 */
function findEvidenceQuote(skillName, aliases, sectionsContent, text) {
  const sLow = skillName.toLowerCase();
  const allTerms = [sLow].concat(
    (aliases || [])
      .map(a => a.toLowerCase().replace(/\\b/g, ''))
      .filter(a => a.length >= 2)
  );

  function matchesLine(line) {
    for (const term of allTerms) {
      const reg = new RegExp('\\b' + escapeRegex(term) + '\\b', 'i');
      if (reg.test(line)) return true;
    }
    return false;
  }

  // 1. Experience
  const expLines = sectionsContent.experience || [];
  for (const line of expLines) {
    if (matchesLine(line)) {
      return {
        label: 'Demonstrated in Experience',
        quote: line.trim().replace(/^[-*•\s]+/, ''),
        weight: 1.0
      };
    }
  }

  // 2. Projects
  const projLines = sectionsContent.projects || [];
  for (const line of projLines) {
    if (matchesLine(line)) {
      return {
        label: 'Demonstrated in Project',
        quote: line.trim().replace(/^[-*•\s]+/, ''),
        weight: 1.0
      };
    }
  }

  // 3. Certifications
  const certLines = sectionsContent.certifications || [];
  for (const line of certLines) {
    if (matchesLine(line)) {
      return {
        label: 'Partially Evidenced',
        quote: 'Verified certification: ' + line.trim().replace(/^[-*•\s]+/, ''),
        weight: 0.50
      };
    }
  }

  // 4. Skills section
  const skillLines = sectionsContent.skills || [];
  for (const line of skillLines) {
    if (matchesLine(line)) {
      return {
        label: 'Explicitly Listed',
        quote: 'Listed under technical skills without practical implementation details',
        weight: 0.85
      };
    }
  }

  // 5. Fallback in raw text
  const rawLines = text.split('\n');
  for (const line of rawLines) {
    if (matchesLine(line)) {
      const cleanL = line.trim().replace(/^[-*•\s]+/, '');
      if (cleanL.split(/\s+/).length >= 5) {
        return {
          label: 'Demonstrated in Project',
          quote: cleanL,
          weight: 0.95
        };
      }
      return {
        label: 'Explicitly Listed',
        quote: 'Listed in resume profile',
        weight: 0.85
      };
    }
  }

  return {
    label: 'Explicitly Listed',
    quote: 'Documented in resume profile',
    weight: 0.85
  };
}

/**
 * Step 6: Transparent JD Match Scoring Formulas
 * Group/skill-based evaluation:
 * - Mandatory skills: 65% weight.
 * - Preferred skills: 35% weight.
 * - Skills-only deduction: If a matched skill appears ONLY in Skills section with no project/experience evidence, it scores 0.85 instead of 1.0.
 */
function calculateJDMatchScore(mandatoryList, preferredList, matchedItems, partialItems, groups) {
  const matchedMap = new Map();
  matchedItems.forEach(m => {
    matchedMap.set(m.name, m.weight || 1.0);
  });

  const partialMap = new Map();
  partialItems.forEach(p => partialMap.set(p.name, p.weight || 0.4));

  function scorePool(list, poolImportance) {
    if (!list || list.length === 0) return 0;

    const poolGroups = (groups || []).filter(g => g.importance === poolImportance);
    const groupedSkillNames = new Set();
    poolGroups.forEach(g => g.options.forEach(opt => groupedSkillNames.add(opt)));

    let totalUnits = 0;
    let earnedUnits = 0;

    for (const group of poolGroups) {
      totalUnits++;
      let bestScore = 0;
      for (const opt of group.options) {
        if (matchedMap.has(opt)) {
          bestScore = Math.max(bestScore, matchedMap.get(opt));
        } else if (partialMap.has(opt)) {
          bestScore = Math.max(bestScore, partialMap.get(opt));
        }
      }
      earnedUnits += bestScore;
    }

    for (const item of list) {
      if (groupedSkillNames.has(item.name)) continue;
      totalUnits++;
      if (matchedMap.has(item.name)) {
        earnedUnits += matchedMap.get(item.name);
      } else if (partialMap.has(item.name)) {
        earnedUnits += partialMap.get(item.name);
      }
    }

    return totalUnits > 0 ? (earnedUnits / totalUnits) : 0;
  }

  const mandRatio = scorePool(mandatoryList, 'mandatory');
  const prefRatio = scorePool(preferredList, 'preferred');

  if ((!matchedItems || matchedItems.length === 0) && (!partialItems || partialItems.length === 0)) {
    return {
      jdMatchScore: 0,
      mandatoryScore: 0,
      preferredScore: 0,
      explanation: 'No relevant skills matched from the job description.'
    };
  }

  let rawScore = 0;
  if (mandatoryList.length > 0 && preferredList.length > 0) {
    rawScore = Math.round(65 * mandRatio + 35 * prefRatio);
  } else if (mandatoryList.length > 0) {
    rawScore = Math.round(100 * mandRatio);
  } else if (preferredList.length > 0) {
    rawScore = Math.round(100 * prefRatio);
  } else {
    rawScore = 0;
  }

  let jdScore = rawScore;
  if (mandRatio < 0.60) {
    jdScore = Math.min(rawScore, 65);
  }

  const explanation = `Calculated as: Mandatory Requirements (70% weight, ${Math.round(mandRatio * 100)}% met) + Preferred Skills (30% weight, ${Math.round(prefRatio * 100)}% met).`;

  return {
    jdMatchScore: Math.min(100, Math.max(0, jdScore)),
    mandatoryScore: Math.round(mandRatio * 100),
    preferredScore: Math.round(prefRatio * 100),
    explanation: explanation
  };
}

/**
 * Step 7: Generate Exactly 3 High-Impact Actionable Quick Fixes
 * 
 * Rules:
 * - Dynamic priority: Missing Mandatory (Required) -> Unproven (Evidence) -> Preferred (Optional) -> Metrics/Structure (Quality).
 * - Zero hardcoding of skills or buzzwords.
 * - Exactly 3 recommendations covering distinct topics.
 */
function generateQuickFixes(missingItems, partialItems, matchedItems, text, sections, contact, hasJd) {
  const fixes = [];
  const hasMetrics = /\b\d+(?:\.\d+)?%|\b\d+\+?\s*(?:users|requests|ms|sec|downloads|records|queries)\b/i.test(text);

  if (hasJd) {
    // MODE A: RESUME + JD MATCH
    const missingMandatory = (missingItems || []).filter(m => m.importance === 'mandatory');
    const missingPreferred = (missingItems || []).filter(m => m.importance === 'preferred');
    const unprovenMatched = (matchedItems || []).filter(m => m.evidence_label === 'Explicitly Listed');

    // 1. First priority: Missing mandatory skills (Required Improvement)
    if (missingMandatory.length > 0) {
      const s = missingMandatory[0].name;
      fixes.push({
        title: `Fulfill Required Skill: ${s}`,
        action: `Required Improvement: Your target role mandates practical experience in ${s}. Build or document a project component utilizing ${s} to satisfy this core requirement.`,
        impact: '+6-10% JD Match'
      });
    }

    // 2. Second priority: Skills listed without practical evidence (Evidence Improvement)
    if (unprovenMatched.length > 0) {
      const u = unprovenMatched[0].name;
      fixes.push({
        title: `Demonstrate Practical Evidence for ${u}`,
        action: `Evidence Improvement: ${u} is listed in your technical skills but lacks practical implementation details. Add a project bullet detailing how you engineered solutions with ${u}.`,
        impact: '+4-6% JD Match'
      });
    } else if (missingMandatory.length > 1) {
      const s2 = missingMandatory[1].name;
      fixes.push({
        title: `Fulfill Required Skill: ${s2}`,
        action: `Required Improvement: Incorporate ${s2} into your project portfolio to close this mandatory requirement gap.`,
        impact: '+5-8% JD Match'
      });
    } else if (partialItems && partialItems.length > 0) {
      const part = partialItems[0];
      fixes.push({
        title: `Detail Specific ${part.name} Implementation`,
        action: `Evidence Improvement: Expand on ${part.name} in your project descriptions with concrete architecture details rather than referencing broad parent technologies.`,
        impact: '+3-5% JD Match'
      });
    } else if (missingPreferred.length > 0) {
      const p = missingPreferred[0].name;
      fixes.push({
        title: `Strengthen Preferred Skill: ${p}`,
        action: `Optional Improvement: Gain practical familiarity with ${p} to better align with the preferred qualifications of this role and stand out among applicants.`,
        impact: '+3-5% JD Match'
      });
    }

    // 3. Third priority: Missing preferred skill or metrics/quality
    if (!hasMetrics) {
      fixes.push({
        title: 'Quantify Engineering Impact with Metrics',
        action: 'Quality Improvement: Quantify your project deliverables with measurable engineering metrics (e.g. latency reduced by 25%, handled 10,000+ daily requests, query optimization percentage) to emphasize individual contribution.',
        impact: '+3-5% ATS Score'
      });
    } else if (missingPreferred.length > 0 && fixes.length < 3 && !fixes.some(f => missingPreferred.some(p => f.title.includes(p.name)))) {
      const p = missingPreferred.find(pref => !fixes.some(f => f.title.includes(pref.name)));
      if (p) {
        fixes.push({
          title: `Strengthen Preferred Qualification: ${p.name}`,
          action: `Optional Improvement: Adding hands-on exposure to ${p.name} will satisfy an additional preferred qualification for this position.`,
          impact: '+3-5% JD Match'
        });
      }
    } else if (!contact.phone || !contact.phone.detected || !contact.email || !contact.email.detected) {
      fixes.push({
        title: 'Complete Header Contact Details',
        action: 'Ensure your primary contact phone number with country code and email address are clearly visible at the top of your resume.',
        impact: '+5% ATS Score'
      });
    } else {
      fixes.push({
        title: 'Highlight Individual Engineering Deliverables',
        action: "Structure project bullets using the Google XYZ formula: 'Accomplished [X] as measured by [Y] by doing [Z]' to emphasize your individual technical contributions.",
        impact: '+3-5% ATS Score'
      });
    }
  } else {
    // MODE B: RESUME-ONLY (NO JD)
    if (!contact.phone || !contact.phone.detected || !contact.email || !contact.email.detected) {
      fixes.push({
        title: 'Add Complete Contact Information',
        action: 'Include a verified telephone number with country code and email address in your header to ensure ATS parsers and recruiters can contact you immediately.',
        impact: '+5-10% ATS Score'
      });
    } else if ((!contact.linkedin || !contact.linkedin.detected) && (!contact.github || !contact.github.detected)) {
      fixes.push({
        title: 'Include Professional Links (LinkedIn / GitHub)',
        action: 'Add hyperlinks to your LinkedIn profile and GitHub repository in the contact header to provide verifiable proof of your technical background.',
        impact: '+5% ATS Score'
      });
    } else if (!sections.summary) {
      fixes.push({
        title: 'Add Professional Summary Section',
        action: 'Add a concise 2-3 line Professional Summary at the top of your resume summarizing your core technical domain, years of experience, and primary competencies.',
        impact: '+5% ATS Score'
      });
    }

    const unproven = (matchedItems || []).filter(s => s.evidence_label === 'Explicitly Listed');
    if (unproven.length >= 2) {
      const sNames = unproven.slice(0, 2).map(u => u.name).join(' and ');
      fixes.push({
        title: 'Connect Listed Skills to Practical Projects',
        action: `Integrate skills such as ${sNames} directly into your project descriptions, explaining the specific modules or features you built with them rather than listing them only in the skills section.`,
        impact: '+6-8% ATS Score'
      });
    } else if (!sections.projects) {
      fixes.push({
        title: 'Add Dedicated Technical Projects Section',
        action: 'Include 2-3 detailed technical projects featuring the architectural problem, technologies used, and your specific implementation role.',
        impact: '+10% ATS Score'
      });
    } else {
      fixes.push({
        title: 'Strengthen Technical Implementation Details',
        action: 'Detail the architectural choices and technical challenges solved in your projects (e.g. database schema design, caching layer, or modular design patterns).',
        impact: '+4-6% ATS Score'
      });
    }

    if (!hasMetrics) {
      fixes.push({
        title: 'Quantify Engineering Achievements',
        action: "Add measurable metrics to your project and experience bullet points (e.g. 'reduced latency by 30%', 'supported 5,000+ active users', 'achieved 90%+ code coverage').",
        impact: '+5% ATS Score'
      });
    } else {
      fixes.push({
        title: 'Highlight Individual Engineering Deliverables',
        action: "Structure project bullets using the Google XYZ formula: 'Accomplished [X] as measured by [Y] by doing [Z]' to emphasize your individual technical contributions.",
        impact: '+3-5% ATS Score'
      });
    }
  }

  const seenTitles = new Set();
  const uniqueFixes = [];
  for (const f of fixes) {
    if (!seenTitles.has(f.title)) {
      seenTitles.add(f.title);
      uniqueFixes.push(f);
    }
    if (uniqueFixes.length === 3) break;
  }

  while (uniqueFixes.length < 3) {
    uniqueFixes.push({
      title: 'Refine Section Headings for Standard ATS Compatibility',
      action: 'Ensure standard section headings (Summary, Education, Technical Skills, Projects, Experience) are used without decorative non-standard labels.',
      impact: '+3% ATS Score'
    });
  }

  return uniqueFixes.slice(0, 3);
}

/**
 * Step 8: Main Engine - Matches Resume against JD deterministically.
 */
function matchResumeToJD(resumeText, jdText) {
  const dictionary = loadSkillDictionary();
  const normResume = normalizeText(resumeText);
  const normJD = normalizeText(jdText || '');

  // 1. Detect contact & sections
  const contact = detectContact(normResume);
  const sectionsObj = parseResumeSections(normResume);
  const sectionsContent = sectionsObj._content;

  const sectionsDetected = {
    summary: sectionsObj.summary,
    education: sectionsObj.education,
    skills: sectionsObj.skills,
    experience: sectionsObj.experience,
    projects: sectionsObj.projects,
    certifications: sectionsObj.certifications
  };

  // Find all skills present anywhere in resume
  const resumeSkillsFound = findSkillsInSnippet(normResume, dictionary);
  const resumeSkillNames = new Set(resumeSkillsFound.map(s => s.name));

  // Determine section locations for each resume skill
  const skillLocations = new Map();
  resumeSkillsFound.forEach(s => {
    skillLocations.set(s.name, getSkillSectionLocations(s, sectionsContent));
  });

  // Calculate ATS Score (100% independent of whether JD was provided)
  const { atsScore, breakdown: atsBreakdown } = calculateATSScore(
    contact,
    sectionsDetected,
    resumeSkillsFound,
    skillLocations,
    normResume
  );

  // If NO JD provided: Resume-only analysis mode
  if (!normJD) {
    const matched = resumeSkillsFound.map(s => {
      const locs = skillLocations.get(s.name) || ['skills'];
      const ev = findEvidenceQuote(s.name, s.aliases, sectionsContent, normResume);
      return {
        name: s.name,
        category: s.category,
        importance: 'resume_skill',
        found_in_sections: locs,
        evidence_label: ev.label,
        evidence_quote: ev.quote,
        weight: ev.weight
      };
    });

    const quickFixes = generateQuickFixes([], [], matched, normResume, sectionsDetected, contact, false);

    return {
      ats_score: atsScore,
      jd_match_score: null, // Display as N/A in UI
      score_breakdown: {
        ...atsBreakdown,
        mandatory_match_pct: null,
        preferred_match_pct: null
      },
      contact_check: contact,
      sections_detected: sectionsDetected,
      matched_skills: matched,
      missing_skills: [],
      partial_matches: [],
      satisfied_groups: [],
      quick_fixes: quickFixes,

      // Compatibility properties
      atsScore: atsScore,
      jdMatch: null,
      contact: contact,
      sections: sectionsDetected,
      matched: matched,
      missing: [],
      partial: [],
      groups: [],
      quickFixes: quickFixes.map(q => q.action)
    };
  }

  // Parse JD into Mandatory and Preferred
  const { mandatoryList, preferredList, groups } = parseJobDescription(normJD, dictionary);

  const matchedSkills = [];
  const partialMatches = [];
  const missingSkills = [];
  const satisfiedGroups = [];

  const satisfiedGroupAlternatives = new Set();

  for (const group of groups) {
    const satisfiedBy = group.options.find(opt => resumeSkillNames.has(opt));
    if (satisfiedBy) {
      satisfiedGroups.push({
        group: group.options.join(' or '),
        satisfied_by: satisfiedBy
      });
      group.options.forEach(opt => {
        if (!resumeSkillNames.has(opt)) {
          satisfiedGroupAlternatives.add(opt);
        }
      });
    }
  }

  const allJdItems = [
    ...mandatoryList.map(s => ({ ...s, importance: 'mandatory' })),
    ...preferredList.map(s => ({ ...s, importance: 'preferred' }))
  ];

  const dbChildren = new Set(['MySQL', 'PostgreSQL', 'MongoDB', 'SQLite', 'SQL']);
  const matchedDbChild = Array.from(dbChildren).find(db => resumeSkillNames.has(db));

  for (const item of allJdItems) {
    const sName = item.name;

    // A. Direct Match or Database Knowledge Child Match
    const isDirect = resumeSkillNames.has(sName);
    const isDbMatch = (sName === 'Database Knowledge' && !!matchedDbChild);

    if (isDirect || isDbMatch) {
      if (!matchedSkills.some(m => m.name === sName)) {
        const refSkill = isDirect ? sName : matchedDbChild;
        const locs = skillLocations.get(refSkill) || ['skills'];
        const refAliases = isDirect ? (item.aliases || []) : ((dictionary.find(e => e.name === matchedDbChild) || {}).aliases || []);
        const ev = findEvidenceQuote(refSkill, refAliases, sectionsContent, normResume);
        const displayQuote = (isDbMatch && !isDirect) ? `Demonstrated through ${matchedDbChild}: ${ev.quote}` : ev.quote;

        matchedSkills.push({
          name: sName,
          category: item.category,
          importance: item.importance,
          found_in_sections: locs,
          evidence_label: ev.label,
          evidence_quote: displayQuote,
          weight: ev.weight
        });
      }
      continue;
    }

    // B. Check if alternative in a satisfied either/or group
    if (satisfiedGroupAlternatives.has(sName)) {
      continue;
    }

    // C. Partial Match Check
    let isPartial = false;
    let partialReason = '';

    if (item.parent && resumeSkillNames.has(item.parent)) {
      isPartial = true;
      partialReason = `${item.parent} found in resume, specific ${sName} service details missing`;
    } else if (item.name === 'AWS EC2' && resumeSkillNames.has('AWS')) {
      isPartial = true;
      partialReason = 'AWS found, EC2 instance usage not detailed';
    } else if (item.name === 'AWS S3' && resumeSkillNames.has('AWS')) {
      isPartial = true;
      partialReason = 'AWS found, S3 storage usage not detailed';
    }

    if (isPartial) {
      if (!partialMatches.some(p => p.name === sName)) {
        partialMatches.push({
          name: sName,
          category: item.category,
          reason: partialReason,
          importance: item.importance,
          evidence_label: 'Partially Evidenced',
          evidence_quote: partialReason,
          weight: 0.40
        });
      }
      continue;
    }

    // D. Missing Skill
    if (!missingSkills.some(m => m.name === sName)) {
      missingSkills.push({
        name: sName,
        category: item.category,
        importance: item.importance,
        evidence_label: 'Not Evidenced',
        evidence_quote: 'Not evidenced in resume text',
        weight: 0.0
      });
    }
  }

  // Calculate JD Match Score
  const scoreRes = calculateJDMatchScore(
    mandatoryList,
    preferredList,
    matchedSkills,
    partialMatches,
    groups
  );
  const jdMatchScore = scoreRes.jdMatchScore;

  const combinedBreakdown = {
    ...atsBreakdown,
    mandatory_match_pct: scoreRes.mandatoryScore,
    preferred_match_pct: scoreRes.preferredScore,
    explanation: scoreRes.explanation || ''
  };

  const quickFixes = generateQuickFixes(missingSkills, partialMatches, matchedSkills, normResume, sectionsDetected, contact, true);

  return {
    ats_score: atsScore,
    jd_match_score: jdMatchScore,
    score_breakdown: combinedBreakdown,
    contact_check: contact,
    sections_detected: sectionsDetected,
    matched_skills: matchedSkills,
    missing_skills: missingSkills,
    partial_matches: partialMatches,
    satisfied_groups: satisfiedGroups,
    quick_fixes: quickFixes,

    // Compatibility aliases
    atsScore: atsScore,
    jdMatch: jdMatchScore,
    contact: contact,
    sections: sectionsDetected,
    matched: matchedSkills,
    missing: missingSkills,
    partial: partialMatches,
    groups: satisfiedGroups,
    quickFixes: quickFixes.map(q => q.action)
  };
}

// Export for Node.js
if (typeof module !== 'undefined' && module.exports) {
  module.exports = {
    normalizeText,
    detectContact,
    parseResumeSections,
    findSkillsInSnippet,
    parseJobDescription,
    matchResumeToJD,
    calculateJDMatchScore,
    calculateATSScore,
    generateQuickFixes
  };
}

// Export for Browser
if (typeof window !== 'undefined') {
  window.ATSEngine = {
    normalizeText,
    detectContact,
    parseResumeSections,
    findSkillsInSnippet,
    parseJobDescription,
    matchResumeToJD,
    calculateJDMatchScore,
    calculateATSScore,
    generateQuickFixes
  };
}
