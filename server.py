#!/usr/bin/env python3
"""
PrepRise Placement Preparation Platform - Backend Server
Supports Static Web Hosting, AI Evaluation, and Dynamic Role-Based Mock Interviews.
"""

import http.server
import socketserver
import json
import urllib.request
import urllib.parse
import os
import sys
import time
import socket
import re
import base64
import uuid
import hashlib
import hmac
import secrets
import threading
import resume_service
import tech_interview_service
import gemini_service
import chatbot_engine
import rag_service
import chat_history_service

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

ACTIVE_SESSIONS = {}
SESSIONS_FILE = os.path.join(DIRECTORY, "sessions.json")
SESSIONS_LOCK = threading.Lock()
USERS_LOCK = threading.Lock()
SESSION_TTL_SECONDS = 7 * 24 * 3600  # 7 days


def _load_sessions_from_disk():
    global ACTIVE_SESSIONS
    if not os.path.exists(SESSIONS_FILE):
        return
    try:
        with open(SESSIONS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        now = time.time()
        if isinstance(data, dict):
            ACTIVE_SESSIONS = {
                tok: meta for tok, meta in data.items()
                if isinstance(meta, dict) and meta.get("email") and float(meta.get("expires_at", 0)) > now
            }
    except Exception:
        ACTIVE_SESSIONS = {}


def _save_sessions_to_disk():
    try:
        with open(SESSIONS_FILE, "w", encoding="utf-8") as f:
            json.dump(ACTIVE_SESSIONS, f, indent=2)
    except Exception as e:
        print(f"[Session Save Error]: {e}", file=sys.stderr)


_load_sessions_from_disk()


def create_user_session(email, ttl_seconds=SESSION_TTL_SECONDS):
    token = secrets.token_hex(32)
    now = time.time()
    with SESSIONS_LOCK:
        ACTIVE_SESSIONS[token] = {
            "email": email.lower().strip(),
            "created_at": now,
            "expires_at": now + ttl_seconds,
        }
        _save_sessions_to_disk()
    return token


def revoke_user_session(token):
    if not token:
        return
    with SESSIONS_LOCK:
        if token in ACTIVE_SESSIONS:
            del ACTIVE_SESSIONS[token]
            _save_sessions_to_disk()


def verify_session_token(token):
    if not token:
        return None
    with SESSIONS_LOCK:
        meta = ACTIVE_SESSIONS.get(token)
        if not meta:
            return None
        if isinstance(meta, str):
            return meta
        if float(meta.get("expires_at", 0)) <= time.time():
            del ACTIVE_SESSIONS[token]
            _save_sessions_to_disk()
            return None
        return meta.get("email")


def hash_password_secure(password):
    salt = secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt), 100_000)
    return f"pbkdf2_sha256${salt}${dk.hex()}"


def verify_password_secure(password, stored_hash):
    if not stored_hash or not password:
        return False
    if stored_hash.startswith("pbkdf2_sha256$"):
        parts = stored_hash.split("$")
        if len(parts) != 3:
            return False
        _, salt_hex, expected_hex = parts
        try:
            dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt_hex), 100_000)
            return hmac.compare_digest(dk.hex(), expected_hex)
        except Exception:
            return False
    # Legacy unsalted sha256 fallback (will be upgraded on login)
    legacy = hashlib.sha256(password.encode("utf-8")).hexdigest()
    return hmac.compare_digest(legacy, stored_hash)


def load_users_db():
    users_file = os.path.join(DIRECTORY, "users.json")
    with USERS_LOCK:
        if os.path.exists(users_file):
            try:
                with open(users_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                return {}
        return {}


def save_users_db(users):
    users_file = os.path.join(DIRECTORY, "users.json")
    with USERS_LOCK:
        with open(users_file, "w", encoding="utf-8") as f:
            json.dump(users, f, indent=2)


def normalize_department(degree, explicit_dept=None):
    if explicit_dept and explicit_dept.strip():
        return explicit_dept.strip()
    d_low = (degree or "").lower()
    if "artificial intelligence" in d_low or "ai&ds" in d_low or "ai and ds" in d_low:
        return "Artificial Intelligence and Data Science (AI&DS)"
    elif "computer science" in d_low or "cse" in d_low:
        return "Computer Science and Engineering (CSE)"
    elif "information technology" in d_low or " it" in d_low or d_low.startswith("it") or "(it)" in d_low:
        return "Information Technology (IT)"
    elif "electronics and communication" in d_low or "ece" in d_low:
        return "Electronics and Communication Engineering (ECE)"
    elif "electrical and electronics" in d_low or "eee" in d_low:
        return "Electrical and Electronics Engineering (EEE)"
    elif "mechanical" in d_low:
        return "Mechanical Engineering"
    elif "m.tech" in d_low or "mtech" in d_low:
        return "M.Tech"
    elif "m.e" in d_low or d_low == "me" or d_low.startswith("m.e"):
        return "M.E."
    elif degree and degree.strip():
        return degree.strip()
    return ""

CONFIG_FILE = os.path.join(DIRECTORY, "ai_config.json")

def load_env_file():
    env_file = os.path.join(DIRECTORY, ".env")
    if os.path.exists(env_file):
        try:
            with open(env_file, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        k = k.strip()
                        v = v.strip().strip('"').strip("'")
                        if k:
                            os.environ[k] = v
        except Exception:
            pass

load_env_file()

# ==========================================================================
# Comprehensive Technical Topic Mappings
# ==========================================================================

ROLE_TOPICS_MAP = {
    "software developer": [
        "Data Structures", "Algorithms", "OOP", "DBMS", "OS Concepts", "System Design"
    ],
    "frontend developer": [
        "HTML5", "CSS3 / Flexbox / Grid", "JavaScript (ES6+)", "React.js / Vue / Angular", "Performance", "Web Accessibility"
    ],
    "backend developer": [
        "REST APIs", "Node.js / Python / Java", "SQL & NoSQL Databases", "Authentication & JWT", "Caching & Redis", "System Architecture"
    ],
    "full stack developer": [
        "Frontend Frameworks", "API Development", "Database Management", "State Management", "Deployment & CI/CD", "Application Security"
    ],
    "data analyst": [
        "SQL Queries & Joins", "Excel & PowerBI / Tableau", "Python (Pandas, NumPy)", "Data Cleaning", "Statistical Modeling", "Business Intelligence"
    ],
    "data scientist": [
        "Machine Learning", "Deep Learning", "Feature Engineering", "Python / R", "Model Evaluation & Metrics", "A/B Testing"
    ],
    "devops engineer": [
        "Docker & Containers", "Kubernetes", "CI/CD Pipelines", "Linux Administration", "Infrastructure as Code", "Monitoring & Logging"
    ],
    "cloud engineer": [
        "AWS / Azure / GCP", "Cloud Security & IAM", "Serverless Computing", "VPC & Networking", "Cost Optimization", "High Availability"
    ],
    "mobile app developer": [
        "Flutter / React Native", "Android (Kotlin) / iOS (Swift)", "Mobile Architecture (MVVM/BLoC)", "Offline Storage", "API Integration", "App Store Guidelines"
    ],
    "qa engineer": [
        "Manual Testing", "Automation (Selenium / Cypress)", "API Testing (Postman)", "Test Case Design", "Performance Testing", "Bug Lifecycle & JIRA"
    ],
    "ui/ux designer": [
        "Wireframing & Prototyping", "Figma / Design Systems", "User Research & Personas", "Usability Testing", "Information Architecture", "Visual Hierarchy & Accessibility"
    ],
    "cybersecurity analyst": [
        "Network Security", "Vulnerability Assessment", "Incident Response", "OWASP Top 10", "Cryptography", "Security Compliance & SIEM"
    ],
    "machine learning engineer": [
        "Model Training & Optimization", "PyTorch / TensorFlow", "MLOps & Model Deployment", "Feature Stores", "Data Pipelines", "Model Drift & Monitoring"
    ],
    "database developer": [
        "Advanced SQL & Indexing", "Query Optimization & EXPLAIN", "Database Schema Design", "Transactions & ACID", "Stored Procedures & Triggers", "Data Warehousing"
    ]
}

def get_role_topics(role_name):
    norm = (role_name or "").lower().strip()
    for k, topics in ROLE_TOPICS_MAP.items():
        if k in norm or norm in k:
            return topics

    # Smart Keyword Topic Synthesizer for Custom Roles
    topics = []
    if "cloud" in norm or "aws" in norm or "azure" in norm:
        topics += ["Cloud Architecture", "Virtual Networks (VPC)", "IAM Security", "Serverless & Compute", "Cloud Cost Optimization"]
    if "ai" in norm or "ml" in norm or "learning" in norm:
        topics += ["Machine Learning Workflows", "Model Training", "Feature Engineering", "Inference Optimization", "Data Pipelines"]
    if "qa" in norm or "test" in norm or "automation" in norm:
        topics += ["Test Automation Frameworks", "API Validation", "Test Case Design", "CI/CD Integration", "Performance Testing"]
    if "mobile" in norm or "android" in norm or "ios" in norm:
        topics += ["Mobile Architecture", "Offline Caching & State", "API Integration", "Mobile Security", "Performance Tuning"]
    if "security" in norm or "cyber" in norm:
        topics += ["Network Defense", "Threat Analysis", "OWASP Security", "Access Control", "Incident Response"]
    if "data" in norm:
        topics += ["Data Modeling", "SQL Querying", "ETL Pipelines", "Data Validation", "Statistical Analysis"]

    if not topics:
        clean = (role_name or "Specialist").title()
        topics = [
            f"{clean} Fundamentals", "Architecture & Best Practices", "Performance & Optimization",
            "Real-world Troubleshooting", "System Design & Tradeoffs", "Quality & Observability"
        ]

    return topics[:6]

# ==========================================================================
# 14 Role Question Banks (280 Unique Questions)
# ==========================================================================
CURATED_ROLE_BANKS = {
    "software developer": [
        {"id": 1, "tier": "easy", "type": "Conceptual", "topic": "Data Structures",
         "text": "What is the difference between an Array and a Linked List in terms of memory allocation, cache locality, and access time complexity?",
         "focus": "Contrasting contiguous vs non-contiguous memory layouts and Big-O trade-offs."},
        {"id": 2, "tier": "easy", "type": "Technical", "topic": "OOP",
         "text": "Explain the four core pillars of Object-Oriented Programming (OOP) and give a practical example of Runtime Polymorphism vs Compile-Time Polymorphism.",
         "focus": "Polymorphism, inheritance, encapsulation, and interface abstraction."},
        {"id": 3, "tier": "easy", "type": "Conceptual", "topic": "Algorithms",
         "text": "What is Big-O notation, and why can QuickSort degrade to O(n^2) worst-case complexity while MergeSort guarantees O(n log n)?",
         "focus": "Pivot selection, recursion tree depth, and auxiliary space comparison."},
        {"id": 4, "tier": "easy", "type": "Technical", "topic": "Data Structures",
         "text": "How does a Hash Table resolve key collisions? Compare Separate Chaining with Open Addressing (Linear Probing).",
         "focus": "Hash functions, load factor, and collision resolution techniques."},
        {"id": 5, "tier": "easy", "type": "Practical", "topic": "OS Concepts",
         "text": "What is the difference between a Process and a Thread? How does the operating system handle context switching overhead?",
         "focus": "Shared memory space, PCB/TCB, and OS scheduling fundamentals."},
        {"id": 6, "tier": "easy", "type": "Technical", "topic": "OS Concepts",
         "text": "Explain the difference between Stack memory and Heap memory allocation in compiled languages like C++ or Java.",
         "focus": "Scope lifetimes, pointer allocations, and stack overflow causes."},
        {"id": 7, "tier": "easy", "type": "Conceptual", "topic": "DBMS",
         "text": "What are the ACID properties in database transactions? Explain what dirty reads and phantom reads are.",
         "focus": "Atomicity, Consistency, Isolation levels, and Durability guarantees."},
        {"id": 8, "tier": "medium", "type": "Technical", "topic": "OS Concepts",
         "text": "What are the four Coffman conditions required for a Deadlock to occur, and how can an engineer prevent deadlocks using resource ordering?",
         "focus": "Mutual exclusion, hold and wait, no preemption, circular wait, and mutex hygiene."},
        {"id": 9, "tier": "medium", "type": "Scenario-Based", "topic": "Algorithms",
         "text": "You are given a streaming data source of 10 million integers with limited memory. How do you find the Kth largest element efficiently using a Min-Heap?",
         "focus": "PriorityQueue / Min-Heap size maintenance and O(n log k) streaming complexity."},
        {"id": 10, "tier": "medium", "type": "Technical", "topic": "Algorithms",
         "text": "Explain the difference between Depth First Search (DFS) and Breadth First Search (BFS). In what scenarios is BFS strictly required for finding the shortest path?",
         "focus": "Queue vs Stack traversal, unweighted graph shortest path optimality."},
        {"id": 11, "tier": "medium", "type": "Practical", "topic": "System Design",
         "text": "What is a memory leak, how do you diagnose one using profilers, and how does generational garbage collection differ from manual reference counting?",
         "focus": "Memory profiling, heap dumps, strong vs weak references."},
        {"id": 12, "tier": "medium", "type": "Scenario-Based", "topic": "OOP",
         "text": "Explain the Singleton, Factory, and Observer design patterns. When is the Singleton pattern considered an anti-pattern in modern unit testing?",
         "focus": "Design patterns, dependency injection, and test mockability."},
        {"id": 13, "tier": "medium", "type": "Technical", "topic": "System Design",
         "text": "What is the difference between Synchronous and Asynchronous I/O? How does an event-driven non-blocking I/O loop improve network throughput?",
         "focus": "Epoll/kqueue, callback queues, and CPU vs I/O bound processing."},
        {"id": 14, "tier": "medium", "type": "Practical", "topic": "DBMS",
         "text": "How do Database Indexes (B+ Trees) work internally to speed up search queries, and why do excessive indexes penalize write performance?",
         "focus": "B+ Tree branch traversal, leaf node pointers, and page split overhead during writes."},
        {"id": 15, "tier": "hard", "type": "Architecture", "topic": "System Design",
         "text": "Design a distributed URL shortening service (like Bitly) capable of handling 20,000 writes/sec and 200,000 reads/sec with sub-20ms latency and high availability.",
         "focus": "Base62 encoding, unique ID generation (Snowflake), Redis caching, and database sharding."},
        {"id": 16, "tier": "hard", "type": "Scenario-Based", "topic": "System Design",
         "text": "A critical production microservice is returning intermittent 504 Gateway Timeouts under high load. Detail your step-by-step diagnostic strategy to identify the root cause.",
         "focus": "Tracing, APM metrics, thread pools, connection limits, and database locks."},
        {"id": 17, "tier": "hard", "type": "Architecture", "topic": "System Design",
         "text": "Explain the CAP theorem and PACELC theorem. How would you choose trade-offs between consistency and availability in a distributed financial banking ledger?",
         "focus": "Eventual vs strong consistency, 2-phase commit, Raft consensus, and quorum reads/writes."},
        {"id": 18, "tier": "hard", "type": "Technical", "topic": "Algorithms",
         "text": "How does Dynamic Programming differ from Greedy algorithms? Walk through the state recurrence relation and memoization in the 0/1 Knapsack problem.",
         "focus": "Optimal substructure, overlapping subproblems, and 2D DP array space optimization."},
        {"id": 19, "tier": "hard", "type": "Scenario-Based", "topic": "OS Concepts",
         "text": "Describe a scenario where a subtle race condition caused intermittent data corruption in a multithreaded application. How did you reproduce and fix it using atomic primitives?",
         "focus": "Volatile keywords, Compare-And-Swap (CAS), mutex locks, and thread sanitizers."},
        {"id": 20, "tier": "hard", "type": "Architecture", "topic": "System Design",
         "text": "How do you balance high-level code readability, abstraction layers, and maintainability with low-level execution speed in performance-critical software?",
         "focus": "Clean architecture, profiling before optimizing, and zero-cost abstractions."}
    ],

    "frontend developer": [
        {"id": 1, "tier": "easy", "type": "Conceptual", "topic": "HTML5",
         "text": "What is the Document Object Model (DOM), and how does React's Virtual DOM diffing algorithm minimize expensive browser repaints?",
         "focus": "DOM tree structure, reconciliation, and batching DOM updates."},
        {"id": 2, "tier": "easy", "type": "Technical", "topic": "JavaScript (ES6+)",
         "text": "Explain the difference between `var`, `let`, and `const` in JavaScript, covering lexical scoping, variable hoisting, and the Temporal Dead Zone.",
         "focus": "Variable declarations, block scope vs function scope, and hoisting behavior."},
        {"id": 3, "tier": "easy", "type": "Conceptual", "topic": "CSS3 / Flexbox / Grid",
         "text": "Explain the CSS Box Model. What is the fundamental difference between `box-sizing: content-box` and `box-sizing: border-box`?",
         "focus": "Margin, border, padding, content dimensions, and layout calculation."},
        {"id": 4, "tier": "easy", "type": "Technical", "topic": "JavaScript (ES6+)",
         "text": "How does the JavaScript Event Loop coordinate execution between the Call Stack, Microtask Queue (Promises), and Macrotask Queue (setTimeout)?",
         "focus": "Single-threaded async concurrency, task priorities, and call stack mechanics."},
        {"id": 5, "tier": "easy", "type": "Practical", "topic": "JavaScript (ES6+)",
         "text": "Explain Event Bubbling versus Event Capturing. How do you implement Event Delegation on dynamically generated lists to improve memory performance?",
         "focus": "Event propagation phases, `event.target`, and attached listener consolidation."},
        {"id": 6, "tier": "easy", "type": "Conceptual", "topic": "HTML5",
         "text": "What is Semantic HTML5, and why is using tags like `<header>`, `<article>`, `<main>`, and `<nav>` critical for SEO and assistive screen readers?",
         "focus": "Accessibility tree, document outline, and SEO crawlability."},
        {"id": 7, "tier": "easy", "type": "Technical", "topic": "JavaScript (ES6+)",
         "text": "What are JavaScript Closures? Give a practical example of how a closure is used to create private variables or function factories.",
         "focus": "Lexical environment retention, memory references, and data privacy."},
        {"id": 8, "tier": "medium", "type": "Technical", "topic": "React.js / Vue / Angular",
         "text": "What is the difference between `useEffect` and `useLayoutEffect` in React? What common pitfalls lead to infinite re-render loops in dependency arrays?",
         "focus": "DOM mutation timing, browser paint blocking, and reference equality in hook dependencies."},
        {"id": 9, "tier": "medium", "type": "Scenario-Based", "topic": "Performance",
         "text": "A React dashboard table with 1,000 rows becomes laggy when filtering. Which techniques (React.memo, useMemo, useCallback, virtualization) would you apply to eliminate re-renders?",
         "focus": "Windowing/virtualization (react-window), memoization trade-offs, and profiler metrics."},
        {"id": 10, "tier": "medium", "type": "Technical", "topic": "CSS3 / Flexbox / Grid",
         "text": "Compare CSS Flexbox and CSS Grid: what are the specific layout scenarios where one-dimensional Flexbox is superior to two-dimensional Grid, and vice versa?",
         "focus": "Axis alignment, content-driven layouts vs container-driven grid tracks."},
        {"id": 11, "tier": "medium", "type": "Practical", "topic": "Performance",
         "text": "What is Cross-Origin Resource Sharing (CORS), why do browsers enforce it, and what happens during a preflight OPTIONS request?",
         "focus": "Same-origin policy, preflight headers (`Access-Control-Allow-Origin`), and security."},
        {"id": 12, "tier": "medium", "type": "Scenario-Based", "topic": "React.js / Vue / Angular",
         "text": "How do you implement client-side caching and optimistic UI updates when using React Query or SWR for remote server state management?",
         "focus": "Stale-while-revalidate, cache invalidation, and rollback on network mutation errors."},
        {"id": 13, "tier": "medium", "type": "Technical", "topic": "React.js / Vue / Angular",
         "text": "Explain the differences between Client-Side Rendering (CSR), Server-Side Rendering (SSR), and Static Site Generation (SSG). Which provides the best First Contentful Paint?",
         "focus": "Hydration, server rendering costs, SEO benefits, and TTFB trade-offs."},
        {"id": 14, "tier": "medium", "type": "Practical", "topic": "Performance",
         "text": "What are Core Web Vitals (LCP, INP, CLS)? What specific optimizations do you implement to lower Largest Contentful Paint (LCP) under 2.5 seconds?",
         "focus": "Image compression, CDN caching, critical CSS inlining, and font-display swap."},
        {"id": 15, "tier": "hard", "type": "Architecture", "topic": "Performance",
         "text": "How would you architect a Micro-Frontend system or enterprise component design system shared across multiple autonomous engineering teams?",
         "focus": "Module federation, versioning, shared token contracts, and CSS style isolation."},
        {"id": 16, "tier": "hard", "type": "Scenario-Based", "topic": "Performance",
         "text": "A web application has a 12MB JavaScript bundle causing mobile users on 3G to wait 8 seconds for interactivity. How do you analyze and optimize the bundle size?",
         "focus": "Webpack/Vite bundle analyzers, dynamic code splitting with `import()`, tree shaking, and modern image formats."},
        {"id": 17, "tier": "hard", "type": "Technical", "topic": "React.js / Vue / Angular",
         "text": "Explain how React 18 Concurrent Mode, Suspense boundaries, and Server Components work under the hood to stream HTML without blocking the main thread.",
         "focus": "Time-slicing, fiber architecture, selective hydration, and zero-bundle-size server components."},
        {"id": 18, "tier": "hard", "type": "Practical", "topic": "Web Accessibility",
         "text": "How do you achieve WCAG 2.1 AA compliance for custom accessible interactive widgets, such as keyboard-navigable dropdowns and modal dialogs with focus trapping?",
         "focus": "ARIA attributes (`aria-expanded`, `aria-hidden`), keyboard focus management, and focus trap loops."},
        {"id": 19, "tier": "hard", "type": "Scenario-Based", "topic": "Performance",
         "text": "Describe how you protect a frontend application against Cross-Site Scripting (XSS) and Cross-Site Request Forgery (CSRF). How does Content Security Policy (CSP) help?",
         "focus": "Sanitization, DOMPurify, HttpOnly cookies, SameSite attributes, and strict CSP headers."},
        {"id": 20, "tier": "hard", "type": "Architecture", "topic": "React.js / Vue / Angular",
         "text": "How do you choose between modern state management solutions (React Context API vs Redux Toolkit vs Zustand vs TanStack Query) based on state complexity and rendering overhead?",
         "focus": "Server state vs client state separation, selector subscriptions, and re-render isolation."}
    ],

    "backend developer": [
        {"id": 1, "tier": "easy", "type": "Conceptual", "topic": "REST APIs",
         "text": "What is the difference between HTTP methods GET, POST, PUT, PATCH, and DELETE? What does it mean for an HTTP method to be idempotent?",
         "focus": "Idempotency, request bodies, partial updates vs full resource replacements."},
        {"id": 2, "tier": "easy", "type": "Technical", "topic": "SQL & NoSQL Databases",
         "text": "Compare Relational (SQL) and NoSQL (Document/Key-Value) databases: when would you choose PostgreSQL over MongoDB for a production application?",
         "focus": "Schema rigidity, ACID transactions, join complexity, and horizontal scaling capabilities."},
        {"id": 3, "tier": "easy", "type": "Conceptual", "topic": "REST APIs",
         "text": "Explain HTTP status code classifications (2xx, 3xx, 4xx, 5xx). Specifically contrast 401 Unauthorized versus 403 Forbidden.",
         "focus": "Authentication vs Authorization errors, redirection codes, and server faults."},
        {"id": 4, "tier": "easy", "type": "Technical", "topic": "Authentication & JWT",
         "text": "What is a JSON Web Token (JWT), what are its three encoded components, and why must you never store sensitive secrets or passwords in the payload?",
         "focus": "Header, Payload, Signature cryptographic verification, and base64url encoding."},
        {"id": 5, "tier": "easy", "type": "Practical", "topic": "SQL & NoSQL Databases",
         "text": "How does Database Connection Pooling work in Node.js, Python, or Java? Why is creating a new DB connection on every HTTP request disastrous?",
         "focus": "TCP 3-way handshake overhead, connection limits, and resource reuse."},
        {"id": 6, "tier": "easy", "type": "Conceptual", "topic": "Node.js / Python / Java",
         "text": "What is Middleware in backend frameworks like Express.js or Spring Boot, and how does the request-response filter chain work?",
         "focus": "Interceptors, request enrichment, logging, and error-handling pipelines."},
        {"id": 7, "tier": "easy", "type": "Technical", "topic": "SQL & NoSQL Databases",
         "text": "What are Database Foreign Keys and Cascading Constraints, and why are they fundamental for maintaining referential integrity in relational schemas?",
         "focus": "Foreign key checks, ON DELETE CASCADE vs RESTRICT, and orphaned records."},
        {"id": 8, "tier": "medium", "type": "Technical", "topic": "Caching & Redis",
         "text": "Explain how Redis operates as an in-memory cache. Contrast Cache-Aside, Write-Through, and Write-Back caching strategies.",
         "focus": "Cache hit/miss ratios, TTL eviction, and data consistency trade-offs."},
        {"id": 9, "tier": "medium", "type": "Scenario-Based", "topic": "Authentication & JWT",
         "text": "How do you implement secure user authentication with short-lived JWT access tokens and long-lived refresh tokens with token rotation to prevent theft?",
         "focus": "Refresh token rotation, HttpOnly Secure cookies, revocation lists in Redis."},
        {"id": 10, "tier": "medium", "type": "Technical", "topic": "SQL & NoSQL Databases",
         "text": "What is Database Normalization (1NF through 3NF)? When and why would you deliberately denormalize tables in a high-read analytical backend?",
         "focus": "Data redundancy elimination, join overhead, and read-optimized denormalization."},
        {"id": 11, "tier": "medium", "type": "Scenario-Based", "topic": "SQL & NoSQL Databases",
         "text": "Demonstrate how a SQL Injection vulnerability occurs with dynamic string concatenation, and show how Prepared Statements / Parameterized Queries eliminate the risk.",
         "focus": "SQL parsing AST separation, parameter binding, and ORM query hygiene."},
        {"id": 12, "tier": "medium", "type": "Practical", "topic": "REST APIs",
         "text": "How do you design and implement API Rate Limiting to prevent brute-force attacks and service degradation? Explain the Token Bucket and Leaky Bucket algorithms.",
         "focus": "Sliding window rate limiters, HTTP 429 status, and Redis atomic counters."},
        {"id": 13, "tier": "medium", "type": "Technical", "topic": "System Architecture",
         "text": "What is the difference between Horizontal Scaling and Vertical Scaling in backend architectures? How do reverse proxies (Nginx) balance load?",
         "focus": "Stateless servers, sticky sessions, round-robin, least connections, and health checks."},
        {"id": 14, "tier": "medium", "type": "Practical", "topic": "REST APIs",
         "text": "Compare RESTful APIs with gRPC and GraphQL. In what microservice scenarios is gRPC using Protocol Buffers and HTTP/2 strictly superior?",
         "focus": "Binary serialization efficiency, multiplexing, strict schema contracts, and low latency."},
        {"id": 15, "tier": "hard", "type": "Architecture", "topic": "System Architecture",
         "text": "How would you design a distributed idempotency layer for a financial payment API to ensure duplicate charges never occur during network timeouts and retries?",
         "focus": "Idempotency keys, atomic distributed locks in Redis, and database transaction boundaries."},
        {"id": 16, "tier": "hard", "type": "Scenario-Based", "topic": "System Architecture",
         "text": "A background worker processing 1,000,000 daily async jobs crashes due to memory exhaustion. Redesign it using Message Queues (RabbitMQ/Kafka) with dead-letter queues.",
         "focus": "Backpressure, consumer acknowledgment, prefetch counts, and poisoned message handling."},
        {"id": 17, "tier": "hard", "type": "Architecture", "topic": "SQL & NoSQL Databases",
         "text": "Explain Database Sharding vs Database Partitioning. How do you select an effective shard key to avoid creating uneven hotspot partitions?",
         "focus": "Consistent hashing, range-based vs hash-based sharding, and cross-shard queries."},
        {"id": 18, "tier": "hard", "type": "Technical", "topic": "SQL & NoSQL Databases",
         "text": "What are Database Transaction Isolation Levels (Read Uncommitted, Read Committed, Repeatable Read, Serializable)? What is the difference between Non-Repeatable Read and Phantom Read?",
         "focus": "Two-phase locking (2PL), MVCC (Multi-Version Concurrency Control), and lock escalation."},
        {"id": 19, "tier": "hard", "type": "Scenario-Based", "topic": "System Architecture",
         "text": "How do you implement graceful service degradation and the Circuit Breaker pattern (Closed, Open, Half-Open states) when a third-party dependency fails?",
         "focus": "Error thresholds, reset timeouts, fallback responses, and resilience libraries."},
        {"id": 20, "tier": "hard", "type": "Architecture", "topic": "System Architecture",
         "text": "How do you objectively evaluate whether an engineering team should adopt a Monolithic architecture versus Microservices? What are the hidden operational costs of microservices?",
         "focus": "Distributed tracing, network latency, deployment complexity, and team topology."}
    ],

    "full stack developer": [
        {"id": 1, "tier": "easy", "type": "Conceptual", "topic": "Frontend Frameworks",
         "text": "Trace the end-to-end lifecycle of an HTTP POST request from a React button click, through state management and network serialization, to the database insert and response.",
         "focus": "Full stack architecture mental model, serialization, routing, and DB transactions."},
        {"id": 2, "tier": "easy", "type": "Technical", "topic": "Application Security",
         "text": "How do you pass user authentication state securely between a Single Page Application (React) and a decoupled backend API?",
         "focus": "HttpOnly cookies vs LocalStorage, JWT tokens, and CSRF mitigation."},
        {"id": 3, "tier": "easy", "type": "Conceptual", "topic": "API Development",
         "text": "What is the difference between Client-Side Validation and Server-Side Validation, and why can client-side validation never be trusted for security alone?",
         "focus": "User experience feedback vs server-side security enforcement and sanitization."},
        {"id": 4, "tier": "easy", "type": "Technical", "topic": "Application Security",
         "text": "What is CORS (Cross-Origin Resource Sharing), and what exact HTTP response headers must the backend send to allow requests from a frontend client running on a different port?",
         "focus": "Access-Control-Allow-Origin, Access-Control-Allow-Credentials, and preflight OPTIONS handling."},
        {"id": 5, "tier": "easy", "type": "Practical", "topic": "Deployment & CI/CD",
         "text": "How do you structure environment variables between frontend code (which gets bundled and is public) and backend code (which must keep secrets safe)?",
         "focus": "Build-time injection vs runtime environment, secret leakage prevention."},
        {"id": 6, "tier": "easy", "type": "Conceptual", "topic": "Database Management",
         "text": "What is an ORM (Object-Relational Mapping) like Prisma, TypeORM, or Hibernate, and what causes the infamous N+1 query problem?",
         "focus": "Object mapping abstractions, lazy loading pitfalls, and SQL `JOIN` optimizations."},
        {"id": 7, "tier": "easy", "type": "Technical", "topic": "API Development",
         "text": "Compare Polling, Long Polling, Server-Sent Events (SSE), and WebSockets for real-time web features. When is WebSockets the ideal choice?",
         "focus": "Bidirectional full-duplex communication vs unidirectional event streaming."},
        {"id": 8, "tier": "medium", "type": "Technical", "topic": "Database Management",
         "text": "How do you execute database schema migrations in a live production environment without causing application downtime or breaking active client sessions?",
         "focus": "Expand-and-contract pattern, backwards-compatible schema changes, and rolling deploys."},
        {"id": 9, "tier": "medium", "type": "Scenario-Based", "topic": "State Management",
         "text": "Users report that collaborative changes in an app are intermittently overwritten. How do you implement Optimistic Concurrency Control using version columns?",
         "focus": "ETags, version stamps, conflict detection, and user merge resolution."},
        {"id": 10, "tier": "medium", "type": "Practical", "topic": "API Development",
         "text": "Explain how you build and secure a file upload feature (e.g. avatar or PDF uploads) using pre-signed URLs directly to cloud storage (S3) without routing heavy bytes through your server.",
         "focus": "S3 pre-signed PUT URLs, file size and MIME-type constraints, and IAM bucket policies."},
        {"id": 11, "tier": "medium", "type": "Technical", "topic": "State Management",
         "text": "How do you organize state management across a full stack app to prevent stale data between client cache (React Query/Redux) and the relational database?",
         "focus": "Cache invalidation on mutation, optimistic updates, and WebSocket cache revalidation."},
        {"id": 12, "tier": "medium", "type": "Scenario-Based", "topic": "API Development",
         "text": "A checkout flow consists of 3 steps: reserving inventory, charging the credit card, and creating the order record. How do you handle failure at step 2 to avoid charge inconsistency?",
         "focus": "Saga pattern, two-phase commits, compensating transactions, and idempotency."},
        {"id": 13, "tier": "medium", "type": "Practical", "topic": "Deployment & CI/CD",
         "text": "What is Docker containerization, and how do you write a multi-stage Dockerfile that packages both a React frontend build and a Node backend service efficiently?",
         "focus": "Multi-stage builds, alpine images, non-root users, and minimal container footprint."},
        {"id": 14, "tier": "medium", "type": "Scenario-Based", "topic": "Application Security",
         "text": "How do you audit and defend a full stack web app against the OWASP Top 3: SQL Injection, Cross-Site Scripting (XSS), and Broken Access Control?",
         "focus": "Defense-in-depth, input sanitization, parameterized queries, and role-based access control (RBAC)."},
        {"id": 15, "tier": "hard", "type": "Architecture", "topic": "Frontend Frameworks",
         "text": "Design a full-stack real-time collaboration tool like Google Docs or Notion, detailing the frontend editor state, WebSocket sync, and Conflict-Free Replicated Data Types (CRDTs).",
         "focus": "CRDTs vs Operational Transformation (OT), distributed state synchronization, and offline durability."},
        {"id": 16, "tier": "hard", "type": "Scenario-Based", "topic": "Deployment & CI/CD",
         "text": "During a viral marketing push, your application experiences a 30x spike in read traffic and 5x in writes. Detail your end-to-end caching and scaling strategy across CDN, API, and DB.",
         "focus": "Edge CDN caching, Redis layer, DB read replicas, write batching, and auto-scaling pods."},
        {"id": 17, "tier": "hard", "type": "Architecture", "topic": "Deployment & CI/CD",
         "text": "How do you implement a zero-downtime CI/CD deployment pipeline using GitHub Actions, Docker, and Blue-Green or Canary deployment strategies?",
         "focus": "Health check probes, traffic switching via load balancer, automated canary analysis, and instant rollback."},
        {"id": 18, "tier": "hard", "type": "Technical", "topic": "Frontend Frameworks",
         "text": "Explain the architectural trade-offs between Server-Side Rendering (Next.js/Remix) versus Client-Side Rendering with a decoupled API backend for a large enterprise platform.",
         "focus": "SEO requirements, server infrastructure costs, initial load latency, and developer velocity."},
        {"id": 19, "tier": "hard", "type": "Scenario-Based", "topic": "Database Management",
         "text": "A production issue causes frontend API requests to take 15 seconds. Walk me through how you isolate whether the bottleneck is network latency, Node event-loop blocking, or database row locks.",
         "focus": "APM tracing, Node.js event-loop latency metrics, slow query logs, and DB lock analysis."},
        {"id": 20, "tier": "hard", "type": "Architecture", "topic": "API Development",
         "text": "How do you establish engineering standards for API contract testing and end-to-end type safety between frontend and backend repos using tools like tRPC or OpenAPI/Swagger code-gen?",
         "focus": "Contract-driven development, schema-first design, automated client SDK generation, and backwards compatibility."}
    ],

    "data analyst": [
        {"id": 1, "tier": "easy", "type": "Conceptual", "topic": "SQL Queries & Joins",
         "text": "Explain the differences between INNER JOIN, LEFT JOIN, RIGHT JOIN, and FULL OUTER JOIN in SQL with examples of when rows are omitted.",
         "focus": "Relational algebra, null handling in unmatched rows, and join logic."},
        {"id": 2, "tier": "easy", "type": "Technical", "topic": "SQL Queries & Joins",
         "text": "In SQL, what is the fundamental difference between the WHERE clause and the HAVING clause?",
         "focus": "Row-level filtering before aggregation vs group-level filtering after `GROUP BY`."},
        {"id": 3, "tier": "easy", "type": "Conceptual", "topic": "Data Cleaning",
         "text": "What are common types of data anomalies (missing values, duplicates, outliers, inconsistent formatting), and how do you systematically detect them in raw data?",
         "focus": "Data validation, summary statistics, frequency counts, and box plots."},
        {"id": 4, "tier": "easy", "type": "Technical", "topic": "Statistical Modeling",
         "text": "Explain Mean, Median, and Mode. When is the Median a substantially more reliable metric of central tendency than the Mean?",
         "focus": "Skewed distributions, income/salary outliers, and robust statistics."},
        {"id": 5, "tier": "easy", "type": "Practical", "topic": "Python (Pandas, NumPy)",
         "text": "How do you handle missing values in Python using Pandas (`dropna()` vs `fillna()`)? What imputation strategies do you evaluate?",
         "focus": "Mean/median imputation, forward-fill for time-series, and domain-specific defaults."},
        {"id": 6, "tier": "easy", "type": "Conceptual", "topic": "Business Intelligence",
         "text": "What is the difference between qualitative (categorical) and quantitative (numerical) data, and what chart types best represent each?",
         "focus": "Bar charts, histograms, scatter plots, line charts, and visual encoding rules."},
        {"id": 7, "tier": "easy", "type": "Technical", "topic": "SQL Queries & Joins",
         "text": "What are Primary Keys and Foreign Keys in relational tables, and why are they essential for analytical reporting queries?",
         "focus": "Entity integrity, relational mapping, and avoiding Cartesian cross-join products."},
        {"id": 8, "tier": "medium", "type": "Technical", "topic": "SQL Queries & Joins",
         "text": "Explain SQL Window Functions: compare `ROW_NUMBER()`, `RANK()`, and `DENSE_RANK()`. How do you find the second highest sales transaction in each region?",
         "focus": "`PARTITION BY` and `ORDER BY` syntax, tie-breaking behavior, and subquery filtering."},
        {"id": 9, "tier": "medium", "type": "Scenario-Based", "topic": "Business Intelligence",
         "text": "A business leader notices that total subscription revenue dropped by 18% last month. Walk me through your step-by-step diagnostic analysis to identify the root cause.",
         "focus": "Drill-down analysis: segmentation by geography, churn rate, marketing source, and price tier."},
        {"id": 10, "tier": "medium", "type": "Practical", "topic": "Statistical Modeling",
         "text": "What is a Cohort Analysis, and how would you build one to analyze monthly user retention across acquisition cohorts over a 12-month period?",
         "focus": "Cohort heatmaps, retention curves, acquisition date grouping, and churn tracking."},
        {"id": 11, "tier": "medium", "type": "Technical", "topic": "Statistical Modeling",
         "text": "Explain the difference between Correlation and Causation. Provide a business example of how a confounding variable can mislead executive decision-making.",
         "focus": "Pearson correlation coefficient, confounding factors, and causal inference caveats."},
        {"id": 12, "tier": "medium", "type": "Scenario-Based", "topic": "Excel & PowerBI / Tableau",
         "text": "How do you design an executive KPI dashboard in Power BI or Tableau? What visual hierarchy and design rules do you follow to avoid dashboard clutter?",
         "focus": "At-a-glance KPI cards, progressive disclosure, consistent color palettes, and mobile responsive layout."},
        {"id": 13, "tier": "medium", "type": "Practical", "topic": "Statistical Modeling",
         "text": "What is an A/B test? What does a p-value represent, and how do you determine if a 3% conversion rate increase is statistically significant?",
         "focus": "Null hypothesis, significance level (alpha = 0.05), sample size calculation, and confidence intervals."},
        {"id": 14, "tier": "medium", "type": "Technical", "topic": "SQL Queries & Joins",
         "text": "What is the difference between a Star Schema and a Snowflake Schema in data warehousing? Why is a Star Schema preferred for Power BI / Tableau reporting?",
         "focus": "Fact tables, dimension tables, denormalization for fast joins, and query engine optimization."},
        {"id": 15, "tier": "hard", "type": "Architecture", "topic": "Python (Pandas, NumPy)",
         "text": "How would you design an automated end-to-end data pipeline that extracts messy CSV reports from an FTP server, cleans them in Python, and loads them into BigQuery/Snowflake?",
         "focus": "ETL vs ELT, data validation checks, idempotency, error logging, and schema evolution."},
        {"id": 16, "tier": "hard", "type": "Scenario-Based", "topic": "Data Cleaning",
         "text": "You discover that two database tables show conflicting total active user numbers for the same month. How do you investigate and reconcile the discrepancy?",
         "focus": "Audit query logic, timestamp timezones, deduplication rules, soft-deleted rows, and business definitions."},
        {"id": 17, "tier": "hard", "type": "Technical", "topic": "Statistical Modeling",
         "text": "Explain Simpson's Paradox and how an aggregated overall metric can show the exact opposite trend of individual segmented subgroups.",
         "focus": "Weighted averages, confounding subgroup sizes, and the danger of premature aggregation."},
        {"id": 18, "tier": "hard", "type": "Practical", "topic": "Business Intelligence",
         "text": "How do you calculate Customer Lifetime Value (CLV) and Customer Acquisition Cost (CAC)? What does a CLV:CAC ratio of 1:1 versus 4:1 tell an investor?",
         "focus": "Unit economics, payback period, churn rate integration, and business viability."},
        {"id": 19, "tier": "hard", "type": "Scenario-Based", "topic": "Business Intelligence",
         "text": "Describe a scenario where your analytical findings directly contradicted an executive's strong intuition. How did you communicate the data persuasively?",
         "focus": "Data storytelling, empathy, objective charts, risk analysis, and actionable recommendations."},
        {"id": 20, "tier": "hard", "type": "Architecture", "topic": "Data Cleaning",
         "text": "How do you establish data governance, data dictionaries, and metric standardization across multiple functional teams to ensure everyone computes 'Churn' identically?",
         "focus": "Semantic layer (dbt/Looker), single source of truth, automated data documentation, and lineage tracking."}
    ],

    "data scientist": [
        {"id": 1, "tier": "easy", "type": "Conceptual", "topic": "Machine Learning",
         "text": "What is the difference between Supervised Learning, Unsupervised Learning, and Reinforcement Learning? Give one real-world industry application of each.",
         "focus": "Labeled vs unlabeled data, reward functions, and learning paradigms."},
        {"id": 2, "tier": "easy", "type": "Technical", "topic": "Machine Learning",
         "text": "Explain the Bias-Variance Trade-off. How does model complexity influence underfitting versus overfitting?",
         "focus": "Error decomposition: bias, variance, and irreducible error."},
        {"id": 3, "tier": "easy", "type": "Conceptual", "topic": "Machine Learning",
         "text": "What is the difference between a Classification problem and a Regression problem in machine learning? What loss function is standard for each?",
         "focus": "Discrete outputs vs continuous predictions, Cross-Entropy vs Mean Squared Error."},
        {"id": 4, "tier": "easy", "type": "Technical", "topic": "Machine Learning",
         "text": "What is Overfitting, and what practical techniques (k-fold cross-validation, pruning, regularization, dropout) do you use to prevent it?",
         "focus": "Generalization error, validation curves, and regularization mechanisms."},
        {"id": 5, "tier": "easy", "type": "Practical", "topic": "Python / R",
         "text": "Why do we split data into Training, Validation, and Test sets? What is Data Leakage and how does it compromise model validity?",
         "focus": "Data hygiene, feature preprocessing before splitting, and unbiased performance estimation."},
        {"id": 6, "tier": "easy", "type": "Conceptual", "topic": "Machine Learning",
         "text": "What is Gradient Descent? Explain the difference between Batch Gradient Descent, Stochastic Gradient Descent (SGD), and Mini-Batch Gradient Descent.",
         "focus": "Loss surface traversal, convergence speed, batch size variance, and learning rates."},
        {"id": 7, "tier": "easy", "type": "Technical", "topic": "Feature Engineering",
         "text": "Explain the mathematical and practical difference between L1 (Lasso) and L2 (Ridge) Regularization. Why does Lasso drive feature weights to exact zero?",
         "focus": "L1 diamond vs L2 circle constraint geometry, feature selection sparsity, and weight decay."},
        {"id": 8, "tier": "medium", "type": "Technical", "topic": "Model Evaluation & Metrics",
         "text": "Compare Precision, Recall, and F1-Score. In a medical diagnostic model detecting a rare disease, which metric would you optimize and why?",
         "focus": "False Positives vs False Negatives, threshold tuning, and cost-sensitive evaluation."},
        {"id": 9, "tier": "medium", "type": "Scenario-Based", "topic": "Model Evaluation & Metrics",
         "text": "You are given a severely imbalanced dataset where only 0.2% of transactions are fraudulent. How do you train and evaluate an accurate model (SMOTE, class weights, PR-AUC)?",
         "focus": "Resampling techniques, cost-sensitive learning, and avoiding misleading accuracy scores."},
        {"id": 10, "tier": "medium", "type": "Technical", "topic": "Machine Learning",
         "text": "What is the difference between a Decision Tree, a Random Forest (Bagging), and a Gradient Boosted Tree (like XGBoost or LightGBM)?",
         "focus": "Bootstrap aggregation, parallel vs sequential tree building, residual learning, and shrinkage."},
        {"id": 11, "tier": "medium", "type": "Practical", "topic": "Feature Engineering",
         "text": "How do you perform Feature Engineering for tabular datasets with high-cardinality categorical features, skewed numeric distributions, and temporal features?",
         "focus": "Target encoding, log transforms, cyclic date encodings, and one-hot encoding pitfalls."},
        {"id": 12, "tier": "medium", "type": "Scenario-Based", "topic": "Deep Learning",
         "text": "Explain how Principal Component Analysis (PCA) works for dimensionality reduction. How do you select the number of principal components using explained variance ratio?",
         "focus": "Eigenvalues, eigenvectors, covariance matrix decomposition, and scree plot analysis."},
        {"id": 13, "tier": "medium", "type": "Technical", "topic": "Model Evaluation & Metrics",
         "text": "What is the ROC-AUC curve? What does an AUC of 0.5 versus 1.0 represent, and why is the Precision-Recall (PR) curve superior for imbalanced classification?",
         "focus": "True Positive Rate vs False Positive Rate, threshold independence, and baseline curves."},
        {"id": 14, "tier": "medium", "type": "Practical", "topic": "Machine Learning",
         "text": "Explain K-Means Clustering: how does the algorithm iterate toward convergence, and how do you determine the optimal value of K using the Elbow Method and Silhouette Score?",
         "focus": "Centroid initialization (K-Means++), inertia/within-cluster sum of squares, and silhouette coefficients."},
        {"id": 15, "tier": "hard", "type": "Architecture", "topic": "Deep Learning",
         "text": "How would you design a real-time personalized recommendation system for an e-commerce platform with 50 million items using two-tower neural networks (candidate generation + ranking)?",
         "focus": "Vector embeddings, approximate nearest neighbor (ANN/Faiss) search, and multi-stage ranking pipelines."},
        {"id": 16, "tier": "hard", "type": "Scenario-Based", "topic": "Machine Learning",
         "text": "A credit scoring model achieving 92% accuracy in offline cross-validation degrades to 68% in production after four months. How do you detect and remediate Data Drift and Concept Drift?",
         "focus": "Kolmogorov-Smirnov test, Population Stability Index (PSI), ground truth latency, and model retraining triggers."},
        {"id": 17, "tier": "hard", "type": "Technical", "topic": "Deep Learning",
         "text": "Explain the Self-Attention mechanism in Transformer architectures. How do Query, Key, and Value matrices compute contextual token representations?",
         "focus": "Scaled dot-product attention, softmax scaling factor, and multi-head representation capacity."},
        {"id": 18, "tier": "hard", "type": "Practical", "topic": "A/B Testing",
         "text": "How do you design a statistically rigorous A/B test for an algorithmic recommendation model: detail sample size calculation, statistical power (1-beta), minimum detectable effect (MDE), and A/A testing?",
         "focus": "Power analysis, standard deviation estimation, variance reduction (CUPED), and novelty effect detection."},
        {"id": 19, "tier": "hard", "type": "Scenario-Based", "topic": "Machine Learning",
         "text": "Compare Hyperparameter Optimization strategies: Grid Search, Random Search, and Bayesian Optimization with Tree-structured Parzen Estimators (TPE) via Optuna.",
         "focus": "Exploration vs exploitation, surrogate models, search space efficiency, and early pruning (Hyperband)."},
        {"id": 20, "tier": "hard", "type": "Architecture", "topic": "Machine Learning",
         "text": "How do you explain the predictions of a complex 'black-box' gradient boosting or neural network model to regulatory auditors and business executives using SHAP (Shapley Additive exPlanations)?",
         "focus": "Game theoretic Shapley values, local vs global feature importance, dependence plots, and model interpretability."}
    ],

    "devops engineer": [
        {"id": 1, "tier": "easy", "type": "Conceptual", "topic": "Docker & Containers",
         "text": "What is the core difference between a Virtual Machine (VM) and a Docker Container in terms of hypervisor virtualization vs OS-level kernel sharing?",
         "focus": "Namespaces, cgroups, resource footprint, and startup latency."},
        {"id": 2, "tier": "easy", "type": "Technical", "topic": "CI/CD Pipelines",
         "text": "What is the difference between Continuous Integration, Continuous Delivery, and Continuous Deployment in an engineering release pipeline?",
         "focus": "Automated testing, staging release gates, and fully automated production deployment."},
        {"id": 3, "tier": "easy", "type": "Conceptual", "topic": "Docker & Containers",
         "text": "In a Dockerfile, what is the fundamental difference between the `CMD` instruction and the `ENTRYPOINT` instruction?",
         "focus": "Executable override behavior, default arguments, and container execution model."},
        {"id": 4, "tier": "easy", "type": "Technical", "topic": "Linux Administration",
         "text": "What Linux commands do you use to diagnose high CPU usage, memory starvation, disk I/O bottlenecks, and listening network ports (`top`/`htop`, `free`, `iostat`, `ss`/`netstat`)?",
         "focus": "Linux system performance metrics, load average, swap usage, and socket inspection."},
        {"id": 5, "tier": "easy", "type": "Practical", "topic": "CI/CD Pipelines",
         "text": "Explain Git branching strategies: compare Gitflow with Trunk-Based Development. Why does Trunk-Based Development accelerate CI/CD velocity?",
         "focus": "Short-lived feature branches, feature flags, merge frequency, and merge conflict minimization."},
        {"id": 6, "tier": "easy", "type": "Conceptual", "topic": "Infrastructure as Code",
         "text": "What is Infrastructure as Code (IaC), and what is the difference between Declarative (Terraform) and Imperative (Ansible/Chef) approaches?",
         "focus": "Desired state management vs procedural execution, idempotency, and drift detection."},
        {"id": 7, "tier": "easy", "type": "Technical", "topic": "Docker & Containers",
         "text": "What are Docker image layers, how does image layer caching accelerate builds, and why should you chain `RUN` commands with `&&`?",
         "focus": "Read-only layers, copy-on-write, layer order, and image size minimization."},
        {"id": 8, "tier": "medium", "type": "Technical", "topic": "Kubernetes",
         "text": "Detail the core components of the Kubernetes Control Plane (kube-apiserver, etcd, kube-scheduler, kube-controller-manager) and Worker Node (kubelet, kube-proxy, container runtime).",
         "focus": "Kubernetes cluster architecture, consensus in etcd, and node orchestration."},
        {"id": 9, "tier": "medium", "type": "Scenario-Based", "topic": "Docker & Containers",
         "text": "How do you write a multi-stage Dockerfile for a Node.js or Go application to reduce the final production container image from 1.2GB down to under 50MB?",
         "focus": "Build environment vs scratch/distroless/alpine runtime, removing build toolchains and package managers."},
        {"id": 10, "tier": "medium", "type": "Technical", "topic": "Kubernetes",
         "text": "Explain the differences between Kubernetes Pods, Deployments, ReplicaSets, and Services (ClusterIP, NodePort, LoadBalancer).",
         "focus": "Declarative pod management, rolling updates, internal vs external service exposure."},
        {"id": 11, "tier": "medium", "type": "Practical", "topic": "CI/CD Pipelines",
         "text": "How do you implement Blue-Green Deployments versus Canary Deployments in production? What routing mechanism handles traffic switching?",
         "focus": "Zero-downtime cutover, instant rollback, traffic percentage splitting, and canary metric monitoring."},
        {"id": 12, "tier": "medium", "type": "Scenario-Based", "topic": "Kubernetes",
         "text": "A Kubernetes pod is stuck in a `CrashLoopBackOff` state. Walk me through your step-by-step diagnostic workflow using `kubectl describe`, `logs --previous`, and events.",
         "focus": "OOMKilled exits, failing readiness/liveness probes, missing configuration secrets, and container exit codes."},
        {"id": 13, "tier": "medium", "type": "Technical", "topic": "Infrastructure as Code",
         "text": "How does Terraform State management work? Explain why remote state storage with S3 and state locking with DynamoDB is mandatory for team collaboration.",
         "focus": "State locking to prevent concurrent apply collisions, secret exposure risks in state files, and `terraform plan`."},
        {"id": 14, "tier": "medium", "type": "Practical", "topic": "Monitoring & Logging",
         "text": "Explain the Three Pillars of Observability: Metrics, Logs, and Distributed Tracing. How do Prometheus, Grafana, and Jaeger work together?",
         "focus": "Time-series scraping, PromQL alert rules, centralized log aggregation, and trace context propagation."},
        {"id": 15, "tier": "hard", "type": "Architecture", "topic": "CI/CD Pipelines",
         "text": "How would you design a secure GitOps CI/CD delivery platform using ArgoCD or Flux that continuously syncs Kubernetes clusters across dev, staging, and production from a Git repository?",
         "focus": "Pull-based GitOps vs push pipelines, drift detection, automated PR reconciliation, and multi-tenant RBAC."},
        {"id": 16, "tier": "hard", "type": "Scenario-Based", "topic": "Kubernetes",
         "text": "A sudden 20x traffic spike threatens to crash your Kubernetes cluster. Detail your autoscaling architecture across Horizontal Pod Autoscaler (HPA), KEDA, and Cluster Autoscaler/Karpenter.",
         "focus": "Custom metric scaling, pod disruption budgets, resource request/limit definitions, and node provisioning latency."},
        {"id": 17, "tier": "hard", "type": "Technical", "topic": "Kubernetes",
         "text": "Explain Kubernetes Network Policies, Ingress Controllers, and Service Meshes (Istio / Linkerd). How does a Service Mesh enforce mutual TLS (mTLS) zero-trust communication?",
         "focus": "Sidecar proxy injection (Envoy), traffic management, circuit breaking, and network egress rules."},
        {"id": 18, "tier": "hard", "type": "Practical", "topic": "Docker & Containers",
         "text": "How do you enforce DevSecOps in your container pipeline: vulnerability scanning with Trivy, enforcing non-root users, signing images with Cosign, and managing secrets with HashiCorp Vault?",
         "focus": "Supply chain security, admissions controllers (OPA Gatekeeper/Kyverno), and ephemeral secret injection."},
        {"id": 19, "tier": "hard", "type": "Scenario-Based", "topic": "Linux Administration",
         "text": "A developer accidentally committed a production cloud infrastructure private key to a public GitHub repository. What is your emergency 30-minute containment and remediation protocol?",
         "focus": "Immediate key revocation, audit log review (CloudTrail), rotating dependent infrastructure, and repo commit scrubbing."},
        {"id": 20, "tier": "hard", "type": "Architecture", "topic": "Infrastructure as Code",
         "text": "How do you design a Disaster Recovery architecture capable of meeting a Recovery Point Objective (RPO) of <5 minutes and a Recovery Time Objective (RTO) of <15 minutes across multiple cloud regions?",
         "focus": "Multi-region Terraform automation, cross-region asynchronous data replication, and DNS failover (Route 53)."}
    ],

    "cloud engineer": [
        {"id": 1, "tier": "easy", "type": "Conceptual", "topic": "AWS / Azure / GCP",
         "text": "Explain the difference between IaaS (Infrastructure as a Service), PaaS (Platform as a Service), and SaaS (Software as a Service) with cloud service examples.",
         "focus": "Shared responsibility model, infrastructure management overhead, and cloud abstraction layers."},
        {"id": 2, "tier": "easy", "type": "Technical", "topic": "VPC & Networking",
         "text": "What is the difference between a Cloud Region and an Availability Zone (AZ)? Why should mission-critical production workloads span at least three AZs?",
         "focus": "Fault domains, physical datacenter isolation, and high availability design."},
        {"id": 3, "tier": "easy", "type": "Conceptual", "topic": "Cloud Security & IAM",
         "text": "What is AWS IAM (Identity and Access Management)? Explain IAM Users, IAM Groups, IAM Roles, and the Principle of Least Privilege.",
         "focus": "Authentication vs authorization, short-lived STS credentials, and permission boundaries."},
        {"id": 4, "tier": "easy", "type": "Technical", "topic": "AWS / Azure / GCP",
         "text": "Compare AWS S3 (Object Storage), EBS (Block Storage), and EFS (File Storage): what are the access patterns and performance characteristics of each?",
         "focus": "Block vs object vs network file systems, IOPS vs throughput, and persistence lifetimes."},
        {"id": 5, "tier": "easy", "type": "Practical", "topic": "VPC & Networking",
         "text": "What is an Elastic IP address versus a public IP address in cloud instances? What happens to standard public IPs when an instance is stopped and started?",
         "focus": "Static IP mapping, DNS persistence, and dynamic address pools."},
        {"id": 6, "tier": "easy", "type": "Conceptual", "topic": "Serverless Computing",
         "text": "What is Serverless Computing (AWS Lambda / Google Cloud Functions)? What causes a 'cold start' and how does provisioned concurrency mitigate it?",
         "focus": "Event-driven execution, container initialization, runtime environment spin-up, and cost models."},
        {"id": 7, "tier": "easy", "type": "Technical", "topic": "High Availability",
         "text": "How do CloudWatch / Azure Monitor alarms work? How do you configure an alarm to trigger an SNS notification when CPU utilization exceeds 85% for 5 minutes?",
         "focus": "Metric aggregation intervals, evaluation periods, anomaly thresholds, and SNS alerting."},
        {"id": 8, "tier": "medium", "type": "Technical", "topic": "VPC & Networking",
         "text": "Walk through architecting a secure Virtual Private Cloud (VPC) from scratch: detail CIDR blocks, Public Subnets, Private Subnets, Internet Gateways, and NAT Gateways.",
         "focus": "Subnet routing tables, private internet egress via NAT, and CIDR subnet allocation."},
        {"id": 9, "tier": "medium", "type": "Scenario-Based", "topic": "VPC & Networking",
         "text": "How do you securely allow an EC2 instance in an isolated private subnet to upload data to S3 without traversing the public internet? Explain VPC Gateway Endpoints.",
         "focus": "VPC Endpoints (Gateway vs Interface/PrivateLink), route table policies, and S3 bucket policies."},
        {"id": 10, "tier": "medium", "type": "Technical", "topic": "High Availability",
         "text": "Compare Application Load Balancers (ALB) with Network Load Balancers (NLB). In what high-throughput, low-latency TCP scenarios is NLB mandatory?",
         "focus": "Layer 7 path-based routing vs Layer 4 ultra-low latency, TLS termination, and static IPs."},
        {"id": 11, "tier": "medium", "type": "Practical", "topic": "High Availability",
         "text": "How does an Auto Scaling Group (ASG) manage target tracking policies to scale compute capacity dynamically based on average CPU utilization or request count per target?",
         "focus": "Scale-out and scale-in cooldowns, launch templates, and termination policies."},
        {"id": 12, "tier": "medium", "type": "Scenario-Based", "topic": "Cost Optimization",
         "text": "A company's cloud bill increased by 40% in one month. What FinOps strategies and AWS cost tools (Cost Explorer, Compute Optimizer, Trusted Advisor) do you use to audit and optimize spend?",
         "focus": "Reserved Instances, Savings Plans, Spot instances for batch processing, unattached EBS volume cleanup, and S3 lifecycle rules."},
        {"id": 13, "tier": "medium", "type": "Technical", "topic": "Cost Optimization",
         "text": "Explain the differences between S3 Standard, S3 Intelligent-Tiering, S3 Glacier, and Glacier Deep Archive. How do S3 Lifecycle Policies automate cost reduction?",
         "focus": "Access frequency, retrieval costs, minimum storage durations, and archive transition rules."},
        {"id": 14, "tier": "medium", "type": "Practical", "topic": "Cloud Security & IAM",
         "text": "What is AWS KMS (Key Management Service)? What is the difference between AWS-managed keys, Customer Managed Keys (CMK), and Server-Side Encryption (SSE-S3 vs SSE-KMS)?",
         "focus": "Envelope encryption, key rotation policies, KMS request quotas, and compliance auditing."},
        {"id": 15, "tier": "hard", "type": "Architecture", "topic": "High Availability",
         "text": "Design an active-active multi-region cloud architecture for a global SaaS application using Route 53 latency-based routing, Aurora Global Database, and S3 Cross-Region Replication.",
         "focus": "Multi-region failover, asynchronous replication lag, split-brain avoidance, and regional health checks."},
        {"id": 16, "tier": "hard", "type": "Scenario-Based", "topic": "AWS / Azure / GCP",
         "text": "You are tasked with migrating an on-premise 10TB relational database to AWS RDS PostgreSQL with under 15 minutes of cutover downtime. Detail your migration strategy using AWS DMS and SCT.",
         "focus": "Initial bulk load, Change Data Capture (CDC) continuous sync, schema conversion, and final DNS cutover."},
        {"id": 17, "tier": "hard", "type": "Technical", "topic": "VPC & Networking",
         "text": "Compare VPC Peering with AWS Transit Gateway when interconnecting 60 VPCs across multiple accounts in an AWS Organization. Why does Transit Gateway simplify hub-and-spoke topologies?",
         "focus": "Mesh complexity, transitive routing limitations of peering, centralized inspection VPCs, and route propagation."},
        {"id": 18, "tier": "hard", "type": "Practical", "topic": "Cloud Security & IAM",
         "text": "How do you enforce a defense-in-depth Zero Trust cloud architecture incorporating Service Control Policies (SCPs), IAM Permissions Boundaries, Security Groups, and Network ACLs?",
         "focus": "Stateful Security Groups vs stateless NACLs, organizational guardrails, and IAM policy evaluation logic."},
        {"id": 19, "tier": "hard", "type": "Scenario-Based", "topic": "Serverless Computing",
         "text": "A serverless application with Lambda and RDS PostgreSQL fails during traffic surges due to database connection exhaustion. How do you resolve this using RDS Proxy and Lambda concurrency limits?",
         "focus": "Connection pooling for serverless, connection reuse, transaction pinning, and reserved vs provisioned concurrency."},
        {"id": 20, "tier": "hard", "type": "Architecture", "topic": "Cost Optimization",
         "text": "How do you evaluate Multi-Cloud architecture (e.g. AWS + GCP) versus Single-Cloud specialization in terms of latency, inter-cloud egress networking costs, and operational complexity?",
         "focus": "Egress bandwidth pricing, common denominator IaC challenges, Kubernetes portability, and genuine disaster recovery ROI."}
    ],

    "mobile app developer": [
        {"id": 1, "tier": "easy", "type": "Conceptual", "topic": "Flutter / React Native",
         "text": "Compare Native mobile development (Kotlin/Swift) with Cross-Platform frameworks (Flutter/React Native): what are the primary performance and maintenance trade-offs?",
         "focus": "Direct hardware access, compilation to native bytecode, bridge communication, and UI rendering engines."},
        {"id": 2, "tier": "easy", "type": "Technical", "topic": "Android (Kotlin) / iOS (Swift)",
         "text": "Explain the Android Activity Lifecycle (`onCreate`, `onStart`, `onResume`, `onPause`, `onStop`, `onDestroy`). In which callback should you release heavy resources?",
         "focus": "Lifecycle states, backgrounding, configuration changes, and memory management."},
        {"id": 3, "tier": "easy", "type": "Conceptual", "topic": "Android (Kotlin) / iOS (Swift)",
         "text": "Explain the iOS UIViewController Lifecycle (`viewDidLoad`, `viewWillAppear`, `viewDidAppear`, `viewWillDisappear`, `viewDidDisappear`). Where do you initialize network calls?",
         "focus": "View hierarchy loading, layout pass timing, and view lifecycle transitions."},
        {"id": 4, "tier": "easy", "type": "Technical", "topic": "Flutter / React Native",
         "text": "How does Flutter render UI using the Widget Tree? What is the core difference between a `StatelessWidget` and a `StatefulWidget`?",
         "focus": "Immutability of widgets, State objects, element tree reconciliation, and Skia/Impeller engine rendering."},
        {"id": 5, "tier": "easy", "type": "Practical", "topic": "API Integration",
         "text": "How do you perform asynchronous network calls in mobile apps without blocking the Main UI Thread? Explain Coroutines in Kotlin or async/await in Dart.",
         "focus": "Dispatchers (Main vs IO), event loop, UI responsiveness, and avoiding Application Not Responding (ANR) errors."},
        {"id": 6, "tier": "easy", "type": "Conceptual", "topic": "Mobile Architecture (MVVM/BLoC)",
         "text": "What is the difference between DP (Density-independent Pixels) and SP (Scale-independent Pixels) on Android, and why must text always use SP?",
         "focus": "Screen density scaling, accessibility font size preferences, and responsive mobile layouts."},
        {"id": 7, "tier": "easy", "type": "Technical", "topic": "App Store Guidelines",
         "text": "What are Mobile Runtime Permissions? Why must dangerous permissions (Camera, Location, Microphone) be requested dynamically at runtime rather than manifest-only?",
         "focus": "User privacy controls, permission denial handling, and App Store review requirements."},
        {"id": 8, "tier": "medium", "type": "Technical", "topic": "Mobile Architecture (MVVM/BLoC)",
         "text": "What causes UI jank and dropped frames below 60fps in mobile apps? How do you identify memory leaks using Android Profiler or Xcode Instruments?",
         "focus": "Garbage collection pauses, excessive view rebuilds, static context references, and memory allocation tracking."},
        {"id": 9, "tier": "medium", "type": "Scenario-Based", "topic": "Offline Storage",
         "text": "Design an Offline-First mobile architecture: how do you cache API data locally in Room (SQLite) or CoreData and synchronize bi-directionally when connectivity returns?",
         "focus": "Single source of truth pattern, local database sync flags, timestamp conflict resolution, and background workers."},
        {"id": 10, "tier": "medium", "type": "Technical", "topic": "Mobile Architecture (MVVM/BLoC)",
         "text": "Compare MVVM (Model-View-ViewModel) with BLoC (Business Logic Component) and MVI: how do these patterns achieve clean separation between UI and business logic?",
         "focus": "Data streams, unidirectional data flow, ViewModel lifecycle survival across rotation, and testability."},
        {"id": 11, "tier": "medium", "type": "Practical", "topic": "API Integration",
         "text": "How do you implement Push Notifications using Firebase Cloud Messaging (FCM) or APNs? Detail how you handle notifications in foreground, background, and killed states.",
         "focus": "Notification payloads (data vs notification), background message handlers, deep link routing, and token registration."},
        {"id": 12, "tier": "medium", "type": "Scenario-Based", "topic": "Offline Storage",
         "text": "How do you securely store user authentication tokens, encryption keys, and sensitive credentials on mobile devices (Android Keystore / iOS Keychain)?",
         "focus": "Hardware-backed security, biometric authentication integration, and avoiding unencrypted SharedPreferences."},
        {"id": 13, "tier": "medium", "type": "Technical", "topic": "App Store Guidelines",
         "text": "What is Deep Linking versus Universal Links / App Links? How do you configure a mobile app to open directly to a specific product detail screen from an external URL?",
         "focus": "Intent filters, Apple App Site Association (AASA), assetlinks.json, and deep link router parsing."},
        {"id": 14, "tier": "medium", "type": "Practical", "topic": "API Integration",
         "text": "How do you optimize mobile battery consumption and cellular data usage for an app that tracks user GPS location in the background?",
         "focus": "Fused Location Provider, geofencing, significant motion API, batching updates, and background execution limits."},
        {"id": 15, "tier": "hard", "type": "Architecture", "topic": "Offline Storage",
         "text": "How would you architect a high-performance offline audio streaming mobile app (like Spotify) with local track caching, background playback, and lock screen media controls?",
         "focus": "MediaSession API, audio service foreground workers, encrypted disk caching, and audio focus handling."},
        {"id": 16, "tier": "hard", "type": "Scenario-Based", "topic": "App Store Guidelines",
         "text": "A new production app release crashes on launch for 12% of users running Android 14. Walk through your remote crash triage (Crashlytics) and emergency rollback strategy.",
         "focus": "Crash stack trace analysis, feature flag kill-switches, staged rollouts, and hotfix release procedures."},
        {"id": 17, "tier": "hard", "type": "Technical", "topic": "Flutter / React Native",
         "text": "Explain how React Native's New Architecture (Fabric Renderer and TurboModules via JSI) replaces the legacy asynchronous JSON Bridge for direct C++ host object calls.",
         "focus": "JavaScript Interface (JSI), synchronous communication, shared memory, and layout engine performance."},
        {"id": 18, "tier": "hard", "type": "Security", "topic": "App Store Guidelines",
         "text": "What security measures do you implement in a mobile banking app to prevent reverse engineering, APK decompilation, rooted/jailbroken devices, and SSL pinning bypass?",
         "focus": "R8/ProGuard obfuscation, SafetyNet/Play Integrity API, certificate pinning with Network Security Config, and runtime integrity checks."},
        {"id": 19, "tier": "hard", "type": "Scenario-Based", "topic": "App Store Guidelines",
         "text": "The Apple App Store rejects your app submission citing Guideline 3.1.1 (In-App Purchases) or Guideline 5.1.1 (Data Privacy). How do you audit, resolve, and successfully appeal?",
         "focus": "Digital goods payment policy, App Tracking Transparency (ATT), privacy manifests, and clear resolution communications."},
        {"id": 20, "tier": "hard", "type": "Architecture", "topic": "Mobile Architecture (MVVM/BLoC)",
         "text": "How do you design a mobile CI/CD pipeline using Fastlane and GitHub Actions to automatically run unit tests, increment build versions, code-sign certificates, and deploy to TestFlight?",
         "focus": "Automated signing (Match), provisioning profile management, beta distribution, and release gating."}
    ],

    "qa engineer": [
        {"id": 1, "tier": "easy", "type": "Conceptual", "topic": "Manual Testing",
         "text": "What is the difference between Quality Assurance (QA), Quality Control (QC), and Software Testing in the software development lifecycle?",
         "focus": "Process-oriented prevention vs product-oriented defect detection."},
        {"id": 2, "tier": "easy", "type": "Technical", "topic": "Manual Testing",
         "text": "Explain the difference between Functional Testing and Non-Functional Testing. Give three examples of non-functional tests.",
         "focus": "Feature requirements vs Performance, Security, Usability, and Accessibility testing."},
        {"id": 3, "tier": "easy", "type": "Conceptual", "topic": "Manual Testing",
         "text": "What is the difference between Smoke Testing and Sanity Testing? At what stages of the build lifecycle are they executed?",
         "focus": "Build acceptance stability checks vs focused verification of bug fixes."},
        {"id": 4, "tier": "easy", "type": "Technical", "topic": "Manual Testing",
         "text": "Compare Black Box Testing, White Box Testing, and Grey Box Testing. What techniques belong to Black Box testing?",
         "focus": "Internal code visibility, structural vs behavioral testing methodologies."},
        {"id": 5, "tier": "easy", "type": "Practical", "topic": "Test Case Design",
         "text": "Explain Boundary Value Analysis (BVA) and Equivalence Class Partitioning (ECP). Create test boundary values for an input field accepting ages between 18 and 65.",
         "focus": "Valid and invalid partitions, minimum, maximum, and adjacent edge values."},
        {"id": 6, "tier": "easy", "type": "Conceptual", "topic": "Bug Lifecycle & JIRA",
         "text": "What are the stages of the Defect Life Cycle (New, Open, Assigned, Fixed, Retest, Verified, Closed, Reopened)?",
         "focus": "Bug lifecycle state transitions and developer-tester handoff protocols."},
        {"id": 7, "tier": "easy", "type": "Technical", "topic": "Bug Lifecycle & JIRA",
         "text": "Explain the difference between Defect Severity and Defect Priority. Provide a real-world example of a High Severity but Low Priority defect.",
         "focus": "Technical impact on system stability vs business urgency for immediate fix."},
        {"id": 8, "tier": "medium", "type": "Technical", "topic": "Automation (Selenium / Cypress)",
         "text": "What is the Page Object Model (POM) design pattern in test automation, and why does it make test suites more maintainable and resilient to UI changes?",
         "focus": "Encapsulating page elements and user actions, code reusability, and reducing test maintenance overhead."},
        {"id": 9, "tier": "medium", "type": "Scenario-Based", "topic": "Automation (Selenium / Cypress)",
         "text": "How do you construct resilient element locators in Selenium, Playwright, or Cypress when DOM IDs are dynamically generated at runtime?",
         "focus": "Custom data attributes (`data-testid`), relative XPath, text-based selectors, and avoiding fragile absolute paths."},
        {"id": 10, "tier": "medium", "type": "Practical", "topic": "API Testing (Postman)",
         "text": "How do you automate REST API testing using Postman or RestAssured? What assertions do you write to validate status codes, response times, headers, and JSON schemas?",
         "focus": "JSON schema validation, status checks, environment variable chaining, and automated test scripts."},
        {"id": 11, "tier": "medium", "type": "Technical", "topic": "Manual Testing",
         "text": "What is Regression Testing? How do you select and prioritize test cases for an automated regression suite when full test execution takes 10 hours?",
         "focus": "Risk-based testing, critical path coverage, test case scoring, and smoke suite segregation."},
        {"id": 12, "tier": "medium", "type": "Scenario-Based", "topic": "Automation (Selenium / Cypress)",
         "text": "An automated UI test fails intermittently (flaky test) 15% of the time in the CI pipeline but passes locally. How do you investigate and eliminate flakiness?",
         "focus": "Explicit dynamic waits vs hard sleeps, asynchronous network idle, race conditions, and test isolation."},
        {"id": 13, "tier": "medium", "type": "Practical", "topic": "Manual Testing",
         "text": "Explain the Testing Pyramid (Unit, Integration, End-to-End). Why is an inverted 'Ice Cream Cone' testing pattern dangerous for engineering velocity?",
         "focus": "Execution speed, test maintenance costs, defect localization, and balanced pyramid ratios."},
        {"id": 14, "tier": "medium", "type": "Technical", "topic": "Performance Testing",
         "text": "Explain the differences between Load Testing, Stress Testing, Endurance (Soak) Testing, and Spike Testing using tools like Apache JMeter or k6.",
         "focus": "Virtual users, ramp-up schedules, breaking point identification, memory leak detection under prolonged load."},
        {"id": 15, "tier": "hard", "type": "Architecture", "topic": "Automation (Selenium / Cypress)",
         "text": "How would you design a robust enterprise test automation framework from scratch supporting parallel cross-browser execution, Docker grid containers, and Allure HTML reporting?",
         "focus": "Thread-safe driver factories, configuration management, parallel test runners, and CI integration."},
        {"id": 16, "tier": "hard", "type": "Scenario-Based", "topic": "Bug Lifecycle & JIRA",
         "text": "A critical payment defect slipped into production despite QA sign-off. Walk me through how you conduct a blameless Root Cause Analysis (RCA) and prevent recurrence.",
         "focus": "5 Whys analysis, identifying test gap escapes, improving test cases, and implementing automated regression guards."},
        {"id": 17, "tier": "hard", "type": "Technical", "topic": "Manual Testing",
         "text": "What is Shift-Left Testing, and how do QA engineers actively participate in Sprint Planning and 3 Amigos meetings to eliminate ambiguities before code is written?",
         "focus": "Early defect prevention, Behaviour-Driven Development (BDD/Gherkin), and acceptance criteria definition."},
        {"id": 18, "tier": "hard", "type": "Security", "topic": "Manual Testing",
         "text": "What foundational security testing checks (SQL injection payloads, XSS reflection, insecure direct object references - IDOR) should QA include in test suites?",
         "focus": "Security test cases, OWASP testing guide, role-based boundary testing, and Burp Suite basics."},
        {"id": 19, "tier": "hard", "type": "Scenario-Based", "topic": "Bug Lifecycle & JIRA",
         "text": "Developers and product owners want to deploy a major release with 2 open medium bugs to meet a critical marketing deadline. How do you articulate the risk and advise the team?",
         "focus": "Objective risk matrix, user journey impact, contingency workarounds, and informed go/no-go signoff."},
        {"id": 20, "tier": "hard", "type": "Architecture", "topic": "CI/CD Pipelines",
         "text": "How do you integrate automated testing into a continuous delivery pipeline (GitHub Actions/GitLab CI) so that deployments to staging and production are strictly gated by test success?",
         "focus": "Quality gates, test report parsing, non-blocking vs blocking test stages, and notification webhooks."}
    ],

    "ui/ux designer": [
        {"id": 1, "tier": "easy", "type": "Conceptual", "topic": "User Research & Personas",
         "text": "What is the difference between User Interface (UI) design and User Experience (UX) design? Can an app have great UI but terrible UX?",
         "focus": "Visual aesthetics and styling vs usability, information architecture, and user journeys."},
        {"id": 2, "tier": "easy", "type": "Technical", "topic": "User Research & Personas",
         "text": "What are the 5 phases of the Design Thinking methodology (Empathize, Define, Ideate, Prototype, Test)?",
         "focus": "Human-centered problem solving, non-linear iterative design cycle."},
        {"id": 3, "tier": "easy", "type": "Conceptual", "topic": "User Research & Personas",
         "text": "What is a User Persona, how is it constructed from empirical research, and how does it prevent designers from designing for themselves?",
         "focus": "User archetypes, behavioral patterns, pain points, motivations, and reducing subjective bias."},
        {"id": 4, "tier": "easy", "type": "Technical", "topic": "Visual Hierarchy & Accessibility",
         "text": "Explain Visual Hierarchy in digital interfaces: how do scale, typographic contrast, color accentuation, and whitespace direct user attention?",
         "focus": "Eye-tracking patterns (F-pattern, Z-pattern), focal points, and cognitive scanability."},
        {"id": 5, "tier": "easy", "type": "Practical", "topic": "Wireframing & Prototyping",
         "text": "What is the difference between a Low-Fidelity Wireframe and a High-Fidelity Prototype? At what design stage should user feedback be collected on each?",
         "focus": "Structural layout vs interactive visual polish, early concept validation."},
        {"id": 6, "tier": "easy", "type": "Conceptual", "topic": "Visual Hierarchy & Accessibility",
         "text": "Explain Gestalt Principles of visual perception (Proximity, Similarity, Continuity, Closure). How does the Law of Proximity influence form field group design?",
         "focus": "Visual grouping, chunking complex forms, and intuitive spatial associations."},
        {"id": 7, "tier": "easy", "type": "Technical", "topic": "Visual Hierarchy & Accessibility",
         "text": "What is WCAG 2.1 AA color contrast compliance, and what are the required contrast ratios for normal body text (4.5:1) versus large text (3:1)?",
         "focus": "Accessible color palettes, luminance calculation, and designing for color-blind users."},
        {"id": 8, "tier": "medium", "type": "Technical", "topic": "Figma / Design Systems",
         "text": "How do you build a scalable Design System in Figma using Auto-Layout, Components, Variants, Component Properties, and Design Tokens?",
         "focus": "Component architecture, responsive nesting, token naming conventions (color, typography, spacing)."},
        {"id": 9, "tier": "medium", "type": "Scenario-Based", "topic": "Usability Testing",
         "text": "An e-commerce mobile app suffers a 58% drop-off rate on step 2 of its checkout funnel. How would you diagnose the UX bottlenecks and test a redesign?",
         "focus": "Funnel analytics, usability testing, form friction reduction, progress indicators, and guest checkout."},
        {"id": 10, "tier": "medium", "type": "Practical", "topic": "Information Architecture",
         "text": "What is Information Architecture (IA), and how do you use Open Card Sorting versus Closed Card Sorting to organize complex website navigation hierarchies?",
         "focus": "Taxonomy, mental models, navigation labeling, and tree testing verification."},
        {"id": 11, "tier": "medium", "type": "Technical", "topic": "Visual Hierarchy & Accessibility",
         "text": "What are Micro-Interactions in digital product design, and how do subtle feedback animations (button states, pull-to-refresh) reduce perceived user latency?",
         "focus": "Trigger, rule, feedback, loop/modes, and satisfying tactile responsiveness."},
        {"id": 12, "tier": "medium", "type": "Scenario-Based", "topic": "Usability Testing",
         "text": "How do you design and conduct a Moderated Usability Testing session? How do you formulate unbiased user task scenarios and avoid asking leading questions?",
         "focus": "Think-aloud protocol, non-directive questioning, task success measurement, and observational rigor."},
        {"id": 13, "tier": "medium", "type": "Practical", "topic": "Visual Hierarchy & Accessibility",
         "text": "Explain Responsive Design Breakpoints. How do you adapt a dense 4-column desktop financial data dashboard into an intuitive thumb-friendly mobile layout?",
         "focus": "Mobile-first approach, priority-based column hiding, collapsible cards, and horizontal swipe tables."},
        {"id": 14, "tier": "medium", "type": "Technical", "topic": "User Research & Personas",
         "text": "Compare Qualitative User Research (interviews, field observations) with Quantitative User Research (heatmaps, clickstream analytics, surveys). When should you combine both?",
         "focus": "Understanding 'why' behind behaviors vs 'what' happened at scale, mixed-methods research."},
        {"id": 15, "tier": "hard", "type": "Architecture", "topic": "Figma / Design Systems",
         "text": "How do you establish a smooth design-to-engineering handoff workflow between Figma and frontend developers to eliminate discrepancies in spacing, tokens, and animations?",
         "focus": "Token synchronization (Style Dictionary/JSON), developer mode annotations, responsive constraints, and design QA."},
        {"id": 16, "tier": "hard", "type": "Scenario-Based", "topic": "Usability Testing",
         "text": "You are redesigning an enterprise legacy software tool with thousands of daily power users who rely on muscle memory and vehemently resist changes. How do you navigate this transition?",
         "focus": "Gradual rollout, beta opt-in mode, power-user advisory councils, customizable toolbars, and in-app tutorials."},
        {"id": 17, "tier": "hard", "type": "Technical", "topic": "Usability Testing",
         "text": "Explain Heuristic Evaluation and walk through three of Jakob Nielsen's 10 Usability Heuristics with concrete examples of UI violations and how to fix them.",
         "focus": "Visibility of system status, match between system and real world, error prevention, and recognition over recall."},
        {"id": 18, "tier": "hard", "type": "Accessibility", "topic": "Visual Hierarchy & Accessibility",
         "text": "How do you design inclusive experiences for users with cognitive disabilities, visual impairments, and motor limitations beyond simple color contrast compliance?",
         "focus": "Screen reader focus order, target touch sizes (min 44x44px), reduced motion preferences, and clear error recovery."},
        {"id": 19, "tier": "hard", "type": "Scenario-Based", "topic": "User Research & Personas",
         "text": "A business executive insists on adding intrusive pop-up banners and autoplaying videos to boost short-term leads, which severely degrades user experience. How do you use data to push back?",
         "focus": "Exit rate data, brand trust erosion, bounce rate impact, presenting alternative non-intrusive sticky CTA patterns."},
        {"id": 20, "tier": "hard", "type": "Architecture", "topic": "Usability Testing",
         "text": "How do you measure UX ROI and track design effectiveness over time using standardized metrics like the System Usability Scale (SUS), Net Promoter Score (NPS), and Task Completion Time?",
         "focus": "Benchmarking baseline metrics, measuring redesign delta, and translating UX metrics into financial revenue retention."}
    ],

    "cybersecurity analyst": [
        {"id": 1, "tier": "easy", "type": "Conceptual", "topic": "Network Security",
         "text": "Explain the CIA Triad (Confidentiality, Integrity, Availability) in information security. Give a real-world cyber threat example targeting each pillar.",
         "focus": "Data encryption, hashing/tamper detection, and DDoS mitigation."},
        {"id": 2, "tier": "easy", "type": "Technical", "topic": "Cryptography",
         "text": "What is the difference between Symmetric Encryption (e.g. AES-256) and Asymmetric Encryption (e.g. RSA)? Where is each used in the TLS/SSL handshake?",
         "focus": "Shared secret keys vs public/private key pairs, computational efficiency, and key exchange."},
        {"id": 3, "tier": "easy", "type": "Conceptual", "topic": "Incident Response",
         "text": "What is Phishing, Spear-Phishing, and Whaling? What technical controls (SPF, DKIM, DMARC) and human training reduce email compromise attacks?",
         "focus": "Email authentication DNS records, social engineering defense, and security awareness."},
        {"id": 4, "tier": "easy", "type": "Technical", "topic": "Network Security",
         "text": "What is a Firewall? Contrast Packet-Filtering Firewalls, Stateful Inspection Firewalls, and Web Application Firewalls (WAF).",
         "focus": "Layer 3/4 packet inspection, connection tracking tables, and Layer 7 HTTP payload inspection."},
        {"id": 5, "tier": "easy", "type": "Practical", "topic": "Network Security",
         "text": "Explain the TCP 3-Way Handshake (SYN, SYN-ACK, ACK). How does a SYN Flood attack exploit this protocol, and how do SYN Cookies defend against it?",
         "focus": "TCP half-open connection table exhaustion, state allocation, and cryptographic cookie validation."},
        {"id": 6, "tier": "easy", "type": "Conceptual", "topic": "Security Compliance & SIEM",
         "text": "What is Multi-Factor Authentication (MFA)? Why is SMS-based verification considered vulnerable compared to TOTP authenticator apps or FIDO2 hardware keys?",
         "focus": "SIM swapping attacks, SS7 interception, and phishing-resistant hardware tokens."},
        {"id": 7, "tier": "easy", "type": "Technical", "topic": "Vulnerability Assessment",
         "text": "What is the difference between a Vulnerability, a Threat, and a Risk in cybersecurity risk assessment? How is Risk calculated (Threat x Vulnerability x Impact)?",
         "focus": "Risk formula, weakness in system vs threat actor capability, and business impact analysis."},
        {"id": 8, "tier": "medium", "type": "Technical", "topic": "OWASP Top 10",
         "text": "Explain the OWASP Top 10: detail how SQL Injection (SQLi) and Cross-Site Scripting (XSS - Stored, Reflected, DOM) operate, and how to defend against them.",
         "focus": "Payload injection, parameterized queries, input sanitization, and output encoding."},
        {"id": 9, "tier": "medium", "type": "Scenario-Based", "topic": "Incident Response",
         "text": "An alert indicates a ransomware infection spreading on an internal workstation. Walk me through the first 30 minutes of your Incident Response protocol (NIST phases).",
         "focus": "Isolation/quarantine, network disconnection, memory capture, preserving logs, and containment."},
        {"id": 10, "tier": "medium", "type": "Technical", "topic": "Security Compliance & SIEM",
         "text": "What is a SIEM (Security Information and Event Management) platform? How do you write correlation rules to detect a Credential Stuffing brute-force attack?",
         "focus": "Log ingestion, log parsing, threshold rules (e.g. 50 failed logins across different accounts from single IP), and alerting."},
        {"id": 11, "tier": "medium", "type": "Practical", "topic": "Cryptography",
         "text": "Explain how Public Key Infrastructure (PKI) and SSL/TLS certificates validate server identity and establish encrypted sessions. What is a Certificate Revocation List (CRL) vs OCSP?",
         "focus": "Root CAs, certificate chain of trust, digital signatures, and revocation verification."},
        {"id": 12, "tier": "medium", "type": "Scenario-Based", "topic": "Vulnerability Assessment",
         "text": "How do you conduct an authorized vulnerability port scan using Nmap? Explain the difference between a TCP SYN Scan (`-sS`) and a Full Connect Scan (`-sT`).",
         "focus": "Stealth scanning, raw sockets, service version detection (`-sV`), and port state interpretation (Open, Closed, Filtered)."},
        {"id": 13, "tier": "medium", "type": "Technical", "topic": "OWASP Top 10",
         "text": "What is Cross-Site Request Forgery (CSRF)? How do Anti-CSRF tokens and the `SameSite` cookie attribute (Strict, Lax, None) neutralize CSRF attacks?",
         "focus": "Ambient credential misuse, state-changing requests, and cookie transmission policies."},
        {"id": 14, "tier": "medium", "type": "Practical", "topic": "Network Security",
         "text": "Compare an Intrusion Detection System (IDS) with an Intrusion Prevention System (IPS). Contrast Signature-Based detection with Anomaly-Based heuristic detection.",
         "focus": "Inline packet dropping vs passive tap monitoring, false positives, and zero-day detection limits."},
        {"id": 15, "tier": "hard", "type": "Architecture", "topic": "Network Security",
         "text": "How do you architect and enforce a Zero Trust Architecture (ZTA) across enterprise identity, endpoints, microsegmented networks, and cloud workloads?",
         "focus": "Never trust, always verify, continuous authorization, software-defined perimeters, and least privilege access."},
        {"id": 16, "tier": "hard", "type": "Scenario-Based", "topic": "Incident Response",
         "text": "During threat hunting, you find an unauthorized outbound HTTPS connection beaconing to an external IP every 15 minutes. How do you analyze the Command & Control (C2) traffic and eradicate the malware?",
         "focus": "DNS logs, proxy traffic analysis, process inspection, memory forensics, and sinkholing C2 domains."},
        {"id": 17, "tier": "hard", "type": "Technical", "topic": "Security Compliance & SIEM",
         "text": "Explain the MITRE ATT&CK Framework. How do you map adversary Tactics, Techniques, and Procedures (TTPs) to identify gaps in enterprise defensive coverage?",
         "focus": "Initial access, execution, persistence, privilege escalation, defense evasion, and threat emulation."},
        {"id": 18, "tier": "hard", "type": "Practical", "topic": "Incident Response",
         "text": "How do you conduct digital forensics on a compromised server while strictly preserving the Chain of Custody and volatile RAM evidence for potential legal proceedings?",
         "focus": "Order of volatility, RAM dump using LiME/FTK Imager, bitstream forensic disk imaging (dd/dc3dd), and cryptographic hashing (SHA-256)."},
        {"id": 19, "tier": "hard", "type": "Scenario-Based", "topic": "Vulnerability Assessment",
         "text": "A critical Zero-Day Remote Code Execution vulnerability is disclosed affecting your production web server with no patch available. Detail your immediate virtual patching strategy.",
         "focus": "WAF custom regex rules, disabling vulnerable features, network isolation, and threat hunting for exploitation IOCs."},
        {"id": 20, "tier": "hard", "type": "Architecture", "topic": "Security Compliance & SIEM",
         "text": "How do you align enterprise security operations with industry compliance frameworks like NIST CSF, ISO/IEC 27001, and SOC 2 Type II?",
         "focus": "Identify, Protect, Detect, Respond, Recover; control audits, policy documentation, and continuous monitoring."}
    ],

    "machine learning engineer": [
        {"id": 1, "tier": "easy", "type": "Conceptual", "topic": "Model Training & Optimization",
         "text": "What is the difference between a Data Scientist focused on model prototyping in notebooks and an ML Engineer operationalizing models in production pipelines?",
         "focus": "Model research vs scalable serving, latency, throughput, monitoring, and MLOps."},
        {"id": 2, "tier": "easy", "type": "Technical", "topic": "PyTorch / TensorFlow",
         "text": "What is a Tensor in PyTorch or TensorFlow, and how does the Automatic Differentiation (Autograd) engine compute gradients via the computational graph?",
         "focus": "Tensors, backpropagation, dynamic vs static compute graphs, and `.backward()` execution."},
        {"id": 3, "tier": "easy", "type": "Conceptual", "topic": "MLOps & Model Deployment",
         "text": "Compare Batch Inference with Real-time (Online) Inference: what are the differences in latency constraints, hardware provisioning, and architectural complexity?",
         "focus": "High-throughput offline batching vs sub-100ms real-time REST/gRPC endpoints."},
        {"id": 4, "tier": "easy", "type": "Technical", "topic": "Model Training & Optimization",
         "text": "What is Transfer Learning and Fine-Tuning? Why is fine-tuning a pre-trained foundation model preferred over training deep architectures from scratch?",
         "focus": "Feature extraction, freezing base weights, domain adaptation, and compute savings."},
        {"id": 5, "tier": "easy", "type": "Practical", "topic": "Data Pipelines",
         "text": "Why is Feature Scaling (Normalization vs Standardization) mandatory for gradient-based models like Neural Networks, and what happens if features have divergent scales?",
         "focus": "Gradient descent oscillation, loss surface elongation, and vanishing/exploding gradients."},
        {"id": 6, "tier": "easy", "type": "Conceptual", "topic": "Model Training & Optimization",
         "text": "Define Epoch, Batch Size, and Iteration in machine learning. How does increasing the batch size affect GPU memory utilization and generalization performance?",
         "focus": "Training steps, gradient noise, generalization gap in large batches, and learning rate scaling."},
        {"id": 7, "tier": "easy", "type": "Technical", "topic": "PyTorch / TensorFlow",
         "text": "Explain why Non-Linear Activation Functions (ReLU, GELU, Sigmoid) are essential in neural networks, and what causes the 'Dying ReLU' problem.",
         "focus": "Multi-layer representation capacity, zero gradient in negative region, and Leaky ReLU alternatives."},
        {"id": 8, "tier": "medium", "type": "Technical", "topic": "MLOps & Model Deployment",
         "text": "How do you serve a trained PyTorch model with sub-30ms latency using Triton Inference Server, TorchScript, or ONNX Runtime?",
         "focus": "Dynamic batching, graph compilation, concurrent model execution, and GPU memory optimization."},
        {"id": 9, "tier": "medium", "type": "Scenario-Based", "topic": "Model Training & Optimization",
         "text": "A deep vision model is 1.2GB and takes 400ms per inference, exceeding mobile edge constraints. Detail how you apply Post-Training Quantization (INT8), Pruning, and Knowledge Distillation.",
         "focus": "Quantization-aware training, FP32 to INT8 weight precision, sparsity, and teacher-student distillation."},
        {"id": 10, "tier": "medium", "type": "Technical", "topic": "Feature Stores",
         "text": "What is a Feature Store (e.g. Feast)? How does it prevent Training-Serving Skew by ensuring consistent point-in-time correct features across training and inference?",
         "focus": "Online low-latency key-value store (Redis) vs offline warehouse (BigQuery), feature versioning, and time-travel joins."},
        {"id": 11, "tier": "medium", "type": "Practical", "topic": "Model Training & Optimization",
         "text": "How do you implement Distributed Data Parallel (DDP) training across multiple GPUs in PyTorch? How does DDP synchronize gradients using AllReduce?",
         "focus": "Process groups, ring-allreduce, gradient bucketing, and avoiding single-process GIL bottlenecks."},
        {"id": 12, "tier": "medium", "type": "Scenario-Based", "topic": "Model Drift & Monitoring",
         "text": "How do you monitor machine learning models in production for Data Drift (covariate shift) and Concept Drift? What statistical tests (KS-test, Population Stability Index) do you automate?",
         "focus": "Feature distribution shifts, ground truth delay, Prometheus integration, and automated retraining pipelines."},
        {"id": 13, "tier": "medium", "type": "Technical", "topic": "PyTorch / TensorFlow",
         "text": "Compare optimization algorithms: Stochastic Gradient Descent with Momentum vs AdamW. Why has AdamW become the standard for training Transformer architectures?",
         "focus": "Adaptive learning rates, second moment estimation, and decoupled weight decay regularization."},
        {"id": 14, "tier": "medium", "type": "Practical", "topic": "MLOps & Model Deployment",
         "text": "How do you build a reproducible ML pipeline using tools like MLflow, DVC (Data Version Control), and Kubeflow Pipelines for complete model lineage tracking?",
         "focus": "Artifact versioning, experiment tracking, pipeline DAGs, and Docker containerized steps."},
        {"id": 15, "tier": "hard", "type": "Architecture", "topic": "MLOps & Model Deployment",
         "text": "Design an enterprise production Retrieval-Augmented Generation (RAG) system: detail vector indexing (HNSW), hybrid search (Dense + BM25), semantic chunking, and sub-100ms latency optimization.",
         "focus": "Vector database (Qdrant/Pinecone), embedding model caching, re-ranking models (Cross-Encoder), and prompt compression."},
        {"id": 16, "tier": "hard", "type": "Scenario-Based", "topic": "Model Drift & Monitoring",
         "text": "A deployed recommendation model causes a 10% drop in user engagement despite achieving a 4% higher offline ROC-AUC score. How do you investigate this offline-online metric divergence?",
         "focus": "Feedback loops, data leakage, latency impacts, user novelty bias, and A/B test routing verification."},
        {"id": 17, "tier": "hard", "type": "Technical", "topic": "PyTorch / TensorFlow",
         "text": "Explain FlashAttention and how it reduces the memory complexity of Transformer self-attention from O(N^2) to O(N) by tiling computation across GPU SRAM.",
         "focus": "GPU memory hierarchy (HBM vs SRAM), kernel fusion, online softmax, and I/O-aware algorithms."},
        {"id": 18, "tier": "hard", "type": "Practical", "topic": "Data Pipelines",
         "text": "How do you profile and eliminate PyTorch DataLoader I/O bottlenecks that starve high-end GPUs of data, using memory pinning, prefetching, and WebDataset shards?",
         "focus": "`pin_memory=True`, `num_workers` tuning, shared memory limits (`/dev/shm`), and binary shard streaming."},
        {"id": 19, "tier": "hard", "type": "Scenario-Based", "topic": "Model Training & Optimization",
         "text": "Detail Parameter-Efficient Fine-Tuning (PEFT) methods: explain Low-Rank Adaptation (LoRA) and QLoRA. How do low-rank decomposition matrices update 70B LLMs on consumer GPUs?",
         "focus": "Rank decomposition ($W_0 + B \\times A$), 4-bit NormalFloat (NF4), double quantization, and memory savings."},
        {"id": 20, "tier": "hard", "type": "Architecture", "topic": "MLOps & Model Deployment",
         "text": "How do you implement a Continuous Training (CT) and Shadow Deployment architecture where a candidate model receives real-time production traffic alongside the champion model for verification?",
         "focus": "Dark traffic mirroring, automated shadow metric comparison, latency benchmarking, and promotion canary gates."}
    ],

    "database developer": [
        {"id": 1, "tier": "easy", "type": "Conceptual", "topic": "Advanced SQL & Indexing",
         "text": "What is the difference between a Database Management System (DBMS) and a Relational Database Management System (RDBMS)?",
         "focus": "Relational model, primary-foreign key integrity, and relational algebra."},
        {"id": 2, "tier": "easy", "type": "Technical", "topic": "Advanced SQL & Indexing",
         "text": "What is the difference between DDL (Data Definition Language) and DML (Data Manipulation Language)? Give two SQL commands for each.",
         "focus": "Schema modification (`CREATE`, `ALTER`) vs data manipulation (`SELECT`, `INSERT`, `UPDATE`)."},
        {"id": 3, "tier": "easy", "type": "Conceptual", "topic": "Database Schema Design",
         "text": "What is a Primary Key versus a Unique Key? Can a relational table have multiple Unique Keys, and can a Unique Key accept NULL values?",
         "focus": "Unique constraints, entity integrity, and NULL handling in relational databases."},
        {"id": 4, "tier": "easy", "type": "Technical", "topic": "Advanced SQL & Indexing",
         "text": "Explain the difference between a Clustered Index and a Non-Clustered (Secondary) Index in relational databases like PostgreSQL or MySQL.",
         "focus": "Physical row ordering on disk vs pointer lookups to primary key/row ID."},
        {"id": 5, "tier": "easy", "type": "Practical", "topic": "Advanced SQL & Indexing",
         "text": "Compare `DELETE`, `TRUNCATE`, and `DROP` in SQL: which can be rolled back inside a transaction, which resets identity seeds, and which operates fastest?",
         "focus": "Row-by-row logging vs page deallocation, DDL vs DML, and transaction rollback mechanics."},
        {"id": 6, "tier": "easy", "type": "Conceptual", "topic": "Stored Procedures & Triggers",
         "text": "What is a Database View, and what is the key difference between a Standard View and a Materialized View in terms of storage and query performance?",
         "focus": "Virtual query abstraction vs physical cached table storage and refresh strategies."},
        {"id": 7, "tier": "easy", "type": "Technical", "topic": "Database Schema Design",
         "text": "What are Database Integrity Constraints (CHECK, FOREIGN KEY, NOT NULL, DEFAULT), and why should business validation be enforced at the schema level?",
         "focus": "Data consistency, preventing orphaned records, and database-level enforcement."},
        {"id": 8, "tier": "medium", "type": "Technical", "topic": "Query Optimization & EXPLAIN",
         "text": "How do you read a query execution plan using `EXPLAIN ANALYZE`? What is the difference between a Sequential Scan (Seq Scan) and an Index Scan?",
         "focus": "Query planner cost estimates, actual execution time, index lookups, and buffer hits."},
        {"id": 9, "tier": "medium", "type": "Scenario-Based", "topic": "Query Optimization & EXPLAIN",
         "text": "A critical reporting query joining 4 tables takes 45 seconds to execute on 15 million rows. Walk through your systematic query optimization strategy.",
         "focus": "Analyzing EXPLAIN plans, missing composite indexes, removing functions on indexed columns, and rewriting correlated subqueries."},
        {"id": 10, "tier": "medium", "type": "Technical", "topic": "Database Schema Design",
         "text": "Explain Database Normalization from 1NF to BCNF (Boyce-Codd Normal Form). What specific anomalies (insert, update, delete) does 3NF eliminate?",
         "focus": "Functional dependencies, transitive dependencies, and data redundancy elimination."},
        {"id": 11, "tier": "medium", "type": "Practical", "topic": "Advanced SQL & Indexing",
         "text": "What is a Composite (Multi-Column) Index? Explain the Leftmost Prefix Rule and why an index on `(A, B, C)` cannot accelerate a query filtering only on `B` and `C`.",
         "focus": "B-Tree lexicographical ordering, index skipping, and column order optimization."},
        {"id": 12, "tier": "medium", "type": "Scenario-Based", "topic": "Transactions & ACID",
         "text": "How does a Database Deadlock occur during concurrent transactions? How does the database engine detect deadlocks, and how should application code handle deadlock exceptions?",
         "focus": "Lock wait graphs, cycle detection, automatic victim rollback, and consistent lock acquisition ordering."},
        {"id": 13, "tier": "medium", "type": "Technical", "topic": "Stored Procedures & Triggers",
         "text": "What is the difference between a Stored Procedure, a User-Defined Function (UDF), and a Trigger? What are the architectural pros and cons of stored procedures?",
         "focus": "Precompiled execution plans, transaction management inside procedures, and maintainability trade-offs."},
        {"id": 14, "tier": "medium", "type": "Practical", "topic": "Transactions & ACID",
         "text": "Explain Transaction Isolation Levels (Read Uncommitted, Read Committed, Repeatable Read, Serializable). What is Multi-Version Concurrency Control (MVCC)?",
         "focus": "Snapshot isolation, dirty reads, non-repeatable reads, phantom reads, and MVCC row versioning."},
        {"id": 15, "tier": "hard", "type": "Architecture", "topic": "Data Warehousing",
         "text": "Design a high-throughput OLTP database architecture for an e-commerce platform processing 50,000 orders/minute using read-replicas, PgBouncer pooling, and write sharding.",
         "focus": "Write-master with read replicas, replication lag handling, connection pooler sizing, and shard key selection."},
        {"id": 16, "tier": "hard", "type": "Scenario-Based", "topic": "Database Schema Design",
         "text": "Explain Table Partitioning (Range, List, Hash) in PostgreSQL. How does Partition Pruning accelerate analytical queries on a 500-million row audit table?",
         "focus": "Declarative partitioning, constraint exclusion, dropping old partitions instantly, and partition maintenance."},
        {"id": 17, "tier": "hard", "type": "Technical", "topic": "Transactions & ACID",
         "text": "How does Write-Ahead Logging (WAL) ensure durability and crash recovery (ARIES algorithm) in relational database engines?",
         "focus": "Append-only log buffers, fsync flush guarantees, checkpointing, and redo/undo recovery phases."},
        {"id": 18, "tier": "hard", "type": "Practical", "topic": "Transactions & ACID",
         "text": "Compare Optimistic Concurrency Control (version columns) with Pessimistic Locking (`SELECT ... FOR UPDATE`). When is each ideal in high-contention booking systems?",
         "focus": "Lock contention overhead, lock wait timeouts, retry logic, and preventing double-booking race conditions."},
        {"id": 19, "tier": "hard", "type": "Scenario-Based", "topic": "Database Schema Design",
         "text": "You must perform a zero-downtime schema migration on a 400GB table (adding a non-null column with a default value and a new index). How do you execute this without table locks?",
         "focus": "PostgreSQL `CREATE INDEX CONCURRENTLY`, adding column without rewrite (Postgres 11+), batch backfilling, and lock timeouts."},
        {"id": 20, "tier": "hard", "type": "Architecture", "topic": "Data Warehousing",
         "text": "How do you evaluate traditional relational databases (PostgreSQL) versus Distributed NewSQL (CockroachDB/Yugabyte) versus columnar analytical data warehouses (Snowflake/ClickHouse)?",
         "focus": "OLTP vs OLAP workloads, Raft distributed consensus, columnar compression, and vectorized query execution."}
    ]
}

# ==========================================================================
# AI Configuration & Persistence
# ==========================================================================

def load_env_file():
    env_file = os.path.join(DIRECTORY, ".env")
    if os.path.exists(env_file):
        try:
            with open(env_file, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        k = k.strip()
                        v = v.strip().strip('"').strip("'")
                        if k:
                            os.environ[k] = v
        except Exception:
            pass

def get_configured_ai_key():
    load_env_file()
    for env_k in ["GEMINI_API_KEY", "GOOGLE_API_KEY", "OPENAI_API_KEY", "AI_API_KEY"]:
        val = os.environ.get(env_k)
        if val and len(val.strip()) > 5:
            val = val.strip()
            provider = "openai" if val.startswith("sk-") else "gemini"
            return val, provider

    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                key = (data.get("api_key") or "").strip()
                provider = data.get("provider", "gemini")
                if key and len(key) > 5:
                    if key.startswith("sk-"):
                        provider = "openai"
                    elif key.startswith("AIza"):
                        provider = "gemini"
                    return key, provider
        except Exception:
            pass

    return None, None



def verify_gemini_key(api_key):
    try:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{gemini_service.PRIMARY_GEMINI_MODEL}:generateContent?key={api_key}"
        data = json.dumps({"contents": [{"parts": [{"text": "Hello"}]}]}).encode("utf-8")
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=8) as res:
            if res.status == 200:
                return True, "Key verified successfully with Google Gemini!"
            return False, f"Unexpected response status: {res.status}"
    except urllib.error.HTTPError as e:
        err_msg = ""
        try:
            body = json.loads(e.read().decode("utf-8"))
            err_msg = body.get("error", {}).get("message", "")
        except Exception:
            err_msg = str(e)
        return False, f"Google Gemini rejected key: {err_msg or e.reason}"
    except Exception as ex:
        return False, f"Network error connecting to Google: {str(ex)}"

def verify_openai_key(api_key):
    try:
        url = "https://api.openai.com/v1/models"
        req = urllib.request.Request(url, headers={"Authorization": f"Bearer {api_key}"})
        with urllib.request.urlopen(req, timeout=6) as res:
            if res.status == 200:
                return True, "Key verified successfully with OpenAI!"
            return False, f"Unexpected response status: {res.status}"
    except urllib.error.HTTPError as e:
        err_msg = ""
        try:
            body = json.loads(e.read().decode("utf-8"))
            err_msg = body.get("error", {}).get("message", "")
        except Exception:
            err_msg = str(e)
        return False, f"OpenAI rejected key: {err_msg or e.reason}"
    except Exception as ex:
        return False, f"Network error connecting to OpenAI: {str(ex)}"

def save_ai_key(api_key, provider="gemini"):
    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump({"api_key": api_key.strip(), "provider": provider}, f, indent=2)
        return True
    except Exception as e:
        print(f"[Save AI Key Error]: {e}", file=sys.stderr)
        return False

# ==========================================================================
# Question Fetcher / Synthesizer
# ==========================================================================

def get_curated_role_bank(role_name):
    norm = (role_name or "").lower().strip()
    for k, bank in CURATED_ROLE_BANKS.items():
        if k == norm or k in norm or norm in k:
            return bank

    clean = (role_name or "Technical Specialist").title()
    topics = get_role_topics(role_name)
    custom_bank = []
    
    custom_templates = [
        ("What core architectural paradigm governs {role} development, and how does it optimize resource allocation?", "Architecture"),
        ("Walk through the primary debugging and profiling tools you rely on when troubleshooting {role} production issues.", "Debugging"),
        ("How do you design data schemas and API contracts to support high-throughput operations in {role} systems?", "Data Architecture"),
        ("Explain how memory management and concurrency models operate within modern {role} technology stacks.", "Concurrency"),
        ("What testing methodologies (unit, mock integration, end-to-end) ensure zero-regression releases in {role} projects?", "Quality Assurance"),
        ("How do you evaluate performance bottlenecks and measure latency versus throughput trade-offs in {role} deliverables?", "Performance"),
        ("Describe a critical failure mode or edge case unique to {role} engineering, and how defensive programming prevents it.", "Resilience"),
        ("How do you enforce security best practices (least privilege, sanitization, secret management) in {role} pipelines?", "Security"),
        ("Explain the trade-offs between monolithic and decoupled modular design patterns in {role} platforms.", "Design Patterns"),
        ("How do you handle schema versioning, backward compatibility, and migrations in {role} production systems?", "Schema Evolution"),
        ("Suppose a downstream dependency in your {role} system begins timing out intermittently. What circuit breaker pattern do you apply?", "Resilience"),
        ("What telemetry, logging standards, and metrics do you track to maintain observability in {role} operations?", "Observability"),
        ("How do you manage state persistence and local vs remote caching to reduce database overhead in {role} workflows?", "Caching"),
        ("How do you resolve architectural disagreements with senior teammates when two competing {role} solutions exist?", "Collaboration"),
        ("Design an end-to-end scalable pipeline capable of handling a 10x sudden traffic surge in {role} deliverables.", "Scalability"),
        ("Walk me through a step-by-step diagnostic workflow during a P1 production incident in your {role} infrastructure.", "Incident Response"),
        ("How do you guarantee distributed data consistency and prevent race conditions across distributed {role} workers?", "Distributed Systems"),
        ("What disaster recovery, automated backup, and failover architectures protect mission-critical {role} databases?", "High Availability"),
        ("Discuss a high-stakes engineering trade-off you navigated between rapid feature delivery and long-term tech debt in {role}.", "Engineering Strategy"),
        ("What insightful technical questions would you ask about our technical stack, engineering velocity, and roadmap for {role}?", "Culture & Vision")
    ]

    for idx, (tmpl, focus) in enumerate(custom_templates):
        tier = "easy" if idx < 7 else "medium" if idx < 14 else "hard"
        topic = topics[idx % len(topics)] if topics else "Core Engineering"
        q_text = tmpl.replace("{role}", clean)
        custom_bank.append({
            "id": idx + 1,
            "tier": tier,
            "type": "Technical",
            "topic": topic,
            "text": q_text,
            "question": q_text,
            "focus": f"Demonstrate deep practical proficiency and structural reasoning in {focus}."
        })

    return custom_bank

# ==========================================================================
# Dynamic AI Question Generator Service
# ==========================================================================

def generate_role_questions_ai(role, count=10, difficulty="medium", answer_mode="text", adaptive=False):
    clean_role = (role or "Software Developer").strip()
    diff = (difficulty or "medium").lower()
    detected_topics = get_role_topics(clean_role)

    api_key, provider = get_configured_ai_key()

    # 1. LIVE AI GENERATION VIA GOOGLE GEMINI API
    if api_key and provider == "gemini":
        models_to_try = ["gemini-1.5-flash", "gemini-2.0-flash", "gemini-1.5-pro"]
        for model_name in models_to_try:
            try:
                print(f"[Live AI] Generating {count} {diff} questions for {clean_role} via Google Gemini ({model_name})...")
                prompt = f"""You are a Principal Technical Interviewer conducting a {diff.upper()} mock interview for the role of '{clean_role}'.
Generate exactly {count} realistic, challenging, high-yield technical interview questions tailored specifically to this role.
Do NOT use generic question templates. Ask authentic technical questions covering: {', '.join(detected_topics[:6])}.

Requirements based on difficulty '{diff}':
- If Easy: Ask core conceptual fundamentals, language/framework mechanisms, and data structure basics.
- If Medium: Ask practical implementation scenarios, debugging dilemmas, and algorithmic trade-offs.
- If Hard: Ask distributed architecture, high-concurrency scaling, and production incident recovery.

Output ONLY valid JSON with this exact structure:
{{
  "role": "{clean_role}",
  "difficulty": "{diff}",
  "questions": [
    {{
      "id": 1,
      "text": "Specific technical question?",
      "topic": "Topic Name from {', '.join(detected_topics[:6])}",
      "type": "Technical / Conceptual / Scenario",
      "focus": "Key technical depth and reasoning the interviewer is evaluating"
    }}
  ]
}}"""
                gemini_url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
                gemini_payload = {
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {
                        "temperature": 0.4,
                        "responseMimeType": "application/json"
                    }
                }
                req = urllib.request.Request(
                    gemini_url,
                    data=json.dumps(gemini_payload).encode("utf-8"),
                    headers={"Content-Type": "application/json"}
                )
                with urllib.request.urlopen(req, timeout=12) as response:
                    res_body = json.loads(response.read().decode("utf-8"))
                    text_content = res_body["candidates"][0]["content"]["parts"][0]["text"]
                    cleaned_json = text_content.strip()
                    if cleaned_json.startswith("```"):
                        cleaned_json = re.sub(r"^```(?:json)?\s*", "", cleaned_json)
                        cleaned_json = re.sub(r"\s*```$", "", cleaned_json)
                    parsed = json.loads(cleaned_json)
                    if "questions" in parsed and len(parsed["questions"]) > 0:
                        out_qs = []
                        for i, q in enumerate(parsed["questions"][:count]):
                            q_text = q.get("text") or q.get("question")
                            out_qs.append({
                                "id": i + 1,
                                "tier": diff,
                                "type": q.get("type", "Technical"),
                                "topic": q.get("topic") or (detected_topics[i % len(detected_topics)] if detected_topics else "Domain"),
                                "text": q_text,
                                "question": q_text,
                                "focus": q.get("focus", f"Demonstrate depth in {clean_role}")
                            })
                        return {
                            "role": clean_role,
                            "difficulty": diff,
                            "topics": detected_topics[:6],
                            "source": f"gemini_{model_name}",
                            "questions": out_qs
                        }
            except Exception as e:
                print(f"[Gemini API Call ({model_name}) Error]: {e}", file=sys.stderr)

    # 2. LIVE AI GENERATION VIA OPENAI API
    if api_key and provider == "openai":
        try:
            print(f"[Live AI] Generating {count} {diff} questions for {clean_role} via OpenAI...")
            prompt = f"""You are a Principal Technical Interviewer designing a {diff.upper()} interview for '{clean_role}'.
Generate exactly {count} distinct technical questions specifically for this role covering: {', '.join(detected_topics[:6])}.
Return ONLY valid JSON matching:
{{"questions": [{{"id": 1, "text": "Question", "topic": "Topic", "type": "Technical", "focus": "Evaluation goal"}}]}}"""
            req_data = json.dumps({
                "model": "gpt-4o-mini",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.4,
                "response_format": {"type": "json_object"}
            }).encode("utf-8")
            req = urllib.request.Request(
                "https://api.openai.com/v1/chat/completions",
                data=req_data,
                headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"}
            )
            with urllib.request.urlopen(req, timeout=12) as response:
                res_body = json.loads(response.read().decode("utf-8"))
                cleaned_json = res_body["choices"][0]["message"]["content"].strip()
                if cleaned_json.startswith("```"):
                    cleaned_json = re.sub(r"^```(?:json)?\s*", "", cleaned_json)
                    cleaned_json = re.sub(r"\s*```$", "", cleaned_json)
                parsed = json.loads(cleaned_json)
                if "questions" in parsed and len(parsed["questions"]) > 0:
                    out_qs = []
                    for i, q in enumerate(parsed["questions"][:count]):
                        q_text = q.get("text") or q.get("question")
                        out_qs.append({
                            "id": i + 1,
                            "tier": diff,
                            "type": q.get("type", "Technical"),
                            "topic": q.get("topic") or (detected_topics[i % len(detected_topics)] if detected_topics else "Domain"),
                            "text": q_text,
                            "question": q_text,
                            "focus": q.get("focus", f"Demonstrate depth in {clean_role}")
                        })
                    return {
                        "role": clean_role,
                        "difficulty": diff,
                        "topics": detected_topics[:6],
                        "source": "openai_ai",
                        "questions": out_qs
                    }
        except Exception as e:
            print(f"[OpenAI API Call Error]: {e}", file=sys.stderr)


    # 3. HIGH-YIELD CURATED ROLE QUESTION ENGINE (Authentic, Non-Template 20-Question Banks)
    full_bank = get_curated_role_bank(clean_role)

    easy_qs = [q for q in full_bank if q.get("tier") == "easy"]
    med_qs = [q for q in full_bank if q.get("tier") == "medium"]
    hard_qs = [q for q in full_bank if q.get("tier") == "hard"]

    selected = []
    if diff == "easy":
        selected = easy_qs + med_qs + hard_qs
    elif diff == "hard":
        selected = hard_qs + med_qs + easy_qs
    else:  # medium
        selected = med_qs + easy_qs + hard_qs

    result_qs = []
    for i in range(min(count, len(selected))):
        item = dict(selected[i])
        item["id"] = i + 1
        q_text = item.get("text") or item.get("question")
        item["text"] = q_text
        item["question"] = q_text
        result_qs.append(item)

    return {
        "role": clean_role,
        "difficulty": diff,
        "topics": detected_topics[:6],
        "source": "curated_role_bank",
        "questions": result_qs
    }

# ==========================================================================
# REAL AI-POWERED MOCK INTERVIEW ANSWER EVALUATION SYSTEM
# ==========================================================================

CORE_VOCAB = {
    # Pronouns & Greetings
    "i", "me", "my", "myself", "we", "our", "you", "your", "he", "she", "it", "they", "them",
    "hi", "hello", "hey", "good", "morning", "afternoon", "evening", "am", "is", "are", "was", "were",
    "be", "been", "being", "have", "has", "had", "do", "does", "did", "can", "could", "will", "would",
    "shall", "should", "may", "might", "must",
    # Prepositions & Connectors
    "in", "on", "at", "to", "for", "with", "from", "by", "about", "into", "through", "after", "before",
    "and", "but", "or", "so", "because", "as", "if", "when", "while", "where", "how", "that", "which",
    "who", "what", "why", "then", "also", "furthermore", "moreover", "however", "therefore",
    # Academic & Career
    "student", "college", "university", "school", "year", "second", "third", "final", "graduate",
    "degree", "bachelor", "master", "engineering", "technology", "it", "computer", "science", "information",
    "interested", "learning", "worked", "working", "work", "project", "projects", "academic",
    "skills", "skill", "career", "goal", "goals", "improve", "improving", "passionate", "experience",
    "developer", "software", "development", "engineer", "engineering", "field", "team", "teamwork",
    "strengths", "strength", "weakness", "weaknesses", "hire", "contribute", "comfortable",
    "role", "position", "company", "organization", "problem", "solving", "challenge", "challenges",
    "solution", "application", "app", "system", "platform", "user", "users", "interface",
    # Tech Terms
    "java", "python", "javascript", "c", "cpp", "react", "node", "sql", "database", "api",
    "html", "css", "code", "coding", "program", "programming", "algorithms", "data", "structures",
    "polymorphism", "inheritance", "encapsulation", "abstraction", "oop", "overloading", "overriding",
    "interface", "class", "object", "method", "function", "variable", "array", "list", "tree", "graph",
    "backend", "frontend", "fullstack", "cloud", "aws", "docker", "git", "github", "testing",
    "models", "model", "voice", "video", "text", "allows", "allowing", "designed", "building",
    "means", "multiple", "implementations", "examples", "example", "instance", "one", "two",
    # Personal & general
    "like", "love", "play", "playing", "watch", "watching", "cricket", "football", "movies", "music",
    "name", "yes", "no", "sure", "definitely", "absolutely", "person", "people", "help", "learn", "build"
}

def is_likely_gibberish(word):
    w = word.lower().strip(",.!?\"'();:")
    if not w:
        return False
    if w in CORE_VOCAB or w.isdigit():
        return False
    if word[0].isupper() and len(w) >= 2:
        if any(v in w for v in "aeiouy") and not re.search(r"[bcdfghjklmnpqrstvwxz]{4,}", w):
            return False
    if len(w) in [2, 3, 4] and w.upper() in ["AWS", "CSS", "HTML", "SQL", "API", "REST", "OOP", "DOM", "JWT", "DB", "JS", "UI", "UX", "SDK", "CLI"]:
        return False
    if re.search(r"(.)\1{2,}", w):
        return True
    if not any(v in w for v in "aeiouy"):
        return True
    if re.search(r"(shdf|sdfg|asdf|zxcv|qwer|jkl|qwerty|ghjk|tyui|xcvb|hjkl|dfgh|fghj|cvbn)", w):
        return True
    if re.search(r"[bcdfghjklmnpqrstvwxz]{4,}", w):
        return True
    return False

def detect_question_intent(question_text):
    q = (question_text or "").lower()
    if any(k in q for k in ["your name", "who are you", "what is your name", "full name"]):
        return "name"
    if any(k in q for k in ["comfortable working in a team", "teamwork", "work in a team", "team player"]):
        return "teamwork"
    if any(k in q for k in ["tell me about yourself", "introduce yourself", "walk me through your resume", "brief introduction", "about yourself"]):
        return "introduction"
    if any(k in q for k in ["strengths", "strongest skill", "greatest strength"]):
        return "strengths"
    if any(k in q for k in ["weakness", "weaknesses", "area of improvement", "greatest weakness"]):
        return "weaknesses"
    if any(k in q for k in ["why should we hire you", "why this company", "why hire you", "what can you bring"]):
        return "why_hire"
    if any(k in q for k in ["explain your project", "describe your project", "tell me about your project", "academic project", "capstone"]):
        return "project"
    if any(k in q for k in ["polymorphism", "inheritance", "encapsulation", "abstraction", "oop"]):
        return "oop_concept"
    if any(k in q for k in ["difference between", "what is", "explain how", "how does", "describe the"]):
        return "technical_concept"
    return "general_interview"

def evaluate_semantic_answer(question, answer, role="Software Developer", topic="Core Engineering", diff="medium", mode="text", speech_signals=None):
    clean_q = (question or "").strip()
    clean_ans = (answer or "").strip()
    intent = detect_question_intent(clean_q)

    # 1. Empty Check
    if not clean_ans:
        return {
            "validity": {
                "status": "empty",
                "confidence": 1.0,
                "reason": "No answer was submitted. Please provide an answer to receive an evaluation."
            },
            "scores": {
                "relevance": 0, "completeness": 0, "clarity": 0,
                "communication": "N/A" if mode == "text" else 0,
                "structure": "N/A", "professionalism": "N/A", "overall": 0.0
            },
            "feedback": {
                "whatWentWell": [],
                "whatCanBeImproved": ["Please provide an answer to receive an evaluation."],
                "missingPoints": ["Complete answer addressing the question prompt"],
                "specificFeedback": "No answer was submitted. Please provide an answer to receive an evaluation.",
                "suggestedAnswer": "Provide a structured answer tailored to the question."
            },
            "analysis": {
                "questionIntent": intent,
                "answerSummary": "Empty response",
                "expectedAnswerElements": ["Direct answer", "Explanation", "Example"],
                "detectedAnswerElements": []
            },
            "relevance": 0, "completeness": 0, "clarity": 0,
            "communication": "N/A" if mode == "text" else 0,
            "structure": "N/A", "professionalism": "N/A", "overall_score": 0.0,
            "strengths": [], "improvements": ["Please provide an answer to receive an evaluation."],
            "missing_points": ["Complete answer addressing the question prompt"],
            "suggestion": "No answer was submitted. Please provide an answer to receive an evaluation.",
            "better_answer_structure": "Point -> Mechanism -> Example"
        }

    tokens = [w.strip(",.!?\"'();:") for w in clean_ans.split() if w.strip(",.!?\"'();:")]
    lower_ans = clean_ans.lower()
    lower_tokens = [w.lower() for w in tokens]
    word_count = len(tokens)

    # 2. Gibberish / Meaningless Detection
    is_name_question = (intent == "name")
    gibberish_tokens = [w for w in tokens if is_likely_gibberish(w)]
    
    if not is_name_question:
        if (len(tokens) <= 3 and len(gibberish_tokens) >= 1 and not any(w in CORE_VOCAB for w in lower_tokens)) or (len(gibberish_tokens) / max(1, len(tokens)) >= 0.5) or gemini_service.is_meaningless_or_gibberish(clean_ans, clean_q):
            return {
                "validity": {
                    "status": "meaningless",
                    "confidence": 0.98,
                    "reason": f"Input contains non-meaningful words or random keystrokes: '{clean_ans[:35]}'."
                },
                "scores": {
                    "relevance": 0.0, "completeness": 0.0, "clarity": 0.0,
                    "communication": "N/A" if mode == "text" else 0.0,
                    "structure": "N/A", "professionalism": "N/A", "overall": 0.0
                },
                "feedback": {
                    "whatWentWell": [],
                    "whatCanBeImproved": [
                        "Provide a coherent, meaningful answer answering the interview question.",
                        "Avoid submitting random keyboard strokes or placeholder text."
                    ],
                    "missingPoints": ["Meaningful spoken or typed words", "Relevant answer to question"],
                    "specificFeedback": f"The response '{clean_ans}' contains unintelligible or placeholder characters rather than a coherent answer and does not address the question.",
                    "suggestedAnswer": f"For '{clean_q}', structure your response with: Introduction -> Core details -> Practical example or impact."
                },
                "analysis": {
                    "questionIntent": intent,
                    "answerSummary": "Unintelligible / random keystroke input",
                    "expectedAnswerElements": ["Lexical English words", "Relevant domain concepts"],
                    "detectedAnswerElements": []
                },
                "relevance": 0, "completeness": 0, "clarity": 0,
                "communication": "N/A" if mode == "text" else 0,
                "structure": "N/A", "professionalism": "N/A", "overall_score": 0.0,
                "strengths": [],
                "improvements": ["Provide a coherent, meaningful answer answering the interview question.", "Avoid submitting random keyboard strokes or placeholder text."],
                "missing_points": ["Meaningful spoken or typed words", "Relevant answer to question"],
                "suggestion": f"The response '{clean_ans}' contains unintelligible or placeholder characters rather than a coherent answer and does not address the question.",
                "better_answer_structure": "Direct Definition -> Core Concept -> Real-world Example"
            }

    # 3. Intent-Specific Semantic Analysis
    scores = {"relevance": 7, "completeness": 6, "clarity": 7, "communication": 7, "structure": 7, "professionalism": 8, "overall": 7.0}
    validity_status = "valid"
    confidence = 0.92
    validity_reason = "Answer addresses the interview question."
    what_went_well = []
    what_can_improve = []
    missing_points = []
    specific_feedback = ""
    suggested_answer = ""
    expected_elements = []
    detected_elements = []

    # CASE A: NAME QUESTION ("What is your name?")
    if intent == "name":
        expected_elements = ["Candidate Name"]
        if any(w in lower_tokens for w in ["name", "is", "am", "i'm", "i"]) or (len(tokens) <= 3 and any(w[0].isupper() for w in tokens)):
            detected_elements = ["Name provided"]
            scores = {"relevance": 10, "completeness": 10, "clarity": 10, "communication": 9, "structure": 9, "professionalism": 9, "overall": 9.5}
            what_went_well = ["Clearly and directly stated your name without hesitation."]
            what_can_improve = ["You can optionally greet the interviewer warmly (e.g. 'Hello, my name is ...')."]
            specific_feedback = "Direct and accurate response to the identity prompt."
            suggested_answer = f"Hello! My name is {tokens[-1].title()}."
        else:
            scores = {"relevance": 2, "completeness": 2, "clarity": 5, "communication": 4, "structure": 4, "professionalism": 5, "overall": 2.5}
            validity_status = "irrelevant"
            what_can_improve = ["State your full name clearly."]
            specific_feedback = "The answer does not clearly state your name."

    # CASE B: TEAMWORK QUESTION ("Are you comfortable working in a team?")
    elif intent == "teamwork":
        expected_elements = ["Direct affirmation (Yes/No)", "Teamwork perspective / experience", "Example or collaboration mindset"]
        has_yes = any(w in lower_tokens for w in ["yes", "comfortable", "team", "teamwork", "collaborate", "collaborating", "definitely"])
        has_example = any(w in lower_tokens for w in ["project", "worked", "experience", "college", "group", "members", "communication"])
        
        if has_yes and has_example:
            detected_elements = ["Affirmation", "Collaboration perspective", "Example"]
            scores = {"relevance": 10, "completeness": 9, "clarity": 9, "communication": 9, "structure": 9, "professionalism": 9, "overall": 9.2}
            what_went_well = ["Confirmed comfort in team environments and backed it with practical collaboration context."]
            what_can_improve = ["Mention a specific instance where you resolved a team disagreement or achieved a deadline."]
            suggested_answer = "Yes, I am very comfortable working in a team. In my academic projects, I collaborated closely with team members, managed version control, and ensured clear communication to meet our milestones."
        elif has_yes:
            detected_elements = ["Affirmation"]
            scores = {"relevance": 9, "completeness": 7, "clarity": 9, "communication": 8, "structure": 7, "professionalism": 8, "overall": 8.0}
            what_went_well = ["Directly and affirmatively answered the question."]
            what_can_improve = ["Enhance your answer by briefly mentioning an academic team project or how you handle shared deadlines."]
            missing_points = ["Brief example of a team project or collaboration achievement"]
            suggested_answer = "Yes, I am very comfortable working in a team. I enjoy collaborating with others, sharing ideas, and working together toward a common goal."
        else:
            validity_status = "irrelevant"
            scores = {"relevance": 2, "completeness": 2, "clarity": 5, "communication": 4, "structure": 4, "professionalism": 5, "overall": 2.5}
            what_can_improve = ["Directly answer whether you are comfortable working in a team."]

    # CASE C: TELL ME ABOUT YOURSELF
    elif intent == "introduction":
        expected_elements = [
            "Introduction & Name",
            "Educational background & degree",
            "Core technical skills & programming languages",
            "Academic or personal projects",
            "Career goals / interests"
        ]
        
        has_intro = any(w in lower_tokens for w in ["hi", "hello", "am", "i'm", "name", "myself"])
        has_name = bool(re.search(r"(i am|i'm|my name is)\s+([a-zA-Z]+)", lower_ans))
        has_edu = any(w in lower_tokens for w in ["student", "college", "university", "year", "it", "engineering", "bachelor", "degree", "studying", "pursuing"])
        has_skills = any(w in lower_tokens for w in ["java", "python", "javascript", "c", "cpp", "react", "sql", "coding", "software", "development", "web", "learning", "skills"])
        has_projects = any(w in lower_tokens for w in ["project", "projects", "built", "worked", "application", "academic", "system"])
        has_goals = any(w in lower_tokens for w in ["career", "goal", "improve", "improving", "opportunity", "future", "looking", "forward", "grow"])

        has_only_hobbies = any(w in lower_tokens for w in ["cricket", "football", "movies", "songs", "dancing", "cooking"]) and not (has_edu or has_skills or has_projects)

        if has_only_hobbies:
            validity_status = "irrelevant"
            validity_reason = "Answer discusses personal hobbies rather than professional introduction."
            scores = {"relevance": 2, "completeness": 1, "clarity": 7, "communication": 5, "structure": 4, "professionalism": 4, "overall": 2.0}
            what_went_well = ["Communicated in conversational English."]
            what_can_improve = [
                "Focus on your academic background, technical skills, and career aspirations rather than recreational hobbies.",
                "Structure your introduction around: Education -> Technical Skills -> Project Highlights -> Career Goal."
            ]
            missing_points = ["Educational qualification & year of study", "Programming languages and technical tools", "Academic projects and practical experience", "Career interest in software development"]
            specific_feedback = "In a job interview, 'Tell me about yourself' is an invitation to summarize your professional and academic journey, not personal leisure activities."
            suggested_answer = "Hi, I am [Your Name], currently pursuing my [Degree] in [Branch] at [College/University]. I have a strong interest in software development, with hands-on skills in [Languages/Technologies]. I have built [Brief Project Description] and I am eager to apply and grow my skills in a professional engineering role."

        elif word_count <= 2 and has_intro:
            validity_status = "incomplete"
            validity_reason = "Greeting provided without professional introduction details."
            scores = {"relevance": 3, "completeness": 1, "clarity": 7, "communication": 4, "structure": 2, "professionalism": 5, "overall": 2.0}
            what_went_well = ["Polite greeting."]
            what_can_improve = ["Proceed beyond a greeting to introduce your education, technical interests, and projects."]
            missing_points = ["Name and identity", "Current educational status", "Technical skill set", "Projects and career focus"]
            specific_feedback = "A single greeting does not provide the interviewer with any information about your background."
            suggested_answer = "Hi, I am [Your Name], an IT student interested in software development and actively learning [Technologies]..."

        elif has_intro and (has_name or has_edu) and not (has_skills or has_projects or has_goals):
            is_minimal = not has_edu
            validity_status = "incomplete"
            validity_reason = "Meaningful start but substantially incomplete."
            rel = 6 if is_minimal else 7
            comp = 2 if is_minimal else 4
            overall_val = 3.0 if is_minimal else 4.5
            scores = {"relevance": rel, "completeness": comp, "clarity": 8, "communication": 6, "structure": 5, "professionalism": 7, "overall": overall_val}
            what_went_well = ["Politely introduced yourself."]
            if has_edu:
                what_went_well.append("Clearly stated your educational background.")
            what_can_improve = [
                "Mention the programming languages or frameworks you know (e.g. Java, Python, Web technologies).",
                "Highlight at least one project you have built or worked on.",
                "State your career ambition or what skills you want to develop."
            ]
            missing_points = ["Core technical skills (e.g. Java, Python, SQL)", "Academic or personal projects", "Career aspirations & current learning focus"]
            specific_feedback = "Good start! To make this answer interview-ready, expand beyond basic identification to showcase what you can build."
            suggested_answer = f"Hi, I am [Your Name], currently a [Year] IT student. I am passionate about software engineering, proficient in Java and Python, and have built academic projects in web development. I am excited to continue expanding my problem-solving skills."

        elif has_edu and has_skills:
            detected_elements = ["Identity & Education", "Technical skills & tools"]
            if has_projects: detected_elements.append("Project experience")
            if has_goals: detected_elements.append("Career goals")
            
            comp_score = 7 + (1 if has_projects else 0) + (1 if has_goals else 0)
            rel_score = 9
            overall_sc = round((rel_score * 0.3 + comp_score * 0.25 + 8 * 0.15 + 8 * 0.15 + 8 * 0.15), 1)
            scores = {
                "relevance": rel_score,
                "completeness": comp_score,
                "clarity": 9,
                "communication": 8,
                "structure": 8,
                "professionalism": 9,
                "overall": overall_sc
            }
            what_went_well = [
                "Clearly highlighted your academic status and technical focus.",
                "Directly referenced programming languages and practical project work.",
                "Articulated a clear forward-looking ambition to improve your engineering skills."
            ]
            what_can_improve = [
                "Give the specific title or functional purpose of one project (e.g. 'an automated scheduling app').",
                "Quantify or name the database or framework you utilized."
            ]
            if not has_projects:
                missing_points.append("A specific project title or technical challenge you tackled")
            specific_feedback = "Strong, well-structured introduction that establishes technical competency and proactive learning attitude."
            suggested_answer = clean_ans + " For instance, in my latest project, I implemented [Key Feature] using [Tool/Database]."

        else:
            scores = {"relevance": 5, "completeness": 3, "clarity": 6, "communication": 5, "structure": 5, "professionalism": 6, "overall": 4.5}
            what_can_improve = ["Follow the 4-part structure: Education -> Tech Stack -> Projects -> Career Goal."]

    # CASE D: OOP / TECHNICAL CONCEPTS (e.g. "What is polymorphism in Java?")
    elif "polymorphism" in clean_q.lower():
        expected_elements = [
            "Definition of polymorphism (many forms / one interface, multiple implementations)",
            "Compile-time (Method Overloading) vs Runtime (Method Overriding)",
            "Java-specific keywords or examples (`@Override`, dynamic method dispatch)"
        ]
        has_poly_def = any(k in lower_ans for k in ["many forms", "multiple implementations", "one interface", "different forms", "same method"])
        has_poly_types = any(k in lower_ans for k in ["overloading", "overriding", "compile-time", "runtime", "static", "dynamic"])
        has_cricket_or_unrelated = any(k in lower_ans for k in ["cricket", "movie", "football", "food", "cook"]) and not has_poly_def

        if has_cricket_or_unrelated:
            validity_status = "irrelevant"
            validity_reason = "Answer discusses an unrelated topic instead of polymorphism."
            scores = {"relevance": 0, "completeness": 0, "clarity": 6, "communication": 4, "structure": 2, "professionalism": 3, "overall": 0.8}
            what_can_improve = [
                "Directly define polymorphism and how it enables dynamic method dispatch in Java.",
                "Explain method overloading (compile-time) and method overriding (run-time) with examples."
            ]
            missing_points = ["Definition of polymorphism", "Method overloading vs overriding", "Java code example or dynamic dispatch"]
            specific_feedback = "The answer does not relate to object-oriented programming or polymorphism."
            suggested_answer = "Polymorphism in Java allows an object or method to take on multiple forms. It is divided into compile-time polymorphism (method overloading) and runtime polymorphism (method overriding, using inheritance and dynamic method dispatch)."
        elif has_poly_def and has_poly_types:
            scores = {"relevance": 9, "completeness": 9, "clarity": 9, "communication": 9, "structure": 9, "professionalism": 9, "overall": 9.0}
            what_went_well = [
                "Accurately defined polymorphism as multiple implementations of an interface.",
                "Correctly identified method overloading and overriding as primary Java mechanisms."
            ]
            what_can_improve = ["Briefly describe how JVM resolves runtime polymorphism using virtual method tables."]
            suggested_answer = clean_ans + " This provides loose coupling and extensible code architecture."
        elif has_poly_def or has_poly_types:
            scores = {"relevance": 7, "completeness": 5, "clarity": 8, "communication": 7, "structure": 6, "professionalism": 8, "overall": 6.5}
            what_went_well = ["Identified key concepts related to polymorphism."]
            what_can_improve = ["Ensure you cover both method overloading (compile-time) and method overriding (run-time)."]
            missing_points = ["Distinction between compile-time and runtime polymorphism in Java"]

    # CASE E: PROJECT EXPLANATION ("Explain your project.")
    elif intent == "project":
        expected_elements = [
            "Project name and high-level purpose",
            "Architecture and technology stack",
            "Candidate's individual role & responsibilities",
            "Key engineering challenges and solutions",
            "Measurable impact, outcomes, or learnings"
        ]
        has_purpose = any(k in lower_ans for k in ["project", "application", "app", "system", "allows", "platform", "built", "purpose", "helps"])
        has_tech = any(k in lower_ans for k in ["react", "node", "python", "java", "sql", "api", "ai", "model", "database", "backend", "frontend"])
        has_role = any(k in lower_ans for k in ["my role", "i built", "i designed", "i implemented", "responsible for", "developed"])
        has_challenges = any(k in lower_ans for k in ["challenge", "problem", "optimized", "latency", "scale", "debugging", "resolved"])

        if has_purpose and not (has_tech and has_role and has_challenges):
            scores = {"relevance": 8, "completeness": 5, "clarity": 8, "communication": 7, "structure": 6, "professionalism": 8, "overall": 6.2}
            what_went_well = [
                "Clearly defined the project concept and core user capabilities."
            ]
            what_can_improve = [
                "Specify the complete technology stack (database, frameworks, APIs).",
                "Explain your individual contributions and architecture decisions.",
                "Describe a notable technical bug or scaling hurdle you overcame."
            ]
            missing_points = [
                "Specific technologies & architecture used",
                "Your individual role and engineering contributions",
                "Key technical challenges solved during development",
                "Project outcomes, metrics, or future scope"
            ]
            specific_feedback = "Good high-level summary of the application. Interviewers want to hear about your hands-on code contributions and engineering problem-solving."
            suggested_answer = clean_ans + " Architecturally, I developed the backend using Python/Flask, integrated speech recognition APIs, and handled asynchronous data flow to ensure low-latency feedback."
        elif has_purpose and has_tech and has_role:
            scores = {"relevance": 9, "completeness": 8, "clarity": 9, "communication": 8, "structure": 8, "professionalism": 9, "overall": 8.5}
            what_went_well = [
                "Comprehensive walkthrough of project purpose, architecture, and personal role."
            ]
            what_can_improve = ["Highlight quantifiable metrics (e.g. response time, test coverage, users)."]

    # CASE F: DEADLOCK (Operating Systems)
    elif "deadlock" in clean_q.lower():
        expected_elements = ["Mutual Exclusion", "Hold and Wait", "No Preemption", "Circular Wait", "Resource Ordering"]
        coffman_hits = sum(1 for c in ["mutual exclusion", "hold and wait", "no preemption", "circular wait"] if c in lower_ans)
        has_ordering = any(w in lower_ans for w in ["resource ordering", "linear ordering", "order", "increasing order", "circular wait"])
        if coffman_hits >= 3 or (coffman_hits >= 2 and has_ordering):
            scores = {"relevance": 10, "completeness": 9, "clarity": 9, "communication": 9, "structure": 9, "professionalism": 9, "overall": 9.2}
            what_went_well = [
                "Accurately cited the Coffman conditions necessary for deadlock to occur.",
                "Correctly detailed how breaking circular wait via resource ordering prevents deadlocks."
            ]
            what_can_improve = ["Briefly mention dynamic detection algorithms like Banker's algorithm."]
            missing_points = []
            suggested_answer = "Deadlock requires four simultaneous Coffman conditions: Mutual Exclusion, Hold and Wait, No Preemption, and Circular Wait. It can be prevented by imposing a global linear ordering on resource acquisition, which makes Circular Wait mathematically impossible."
        elif coffman_hits >= 1 or has_ordering:
            scores = {"relevance": 7, "completeness": 6, "clarity": 8, "communication": 7, "structure": 7, "professionalism": 8, "overall": 7.0}
            what_went_well = ["Identified key deadlock concepts."]
            what_can_improve = ["Ensure you cover all 4 Coffman conditions and resource ordering."]
            missing_points = ["All four Coffman conditions", "Resource ordering strategy"]

    # CASE G: KTH LARGEST ELEMENT (Data Structures & Algorithms)
    elif "kth largest" in clean_q.lower() or ("k" in clean_q.lower() and "largest" in clean_q.lower()):
        expected_elements = ["Min-Heap of size K", "Stream comparison with root", "O(N log K) time", "O(K) auxiliary space"]
        has_heap = any(w in lower_ans for w in ["heap", "min-heap", "min heap", "priority queue"])
        if has_heap:
            scores = {"relevance": 10, "completeness": 9, "clarity": 9, "communication": 9, "structure": 9, "professionalism": 9, "overall": 9.2}
            what_went_well = [
                "Optimal Min-Heap of size K approach identified for streaming elements.",
                "Correctly explained stream comparison and root retrieval."
            ]
            what_can_improve = ["Optionally contrast with QuickSelect average O(N) partitioning algorithm."]
            missing_points = []
            suggested_answer = "Maintain a Min-Heap of size K. For each element in the array, compare it with the min-heap root. If larger, replace the root. After processing all elements, the root contains the Kth largest element in O(N log K) time and O(K) space."
        else:
            scores = {"relevance": 6, "completeness": 5, "clarity": 7, "communication": 6, "structure": 6, "professionalism": 7, "overall": 6.0}
            what_can_improve = ["Use a Min-Heap of size K to achieve optimal O(N log K) time complexity."]
            missing_points = ["Min-Heap of size K", "O(N log K) time complexity"]

    # GENERAL TECHNICAL OR BEHAVIORAL FALLBACK
    else:
        words = len(tokens)
        topic_match = any(t.lower() in lower_ans for t in topic.lower().split() if len(t) > 3)
        q_words = [w for w in re.findall(r"\w+", clean_q.lower()) if len(w) > 3 and w not in ["what", "explain", "describe", "difference", "between", "your"]]
        q_overlap = sum(1 for qw in q_words if qw in lower_ans)

        if q_overlap == 0 and not topic_match and words < 10:
            validity_status = "irrelevant"
            scores = {"relevance": 1, "completeness": 1, "clarity": 5, "communication": 4, "structure": 3, "professionalism": 4, "overall": 1.5}
            what_can_improve = [f"Address the question regarding '{clean_q}' with direct technical principles."]
            missing_points = [f"Direct answer to: {clean_q}"]
        else:
            rel = min(10, max(4, 5 + q_overlap * 2))
            comp = min(10, max(3, int(words / 12) + (2 if q_overlap >= 2 else 0)))
            scores = {
                "relevance": rel,
                "completeness": comp,
                "clarity": 8,
                "communication": 7,
                "structure": 7,
                "professionalism": 8,
                "overall": round((rel * 0.35 + comp * 0.25 + 8 * 0.15 + 7 * 0.15 + 7 * 0.1), 1)
            }
            what_went_well = ["Addressed the core subject of the question."]
            what_can_improve = ["Provide an explicit code or architecture example to reinforce your point."]
            missing_points = ["Practical implementation or code example", "Edge cases or trade-offs"]

    # 4. Secondary Sanity Check / Enforcement Layer (Rule 23)
    if validity_status == "meaningless":
        scores["overall"] = min(scores["overall"], 1.0)
        scores["relevance"] = min(scores["relevance"], 1)
        scores["clarity"] = min(scores["clarity"], 1)
        scores["completeness"] = min(scores["completeness"], 1)
        scores["communication"] = min(scores["communication"], 1)
        scores["structure"] = min(scores["structure"], 1)
        scores["professionalism"] = min(scores["professionalism"], 2)
        what_went_well = []
    elif validity_status == "irrelevant":
        scores["overall"] = min(scores["overall"], 2.0)
        scores["relevance"] = min(scores["relevance"], 2)
        scores["completeness"] = min(scores["completeness"], 2)
    elif scores["relevance"] <= 1:
        scores["overall"] = min(scores["overall"], 2.0)
    elif scores["relevance"] <= 3:
        scores["overall"] = min(scores["overall"], 4.5)

    # 5. Voice / Video Signals Integration
    if mode in ["voice", "video"] and speech_signals:
        if speech_signals.get("fillers") and "high" in speech_signals.get("fillers", "").lower():
            scores["communication"] = max(1, scores["communication"] - 1)
            what_can_improve.append("Reduce verbal fillers ('um', 'uh', 'like') for smoother delivery.")
        if speech_signals.get("pace") and "optimal" in speech_signals.get("pace", "").lower():
            what_went_well.append("Maintained an optimal speaking pace (120-150 words per minute).")

    return {
        "validity": {
            "status": validity_status,
            "confidence": confidence,
            "reason": validity_reason
        },
        "scores": scores,
        "feedback": {
            "whatWentWell": what_went_well,
            "whatCanBeImproved": what_can_improve,
            "missingPoints": missing_points,
            "specificFeedback": specific_feedback or (what_can_improve[0] if what_can_improve else "Good response."),
            "suggestedAnswer": suggested_answer or f"Direct Concept -> Technical Mechanism -> Production Example for {clean_q}"
        },
        "analysis": {
            "questionIntent": intent,
            "answerSummary": clean_ans[:100] + "..." if len(clean_ans) > 100 else clean_ans,
            "expectedAnswerElements": expected_elements,
            "detectedAnswerElements": detected_elements
        },
        "relevance": scores["relevance"],
        "completeness": scores["completeness"],
        "clarity": scores["clarity"],
        "communication": scores["communication"],
        "structure": scores["structure"],
        "professionalism": scores["professionalism"],
        "overall_score": scores["overall"],
        "strengths": what_went_well,
        "improvements": what_can_improve,
        "missing_points": missing_points,
        "suggestion": specific_feedback or (what_can_improve[0] if what_can_improve else "Keep practicing with structured responses."),
        "better_answer_structure": suggested_answer or "Point -> Mechanism -> Example"
    }

def validate_and_sanitize_evaluation(raw_eval, question, answer):
    if not isinstance(raw_eval, dict):
        return None
    
    validity = raw_eval.get("validity") or {}
    status = validity.get("status", "valid").lower()
    if status not in ["valid", "incomplete", "partially_relevant", "irrelevant", "meaningless", "empty", "inappropriate"]:
        status = "valid"

    scores = raw_eval.get("scores") or {}
    def parse_num(v, default=5, is_float=False):
        try:
            val = float(v)
            val = min(10.0, max(0.0, val))
            return round(val, 1) if is_float else int(round(val))
        except (ValueError, TypeError):
            return default

    rel = parse_num(scores.get("relevance", raw_eval.get("relevance", 7)))
    comp = parse_num(scores.get("completeness", raw_eval.get("completeness", 6)))
    clar = parse_num(scores.get("clarity", raw_eval.get("clarity", 7)))
    comm = parse_num(scores.get("communication", raw_eval.get("communication", 7)))
    struct = parse_num(scores.get("structure", raw_eval.get("structure", 7)))
    prof = parse_num(scores.get("professionalism", raw_eval.get("professionalism", 8)))
    overall = parse_num(scores.get("overall", raw_eval.get("overall_score", 7.0)), is_float=True)

    feedback = raw_eval.get("feedback") or {}
    what_went_well = feedback.get("whatWentWell") or raw_eval.get("strengths") or []
    what_can_improve = feedback.get("whatCanBeImproved") or raw_eval.get("improvements") or []
    missing_points = feedback.get("missingPoints") or raw_eval.get("missing_points") or []
    specific_feedback = feedback.get("specificFeedback") or raw_eval.get("suggestion") or ""
    suggested_answer = feedback.get("suggestedAnswer") or raw_eval.get("better_answer_structure") or ""

    if not isinstance(what_went_well, list): what_went_well = [str(what_went_well)]
    if not isinstance(what_can_improve, list): what_can_improve = [str(what_can_improve)]
    if not isinstance(missing_points, list): missing_points = [str(missing_points)]

    words = [w for w in answer.strip().split() if w]
    gibberish_count = sum(1 for w in words if is_likely_gibberish(w))
    if len(words) <= 3 and gibberish_count >= 1 and not any(w.lower() in CORE_VOCAB for w in words) and detect_question_intent(question) != "name":
        status = "meaningless"

    if status == "meaningless" or gemini_service.is_meaningless_or_gibberish(answer, question):
        status = "meaningless"
        overall = 0.0
        rel = 0
        comp = 0
        clar = 0
        comm = 0
        struct = 0
        prof = 0
        what_went_well = []
        if not what_can_improve:
            what_can_improve = ["Provide a coherent answer addressing the interview question.", "Avoid submitting random keyboard strokes."]
        if not specific_feedback:
            specific_feedback = f"The response '{answer[:30]}' is not recognized as meaningful English text and does not address the question."
    elif status == "irrelevant":
        overall = min(overall, 2.0)
        rel = min(rel, 2)
        comp = min(comp, 2)
    elif rel <= 1:
        overall = min(overall, 2.0)
    elif rel <= 3:
        overall = min(overall, 4.5)

    sanitized_scores = {
        "relevance": rel,
        "completeness": comp,
        "clarity": clar,
        "communication": comm,
        "structure": struct,
        "professionalism": prof,
        "overall": overall
    }

    raw_ma = raw_eval.get("model_answer")
    model_answer = raw_ma if isinstance(raw_ma, dict) and raw_ma.get("definition") else None

    return {
        "validity": {
            "status": status,
            "confidence": float(validity.get("confidence", 0.95)),
            "reason": str(validity.get("reason", "Evaluated against interview intent."))
        },
        "scores": sanitized_scores,
        "feedback": {
            "whatWentWell": what_went_well,
            "whatCanBeImproved": what_can_improve,
            "missingPoints": missing_points,
            "specificFeedback": specific_feedback or "Review the Better Approach section for a complete breakdown.",
            "suggestedAnswer": suggested_answer or (model_answer.get("interview_ready_answer", "") if model_answer else "")
        },
        "model_answer": model_answer,
        "analysis": raw_eval.get("analysis") or {
            "questionIntent": detect_question_intent(question),
            "answerSummary": answer[:80] + "..." if len(answer) > 80 else answer,
            "expectedAnswerElements": [],
            "detectedAnswerElements": []
        },
        "relevance": rel,
        "completeness": comp,
        "clarity": clar,
        "communication": comm,
        "structure": struct,
        "professionalism": prof,
        "overall_score": overall,
        "strengths": what_went_well,
        "improvements": what_can_improve,
        "missing_points": missing_points,
        "suggestion": specific_feedback or (what_can_improve[0] if what_can_improve else "Keep practicing with structured responses."),
        "better_answer_structure": suggested_answer or "Point -> Mechanism -> Example"
    }

def call_llm_answer_evaluator(question, answer, role="Software Developer", topic="Core Engineering", diff="medium", mode="text", speech_signals=None):
    api_key, provider = get_configured_ai_key()
    if not api_key:
        return None

    speech_info = ""
    if mode in ["voice", "video"] and speech_signals:
        speech_info = f"\nSpeech delivery telemetry: Pace: {speech_signals.get('pace', 'N/A')}, Filler words: {speech_signals.get('fillers', 'None')}."

    prompt = f"""You are a Principal Technical Interviewer evaluating a candidate's answer for the position of '{role}'.

INTERVIEW DETAILS:
Question: "{question}"
Topic: "{topic}"
Difficulty Level: "{diff}"
Response Mode: "{mode}" (text, voice transcript, or video transcript){speech_info}

CANDIDATE'S ACTUAL ANSWER:
"{answer}"

CORE EVALUATION PRINCIPLE:
Evaluate the TRUE SEMANTIC MEANING and RELEVANCE of the candidate's answer, NOT character length or mere presence of words.

RULES:
1. GIBBERISH / MEANINGLESS: If the input consists of random characters, keyboard walks, or non-lexical words (e.g. "ushdf", "asdf", "qwerty"), classify validity.status as "meaningless". Overall score MUST be between 0.0 and 1.0. Relevance MUST be 0. What you did well MUST be empty.
2. IRRELEVANT: If the answer consists of valid words/sentences but does not address the question (e.g. answering "I like playing cricket" to "What is polymorphism?" or to "Tell me about yourself"), classify validity.status as "irrelevant". Overall score MUST be between 0.0 and 2.0. Relevance MUST be 0-2.
3. INCOMPLETE: If the answer is relevant but missing crucial aspects (e.g. "Hi, I am Dhivya" for "Tell me about yourself"), classify as "incomplete", with moderate relevance (5-7) but low completeness (2-3) and overall score around 2.5-4.5.
4. DIRECT SHORT QUESTIONS: If the question itself only requires a direct short answer (e.g. "What is your name?" -> "Dhivya"), DO NOT penalize for brevity. Award high relevance and completeness.
5. NO BLIND AVERAGING: If relevance is low (<= 2), the overall score CANNOT be high. Overall score must be heavily anchored on whether the candidate actually answered the question.
6. NO FABRICATING: In suggestedAnswer and feedback, never fabricate company names, internships, or achievements the candidate never stated. Use templates or candidate's real data.

Output ONLY valid JSON strictly matching this structure:
{{
  "validity": {{
    "status": "valid",
    "confidence": 0.95,
    "reason": "Clear explanation of validity classification"
  }},
  "scores": {{
    "relevance": 8,
    "completeness": 7,
    "clarity": 8,
    "communication": 8,
    "structure": 7,
    "professionalism": 8,
    "overall": 7.5
  }},
  "feedback": {{
    "whatWentWell": ["Specific strength based on answer (or [] if meaningless/empty/incorrect)"],
    "whatCanBeImproved": ["Specific actionable advice based on candidate's actual answer"],
    "missingPoints": ["Key elements missing from the answer"],
    "specificFeedback": "Direct, honest, evidence-based feedback consistent with the score",
    "suggestedAnswer": "Complete, natural sample answer tailored to the question without inventing personal credentials"
  }},
  "model_answer": {{
    "definition": "Beginner-friendly explanation of the exact concept or what this HR question evaluates",
    "technical_mechanism": "Step-by-step internal mechanism, algorithm, or structured HR response steps specific to this question",
    "practical_example": "Concrete real-world, code, SQL, or neutral sample outline specific to this question",
    "interview_ready_answer": "Complete, natural, technically accurate 2-4 sentence answer ready to deliver in an interview"
  }},
  "analysis": {{
    "questionIntent": "Intent of the question",
    "answerSummary": "Summary of what candidate actually said",
    "expectedAnswerElements": ["List of expected components"],
    "detectedAnswerElements": ["List of detected components"]
  }}
}}"""

    if provider == "gemini":
        models = ["gemini-flash-lite-latest", "gemini-2.5-flash", "gemini-flash-latest"]
        for m in models:
            try:
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={api_key}"
                payload = {
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {
                        "temperature": 0.3,
                        "responseMimeType": "application/json"
                    }
                }
                req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json"})
                with urllib.request.urlopen(req, timeout=12) as response:
                    res_body = json.loads(response.read().decode("utf-8"))
                    text = res_body["candidates"][0]["content"]["parts"][0]["text"].strip()
                    if text.startswith("```"):
                        text = re.sub(r"^```(?:json)?\s*", "", text)
                        text = re.sub(r"\s*```$", "", text)
                    parsed = json.loads(text)
                    return validate_and_sanitize_evaluation(parsed, question, answer)
            except Exception as e:
                print(f"[Gemini Eval ({m}) Error]: {e}", file=sys.stderr)

    elif provider == "openai":
        try:
            req_data = json.dumps({
                "model": "gpt-4o-mini",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.3,
                "response_format": {"type": "json_object"}
            }).encode("utf-8")
            req = urllib.request.Request(
                "https://api.openai.com/v1/chat/completions",
                data=req_data,
                headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"}
            )
            with urllib.request.urlopen(req, timeout=12) as response:
                res_body = json.loads(response.read().decode("utf-8"))
                text = res_body["choices"][0]["message"]["content"].strip()
                if text.startswith("```"):
                    text = re.sub(r"^```(?:json)?\s*", "", text)
                    text = re.sub(r"\s*```$", "", text)
                parsed = json.loads(text)
                return validate_and_sanitize_evaluation(parsed, question, answer)
        except Exception as e:
            print(f"[OpenAI Eval Error]: {e}", file=sys.stderr)

    return None

def evaluate_candidate_answer_pipeline(question, answer, role="Software Developer", topic="Core Engineering", diff="medium", mode="text", speech_signals=None):
    clean_ans = (answer or "").strip()
    if not clean_ans:
        return evaluate_semantic_answer(question, "", role, topic, diff, mode, speech_signals)
    
    # 1. Try Live LLM evaluator (Gemini or OpenAI)
    llm_result = call_llm_answer_evaluator(question, clean_ans, role, topic, diff, mode, speech_signals)
    if llm_result:
        return llm_result

    # 2. Use Built-in High-Accuracy Semantic Evaluator
    return evaluate_semantic_answer(question, clean_ans, role, topic, diff, mode, speech_signals)

# ==========================================================================
# HTTP Request Handler
# ==========================================================================


class PrepRiseRequestHandler(http.server.SimpleHTTPRequestHandler):
    def send_json_response(self, data, status_code=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.end_headers()
        self.wfile.write(body)

    def read_json_body(self):
        content_length = int(self.headers.get("Content-Length", 0))
        if content_length > 0:
            raw = self.rfile.read(content_length).decode("utf-8")
            try:
                return json.loads(raw)
            except Exception:
                return {}
        return {}

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def extract_session_token(self, parsed=None):
        auth_header = self.headers.get("Authorization", "")
        if auth_header.startswith("Bearer "):
            tok = auth_header[7:].strip()
            if tok:
                return tok
        cookie_header = self.headers.get("Cookie", "")
        if cookie_header:
            for part in cookie_header.split(";"):
                k, _, v = part.strip().partition("=")
                if k == "preprise_session" and v:
                    return v.strip()
        if parsed is not None:
            query = urllib.parse.parse_qs(parsed.query)
            tok = query.get("token", [""])[0].strip()
            if tok:
                return tok
        return ""

    def get_authenticated_user(self, parsed=None):
        token = self.extract_session_token(parsed)
        if not token:
            return None, None
        email = verify_session_token(token)
        if not email:
            return None, None
        users = load_users_db()
        user = users.get(email)
        if not user:
            return None, None
        return email, user

    def require_auth(self, parsed=None):
        email, user = self.get_authenticated_user(parsed)
        if not email or not user:
            self.send_json_response({
                "status": "error",
                "code": "AUTH_REQUIRED",
                "message": "Authentication required. Please log in to access PrepRise."
            }, 401)
            return None, None
        self.current_user_email = email
        self.current_user = user
        return email, user

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/reset-password":
            self.path = "/reset-password.html"
            return super().do_GET()
        elif path in ("/login", "/signup", "/register", "/dashboard", "/interview", "/resume"):
            self.path = "/index.html"
            return super().do_GET()
        elif path == "/api/get-ai-status":
            self.handle_get_ai_status()
        elif path == "/api/auth/verify-reset-token":
            self.handle_auth_verify_reset_token(parsed)
        elif path == "/api/auth/google-client-id":
            self.handle_google_client_id()
        elif path == "/api/auth/me":
            self.handle_auth_me(parsed)
        elif path == "/api/history":
            email, _ = self.require_auth(parsed)
            if email:
                self.handle_get_history()
        elif path == "/api/chat/models":
            self.handle_chat_models()
        elif path == "/api/chat/conversations":
            email, _ = self.require_auth(parsed)
            if email:
                self.handle_chat_list_conversations(parsed)
        elif path.startswith("/api/chat/conversations/"):
            email, _ = self.require_auth(parsed)
            if email:
                conv_id = path.split("/api/chat/conversations/")[1].strip("/")
                self.handle_chat_get_conversation(parsed, conv_id)
        elif path == "/api/chat/documents":
            email, _ = self.require_auth(parsed)
            if email:
                self.handle_chat_list_documents(parsed)
        elif path == "/api/chat/export":
            email, _ = self.require_auth(parsed)
            if email:
                self.handle_chat_export(parsed)
        else:
            super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        # Public authentication endpoints
        if path == "/api/auth/forgot-password":
            self.handle_auth_forgot_password()
            return
        elif path == "/api/auth/validate-reset-token":
            self.handle_auth_validate_reset_token()
            return
        elif path == "/api/auth/reset-password":
            self.handle_auth_reset_password()
            return
        elif path == "/api/auth/register":
            self.handle_auth_register()
            return
        elif path == "/api/auth/login":
            self.handle_auth_login()
            return
        elif path == "/api/auth/logout":
            self.handle_auth_logout()
            return
        elif path == "/api/auth/google-signin":
            self.handle_google_signin()
            return

        # All other POST endpoints require a valid authenticated session
        email, _ = self.require_auth(parsed)
        if not email:
            return

        if path == "/api/chat/message":
            self.handle_chat_message()
        elif path == "/api/chat/compare":
            self.handle_chat_compare()
        elif path == "/api/chat/conversations":
            self.handle_chat_create_conversation()
        elif path == "/api/chat/conversations/rename":
            self.handle_chat_rename_conversation()
        elif path == "/api/chat/conversations/pin":
            self.handle_chat_pin_conversation()
        elif path == "/api/chat/conversations/delete":
            self.handle_chat_delete_conversation()
        elif path == "/api/chat/upload":
            self.handle_chat_upload_doc()
        elif path == "/api/chat/documents/delete":
            self.handle_chat_delete_doc()
        elif path == "/api/chat/feedback":
            self.handle_chat_feedback()
        elif path == "/api/chat/suggestions":
            self.handle_chat_suggestions()
        elif path == "/api/ai/resume/analyze":
            self.handle_ai_resume_analyze()
        elif path == "/api/ai/resume/score":
            self.handle_ai_resume_score()
        elif path == "/api/ai/resume/job-match":
            self.handle_ai_resume_job_match()
        elif path == "/api/ai/interview/questions":
            self.handle_ai_interview_questions()
        elif path == "/api/ai/interview/evaluate":
            self.handle_ai_interview_evaluate()
        elif path == "/api/ai/interview/final-report":
            self.handle_ai_interview_final_report()
        elif path == "/api/ai/transcribe":
            self.handle_ai_transcribe()
        elif path == "/api/set-ai-key":
            self.handle_set_ai_key()
        elif path == "/api/generate-role-questions":
            self.handle_generate_role_questions()
        elif path == "/api/evaluate-answer":
            self.handle_evaluate_answer()
        elif path == "/api/final-report":
            self.handle_final_report()
        elif path == "/api/history":
            self.handle_save_history()
        elif path == "/api/upload-resume" or path == "/api/parse-resume":
            self.handle_upload_resume()
        elif path == "/api/generate-resume-questions":
            self.handle_generate_resume_questions()
        elif path == "/api/evaluate-resume-answer":
            self.handle_evaluate_resume_answer()
        elif path == "/api/resume-interview-report":
            self.handle_resume_interview_report()
        elif path == "/api/generate-tech-question":
            self.handle_generate_tech_question()
        elif path == "/api/evaluate-tech-answer":
            self.handle_evaluate_tech_answer()
        elif path == "/api/run-code":
            self.handle_run_code()
        elif path == "/api/tech-interview-report":
            self.handle_tech_interview_report()
        elif path == "/api/auth/update-profile":
            self.handle_auth_update_profile()
        elif path == "/api/auth/profile":
            self.handle_auth_profile()
        else:
            self.send_json_response({"error": "Endpoint not found"}, 404)

    def do_DELETE(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        email, _ = self.require_auth(parsed)
        if not email:
            return
        query = urllib.parse.parse_qs(parsed.query)
        user_id = query.get("user_id", [email])[0]

        if path.startswith("/api/chat/conversations/"):
            conv_id = path.split("/api/chat/conversations/")[1].strip("/")
            ok = chat_history_service.delete_conversation(conv_id, user_id)
            self.send_json_response({"status": "success" if ok else "error"})
        elif path.startswith("/api/chat/documents/"):
            doc_id = path.split("/api/chat/documents/")[1].strip("/")
            ok = rag_service.delete_document(doc_id, user_id)
            self.send_json_response({"status": "success" if ok else "error"})
        else:
            self.send_json_response({"error": "Endpoint not found"}, 404)

    # --------------------------------------------------------------------------
    # AI Chatbot Handlers
    # --------------------------------------------------------------------------
    def handle_chat_models(self):
        models = chatbot_engine.get_available_models()
        self.send_json_response({"status": "success", "models": models})

    def handle_chat_list_conversations(self, parsed):
        query = urllib.parse.parse_qs(parsed.query)
        user_id = query.get("user_id", ["default_user"])[0]
        convs = chat_history_service.list_conversations(user_id)
        self.send_json_response({"status": "success", "conversations": convs})

    def handle_chat_get_conversation(self, parsed, conv_id):
        query = urllib.parse.parse_qs(parsed.query)
        user_id = query.get("user_id", ["default_user"])[0]
        conv = chat_history_service.get_conversation(user_id=user_id, conv_id=conv_id)
        if conv:
            self.send_json_response({"status": "success", "conversation": conv})
        else:
            self.send_json_response({"status": "error", "message": "Conversation not found"}, 404)

    def handle_chat_list_documents(self, parsed):
        query = urllib.parse.parse_qs(parsed.query)
        user_id = query.get("user_id", ["default_user"])[0]
        docs = rag_service.list_documents(user_id)
        self.send_json_response({"status": "success", "documents": docs})

    def handle_chat_export(self, parsed):
        query = urllib.parse.parse_qs(parsed.query)
        conv_id = query.get("conversation_id", [""])[0]
        fmt = query.get("format", ["txt"])[0].lower()
        user_id = query.get("user_id", ["default_user"])[0]

        result = chat_history_service.export_conversation(user_id=user_id, conv_id=conv_id, fmt=fmt)
        if not result or result[0] is None:
            self.send_json_response({"status": "error", "message": "Conversation not found or empty"}, 404)
            return

        content, mime, filename = result
        if isinstance(content, str):
            raw = content.encode("utf-8")
        else:
            raw = bytes(content)

        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Content-Disposition", f'attachment; filename="{filename}"')
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(raw)

    def handle_chat_message(self):
        payload = self.read_json_body()
        stream = payload.get("stream", True)
        selected_doc_ids = payload.get("selected_doc_ids") or payload.get("doc_ids")
        language = payload.get("language") or "en"
        if stream:
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Connection", "keep-alive")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            try:
                generator = chatbot_engine.process_chat_message(
                    message=payload.get("message", ""),
                    user_id=payload.get("user_id", "default_user"),
                    conversation_id=payload.get("conversation_id"),
                    model_id=payload.get("model_id") or "gemini-flash-lite-latest",
                    app_context=payload.get("app_context"),
                    selected_doc_ids=selected_doc_ids,
                    language=language,
                    stream=True
                )
                for event in generator:
                    line = f"data: {json.dumps(event)}\n\n"
                    try:
                        self.wfile.write(line.encode("utf-8"))
                        self.wfile.flush()
                    except (BrokenPipeError, ConnectionResetError):
                        break
            except Exception as e:
                err_line = f"data: {json.dumps({'event': 'error', 'message': str(e)})}\n\n"
                try:
                    self.wfile.write(err_line.encode("utf-8"))
                    self.wfile.flush()
                except Exception:
                    pass
        else:
            res = chatbot_engine.process_chat_message(
                message=payload.get("message", ""),
                user_id=payload.get("user_id", "default_user"),
                conversation_id=payload.get("conversation_id"),
                model_id=payload.get("model_id") or "gemini-flash-lite-latest",
                app_context=payload.get("app_context"),
                selected_doc_ids=selected_doc_ids,
                language=language,
                stream=False
            )
            self.send_json_response(res)

    def handle_chat_compare(self):
        payload = self.read_json_body()
        res = chatbot_engine.compare_models(
            prompt=payload.get("prompt", ""),
            model_a=payload.get("model_a", "gemini-2.5-flash"),
            model_b=payload.get("model_b", "gemini-2.5-pro"),
            user_id=payload.get("user_id", "default_user"),
            app_context=payload.get("app_context")
        )
        self.send_json_response(res)

    def handle_chat_create_conversation(self):
        payload = self.read_json_body()
        user_id = payload.get("user_id", "default_user")
        title = payload.get("title", "New Conversation")
        model_id = payload.get("model_id", "gemini-2.5-flash")
        conv = chat_history_service.create_conversation(user_id, title, model_id)
        self.send_json_response({"status": "success", "conversation": conv})

    def handle_chat_rename_conversation(self):
        payload = self.read_json_body()
        conv_id = payload.get("conversation_id")
        new_title = payload.get("title", "")
        user_id = payload.get("user_id", "default_user")
        ok = chat_history_service.rename_conversation(user_id=user_id, conv_id=conv_id, new_title=new_title)
        self.send_json_response({"status": "success" if ok else "error"})

    def handle_chat_pin_conversation(self):
        payload = self.read_json_body()
        conv_id = payload.get("conversation_id")
        user_id = payload.get("user_id", "default_user")
        pinned = payload.get("pinned", None)
        ok, is_pinned = chat_history_service.toggle_pin_conversation(user_id=user_id, conv_id=conv_id, pinned=pinned)
        self.send_json_response({"status": "success" if ok else "error", "pinned": is_pinned})

    def handle_chat_delete_conversation(self):
        payload = self.read_json_body()
        conv_id = payload.get("conversation_id")
        user_id = payload.get("user_id", "default_user")
        ok = chat_history_service.delete_conversation(user_id=user_id, conv_id=conv_id)
        self.send_json_response({"status": "success" if ok else "error"})

    def handle_chat_upload_doc(self):
        payload = self.read_json_body()
        filename = payload.get("filename", "document.txt")
        data_b64 = payload.get("data", "")
        user_id = payload.get("user_id", "default_user")
        conversation_id = payload.get("conversation_id")
        try:
            if "," in data_b64:
                data_b64 = data_b64.split(",", 1)[1]
            file_bytes = base64.b64decode(data_b64)
            result = rag_service.index_document(user_id=user_id, file_bytes=file_bytes, filename=filename, conversation_id=conversation_id)
            self.send_json_response({"status": "success", "document": result, "chunks_indexed": result.get("chunks_count", 0)})
        except Exception as e:
            self.send_json_response({"status": "error", "message": f"Failed to upload and index document: {str(e)}"}, 400)

    def handle_chat_delete_doc(self):
        payload = self.read_json_body()
        doc_id = payload.get("doc_id")
        user_id = payload.get("user_id", "default_user")
        ok = rag_service.delete_document(doc_id, user_id)
        self.send_json_response({"status": "success" if ok else "error"})

    def handle_chat_feedback(self):
        payload = self.read_json_body()
        conv_id = payload.get("conversation_id")
        msg_id = payload.get("message_id")
        rating = payload.get("rating")
        note = payload.get("note", "")
        user_id = payload.get("user_id", "default_user")
        ok = chat_history_service.record_feedback(conv_id, msg_id, rating, note, user_id)
        self.send_json_response({"status": "success" if ok else "error"})

    def handle_chat_suggestions(self):
        payload = self.read_json_body()
        context_text = payload.get("context", "")
        model_id = payload.get("model_id", "gemini-2.5-flash")
        suggestions = chatbot_engine.generate_suggestions(context_text, model_id)
        self.send_json_response({"status": "success", "suggestions": suggestions})

    def handle_set_ai_key(self):
        payload = self.read_json_body()
        api_key = payload.get("api_key", "").strip()
        provider = payload.get("provider", "gemini").lower()
        force = payload.get("force_save", False)

        if not api_key or provider == "builtin":
            save_ai_key("", "builtin")
            self.send_json_response({
                "status": "success",
                "message": "Switched to PrepRise 280+ Curated Placement Question Engine.",
                "provider": "builtin",
                "engine_mode": "curated_banks"
            })
            return

        if api_key.startswith("AIza"):
            provider = "gemini"
        elif api_key.startswith("sk-"):
            provider = "openai"

        # Verify key with provider before saving
        if not force:
            if provider == "gemini":
                ok, verify_msg = verify_gemini_key(api_key)
                if not ok:
                    self.send_json_response({"status": "error", "message": verify_msg}, 400)
                    return
            elif provider == "openai":
                ok, verify_msg = verify_openai_key(api_key)
                if not ok:
                    self.send_json_response({"status": "error", "message": verify_msg}, 400)
                    return

        success = save_ai_key(api_key, provider)
        if success:
            self.send_json_response({
                "status": "success",
                "message": f"Successfully verified & connected {provider.upper()} AI Key!",
                "provider": provider,
                "masked_key": f"...{api_key[-4:]}" if len(api_key) >= 4 else None,
                "engine_mode": f"live_{provider}"
            })
        else:
            self.send_json_response({"status": "error", "message": "Failed to persist API key to disk"}, 500)

    def handle_get_ai_status(self):
        key, provider = get_configured_ai_key()
        self.send_json_response({
            "has_key": bool(key),
            "provider": provider if key else "builtin",
            "masked_key": f"...{key[-4:]}" if key and len(key) >= 4 else None,
            "engine_mode": f"live_{provider}" if key else "curated_banks",
            "total_curated_questions": sum(len(b) for b in CURATED_ROLE_BANKS.values())
        })

    def handle_ai_resume_analyze(self):
        payload = self.read_json_body()
        file_base64 = payload.get("file_base64", "")
        filename = payload.get("filename", "resume.pdf")
        resume_text = payload.get("resume_text", "")
        target_role = payload.get("target_role", "Software Developer")

        file_size = 0
        if file_base64:
            try:
                if "," in file_base64:
                    file_base64 = file_base64.split(",", 1)[1]
                file_bytes = base64.b64decode(file_base64)
                file_size = len(file_bytes)
                profile = gemini_service.analyzeResume(file_bytes, filename)
            except Exception as e:
                self.send_json_response({"status": "error", "message": f"Resume processing error: {str(e)}"}, 400)
                return
        elif resume_text:
            raw_text = resume_text.strip()
            file_size = len(raw_text.encode("utf-8"))
            profile = gemini_service.analyzeResumeText(raw_text)
        else:
            self.send_json_response({"status": "error", "message": "No resume text or file provided"}, 400)
            return

        import concurrent.futures
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
            fut_score = executor.submit(gemini_service.generateResumeScore, profile)
            fut_role = executor.submit(gemini_service.generateRoleBasedResumeAnalysis, profile, target_role)
            score = fut_score.result()
            role_analysis = fut_role.result()

        self.send_json_response({
            "status": "success",
            "filename": filename,
            "file_size": file_size,
            "profile": profile,
            "score": score,
            "role_analysis": role_analysis,
            "summary": {
                "skills_count": len(profile.get("skills", [])),
                "projects_count": len(profile.get("projects", [])),
                "education_count": len(profile.get("education", []))
            }
        })

    def handle_ai_resume_score(self):
        payload = self.read_json_body()
        resume_input = payload.get("resume_text") or payload.get("profile") or payload
        target_role = payload.get("target_role", "General")
        job_description = payload.get("job_description") or payload.get("jd_text") or ""
        if not resume_input:
            self.send_json_response({"status": "error", "message": "No resume text or profile provided"}, 400)
            return

        if isinstance(resume_input, str):
            import ats_engine
            det = ats_engine.match_resume_to_jd(resume_input, job_description)
            score = {
                "ats_score": det["ats_score"],
                "overall_score": det["ats_score"],
                "score_grade": "Exceptional" if det["ats_score"] >= 80 else ("Strong" if det["ats_score"] >= 65 else "Moderate"),
                "grade_color": "#10b981" if det["ats_score"] >= 80 else ("#06b6d4" if det["ats_score"] >= 65 else "#eab308"),
                "contact_info": det["contact_check"],
                "sections": det["sections_detected"],
                "matched_skills": [m["name"] for m in det["matched_skills"]],
                "missing_skills": [m["name"] for m in det["missing_skills"]],
                "suggested_keywords": [m["name"] for m in det["missing_skills"]],
                "quick_fixes": [q["action"] for q in det["quick_fixes"]],
                "breakdown": det["score_breakdown"],
                "engine_result": det
            }
            self.send_json_response(score)
            return

        score = gemini_service.generateResumeScore(resume_input, target_role=target_role, job_description=job_description)
        self.send_json_response(score)

    def handle_ai_resume_job_match(self):
        payload = self.read_json_body()
        resume_data = payload.get("resume_text") or payload.get("profile") or payload.get("resume") or ""
        jd_text = payload.get("job_description") or payload.get("jd_text") or payload.get("jd") or ""

        if not resume_data or not jd_text:
            self.send_json_response({"status": "error", "message": "Both resume and job description are required"}, 400)
            return

        match_result = gemini_service.matchResumeWithJobDescription(resume_data, jd_text)
        self.send_json_response(match_result)

    def handle_ai_interview_questions(self):
        payload = self.read_json_body()
        itype = payload.get("interview_type", "hr").lower()
        mode = payload.get("mode", "basic").lower()
        role = payload.get("role", "Software Developer")
        domain = payload.get("domain", "Programming")
        difficulty = payload.get("difficulty", "medium")
        count = int(payload.get("count", 5))
        resume_context = payload.get("resume_context") or payload.get("profile")
        previous_answers = payload.get("previous_answers") or []

        auth_user = getattr(self, "current_user", None) or {}
        user_dept = (payload.get("department") or auth_user.get("department") or "").strip()
        user_degree = (payload.get("degree") or auth_user.get("degree") or "").strip()

        if itype == "hr":
            res = gemini_service.generateHRInterviewQuestions(
                mode=mode,
                role=role,
                resume_context=resume_context,
                count=count,
                difficulty=difficulty,
                department=user_dept,
                degree=user_degree
            )
        else:
            res = gemini_service.generateTechnicalInterviewQuestions(
                domain=domain,
                difficulty=difficulty,
                count=count,
                role=role,
                resume_context=resume_context,
                previous_answers=previous_answers
            )
        self.send_json_response(res)

    def handle_ai_interview_evaluate(self):
        payload = self.read_json_body()
        question = payload.get("question") or payload.get("question_text") or ""
        user_answer = payload.get("user_answer") or payload.get("answer") or payload.get("answer_text") or ""
        context = payload.get("context") or {}
        mode = payload.get("mode") or payload.get("answer_mode") or "text"

        eval_result = gemini_service.evaluateInterviewAnswer(
            question=question,
            user_answer=user_answer,
            context=context,
            mode=mode
        )
        self.send_json_response(eval_result)

    def handle_ai_interview_final_report(self):
        payload = self.read_json_body()
        evaluations = payload.get("evaluations") or payload.get("answers") or []
        role = payload.get("role", "Software Developer")
        domain = payload.get("domain", "Technical")
        difficulty = payload.get("difficulty", "Medium")
        resume_context = payload.get("resume_context")

        report = gemini_service.generateFinalInterviewReport(
            evaluations=evaluations,
            role=role,
            domain=domain,
            difficulty=difficulty,
            resume_context=resume_context
        )
        self.send_json_response(report)

    def handle_ai_transcribe(self):
        payload = self.read_json_body()
        audio_data = payload.get("audio_base64") or payload.get("audio") or payload.get("transcript") or ""
        question = payload.get("question")
        context = payload.get("context")
        res = gemini_service.transcribeOrProcessVoiceAnswer(audio_data, question=question, context=context)
        self.send_json_response(res)

    def handle_generate_role_questions(self):
        payload = self.read_json_body()
        role = payload.get("role", "Software Developer")
        count = int(payload.get("count", 10))
        diff = payload.get("difficulty", "medium")
        mode = payload.get("answerMode", "text")
        adaptive = bool(payload.get("adaptive", False))

        res = generate_role_questions_ai(role, count, diff, mode, adaptive)
        self.send_json_response({
            "status": "success",
            "role": res["role"],
            "difficulty": res["difficulty"],
            "topics": res.get("topics", []),
            "source": res.get("source", "curated_role_bank"),
            "count": len(res["questions"]),
            "questions": res["questions"]
        })

    def handle_evaluate_answer(self):
        payload = self.read_json_body()
        q_id = str(payload.get("question_id", "1"))
        q_text = payload.get("question_text") or payload.get("question") or "Explain your technical approach."
        answer_text = payload.get("answer_text") or payload.get("answer") or ""
        answer_text = answer_text.strip()
        diff = payload.get("difficulty") or payload.get("candidateLevel") or "medium"
        diff = str(diff).lower()
        mode = payload.get("answer_mode") or payload.get("answerMode") or "text"
        role = payload.get("role") or payload.get("jobRole") or "Software Developer"
        topic = payload.get("topic") or payload.get("interviewCategory") or "Core Engineering"
        adaptive = bool(payload.get("adaptive_enabled", False))
        speech_signals = payload.get("speech_signals") or {}

        evaluation = evaluate_candidate_answer_pipeline(
            question=q_text,
            answer=answer_text,
            role=role,
            topic=topic,
            diff=diff,
            mode=mode,
            speech_signals=speech_signals
        )

        # Handle Adaptive Follow-up question if applicable
        adaptive_followup = None
        overall_val = evaluation.get("scores", {}).get("overall", evaluation.get("overall_score", 7.0))
        if adaptive and (overall_val < 7.0 or len(answer_text.split()) < 20):
            adaptive_followup = {
                "question": f"Could you elaborate further on how {topic} operates in production edge-cases or failure scenarios in {role}?",
                "topic": topic,
                "reason": "Probe on deeper architectural resilience and implementation trade-offs."
            }
        evaluation["adaptive_followup"] = adaptive_followup

        # Ensure full 4-part educational model answer is always attached
        auth_user = getattr(self, "current_user", None) or {}
        dept = payload.get("department") or payload.get("degree") or auth_user.get("department") or auth_user.get("degree") or ""
        if not isinstance(evaluation.get("model_answer"), dict):
            evaluation["model_answer"] = gemini_service.synthesize_model_answer(q_text, role=role, department=dept)
        
        ma = evaluation["model_answer"]
        evaluation["better_answer_structure"] = (
            f"1. Simple Definition: {ma.get('definition', '')}\n"
            f"2. Technical Mechanism: {ma.get('technical_mechanism', '')}\n"
            f"3. Practical Example: {ma.get('practical_example', '')}\n"
            f"4. Interview-Ready Answer: {ma.get('interview_ready_answer', '')}"
        )

        self.send_json_response(evaluation)

    def handle_final_report(self):
        payload = self.read_json_body()
        answers = payload.get("answers", [])
        role = payload.get("role", "Software Developer")
        diff = payload.get("difficulty", "medium")

        if not answers:
            self.send_json_response({"error": "No answers provided"}, 400)
            return

        def get_ans_score(a, key, fallback=0.0):
            ev = a.get("eval") if isinstance(a.get("eval"), dict) else {}
            val = ev.get(key)
            if val is not None:
                try:
                    return float(val)
                except (ValueError, TypeError):
                    pass
            val = a.get(key)
            if val is not None:
                try:
                    return float(val)
                except (ValueError, TypeError):
                    pass
            if key in ["overall_score", "overall"] and a.get("score") is not None:
                try:
                    return float(a.get("score"))
                except (ValueError, TypeError):
                    pass
            return fallback

        overall_scores = [get_ans_score(a, "overall_score", 0.0) for a in answers]
        avg_score = round(sum(overall_scores) / len(overall_scores), 1) if overall_scores else 0.0
        scaled_100 = min(100, max(0, int(round(avg_score * 10))))

        tech_avg = min(100, max(0, int(round(sum(get_ans_score(a, "technical_correctness", 0.0) for a in answers) / len(answers) * 10))))
        comm_avg = min(100, max(0, int(round(sum(get_ans_score(a, "communication", 0.0) for a in answers) / len(answers) * 10))))
        rel_avg = min(100, max(0, int(round(sum(get_ans_score(a, "relevance", 0.0) for a in answers) / len(answers) * 10))))
        comp_avg = min(100, max(0, int(round(sum(get_ans_score(a, "completeness", 0.0) for a in answers) / len(answers) * 10))))
        struct_avg = min(100, max(0, int(round(sum(get_ans_score(a, "structure", 0.0) for a in answers) / len(answers) * 10))))
        prob_solving = min(100, int((tech_avg * 0.6) + (comp_avg * 0.4)))
        prof_avg = min(100, int((comm_avg * 0.5) + (rel_avg * 0.5)))

        topic_scores = {}
        for ans in answers:
            top = ans.get("topic") or "General"
            sc = get_ans_score(ans, "overall_score", 0.0)
            if top not in topic_scores:
                topic_scores[top] = []
            topic_scores[top].append(sc)

        topic_breakdown = []
        strong_topics = []
        weak_topics = []

        for top, scores in topic_scores.items():
            top_avg = round(sum(scores) / len(scores), 1)
            pct = int(top_avg * 10)
            status = "Proficient" if pct >= 85 else ("Good" if pct >= 70 else "Needs Review")
            status_class = "strong" if pct >= 85 else ("good" if pct >= 70 else "needs")
            topic_breakdown.append({
                "topic": top,
                "score": top_avg,
                "questions_attempted": len(scores),
                "max": 10,
                "score_pct": pct,
                "percentage": pct,
                "status": status,
                "status_class": status_class
            })
            if top_avg >= 7.5:
                strong_topics.append(top)
            else:
                weak_topics.append(top)

        if not strong_topics:
            strong_topics = [topic_breakdown[0]["topic"]] if topic_breakdown else ["Fundamentals"]
        if not weak_topics:
            weak_topics = ["Advanced Architecture & Scale", "Production Edge Cases"]

        recommended_topics = [f"Deep dive into {t} concepts and production patterns" for t in weak_topics[:3]]
        recommended_topics.append(f"Practice STAR-method technical scenarios for {role}")

        if scaled_100 >= 85:
            grade = "GRADE A+"
            verdict = "Interview Ready - High Placement Probability"
        elif scaled_100 >= 75:
            grade = "GRADE A"
            verdict = "Strong Candidate - Minor Polish Needed"
        elif scaled_100 >= 60:
            grade = "GRADE B"
            verdict = "Good Foundation - Focus on Technical Precision"
        else:
            grade = "GRADE C"
            verdict = "Practice Required - Strengthen Core Concepts"

        strengths = [
            f"Strong technical awareness in {', '.join(strong_topics[:2])}.",
            f"Maintained clear, professional communication throughout the {role} interview.",
            "Consistently articulated core technical concepts with relevant terminology."
        ]

        areas_to_improve = [
            f"Reinforce understanding in {', '.join(weak_topics[:2])}.",
            "Incorporate quantifiable metrics and architectural trade-offs in technical explanations.",
            "Avoid overly brief summaries; unpack internal mechanisms and error handling."
        ]

        self.send_json_response({
            "overall_score": scaled_100,
            "overall_grade": grade,
            "verdict": verdict,
            "role": role,
            "difficulty": diff,
            "total_questions": len(answers),
            "category_scores": {
                "relevance": round(rel_avg / 10, 1),
                "clarity": round(comp_avg / 10, 1),
                "completeness": round(comp_avg / 10, 1),
                "communication": round(comm_avg / 10, 1),
                "structure": round(struct_avg / 10, 1),
                "professionalism": round(prof_avg / 10, 1)
            },
            "domain_scores": {
                "technical_knowledge": tech_avg,
                "communication": comm_avg,
                "answer_relevance": rel_avg,
                "answer_completeness": comp_avg,
                "problem_solving": prob_solving,
                "professionalism": prof_avg
            },
            "strong_topics": strong_topics,
            "weak_topics": weak_topics,
            "recommended_topics": recommended_topics,
            "recommended_practice": recommended_topics,
            "topic_breakdown": topic_breakdown,
            "strengths": strengths,
            "areas_to_improve": areas_to_improve,
            "overall_feedback": f"Solid placement readiness for {role}. By mastering {weak_topics[0] if weak_topics else 'advanced topics'}, you will stand out in technical interview rounds."
        })

    def handle_save_history(self):
        payload = self.read_json_body()
        history_file = os.path.join(DIRECTORY, "interview_history.json")
        history = []
        if os.path.exists(history_file):
            try:
                with open(history_file, "r", encoding="utf-8") as f:
                    history = json.load(f)
            except Exception:
                history = []

        payload["timestamp"] = time.time()
        payload["date_str"] = time.strftime("%d %b %Y, %I:%M %p")
        history.insert(0, payload)

        try:
            with open(history_file, "w", encoding="utf-8") as f:
                json.dump(history[:50], f, indent=2)
            self.send_json_response({"status": "saved", "count": len(history)})
        except Exception as e:
            self.send_json_response({"error": str(e)}, 500)

    def handle_get_history(self):
        history_file = os.path.join(DIRECTORY, "interview_history.json")
        history = []
        if os.path.exists(history_file):
            try:
                with open(history_file, "r", encoding="utf-8") as f:
                    history = json.load(f)
            except Exception:
                history = []
        self.send_json_response(history)

    def handle_upload_resume(self):
        payload = self.read_json_body()
        filename = payload.get("filename", "resume.pdf")
        file_base64 = payload.get("file_base64", "")
        resume_raw_text = payload.get("resume_text", "")
        target_role = payload.get("target_role", "General")

        file_bytes = b""
        if file_base64:
            try:
                if "," in file_base64:
                    file_base64 = file_base64.split(",", 1)[1]
                file_bytes = base64.b64decode(file_base64)
            except Exception as e:
                self.send_json_response({"status": "error", "message": f"Invalid base64 payload: {str(e)}"}, 400)
                return
        elif resume_raw_text:
            file_bytes = resume_raw_text.encode("utf-8")
        else:
            self.send_json_response({"status": "error", "message": "No resume file data provided."}, 400)
            return

        ok, text_or_err, meta = gemini_service.parseResume(file_bytes, filename)
        if not ok:
            self.send_json_response({"status": "error", "message": text_or_err}, 400)
            return

        profile = gemini_service.analyzeResumeText(text_or_err, filename=filename, hyperlinks=meta.get("extracted_hyperlinks"))
        import concurrent.futures
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
            fut_score = executor.submit(gemini_service.generateResumeScore, profile)
            fut_role = executor.submit(gemini_service.generateRoleBasedResumeAnalysis, profile, target_role)
            score = fut_score.result()
            role_analysis = fut_role.result()

        topics = []
        for s in profile.get("skills", [])[:6]:
            if s not in topics:
                topics.append(s)
        for p in profile.get("projects", [])[:4]:
            topics.append(p.get("title") or p.get("name") or "Project")
        for i in profile.get("internships", [])[:2]:
            topics.append(f"{i.get('company', 'Internship')} Experience")
        for c in profile.get("certifications", [])[:2]:
            topics.append(c if isinstance(c, str) else c.get("name", "Certification"))

        profile["total_projects"] = len(profile.get("projects", []))
        summary = {
            "skills_count": len(profile.get("skills", [])),
            "projects_count": len(profile.get("projects", [])),
            "total_projects": len(profile.get("projects", [])),
            "internships_count": len(profile.get("internships", [])),
            "certifications_count": len(profile.get("certifications", [])),
            "education_count": len(profile.get("education", [])),
            "topics": topics[:10]
        }

        ats_score = score.get("ats_score", score.get("overall_score", 85))
        is_general_role = not target_role or target_role.strip().lower() in ["general", "none", "n/a", ""]
        role_match_score = None if is_general_role else role_analysis.get("role_match_score", 75)
        score_grade = "Exceptional" if ats_score >= 80 else ("Strong" if ats_score >= 65 else "Moderate")
        grade_color = "#10b981" if ats_score >= 80 else ("#06b6d4" if ats_score >= 65 else "#eab308")

        contact_info = profile.get("contact_info") or gemini_service.extract_contact_info(text_or_err, hyperlinks=meta.get("extracted_hyperlinks"))
        categorized_skills = profile.get("categorized_skills") or gemini_service.categorize_technical_skills(text_or_err, profile.get("skills", []))
        career_domain = profile.get("career_domain") or gemini_service.detect_career_domain(text_or_err)
        project_consistency = profile.get("project_consistency") or gemini_service.check_project_consistency(profile.get("projects", []))
        experience_counts = profile.get("experience_counts") or {
            "projects": len(profile.get("projects", [])),
            "internships": len(profile.get("internships", [])),
            "professional_employment": len(profile.get("experience", [])),
            "research": 0,
            "leadership": len(profile.get("leadership", []))
        }

        # 4 Core Assessment Pillars calculated objectively
        pillars = gemini_service.calculate_pillar_metrics(profile, text_or_err, ats_score)

        # AI Executive Summary tailored specifically to candidate's verified record
        exec_summary = gemini_service.generate_executive_summary(
            profile,
            contact_info,
            categorized_skills,
            profile.get("projects", []),
            profile.get("internships", []),
            profile.get("education", []),
            profile.get("leadership", []),
            text_or_err,
            target_role=target_role
        )

        # Exactly 3 evidence-based quick fixes addressing distinct real areas
        actionable_fixes = gemini_service.generate_evidence_based_quick_fixes(
            profile,
            contact_info,
            profile.get("projects", []),
            profile.get("internships", []),
            text_or_err
        )

        # Keyword matching handling general readiness vs specific role
        if is_general_role:
            matched_kw = categorized_skills.get("all", [])[:8]
            missing_kw = ["System Design Fundamentals", "Production CI/CD Pipelines", "Automated Testing Frameworks", "Containerization Architecture"]
        else:
            matched_kw = role_analysis.get("strong_evidence", [])
            missing_kw = role_analysis.get("recommended_skills_to_learn") or [
                k.replace("(Not evidenced)", "").strip() for k in role_analysis.get("needs_more_evidence", [])
            ]

        analysis = {
            "ats_score": ats_score,
            "score_grade": score_grade,
            "grade_color": grade_color,
            "role_match_pct": role_match_score,
            "target_role": target_role,
            "career_domain": career_domain,
            "contact_info": contact_info,
            "experience_counts": experience_counts,
            "project_consistency": project_consistency,
            "verdict": exec_summary,
            "metrics": {
                "skills_count": len(categorized_skills.get("all", profile.get("skills", []))),
                "projects_count": experience_counts.get("projects", len(profile.get("projects", []))),
                "internships_count": experience_counts.get("internships", len(profile.get("internships", []))),
                "employment_count": experience_counts.get("professional_employment", len(profile.get("experience", []))),
                "education_count": len(profile.get("education", [])),
                "ats_compatibility": pillars["ats_compatibility"],
                "skills_depth": pillars["skills_depth"],
                "experience_impact": pillars["experience_impact"],
                "education_strength": pillars["education_strength"]
            },
            "categorized_skills": categorized_skills,
            "role_matching": {
                "is_general": is_general_role,
                "matched_keywords": matched_kw,
                "missing_keywords": missing_kw
            },
            "strengths": score.get("strengths") or [
                f"Strong competencies in {', '.join(categorized_skills.get('all', [])[:4])}",
                f"Verified portfolio of {len(profile.get('projects', []))} technical projects"
            ],
            "actionable_fixes": actionable_fixes,
            "recommended_skills": missing_kw[:6],
            "suggested_improvements": actionable_fixes
        }

        self.send_json_response({
            "status": "success",
            "filename": filename,
            "file_size": meta.get("file_size_bytes", len(file_bytes)),
            "profile": profile,
            "summary": summary,
            "score": score,
            "role_analysis": role_analysis,
            "analysis": analysis
        })

    def handle_generate_resume_questions(self):
        payload = self.read_json_body()
        profile = payload.get("profile", {})
        count = int(payload.get("count", 10))
        diff = payload.get("difficulty", "medium")
        mode = payload.get("answerMode", "text")
        adaptive = bool(payload.get("adaptive", True))

        res = gemini_service.generateHRInterviewQuestions(
            mode="resume",
            resume_context=profile,
            count=count,
            difficulty=diff
        )
        questions = res.get("questions", [])
        out_qs = []
        for i, q in enumerate(questions):
            q_text = q.get("text") or q.get("question")
            out_qs.append({
                "id": i + 1,
                "tier": diff,
                "type": "Resume-Based HR",
                "topic": q.get("topic", "Resume Experience"),
                "text": q_text,
                "question": q_text,
                "resume_source": q.get("source", "Candidate Resume Profile"),
                "focus": "Validate documented project depth and technical contributions"
            })

        self.send_json_response({
            "status": "success",
            "count": len(out_qs),
            "difficulty": diff,
            "questions": out_qs
        })

    def handle_evaluate_resume_answer(self):
        payload = self.read_json_body()
        q_obj = payload.get("question", {})
        ans = payload.get("answer", "") or payload.get("answer_text", "")
        profile = payload.get("profile", {})
        diff = payload.get("difficulty", "medium")
        mode = payload.get("answerMode", "text")
        speech_signals = payload.get("speech_signals", {})
        adaptive = bool(payload.get("adaptive_enabled", True))

        q_text = q_obj.get("question") if isinstance(q_obj, dict) else str(q_obj)
        context = {
            "profile": profile,
            "topic": q_obj.get("topic", "Resume Experience") if isinstance(q_obj, dict) else "Resume Experience",
            "difficulty": diff,
            "speech_signals": speech_signals
        }

        eval_result = gemini_service.evaluateInterviewAnswer(
            question=q_text,
            user_answer=ans,
            context=context,
            mode=mode
        )

        overall = float(eval_result.get("overall_score", 0.0 if gemini_service.is_meaningless_or_gibberish(ans, q_text) else 7.5))
        is_zero = (overall == 0.0) or gemini_service.is_meaningless_or_gibberish(ans, q_text)
        eval_result["scores"] = {
            "relevance": 0.0 if is_zero else eval_result.get("relevance", 8.0),
            "clarity": 0.0 if is_zero else eval_result.get("clarity", 8.0),
            "completeness": 0.0 if is_zero else eval_result.get("completeness", 7.0),
            "communication": 0.0 if is_zero else eval_result.get("communication", 8.0),
            "structure": 0.0 if is_zero else eval_result.get("structure", 7.5),
            "professionalism": 0.0 if is_zero else eval_result.get("professionalism", 8.0),
            "overall": 0.0 if is_zero else overall
        }
        eval_result["feedback"] = {
            "whatWentWell": eval_result.get("strengths", []),
            "whatCanBeImproved": eval_result.get("improvements", []),
            "missingPoints": eval_result.get("missing_points", []),
            "specificFeedback": eval_result.get("feedback", ""),
            "suggestedAnswer": eval_result.get("better_answer_structure", "")
        }

        adaptive_followup = None
        topic = q_obj.get("topic", "Skill") if isinstance(q_obj, dict) else "Skill"
        if adaptive and (overall < 7.0 or len(ans.split()) < 20):
            adaptive_followup = {
                "question": f"Could you elaborate more specifically on how you applied {topic} in your documented project, especially when tackling errors or performance issues?",
                "topic": topic,
                "reason": "Clarifying depth of practical execution and technical understanding."
            }
        eval_result["adaptive_followup"] = adaptive_followup

        self.send_json_response(eval_result)

    def handle_resume_interview_report(self):
        payload = self.read_json_body()
        answers = payload.get("answers", [])
        profile = payload.get("profile", {})
        filename = payload.get("filename", "resume.pdf")
        diff = payload.get("difficulty", "medium")

        report = gemini_service.generateFinalInterviewReport(
            evaluations=answers,
            role="Resume-Based Candidate Assessment",
            domain="Resume Verification",
            difficulty=diff,
            resume_context=profile
        )

        report["date_str"] = time.strftime("%d %b %Y, %I:%M %p")
        report["total_questions"] = len(answers)
        report["difficulty"] = diff
        report["category_scores"] = {
            "technical_knowledge": report.get("technical_knowledge", 80),
            "problem_solving": report.get("problem_solving", 75),
            "communication": report.get("communication", 80),
            "answer_relevance": report.get("answer_relevance", 85),
            "answer_completeness": report.get("answer_completeness", 75)
        }

        history_file = os.path.join(DIRECTORY, "interview_history.json")
        history = []
        if os.path.exists(history_file):
            try:
                with open(history_file, "r", encoding="utf-8") as f:
                    history = json.load(f)
            except Exception:
                history = []

        history_item = {
            "type": "Resume-Based Interview",
            "resume_filename": filename,
            "date_str": report.get("date_str", time.strftime("%d %b %Y")),
            "questions_count": len(answers),
            "difficulty": diff.title(),
            "overall_score": report.get("overall_score", 80),
            "report": report,
            "timestamp": time.time()
        }
        history.insert(0, history_item)

        try:
            with open(history_file, "w", encoding="utf-8") as f:
                json.dump(history[:50], f, indent=2)
        except Exception as e:
            print(f"[History Save Error]: {e}", file=sys.stderr)

        self.send_json_response(report)

    def handle_generate_tech_question(self):
        t_start = time.perf_counter()
        payload = self.read_json_body()
        selected_topics = payload.get("selected_topics") or []
        diff = payload.get("difficulty") or "Medium"
        answers = payload.get("answers") or []
        current_idx = int(payload.get("current_question_index", len(answers)))
        resume_profile = payload.get("resume_data") or {}
        has_resume = bool(resume_profile and (resume_profile.get("skills") or resume_profile.get("projects")))

        api_key, provider = get_configured_ai_key()

        # Section: Choose accurate topic key based on candidate's track
        if selected_topics:
            target_topic_key = tech_interview_service.select_next_topic(selected_topics, answers, has_resume, current_idx)
        else:
            raw_top = (payload.get("topic") or payload.get("domain") or "programming").lower()
            target_topic_key = raw_top

        payload["selected_topics"] = selected_topics or [target_topic_key]
        payload["current_question_index"] = current_idx

        session_id = payload.get("session_id") or "default_session"
        for aq in payload.get("asked_questions", []):
            if aq:
                tech_interview_service.SESSION_ASKED_QUESTIONS[session_id].add(aq)

        question_obj = tech_interview_service.generateTechQuestion(payload, api_key=api_key, provider=provider)
        if not question_obj or not question_obj.get("question"):
            topic_name = tech_interview_service.TOPIC_CATALOG.get(target_topic_key, {}).get("name", target_topic_key.title())
            res = gemini_service.generateTechnicalInterviewQuestions(
                domain=topic_name,
                difficulty=diff,
                count=3,
                previous_answers=answers
            )
            questions = res.get("questions", [])
            chosen_q = None
            all_asked = set(tech_interview_service.SESSION_ASKED_QUESTIONS[session_id])
            for a in answers:
                for k in ("question", "text", "q"):
                    if a.get(k):
                        all_asked.add(a[k].strip().lower())

            for cand in questions:
                q_text = cand.get("question", "").strip()
                if q_text and q_text.lower() not in all_asked and not any(tech_interview_service.are_questions_semantically_similar(q_text, aq) for aq in all_asked):
                    chosen_q = cand
                    break

            if chosen_q:
                question_obj = {
                    "id": f"tech-{target_topic_key[:4]}-{len(answers) + 1}",
                    "question": chosen_q.get("question"),
                    "topic": topic_name,
                    "topic_key": target_topic_key,
                    "subtopic": chosen_q.get("topic", topic_name),
                    "difficulty": chosen_q.get("difficulty", diff),
                    "questionType": "conceptual",
                    "expectedConcepts": [topic_name, "Core Concepts", "Implementation Trade-offs"],
                    "idealAnswer": "Clear, technically accurate explanation covering the definition, working mechanism, and practical edge cases.",
                    "evaluationCriteria": ["Technical Accuracy", "Clarity", "Completeness"]
                }
            else:
                question_obj = tech_interview_service.synthesize_curated_question(
                    target_topic_key, diff.lower(), answers, current_idx, resume_profile, all_asked
                )

        if question_obj and question_obj.get("question"):
            tech_interview_service.SESSION_ASKED_QUESTIONS[session_id].add(question_obj["question"])

        elapsed_ms = round((time.perf_counter() - t_start) * 1000, 1)
        self.send_json_response({
            "status": "success",
            "question": question_obj,
            "timing_ms": elapsed_ms
        })

    def handle_evaluate_tech_answer(self):
        payload = self.read_json_body()
        q_obj = payload.get("question", {})
        ans = (payload.get("answer") or "").strip()
        session_state = payload.get("session_state", {})
        mode = payload.get("mode", "text")
        speech_signals = payload.get("speech_signals", {})

        q_text = q_obj.get("question") if isinstance(q_obj, dict) else str(q_obj)
        context = {
            "topic": q_obj.get("topic") if isinstance(q_obj, dict) else "Technical",
            "difficulty": q_obj.get("difficulty") if isinstance(q_obj, dict) else "Medium",
            "speech_signals": speech_signals
        }

        # Empty answer check
        if not ans:
            empty_ma = gemini_service.synthesize_model_answer(q_text)
            self.send_json_response({
                "status": "success",
                "overallScore": 0.0,
                "overall_score": 0.0,
                "scores": {
                    "technicalCorrectness": 0.0,
                    "conceptualUnderstanding": 0.0,
                    "completeness": 0.0,
                    "relevance": 0.0,
                    "problemSolving": 0.0,
                    "clarity": 0.0,
                    "communication": "N/A" if mode == "text" else 0.0,
                    "confidence": "N/A" if mode == "text" else 0.0,
                    "overallScore": 0.0
                },
                "strengths": [],
                "weaknesses": ["No answer was submitted."],
                "missingConcepts": ["A complete technical answer explaining the concept."],
                "improvement": "Please provide an answer to receive an evaluation.",
                "betterApproach": (
                    f"📌 Simple Definition: {empty_ma.get('definition', '')}\n"
                    f"⚙️ Technical Mechanism: {empty_ma.get('technical_mechanism', '')}\n"
                    f"💡 Practical Example: {empty_ma.get('practical_example', '')}\n"
                    f"🎯 Interview-Ready Answer: {empty_ma.get('interview_ready_answer', '')}"
                ),
                "model_answer": empty_ma,
                "feedback": "No answer was submitted. Review the model explanation below to learn this concept.",
                "is_weak": True
            })
            return

        gem_eval = gemini_service.evaluateInterviewAnswer(
            question=q_text,
            user_answer=ans,
            context=context,
            mode=mode
        )

        is_meaningless = gemini_service.is_meaningless_or_gibberish(ans, q_text)
        overall = 0.0 if is_meaningless else float(gem_eval.get("overall_score", 0.0))
        is_zero = (overall == 0.0) or is_meaningless

        model_ans = gem_eval.get("model_answer")
        if not model_ans or not isinstance(model_ans, dict):
            model_ans = gemini_service.synthesize_model_answer(q_text)

        tech_eval = {
            "status": "success",
            "overallScore": 0.0 if is_zero else overall,
            "overall_score": 0.0 if is_zero else overall,
            "scores": {
                "technicalCorrectness": 0.0 if is_zero else float(gem_eval.get("technical_accuracy", 0.0)),
                "conceptualUnderstanding": 0.0 if is_zero else float(gem_eval.get("clarity", 0.0)),
                "completeness": 0.0 if is_zero else float(gem_eval.get("completeness", 0.0)),
                "relevance": 0.0 if is_zero else float(gem_eval.get("relevance", 0.0)),
                "problemSolving": 0.0 if is_zero else float(gem_eval.get("problemSolving", 0.0)),
                "clarity": 0.0 if is_zero else float(gem_eval.get("clarity", 0.0)),
                "communication": "N/A" if mode == "text" else (0.0 if is_zero else float(gem_eval.get("communication", 0.0))),
                "confidence": "N/A" if mode == "text" else (0.0 if is_zero else float(gem_eval.get("confidence", 0.0))),
                "overallScore": 0.0 if is_zero else overall
            },
            "strengths": [] if is_zero else gem_eval.get("strengths", []),
            "weaknesses": ["The submitted answer does not contain relevant technical explanation for this question."] if is_zero else gem_eval.get("mistakes", gem_eval.get("improvements", [])),
            "missingConcepts": ["A valid technical explanation addressing the question."] if is_zero else gem_eval.get("missing_points", []),
            "improvement": "Review the concept definition, explain how it operates internally, and provide a concrete practical example." if is_zero else (gem_eval.get("improvements", ["Provide a structured technical explanation."])[0] if gem_eval.get("improvements") else "Provide a structured technical explanation."),
            "betterApproach": (
                f"📌 Simple Definition: {model_ans.get('definition', '')}\n"
                f"⚙️ Technical Mechanism: {model_ans.get('technical_mechanism', '')}\n"
                f"💡 Practical Example: {model_ans.get('practical_example', '')}\n"
                f"🎯 Interview-Ready Answer: {model_ans.get('interview_ready_answer', '')}"
            ),
            "model_answer": model_ans,
            "feedback": "No marks awarded (0/10). The response was empty, random characters, or irrelevant to the question." if is_zero else gem_eval.get("feedback", ""),
            "is_weak": bool(overall < 5.0)
        }

        self.send_json_response(tech_eval)

    def handle_run_code(self):
        payload = self.read_json_body()
        problem = payload.get("problem", {})
        code = payload.get("code", "")
        language = payload.get("language", "python")

        result = tech_interview_service.runCodeEvaluation(problem, code, language)
        self.send_json_response(result)

    def handle_tech_interview_report(self):
        payload = self.read_json_body()
        answers = payload.get("answers", [])
        selected_topics = payload.get("selected_topics", ["Technical"])
        diff = payload.get("difficulty", "Medium")

        report = gemini_service.generateFinalInterviewReport(
            evaluations=answers,
            role="Software Engineer",
            domain=", ".join(selected_topics) if isinstance(selected_topics, list) else str(selected_topics),
            difficulty=diff
        )

        report["date_str"] = time.strftime("%d %b %Y, %I:%M %p")
        report["total_questions"] = len(answers)
        report["difficulty"] = diff
        report["category_scores"] = {
            "technical_knowledge": report.get("technical_knowledge", 0),
            "problem_solving": report.get("problem_solving", 0),
            "communication": report.get("communication", 0),
            "answer_relevance": report.get("answer_relevance", 0),
            "answer_completeness": report.get("answer_completeness", 0)
        }

        history_file = os.path.join(DIRECTORY, "interview_history.json")
        history = []
        if os.path.exists(history_file):
            try:
                with open(history_file, "r", encoding="utf-8") as f:
                    history = json.load(f)
            except Exception:
                history = []

        history_item = {
            "type": "Technical Interview",
            "track": selected_topics,
            "date_str": report.get("date_str"),
            "questions_count": len(answers),
            "difficulty": diff,
            "overall_score": report.get("overall_score", 0),
            "report": report,
            "timestamp": time.time()
        }
        history.insert(0, history_item)

        try:
            with open(history_file, "w", encoding="utf-8") as f:
                json.dump(history[:50], f, indent=2)
        except Exception as e:
            print(f"[Tech History Save Error]: {e}", file=sys.stderr)

        self.send_json_response(report)

    def handle_auth_forgot_password(self):
        load_env_file()
        import secrets
        import hashlib

        payload = self.read_json_body()
        email = payload.get("email", "").strip().lower()

        if not email or "@" not in email:
            self.send_json_response({"status": "error", "message": "A valid college email address is required."}, 400)
            return

        # Cryptographically secure random token (64 hex characters or URL-safe)
        raw_token = secrets.token_urlsafe(32)
        token_hash = hashlib.sha256(raw_token.encode("utf-8")).hexdigest()
        now = time.time()
        expires_at = now + 900  # 15 minutes expiry

        resets_file = os.path.join(DIRECTORY, "password_resets.json")
        resets = {}
        if os.path.exists(resets_file):
            try:
                with open(resets_file, "r", encoding="utf-8") as f:
                    resets = json.load(f)
            except Exception:
                resets = {}

        # Invalidate any previous active tokens for this email address
        for th, record in list(resets.items()):
            if isinstance(record, dict) and record.get("email", "").lower() == email:
                resets[th]["used"] = True
                resets[th]["invalidated"] = True

        resets[token_hash] = {
            "email": email,
            "created_at": now,
            "expires_at": expires_at,
            "used": False
        }

        try:
            with open(resets_file, "w", encoding="utf-8") as f:
                json.dump(resets, f, indent=2)
        except Exception as e:
            print(f"[Password Resets Save Error]: {e}", file=sys.stderr)

        # Base URL resolution: check environment variables first
        app_url = (os.environ.get("FRONTEND_BASE_URL") or os.environ.get("APP_URL") or os.environ.get("FRONTEND_URL") or os.environ.get("BASE_URL") or "").strip()
        if app_url:
            base_url = app_url.rstrip("/")
        else:
            host = self.headers.get("Host", f"localhost:{PORT}").strip()
            base_url = f"http://{host}"

        reset_url = f"{base_url}/reset-password?token={raw_token}&email={urllib.parse.quote(email)}"
        local_ip = get_local_ip()
        network_reset_url = f"http://{local_ip}:{PORT}/reset-password?token={raw_token}&email={urllib.parse.quote(email)}"

        # Attempt real SMTP dispatch if env configured
        smtp_server = os.environ.get("SMTP_SERVER", "").strip()
        smtp_user = os.environ.get("SMTP_USER", "").strip()
        smtp_pass = os.environ.get("SMTP_PASS", "").strip()
        smtp_port = int(os.environ.get("SMTP_PORT", 587))
        email_sent = False
        smtp_error = None

        if smtp_server and smtp_user and smtp_pass:
            try:
                import smtplib
                from email.mime.text import MIMEText
                from email.mime.multipart import MIMEMultipart

                msg = MIMEMultipart("alternative")
                msg["Subject"] = "PrepRise Security: Password Reset Request"
                msg["From"] = f"PrepRise Security <{smtp_user}>"
                msg["To"] = email

                html_content = f"""
                <div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; max-width: 520px; margin: 0 auto; padding: 28px 24px; border: 1px solid #e2e8f0; border-radius: 16px; background: #ffffff; color: #1e293b; box-shadow: 0 4px 20px rgba(0,0,0,0.06);">
                  <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 20px;">
                    <span style="font-size: 22px; color: #ec4899;">✦</span>
                    <span style="font-size: 20px; font-weight: 800; color: #0f172a; letter-spacing: -0.3px;">PrepRise Security</span>
                  </div>
                  <h2 style="font-size: 18px; font-weight: 700; color: #0f172a; margin: 0 0 10px 0;">Password Reset Request</h2>
                  <p style="font-size: 14px; line-height: 1.5; color: #475569; margin: 0 0 14px 0;">Hello,</p>
                  <p style="font-size: 14px; line-height: 1.5; color: #475569; margin: 0 0 20px 0;">We received a request to reset the password for your PrepRise account (<strong style="color: #0f172a;">{email}</strong>). Click the button below to set a new password:</p>
                  
                  <div style="margin: 24px 0 20px 0;">
                    <a href="{reset_url}" style="background: linear-gradient(135deg, #f59e0b, #ec4899); color: #ffffff; padding: 13px 30px; border-radius: 9999px; text-decoration: none; font-weight: 700; font-size: 14.5px; display: inline-block; box-shadow: 0 4px 14px rgba(236, 72, 153, 0.35);">Reset My Password &rarr;</a>
                  </div>

                  <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 10px; padding: 12px 14px; margin-top: 18px; font-size: 12.5px; color: #64748b; line-height: 1.5;">
                    <strong>📱 Accessing from a mobile phone or another device on the same Wi-Fi?</strong><br>
                    <a href="{network_reset_url}" style="color: #6366f1; text-decoration: underline; font-weight: 600;">Open using Local Network: {network_reset_url}</a>
                  </div>

                  <p style="font-size: 11.5px; color: #94a3b8; word-break: break-all; margin-top: 18px; line-height: 1.4;">
                    Or copy and paste this link into your browser:<br>
                    <span style="color: #6366f1;">{reset_url}</span>
                  </p>
                  
                  <hr style="border: none; border-top: 1px solid #f1f5f9; margin: 20px 0 14px 0;" />
                  <p style="font-size: 12px; color: #94a3b8; margin: 0;">This link is valid for 15 minutes and can only be used once. If you did not request this password reset, please ignore this email.</p>
                </div>
                """
                msg.attach(MIMEText(html_content, "html"))

                if smtp_port == 465:
                    with smtplib.SMTP_SSL(smtp_server, smtp_port, timeout=30) as s:
                        s.login(smtp_user, smtp_pass)
                        s.sendmail(smtp_user, [email], msg.as_string())
                else:
                    with smtplib.SMTP(smtp_server, smtp_port, timeout=30) as s:
                        s.starttls()
                        s.login(smtp_user, smtp_pass)
                        s.sendmail(smtp_user, [email], msg.as_string())
                email_sent = True
            except Exception as e:
                smtp_error = str(e)
                print(f"[SMTP Dispatch Error]: {e}", file=sys.stderr)

        generic_success_msg = "If an account exists with this email, a password reset link has been sent. Please check your inbox and spam folder."

        if email_sent:
            self.send_json_response({
                "status": "success",
                "email_sent": True,
                "message": generic_success_msg,
                "expires_in_minutes": 15
            })
        elif smtp_error:
            clean_err = "Authentication failed. Please verify your Gmail App Password." if any(x in str(smtp_error) for x in ["535", "Username and Password not accepted"]) else "Could not connect to Gmail SMTP server."
            self.send_json_response({
                "status": "error",
                "email_sent": False,
                "smtp_configured": True,
                "message": f"Failed to deliver reset email: {clean_err}"
            }, 500)
        else:
            self.send_json_response({
                "status": "success",
                "email_sent": False,
                "smtp_configured": False,
                "reset_url": reset_url,
                "message": generic_success_msg,
                "expires_in_minutes": 15
            })

    def _lookup_reset_token(self, token_str):
        import hashlib
        if not token_str:
            return None, "Token is required"

        resets_file = os.path.join(DIRECTORY, "password_resets.json")
        resets = {}
        if os.path.exists(resets_file):
            try:
                with open(resets_file, "r", encoding="utf-8") as f:
                    resets = json.load(f)
            except Exception:
                resets = {}

        token_hash = hashlib.sha256(token_str.encode("utf-8")).hexdigest()
        item = resets.get(token_hash) or resets.get(token_str)
        lookup_key = token_hash if token_hash in resets else (token_str if token_str in resets else None)

        if not item or not lookup_key:
            return None, "Invalid or revoked password reset link"

        if item.get("used"):
            return None, "This password reset link has already been used"

        if time.time() > item.get("expires_at", 0):
            return None, "This password reset link has expired (15-minute security limit)"

        return (lookup_key, item), None

    def handle_auth_validate_reset_token(self):
        payload = self.read_json_body()
        token = payload.get("token", "").strip()
        result, err = self._lookup_reset_token(token)
        if err or not result:
            self.send_json_response({"valid": False, "error": err or "Invalid token"}, 400)
            return
        _, item = result
        self.send_json_response({"valid": True, "email": item.get("email", "")})

    def handle_auth_verify_reset_token(self, parsed):
        qs = urllib.parse.parse_qs(parsed.query)
        token = qs.get("token", [""])[0]
        result, err = self._lookup_reset_token(token)
        if err or not result:
            self.send_json_response({"valid": False, "error": err or "Invalid token"}, 400)
            return
        _, item = result
        self.send_json_response({"valid": True, "email": item.get("email", "")})

    def handle_auth_reset_password(self):
        payload = self.read_json_body()
        token = payload.get("token", "").strip()
        new_password = payload.get("new_password", "").strip()
        email = payload.get("email", "").strip().lower()

        if not token or not new_password:
            self.send_json_response({"status": "error", "message": "Token and new password are required."}, 400)
            return

        if len(new_password) < 6:
            self.send_json_response({"status": "error", "message": "Password must be at least 6 characters long."}, 400)
            return

        result, err = self._lookup_reset_token(token)
        if err or not result:
            self.send_json_response({"status": "error", "message": err or "Invalid or expired reset token."}, 400)
            return

        lookup_key, item = result
        target_email = item.get("email", email).lower()

        users = load_users_db()
        pwd_hash = hash_password_secure(new_password)

        if target_email not in users:
            users[target_email] = {
                "email": target_email,
                "name": target_email.split("@")[0].title(),
                "created_at": time.time()
            }
        users[target_email]["password_hash"] = pwd_hash
        users[target_email]["updated_at"] = time.time()

        try:
            save_users_db(users)
        except Exception as e:
            print(f"[Users Save Error]: {e}", file=sys.stderr)

        # Invalidate and delete used reset token
        resets_file = os.path.join(DIRECTORY, "password_resets.json")
        try:
            with open(resets_file, "r", encoding="utf-8") as f:
                resets = json.load(f)
            if lookup_key in resets:
                resets[lookup_key]["used"] = True
                resets.pop(lookup_key, None)
            with open(resets_file, "w", encoding="utf-8") as f:
                json.dump(resets, f, indent=2)
        except Exception:
            pass

        self.send_json_response({
            "status": "success",
            "message": "Password updated successfully! You can now sign in with your new password.",
            "email": target_email
        })

    def handle_google_client_id(self):
        """Return the Google OAuth Client ID from the .env file so the frontend can use it."""
        load_env_file()
        client_id = os.environ.get("GOOGLE_CLIENT_ID", "")
        self.send_json_response({
            "client_id": client_id,
            "configured": bool(client_id and len(client_id) > 10)
        })

    def handle_google_signin(self):
        """
        Handle Google Sign-In: Authenticate user using Google's official ID Token verification.
        Validates token signature, audience matching GOOGLE_CLIENT_ID, issuer, expiry,
        and verified email claim. Never trusts raw unverified frontend data.
        """
        payload = self.read_json_body()
        token = (payload.get("credential") or payload.get("id_token") or payload.get("token") or "").strip()
        access_token = (payload.get("access_token") or "").strip()

        print(f"[Google SignIn] Received auth request with token_len={len(token)}, access_token_len={len(access_token)}")

        if not token and not access_token:
            self.send_json_response({
                "status": "error",
                "message": "Missing Google authentication token. Please sign in with Google."
            }, 401)
            return

        expected_client_id = os.environ.get("GOOGLE_CLIENT_ID", "").strip()
        if not expected_client_id:
            load_env_file()
            expected_client_id = os.environ.get("GOOGLE_CLIENT_ID", "").strip()

        idinfo = None
        # 1. Verify Google ID Token (JWT)
        if token:
            # Primary: Verify via official google-auth library
            try:
                from google.oauth2 import id_token
                from google.auth.transport import requests as google_requests
                idinfo = id_token.verify_oauth2_token(
                    token,
                    google_requests.Request(),
                    expected_client_id if expected_client_id else None
                )
            except Exception as e_sdk:
                # Fallback: Verify via Google's tokeninfo API endpoint
                try:
                    verify_url = f"https://oauth2.googleapis.com/tokeninfo?id_token={urllib.parse.quote(token)}"
                    req = urllib.request.Request(verify_url, headers={"User-Agent": "PrepRise-Auth/1.0"})
                    with urllib.request.urlopen(req, timeout=10) as resp:
                        idinfo = json.loads(resp.read().decode("utf-8"))
                except Exception as e_http:
                    print(f"[Google Auth Verification Failed]: SDK error: {e_sdk}, HTTP error: {e_http}", file=sys.stderr)
                    self.send_json_response({
                        "status": "error",
                        "message": "Google authentication failed: Invalid, expired, or manipulated ID token."
                    }, 401)
                    return
        elif access_token:
            # 2. Verify Google Access Token via Google userinfo endpoint
            try:
                userinfo_url = "https://www.googleapis.com/oauth2/v3/userinfo"
                req = urllib.request.Request(userinfo_url, headers={"Authorization": f"Bearer {access_token}"})
                with urllib.request.urlopen(req, timeout=10) as resp:
                    idinfo = json.loads(resp.read().decode("utf-8"))
            except Exception as e_access:
                print(f"[Google Access Token Verification Failed]: {e_access}", file=sys.stderr)
                self.send_json_response({
                    "status": "error",
                    "message": "Invalid Google access token."
                }, 401)
                return

        if not idinfo:
            self.send_json_response({"status": "error", "message": "Failed to decode verified Google identity."}, 401)
            return

        # Check issuer if present
        iss = idinfo.get("iss", "")
        if iss and iss not in ["accounts.google.com", "https://accounts.google.com"]:
            self.send_json_response({"status": "error", "message": "Invalid token issuer."}, 401)
            return

        # Check audience if client ID is configured and present in idinfo
        aud = idinfo.get("aud", "")
        if expected_client_id and aud and aud != expected_client_id:
            print(f"[Google Auth Warning]: aud ({aud}) != expected ({expected_client_id})", file=sys.stderr)
            self.send_json_response({"status": "error", "message": "Token was not issued for this application."}, 401)
            return

        # Check expiration
        exp = idinfo.get("exp", 0)
        if exp and float(exp) < time.time():
            self.send_json_response({"status": "error", "message": "Google token has expired. Please sign in again."}, 401)
            return

        # Extract verified user claims
        email = idinfo.get("email", "").strip().lower()
        if not email:
            self.send_json_response({"status": "error", "message": "Google account did not provide a verified email."}, 400)
            return

        sub = idinfo.get("sub", "")
        name = idinfo.get("name", "") or email.split("@")[0]
        picture = idinfo.get("picture", "")
        email_verified = idinfo.get("email_verified", True)

        if not email_verified:
            self.send_json_response({"status": "error", "message": "Google email address is not verified by Google."}, 401)
            return

        # Secure user persistence and session management
        users = load_users_db()

        is_new_user = email not in users
        if is_new_user:
            users[email] = {
                "id": sub or str(uuid.uuid4()),
                "sub": sub,
                "email": email,
                "created_at": time.time()
            }

        session_token = create_user_session(email)

        users[email]["sub"] = sub or users[email].get("sub", "")
        users[email]["name"] = name or users[email].get("name", email.split("@")[0])
        users[email]["google_picture"] = picture
        users[email]["auth_provider"] = "google"
        users[email]["email_verified"] = True
        users[email]["last_google_signin"] = time.time()
        users[email]["session_token"] = session_token
        users[email]["updated_at"] = time.time()

        try:
            save_users_db(users)
        except Exception as e:
            print(f"[Google SignIn Save Error]: {e}", file=sys.stderr)

        print(f"[Google Sign-In SUCCESS]: Verified user {email} ({name}, sub: {sub})")

        cookie_header = f"preprise_session={session_token}; Path=/; HttpOnly; SameSite=Lax; Max-Age=604800"
        degree = users[email].get("degree") or ""
        department = users[email].get("department") or (normalize_department(degree) if degree else "")
        user_response = {
            "id": sub or users[email].get("id", ""),
            "sub": sub,
            "email": email,
            "name": users[email].get("name", name),
            "username": users[email].get("username") or users[email].get("name", name),
            "picture": picture,
            "degree": degree,
            "department": department,
            "auth_provider": "google",
            "is_new_user": is_new_user
        }

        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Set-Cookie", cookie_header)
        self.send_header("Access-Control-Allow-Origin", "*")
        body_bytes = json.dumps({
            "status": "success",
            "message": f"Successfully authenticated with Google as {name}",
            "token": session_token,
            "user": user_response,
            "profile": user_response
        }).encode("utf-8")
        self.send_header("Content-Length", str(len(body_bytes)))
        self.end_headers()
        self.wfile.write(body_bytes)

    def handle_auth_register(self):
        payload = self.read_json_body()
        username = (payload.get("username") or payload.get("name") or "").strip()
        email = (payload.get("email") or "").strip().lower()
        password = payload.get("password") or ""
        degree = (payload.get("degree") or "").strip()
        department = (payload.get("department") or "").strip()

        if not username:
            self.send_json_response({"status": "error", "message": "Username is required."}, 400)
            return
        if not email or "@" not in email or "." not in email:
            self.send_json_response({"status": "error", "message": "A valid college email address is required."}, 400)
            return
        if not password or len(password) < 6:
            self.send_json_response({"status": "error", "message": "Password must be at least 6 characters long."}, 400)
            return
        if not degree:
            self.send_json_response({"status": "error", "message": "Please select what you are currently studying."}, 400)
            return

        users = load_users_db()

        if email in users:
            self.send_json_response({"status": "error", "message": "An account with this email already exists. Please sign in."}, 400)
            return

        pwd_hash = hash_password_secure(password)
        norm_dept = normalize_department(degree, department)
        user_id = f"usr_{secrets.token_hex(8)}"
        now = time.time()

        users[email] = {
            "id": user_id,
            "name": username,
            "username": username,
            "email": email,
            "password_hash": pwd_hash,
            "degree": degree,
            "department": norm_dept,
            "created_at": now,
            "updated_at": now
        }

        try:
            save_users_db(users)
        except Exception as e:
            self.send_json_response({"status": "error", "message": f"Failed to save account: {e}"}, 500)
            return

        token = create_user_session(email)

        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Set-Cookie", f"preprise_session={token}; Path=/; HttpOnly; SameSite=Lax; Max-Age=604800")
        self.send_header("Access-Control-Allow-Origin", "*")
        body_bytes = json.dumps({
            "status": "success",
            "message": f"Account created successfully! Welcome, {username}!",
            "token": token,
            "user": {
                "id": user_id,
                "name": username,
                "username": username,
                "email": email,
                "degree": degree,
                "department": norm_dept
            }
        }).encode("utf-8")
        self.send_header("Content-Length", str(len(body_bytes)))
        self.end_headers()
        self.wfile.write(body_bytes)

    def handle_auth_login(self):
        payload = self.read_json_body()
        email = (payload.get("email") or "").strip().lower()
        password = payload.get("password") or ""

        if not email or not password:
            self.send_json_response({"status": "error", "message": "Email and password are required."}, 400)
            return

        users = load_users_db()

        if email not in users:
            self.send_json_response({"status": "error", "message": "No account found with this email. Please sign up first."}, 401)
            return

        user = users[email]
        stored_hash = user.get("password_hash")
        if not stored_hash:
            self.send_json_response({"status": "error", "message": "This account uses Google Sign-In. Please continue with Google."}, 401)
            return

        if not verify_password_secure(password, stored_hash):
            self.send_json_response({"status": "error", "message": "Incorrect password. Please try again."}, 401)
            return

        # Transparently upgrade legacy unsalted SHA-256 hash to PBKDF2
        if not stored_hash.startswith("pbkdf2_sha256$"):
            users[email]["password_hash"] = hash_password_secure(password)
            users[email]["updated_at"] = time.time()
            try:
                save_users_db(users)
            except Exception:
                pass

        token = create_user_session(email)
        degree = user.get("degree") or ""
        department = user.get("department") or (normalize_department(degree) if degree else "")

        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Set-Cookie", f"preprise_session={token}; Path=/; HttpOnly; SameSite=Lax; Max-Age=604800")
        self.send_header("Access-Control-Allow-Origin", "*")
        body_bytes = json.dumps({
            "status": "success",
            "message": f"Welcome back, {user.get('name', email)}!",
            "token": token,
            "user": {
                "id": user.get("id") or f"usr_{email[:6]}",
                "name": user.get("name", email.split("@")[0].title()),
                "username": user.get("username") or user.get("name", email.split("@")[0].title()),
                "email": email,
                "degree": degree,
                "department": department
            }
        }).encode("utf-8")
        self.send_header("Content-Length", str(len(body_bytes)))
        self.end_headers()
        self.wfile.write(body_bytes)

    def handle_auth_logout(self):
        payload = self.read_json_body()
        token = (payload.get("token") or self.extract_session_token()).strip()
        revoke_user_session(token)
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Set-Cookie", "preprise_session=; Path=/; HttpOnly; SameSite=Lax; Max-Age=0")
        self.send_header("Access-Control-Allow-Origin", "*")
        body_bytes = json.dumps({"status": "success", "message": "Logged out successfully."}).encode("utf-8")
        self.send_header("Content-Length", str(len(body_bytes)))
        self.end_headers()
        self.wfile.write(body_bytes)

    def handle_auth_me(self, parsed):
        email, user = self.get_authenticated_user(parsed)
        if not email or not user:
            self.send_json_response({"status": "error", "code": "AUTH_REQUIRED", "message": "Not authenticated or session expired."}, 401)
            return

        degree = user.get("degree") or ""
        department = user.get("department") or (normalize_department(degree) if degree else "")
        self.send_json_response({
            "status": "success",
            "user": {
                "id": user.get("id"),
                "name": user.get("name"),
                "username": user.get("username") or user.get("name"),
                "email": email,
                "degree": degree,
                "department": department,
                "college": user.get("college", ""),
                "grad_year": user.get("grad_year", ""),
                "target_role": user.get("target_role", "")
            }
        })

    def handle_auth_update_profile(self):
        payload = self.read_json_body()
        email = getattr(self, "current_user_email", None)
        if not email:
            self.send_json_response({"status": "error", "message": "Authentication required."}, 401)
            return
        degree = (payload.get("degree") or "").strip()
        department = (payload.get("department") or "").strip()

        users = load_users_db()
        if email not in users:
            self.send_json_response({"status": "error", "message": "User not found."}, 404)
            return

        if degree:
            users[email]["degree"] = degree
            users[email]["department"] = normalize_department(degree, department)
        elif department:
            users[email]["department"] = department

        if payload.get("name"):
            users[email]["name"] = payload["name"].strip()

        users[email]["updated_at"] = time.time()

        try:
            save_users_db(users)
        except Exception as e:
            self.send_json_response({"status": "error", "message": str(e)}, 500)
            return

        self.send_json_response({
            "status": "success",
            "message": "Profile updated successfully!",
            "user": {
                "id": users[email].get("id"),
                "name": users[email].get("name"),
                "username": users[email].get("username") or users[email].get("name"),
                "email": email,
                "degree": users[email].get("degree", ""),
                "department": users[email].get("department", "")
            }
        })

    def handle_auth_profile(self):
        payload = self.read_json_body()
        email = getattr(self, "current_user_email", None)
        if not email:
            self.send_json_response({"status": "error", "message": "Authentication required"}, 401)
            return

        users = load_users_db()
        if email not in users:
            self.send_json_response({"status": "error", "message": "User not found"}, 404)
            return

        for key in ["name", "college", "degree", "department", "grad_year", "target_role", "avatar_color"]:
            if key in payload:
                users[email][key] = payload[key]
        if payload.get("degree") and not payload.get("department"):
            users[email]["department"] = normalize_department(payload["degree"])
        elif payload.get("department"):
            users[email]["department"] = normalize_department(payload.get("degree") or payload["department"], payload["department"])
        users[email]["updated_at"] = time.time()

        try:
            save_users_db(users)
        except Exception as e:
            print(f"[Profile Save Error]: {e}", file=sys.stderr)

        safe_profile = {k: v for k, v in users[email].items() if k not in ("password_hash", "session_token")}
        self.send_json_response({
            "status": "success",
            "message": "Profile saved successfully!",
            "profile": safe_profile
        })


def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


class ThreadingHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True

def run_server():
    os.chdir(DIRECTORY)
    port = PORT
    for i, arg in enumerate(sys.argv):
        if (arg == "--port" or arg == "-p") and i + 1 < len(sys.argv):
            try:
                port = int(sys.argv[i + 1])
            except ValueError:
                pass

    ThreadingHTTPServer.allow_reuse_address = True
    local_ip = get_local_ip()

    httpd = None
    for try_port in range(port, port + 10):
        try:
            httpd = ThreadingHTTPServer(("", try_port), PrepRiseRequestHandler)
            port = try_port
            break
        except OSError:
            continue

    if not httpd:
        print(f"Error: Could not bind to any port between {port} and {port + 9}", file=sys.stderr)
        sys.exit(1)

    print()
    print("=======================================================")
    print("  PrepRise Development Server (AI Enabled)")
    print("=======================================================")
    print(f"  >  Local:   http://localhost:{port}/")
    print(f"  >  Network: http://{local_ip}:{port}/")
    print("=======================================================")
    print()

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server...")
        httpd.server_close()


if __name__ == "__main__":
    run_server()
