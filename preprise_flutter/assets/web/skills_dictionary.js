/**
 * CANONICAL SKILLS DICTIONARY (Browser & Node.js Universal)
 */
(function() {
  const skills = [
  {
    "name": "Python",
    "category": "Programming Languages",
    "aliases": [
      "python",
      "python3",
      "py"
    ]
  },
  {
    "name": "Java",
    "category": "Programming Languages",
    "aliases": [
      "java",
      "java8",
      "java11",
      "java17",
      "java21",
      "core java"
    ]
  },
  {
    "name": "JavaScript",
    "category": "Programming Languages",
    "aliases": [
      "javascript",
      "js",
      "ecmascript",
      "es6",
      "vanilla js"
    ]
  },
  {
    "name": "TypeScript",
    "category": "Programming Languages",
    "aliases": [
      "typescript",
      "ts"
    ]
  },
  {
    "name": "C",
    "category": "Programming Languages",
    "aliases": [
      "c language",
      "c programming",
      "\\bc\\b"
    ]
  },
  {
    "name": "C++",
    "category": "Programming Languages",
    "aliases": [
      "c\\+\\+",
      "cpp",
      "cplusplus"
    ]
  },
  {
    "name": "C#",
    "category": "Programming Languages",
    "aliases": [
      "c#",
      "csharp",
      "c-sharp"
    ]
  },
  {
    "name": "Go",
    "category": "Programming Languages",
    "aliases": [
      "golang",
      "\\bgo\\b"
    ]
  },
  {
    "name": "SQL",
    "category": "Programming Languages",
    "aliases": [
      "sql",
      "structured query language"
    ]
  },
  {
    "name": "Kotlin",
    "category": "Programming Languages",
    "aliases": [
      "kotlin"
    ]
  },
  {
    "name": "PHP",
    "category": "Programming Languages",
    "aliases": [
      "php"
    ]
  },
  {
    "name": "Ruby",
    "category": "Programming Languages",
    "aliases": [
      "ruby"
    ]
  },
  {
    "name": "React",
    "category": "Frontend",
    "aliases": [
      "react",
      "react.js",
      "reactjs"
    ]
  },
  {
    "name": "Angular",
    "category": "Frontend",
    "aliases": [
      "angular",
      "angularjs",
      "angular 2+"
    ]
  },
  {
    "name": "Vue.js",
    "category": "Frontend",
    "aliases": [
      "vue",
      "vue.js",
      "vuejs"
    ]
  },
  {
    "name": "HTML",
    "category": "Frontend",
    "aliases": [
      "html",
      "html5"
    ]
  },
  {
    "name": "CSS",
    "category": "Frontend",
    "aliases": [
      "css",
      "css3"
    ]
  },
  {
    "name": "Tailwind CSS",
    "category": "Frontend",
    "aliases": [
      "tailwind",
      "tailwind css",
      "tailwindcss"
    ]
  },
  {
    "name": "Next.js",
    "category": "Frontend",
    "aliases": [
      "next.js",
      "nextjs",
      "next js"
    ]
  },
  {
    "name": "Django",
    "category": "Backend",
    "aliases": [
      "django",
      "django rest framework",
      "drf"
    ]
  },
  {
    "name": "Flask",
    "category": "Backend",
    "aliases": [
      "flask",
      "flask-restful"
    ]
  },
  {
    "name": "FastAPI",
    "category": "Backend",
    "aliases": [
      "fastapi",
      "fast-api"
    ]
  },
  {
    "name": "Spring Boot",
    "category": "Backend",
    "aliases": [
      "spring boot",
      "springboot",
      "spring-boot",
      "spring framework",
      "\\bspring\\b"
    ]
  },
  {
    "name": "Node.js",
    "category": "Backend",
    "aliases": [
      "node.js",
      "nodejs",
      "node js",
      "\\bnode\\b"
    ]
  },
  {
    "name": "Express.js",
    "category": "Backend",
    "aliases": [
      "express.js",
      "expressjs",
      "express js",
      "\\bexpress\\b"
    ]
  },
  {
    "name": "GraphQL",
    "category": "Backend",
    "aliases": [
      "graphql"
    ]
  },
  {
    "name": "MySQL",
    "category": "Databases",
    "aliases": [
      "mysql"
    ],
    "parent": "SQL"
  },
  {
    "name": "PostgreSQL",
    "category": "Databases",
    "aliases": [
      "postgresql",
      "postgres",
      "psql"
    ],
    "parent": "SQL"
  },
  {
    "name": "MongoDB",
    "category": "Databases",
    "aliases": [
      "mongodb",
      "mongo",
      "nosql",
      "no-sql"
    ]
  },
  {
    "name": "Redis",
    "category": "Databases",
    "aliases": [
      "redis",
      "redis cache",
      "redis caching"
    ],
    "parent": "Caching"
  },
  {
    "name": "SQLite",
    "category": "Databases",
    "aliases": [
      "sqlite",
      "sqlite3"
    ],
    "parent": "SQL"
  },
  {
    "name": "Oracle",
    "category": "Databases",
    "aliases": [
      "oracle db",
      "oracle database",
      "\\boracle\\b"
    ],
    "parent": "SQL"
  },
  {
    "name": "Hibernate",
    "category": "Frameworks",
    "aliases": [
      "hibernate",
      "hibernate orm",
      "jpa"
    ]
  },
  {
    "name": "Redux",
    "category": "Frameworks",
    "aliases": [
      "redux",
      "redux toolkit"
    ]
  },
  {
    "name": "PyTorch",
    "category": "Frameworks",
    "aliases": [
      "pytorch",
      "torch"
    ]
  },
  {
    "name": "TensorFlow",
    "category": "Frameworks",
    "aliases": [
      "tensorflow",
      "tf"
    ]
  },
  {
    "name": "Docker",
    "category": "Tools",
    "aliases": [
      "docker",
      "docker container",
      "docker containers",
      "containerization",
      "containers",
      "dockerfile",
      "docker compose"
    ]
  },
  {
    "name": "Kubernetes",
    "category": "Tools",
    "aliases": [
      "kubernetes",
      "k8s",
      "k8",
      "k8s cluster"
    ]
  },
  {
    "name": "Git",
    "category": "Tools",
    "aliases": [
      "git",
      "version control",
      "vcs"
    ]
  },
  {
    "name": "GitHub",
    "category": "Tools",
    "aliases": [
      "github",
      "github repo",
      "github repository"
    ]
  },
  {
    "name": "Postman",
    "category": "Tools",
    "aliases": [
      "postman",
      "postman api",
      "postman collections"
    ]
  },
  {
    "name": "Linux",
    "category": "Tools",
    "aliases": [
      "linux",
      "ubuntu",
      "bash",
      "shell scripting",
      "unix"
    ]
  },
  {
    "name": "Jira",
    "category": "Tools",
    "aliases": [
      "jira",
      "atlassian jira"
    ]
  },
  {
    "name": "AWS",
    "category": "Tools",
    "aliases": [
      "aws",
      "amazon web services",
      "aws cloud",
      "aws academy",
      "aws certified"
    ]
  },
  {
    "name": "AWS EC2",
    "category": "Tools",
    "aliases": [
      "aws ec2",
      "ec2",
      "elastic compute cloud",
      "amazon ec2"
    ],
    "parent": "AWS"
  },
  {
    "name": "AWS S3",
    "category": "Tools",
    "aliases": [
      "aws s3",
      "s3",
      "simple storage service",
      "amazon s3"
    ],
    "parent": "AWS"
  },
  {
    "name": "PyTest",
    "category": "Tools",
    "aliases": [
      "pytest",
      "py.test",
      "python unittest"
    ],
    "parent": "Unit Testing"
  },
  {
    "name": "JUnit",
    "category": "Tools",
    "aliases": [
      "junit",
      "junit5",
      "junit4"
    ],
    "parent": "Unit Testing"
  },
  {
    "name": "Jest",
    "category": "Tools",
    "aliases": [
      "jest"
    ],
    "parent": "Unit Testing"
  },
  {
    "name": "Mocha",
    "category": "Tools",
    "aliases": [
      "mocha",
      "mocha.js"
    ],
    "parent": "Unit Testing"
  },
  {
    "name": "OOP",
    "category": "Core Concepts",
    "aliases": [
      "oop",
      "oops",
      "object oriented programming",
      "object-oriented programming",
      "object oriented",
      "object-oriented"
    ]
  },
  {
    "name": "Data Structures",
    "category": "Core Concepts",
    "aliases": [
      "data structures",
      "data structure",
      "dsa"
    ]
  },
  {
    "name": "Algorithms",
    "category": "Core Concepts",
    "aliases": [
      "algorithms",
      "algorithm",
      "algorithmic",
      "dsa"
    ]
  },
  {
    "name": "REST API",
    "category": "Core Concepts",
    "aliases": [
      "rest api",
      "rest apis",
      "restful api",
      "restful apis",
      "restful",
      "rest web services",
      "rest"
    ]
  },
  {
    "name": "API Testing",
    "category": "Core Concepts",
    "aliases": [
      "api testing",
      "testing rest apis",
      "api test",
      "api verification",
      "endpoint testing"
    ],
    "parent": "REST API"
  },
  {
    "name": "Caching",
    "category": "Core Concepts",
    "aliases": [
      "caching",
      "cache",
      "caching mechanisms",
      "caching concepts"
    ]
  },
  {
    "name": "Microservices",
    "category": "Core Concepts",
    "aliases": [
      "microservices",
      "microservice",
      "microservice architecture",
      "distributed systems"
    ]
  },
  {
    "name": "CI/CD",
    "category": "Core Concepts",
    "aliases": [
      "ci/cd",
      "cicd",
      "ci-cd",
      "continuous integration",
      "continuous delivery",
      "continuous deployment",
      "github actions",
      "jenkins",
      "gitlab ci"
    ]
  },
  {
    "name": "Agile",
    "category": "Core Concepts",
    "aliases": [
      "agile",
      "scrum",
      "agile methodology",
      "agile methodologies",
      "kanban",
      "sprints"
    ]
  },
  {
    "name": "Unit Testing",
    "category": "Core Concepts",
    "aliases": [
      "unit testing",
      "unit tests",
      "unit test",
      "test driven development",
      "tdd"
    ]
  },
  {
    "name": "Authentication",
    "category": "Core Concepts",
    "aliases": [
      "authentication",
      "auth",
      "authorization",
      "user authentication",
      "rbac"
    ]
  },
  {
    "name": "JWT",
    "category": "Core Concepts",
    "aliases": [
      "jwt",
      "json web token",
      "json web tokens"
    ],
    "parent": "Authentication"
  },
  {
    "name": "OAuth",
    "category": "Core Concepts",
    "aliases": [
      "oauth",
      "oauth2",
      "oauth 2.0",
      "oauth2.0"
    ],
    "parent": "Authentication"
  },
  {
    "name": "System Design",
    "category": "Core Concepts",
    "aliases": [
      "system design",
      "distributed systems architecture",
      "high level design",
      "low level design",
      "hld",
      "lld"
    ]
  },
  {
    "name": "Problem Solving",
    "category": "Soft Skills",
    "aliases": [
      "problem solving",
      "problem-solving",
      "analytical thinking",
      "analytical skills"
    ]
  },
  {
    "name": "Communication",
    "category": "Soft Skills",
    "aliases": [
      "communication",
      "written communication",
      "verbal communication",
      "presentation skills"
    ]
  },
  {
    "name": "Teamwork",
    "category": "Soft Skills",
    "aliases": [
      "teamwork",
      "team player",
      "cross-functional collaboration",
      "team collaboration"
    ]
  },
  {
    "name": "Leadership",
    "category": "Soft Skills",
    "aliases": [
      "leadership",
      "mentoring",
      "tech lead",
      "team lead"
    ]
  },
  {
    "name": "Time Management",
    "category": "Soft Skills",
    "aliases": [
      "time management",
      "prioritization",
      "deadline driven",
      "multitasking"
    ]
  },
  {
    "name": "Adaptability",
    "category": "Soft Skills",
    "aliases": [
      "adaptability",
      "fast learner",
      "quick learner",
      "self-starter"
    ]
  },
  {
    "name": "Artificial Intelligence",
    "category": "Core Concepts",
    "aliases": [
      "artificial intelligence",
      "ai",
      "artificial intelligence (ai)"
    ]
  },
  {
    "name": "Machine Learning",
    "category": "Core Concepts",
    "aliases": [
      "machine learning",
      "ml",
      "machine learning (ml)"
    ],
    "parent": "Artificial Intelligence"
  },
  {
    "name": "Deep Learning",
    "category": "Core Concepts",
    "aliases": [
      "deep learning",
      "dl",
      "deep neural networks",
      "dnn"
    ],
    "parent": "Machine Learning"
  },
  {
    "name": "Natural Language Processing",
    "category": "Core Concepts",
    "aliases": [
      "natural language processing",
      "nlp"
    ],
    "parent": "Artificial Intelligence"
  },
  {
    "name": "Computer Vision",
    "category": "Core Concepts",
    "aliases": [
      "computer vision",
      "cv",
      "image processing"
    ],
    "parent": "Artificial Intelligence"
  },
  {
    "name": "Scikit-Learn",
    "category": "Frameworks",
    "aliases": [
      "scikit-learn",
      "scikit learn",
      "sklearn"
    ]
  },
  {
    "name": "OpenCV",
    "category": "Frameworks",
    "aliases": [
      "opencv",
      "cv2"
    ]
  },
  {
    "name": "Pandas",
    "category": "Frameworks",
    "aliases": [
      "pandas"
    ]
  },
  {
    "name": "NumPy",
    "category": "Frameworks",
    "aliases": [
      "numpy"
    ]
  },
  {
    "name": "Cybersecurity",
    "category": "Core Concepts",
    "aliases": [
      "cybersecurity",
      "cyber security",
      "information security",
      "infosec",
      "network security"
    ]
  },
  {
    "name": "Cloud Computing",
    "category": "Tools",
    "aliases": [
      "cloud computing",
      "cloud"
    ]
  },
  {
    "name": "Database Knowledge",
    "category": "Databases",
    "aliases": [
      "database knowledge",
      "databases",
      "database",
      "relational database",
      "relational databases",
      "database design",
      "database management",
      "dbms",
      "sql databases",
      "nosql databases"
    ]
  }
];

  if (typeof module !== "undefined" && module.exports) {
    module.exports = skills;
  }
  if (typeof window !== "undefined") {
    window.SKILLS_DICTIONARY = skills;
  }
})();
