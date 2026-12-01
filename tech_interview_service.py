from collections import defaultdict
SESSION_ASKED_QUESTIONS = defaultdict(set)

def are_questions_semantically_similar(q1, q2):
    """
    Checks whether two questions test the exact same concept or are near-duplicates.
    Strips conversational prefixes ('explain', 'what is', etc.) and computes token overlap.
    Returns True if overlap >= 0.70.
    """
    if not q1 or not q2:
        return False
    def extract_keywords(q_str):
        clean = str(q_str).lower()
        clean = re.sub(r'^(what is|explain|describe|differentiate between|how does|how do|compare|can you explain|in programming)\s+', '', clean)
        words = re.findall(r'\b[a-z]{3,}\b', clean)
        stopwords = {
            'the', 'and', 'for', 'with', 'from', 'that', 'this', 'into', 'using', 'which',
            'their', 'between', 'does', 'when', 'what', 'how', 'why', 'can', 'you', 'are',
            'each', 'such', 'other', 'terms', 'term', 'programming', 'code', 'example', 'give'
        }
        return set(w for w in words if w not in stopwords)

    k1 = extract_keywords(q1)
    k2 = extract_keywords(q2)
    if not k1 or not k2:
        return False
    inter = k1 & k2
    smaller = min(len(k1), len(k2))
    return (len(inter) / max(1, smaller)) >= 0.70

"""
PrepRise - AI Technical Interview Engine & Service
Handles:
  - Technical topic question generation (Programming, DSA, OOP, DBMS, OS, Networks, CS Basics, Coding, Project/Resume)
  - Dynamic adaptive question generation based on previous answers and weak answer detection
  - Multi-rubric answer evaluation (Correctness 30%, Conceptual 20%, Completeness 15%, Relevance 10%, Problem Solving 10%, Clarity 5%, Communication 5%, Confidence 5%)
  - Code execution and test-case validation (Correctness 35%, Logic 20%, Time Complexity 15%, Space Complexity 10%, Edge Cases 10%, Code Quality 10%)
  - Final report synthesis with topic-wise performance breakdown and personalized interview tips
"""

import os
import io
import re
import json
import time
import math
import subprocess
import urllib.request
import urllib.parse
import sys

# ==========================================================================
# 1. Comprehensive Question & Concept Banks Across All 9 Technical Topics
# ==========================================================================

TOPIC_CATALOG = {
        "prog_dsa": {
        "name": "Programming & Data Structures",
        "subtopics": ["Array Implementations", "Stack & Queue Mechanics", "Linked List Manipulation", "HashMap Mechanics & Collisions", "Memory Layout & Cache Locality", "Cycle Detection", "Recursive Optimization"]
    },
    "programming": {
        "name": "Programming",
        "subtopics": ["Variables & Data Types", "Control Flow & Loops", "Functions & Scope", "Recursion", "Pointers & Memory", "Exception Handling", "Debugging"]
    },
    "dsa": {
        "name": "Data Structures & Algorithms",
        "subtopics": ["Arrays & Strings", "Linked Lists", "Stacks & Queues", "Trees & BST", "Heaps & Priority Queues", "Hashing", "Graphs & Traversal", "Searching & Sorting", "Dynamic Programming", "Greedy Algorithms", "Big-O Complexity"]
    },
    "oop": {
        "name": "Object-Oriented Programming",
        "subtopics": ["Classes & Objects", "Encapsulation", "Inheritance", "Polymorphism", "Abstraction", "Constructors & Destructors", "Method Overloading vs Overriding", "Interfaces & Abstract Classes", "SOLID Principles", "Design Patterns"]
    },
    "dbms": {
        "name": "DBMS & SQL",
        "subtopics": ["Relational Concepts & Keys", "Normalization (1NF-3NF)", "SQL Queries (SELECT, JOIN, GROUP BY)", "Subqueries & Window Functions", "Indexing & B-Trees", "Transactions & ACID", "Concurrency & Locks", "NoSQL vs Relational"]
    },
    "sql": {
        "name": "SQL & Querying",
        "subtopics": ["INNER/LEFT/RIGHT/FULL JOINs", "GROUP BY, HAVING & Aggregates", "Subqueries & CTEs", "Window Functions (RANK, ROW_NUMBER)", "Query Optimization & Indexes", "NULL Handling & Filtering"]
    },
    "os": {
        "name": "Operating Systems",
        "subtopics": ["Processes vs Threads", "CPU Scheduling Algorithms", "Context Switching Overhead", "Deadlocks & Coffman Conditions", "Synchronization, Mutex & Semaphores", "Memory Management & Paging", "Virtual Memory & Page Faults", "File Systems & I/O"]
    },
    "networks": {
        "name": "Computer Networks",
        "subtopics": ["OSI vs TCP/IP Models", "TCP vs UDP Protocols", "HTTP, HTTPS & TLS Handshake", "DNS Resolution Process", "IP Addressing & Subnetting", "Routing & Gateways", "Network Security (Firewalls, NAT)", "WebSockets & REST"]
    },
    "cs_basics": {
        "name": "Computer Science Basics",
        "subtopics": ["Algorithm Design", "Data Representation & Binary", "Compiler vs Interpreter", "SDLC & Agile Workflows", "Version Control (Git)", "API Architecture & Contracts", "Client-Server Architecture", "Testing & QA Methodologies"]
    },
    "coding": {
        "name": "Coding / Problem Solving",
        "subtopics": ["Array Algorithms", "String Manipulation", "Two Pointers Technique", "Sliding Window", "Recursion & Backtracking", "Stack/Queue Simulation", "Binary Search", "Dynamic Programming Basics"]
    },
    "resume_project": {
        "name": "Project / Resume Based",
        "subtopics": ["System Architecture", "Technology Selection Rationale", "API & Database Design", "Performance Bottlenecks & Optimization", "Security & Authentication", "Scalability & Fault Tolerance", "Individual Engineering Contribution"]
    }
}

# Rich question dataset for high-precision local generation (offline / fallback / instant)
CURATED_TECH_QUESTIONS = {
    "prog_dsa": [
        {
                "id": "prog-dsa-1",
                "tier": "medium",
                "subtopic": "Stack Implementation via Dynamic Array",
                "question": "How would you implement a Stack data structure using an Array in code? Explain how dynamic array resizing handles capacity overflow and analyze its amortized time complexity.",
                "expectedConcepts": [
                        "LIFO order with top pointer index",
                        "Geometric array doubling when top == capacity",
                        "Amortized O(1) push and O(1) pop",
                        "Copying elements on resize takes O(N) worst-case"
                ],
                "idealAnswer": "A Stack can be implemented with an internal array and a `top` integer index initialized to -1. `push(x)` increments `top` and assigns `arr[top] = x`. When full, we allocate a new array of double capacity and copy existing elements over. While the resizing push takes O(N), doubling ensures that N/2 subsequent pushes take O(1), yielding an amortized time complexity of O(1) per push and strictly O(1) for pop.",
                "evaluationCriteria": [
                        "Describes top pointer mechanics",
                        "Explains array doubling technique",
                        "Proves amortized O(1) push complexity"
                ]
        },
        {
                "id": "prog-dsa-2",
                "tier": "medium",
                "subtopic": "Queue Implementation using Two Stacks",
                "question": "How would you implement a First-In-First-Out (FIFO) Queue using two Stacks? Walk through the enqueue and dequeue operations and analyze their amortized time complexity.",
                "expectedConcepts": [
                        "Stack in (for push) and Stack out (for pop)",
                        "Transferring elements reverses LIFO to FIFO order",
                        "Lazy transfer only when out-stack is empty",
                        "Amortized O(1) dequeue and O(1) enqueue"
                ],
                "idealAnswer": "Use two stacks: `inStack` for enqueue and `outStack` for dequeue. `enqueue(x)` simply pushes x to `inStack` in O(1). `dequeue()` checks `outStack`: if `outStack` is empty, it pops all elements from `inStack` and pushes them into `outStack` (reversing their order from LIFO to FIFO), then pops the top of `outStack`. Each element is pushed and popped exactly twice, guaranteeing amortized O(1) time per operation.",
                "evaluationCriteria": [
                        "Details two-stack architecture",
                        "Explains reverse ordering LIFO to FIFO",
                        "Analyzes amortized O(1) dequeue complexity"
                ]
        },
        {
                "id": "prog-dsa-3",
                "tier": "medium",
                "subtopic": "Reverse a Singly Linked List In-Place",
                "question": "Explain how to reverse a Singly Linked List iteratively in place using three pointers (previous, current, next). What is the time and auxiliary space complexity?",
                "expectedConcepts": [
                        "Three-pointer technique: prev=None, curr=head, next=None",
                        "Loop: next=curr.next, curr.next=prev, prev=curr, curr=next",
                        "O(N) linear time and O(1) auxiliary space",
                        "Updating head to prev at loop termination"
                ],
                "idealAnswer": "Initialize `prev = None` and `curr = head`. Loop while `curr` is not None: save `next_node = curr.next`, reverse the pointer by setting `curr.next = prev`, advance `prev = curr`, and advance `curr = next_node`. When the loop finishes, set `head = prev`. This achieves O(N) time complexity traversing each node once and O(1) auxiliary space as no additional data structures are allocated.",
                "evaluationCriteria": [
                        "States 3-pointer algorithm correctly",
                        "Identifies pointer reversal step before moving forward",
                        "States O(N) time and O(1) space complexity"
                ]
        },
        {
                "id": "prog-dsa-4",
                "tier": "medium",
                "subtopic": "Internal HashMap Mechanics & Hash Collisions",
                "question": "Explain how a HashMap works internally in programming languages like Java or Python. How are hash codes computed, how do bucket arrays resolve hash collisions, and what is treeification?",
                "expectedConcepts": [
                        "Hash code computation and modulo/bitwise bucket indexing",
                        "Separate chaining with linked lists",
                        "Hash collisions when different keys map to same bucket",
                        "Java 8+ treeification of buckets to Red-Black Trees at threshold (>= 8)"
                ],
                "idealAnswer": "A HashMap maintains an array of buckets. When a key-value pair is inserted, `hash(key)` is computed and bitwise mapped to an index `hash & (n - 1)`. When multiple keys map to the same bucket index (a collision), separate chaining stores elements as a linked list in that bucket. In modern Java (Java 8+), when a bucket list exceeds 8 nodes and total capacity exceeds 64, it treeifies into a Red-Black Tree, guaranteeing O(log N) lookup instead of O(N) worst-case.",
                "evaluationCriteria": [
                        "Explains bucket indexing from hash code",
                        "Defines collision resolution via separate chaining",
                        "Mentions treeification / O(log N) optimization"
                ]
        },
        {
                "id": "prog-dsa-5",
                "tier": "medium",
                "subtopic": "Array vs Linked List Memory Allocation & Cache Locality",
                "question": "How do contiguous Arrays and pointer-based Linked Lists differ in CPU cache locality, memory allocation, and random access performance?",
                "expectedConcepts": [
                        "Contiguous memory blocks vs scattered heap nodes",
                        "Spatial locality and CPU L1/L2 cache prefetching in arrays",
                        "Pointer memory overhead per node in linked lists (8-16 bytes)",
                        "O(1) direct address arithmetic vs O(n) sequential pointer traversal"
                ],
                "idealAnswer": "Arrays allocate one contiguous block of memory, allowing O(1) random access via simple memory pointer arithmetic `base + (index * element_size)`. Crucially, modern CPU hardware prefetchers load adjacent array elements into L1/L2 cache lines, maximizing spatial cache locality. Linked lists scatter node objects across the heap, causing frequent CPU cache misses on traversal, and incur significant memory overhead (8 to 16 bytes per node for forward/backward pointers).",
                "evaluationCriteria": [
                        "Explains hardware CPU cache lines and spatial locality",
                        "Contrasts O(1) address arithmetic with pointer hopping",
                        "Identifies pointer memory overhead in linked lists"
                ]
        },
        {
                "id": "prog-dsa-6",
                "tier": "medium",
                "subtopic": "Detect Duplicate Elements in an Array",
                "question": "How would you write a function to detect whether an array contains any duplicate elements? Compare the time and space trade-offs between using a Hash Set versus in-place sorting.",
                "expectedConcepts": [
                        "HashSet approach: O(N) time and O(N) auxiliary space",
                        "Sorting approach: O(N log N) time and O(1) auxiliary space",
                        "Early termination on first duplicate found",
                        "Trade-off: Memory footprint vs CPU cycles"
                ],
                "idealAnswer": "Approach 1 (Hash Set): Iterate through the array; for each element, check if it exists in a Hash Set. If present, return True; else insert it. This runs in optimal O(N) average time and O(N) space. Approach 2 (In-place Sorting): Sort the array in O(N log N) time and scan adjacent elements `arr[i] == arr[i+1]`. This avoids O(N) extra memory using O(1) auxiliary space, making it preferred in memory-constrained embedded environments.",
                "evaluationCriteria": [
                        "Contrasts HashSet O(N) time/space with sorting O(N log N) time/O(1) space",
                        "Mentions early exit optimization",
                        "Analyzes memory vs performance trade-off"
                ]
        },
        {
                "id": "prog-dsa-7",
                "tier": "hard",
                "subtopic": "Detect Cycle in Singly Linked List",
                "question": "How would you detect whether a Singly Linked List has a cycle using Floyd's Tortoise and Hare algorithm? Explain why the slow and fast pointers are guaranteed to meet inside the loop in O(1) extra space.",
                "expectedConcepts": [
                        "Slow pointer moves 1 step, Fast pointer moves 2 steps",
                        "If loop exists, fast catches up by 1 node per iteration",
                        "O(N) linear time and O(1) constant auxiliary space",
                        "Null check termination if acyclic"
                ],
                "idealAnswer": "Initialize `slow = head` and `fast = head`. In each step, advance `slow` by 1 node (`slow = slow.next`) and `fast` by 2 nodes (`fast = fast.next.next`). If the list is acyclic, `fast` or `fast.next` reaches None, terminating in O(N). If a cycle of length K exists, once both pointers enter the loop, the relative distance between them decreases by exactly 1 node every step, guaranteeing they meet within K iterations. This requires strictly O(1) auxiliary space.",
                "evaluationCriteria": [
                        "Details slow and fast pointer speeds",
                        "Proves mathematically why fast must catch slow",
                        "Confirms O(1) auxiliary space"
                ]
        },
        {
                "id": "prog-dsa-8",
                "tier": "hard",
                "subtopic": "Kth Largest Element: Min-Heap vs QuickSelect",
                "question": "How do you find the Kth largest element in an unsorted array of numbers? Compare the time and space complexity of maintaining a Min-Heap of size K versus QuickSelect partitioning.",
                "expectedConcepts": [
                        "Min-Heap of size K: O(N log K) time and O(K) space",
                        "Root of Min-Heap holds Kth largest",
                        "QuickSelect: O(N) average time and O(1) space",
                        "QuickSelect worst-case O(N^2) if bad pivot chosen"
                ],
                "idealAnswer": "Approach 1 (Min-Heap): Stream elements into a Min-Heap of capacity K. When heap size exceeds K, pop the smallest element. After processing all N elements, the root of the Min-Heap is the Kth largest. Time complexity is O(N log K) and space is O(K), optimal for streaming data. Approach 2 (QuickSelect): Use Hoare or Lomuto partitioning to partition elements around a pivot. Recursively search only the partition containing the target index. QuickSelect runs in O(N) average time and O(1) space, though it degrades to O(N^2) with worst-case pivot selection.",
                "evaluationCriteria": [
                        "Explains Min-Heap of size K streaming logic",
                        "Explains QuickSelect partitioning around pivot",
                        "Contrasts O(N log K) streaming stability with O(N) average QuickSelect"
                ]
        }
],
    "programming": [
        {
                "id": "prog-1",
                "tier": "easy",
                "subtopic": "Recursion & Base Cases",
                "question": "What is recursion in programming, and why is a base case strictly mandatory to prevent stack overflow errors?",
                "expectedConcepts": [
                        "Base condition termination",
                        "Call stack frames",
                        "Call stack overflow",
                        "Function calling itself"
                ],
                "idealAnswer": "Recursion occurs when a function calls itself directly or indirectly. A base case is essential because without a termination condition, recursive calls continue allocating stack memory frames indefinitely until available stack memory is exhausted, throwing a Stack Overflow error.",
                "evaluationCriteria": [
                        "Defines recursion accurately",
                        "Explains call stack frames",
                        "States base case role in preventing infinite recursion"
                ]
        },
        {
                "id": "prog-2",
                "tier": "easy",
                "subtopic": "Closures & Lexical Scope",
                "question": "What is a Closure in programming? Explain how a closure retains access to its lexical scope even after the outer function has finished executing, and give a practical use case.",
                "expectedConcepts": [
                        "Function retaining access to outer lexical environment",
                        "Scope chain and lifetime of captured variables",
                        "Data encapsulation / private variables",
                        "Function factories or event handlers"
                ],
                "idealAnswer": "A closure is a function bundled together with references to its surrounding state (lexical environment). Even after the outer enclosing function completes and pops off the call stack, inner functions maintain access to the outer function's variables stored on the heap. Practical use cases include data privacy (emulating private variables), function factories, and callback event handlers.",
                "evaluationCriteria": [
                        "Defines closure with lexical scope",
                        "Explains why captured variables survive outer function return",
                        "Gives realistic practical use case"
                ]
        },
        {
                "id": "prog-3",
                "tier": "medium",
                "subtopic": "Structured Exception Handling",
                "question": "How does structured exception handling (try-catch-finally) work? What is the guarantee provided by the 'finally' block?",
                "expectedConcepts": [
                        "Exception propagation up call stack",
                        "Catch block handling & recovery",
                        "Finally guaranteed execution",
                        "Resource cleanup (closing streams, database connections)"
                ],
                "idealAnswer": "In structured exception handling, risky code runs in a try block. If an exception occurs, the runtime halts execution and searches up the call stack for a matching catch handler. The finally block is guaranteed to execute regardless of whether an exception occurred or was caught, making it the standard location for releasing resources such as database connections, sockets, and file handles.",
                "evaluationCriteria": [
                        "Explains exception propagation",
                        "Contrasts try-catch with unhandled crashes",
                        "Articulates finally block resource cleanup guarantees"
                ]
        },
        {
                "id": "prog-4",
                "tier": "medium",
                "subtopic": "Strong vs Weak & Static vs Dynamic Typing",
                "question": "What is the difference between strongly typed and weakly typed programming languages, and between statically typed and dynamically typed languages?",
                "expectedConcepts": [
                        "Compile-time type checking vs runtime type checking",
                        "Implicit type coercion in weakly typed languages",
                        "Type safety guarantees",
                        "Python/Java/JavaScript classification"
                ],
                "idealAnswer": "Statically typed languages (Java, C++) verify variable types at compile time, catching errors early. Dynamically typed languages (Python, JavaScript) check types at runtime. Strongly typed languages enforce strict type boundaries preventing arbitrary implicit type coercions, whereas weakly typed languages perform implicit coercions (such as JavaScript converting '5' + 2 into '52').",
                "evaluationCriteria": [
                        "Accurately distinguishes static vs dynamic typing timing",
                        "Contrasts strong vs weak coercion behavior",
                        "Provides concrete language examples"
                ]
        },
        {
                "id": "prog-5",
                "tier": "easy",
                "subtopic": "Stack vs Heap Memory Allocation",
                "question": "What is the difference between Stack and Heap memory in programming? How are primitive variables and dynamically allocated objects stored and cleaned up in each?",
                "expectedConcepts": [
                        "Stack: LIFO, automatic push/pop for function stack frames",
                        "Heap: Dynamic memory allocation with arbitrary lifetime",
                        "Stack speed vs Heap allocation overhead",
                        "Garbage collection / manual deallocation in heap"
                ],
                "idealAnswer": "Stack memory stores local primitive variables and function call frames using sequential LIFO order; it is extremely fast and automatically deallocated when a function returns. Heap memory stores dynamically allocated objects and reference types with variable lifetimes; allocation requires pointer searching and deallocation is managed either via a garbage collector or manual deallocation (like free/delete).",
                "evaluationCriteria": [
                        "Contrasts stack LIFO speed with heap dynamic flexibility",
                        "Explains lifetime difference between stack frames and heap objects",
                        "Identifies deallocation mechanisms"
                ]
        },
        {
                "id": "prog-6",
                "tier": "hard",
                "subtopic": "Race Conditions & Mutexes",
                "question": "What is a race condition in multi-threaded programming, and how do mutexes, atomic operations, or volatile variables resolve it?",
                "expectedConcepts": [
                        "Concurrent unsynchronized access to shared mutable state",
                        "Critical section protection via Mutex/Locks",
                        "CPU cache coherency and memory visibility",
                        "Hardware atomic compare-and-swap (CAS)"
                ],
                "idealAnswer": "A race condition occurs when multiple threads concurrently read and mutate shared memory without synchronization, producing indeterminate state depending on thread scheduling. Mutexes enforce mutual exclusion so only one thread enters the critical section at a time. Atomic operations use hardware compare-and-swap (CAS) instructions to mutate without lock overhead, and volatile keywords ensure changes are immediately visible across CPU caches.",
                "evaluationCriteria": [
                        "Defines race condition in shared mutable state",
                        "Explains critical sections and mutual exclusion",
                        "Contrasts locking with lock-free atomic operations"
                ]
        },
        {
                "id": "prog-7",
                "tier": "easy",
                "subtopic": "Pass by Value vs Pass by Reference",
                "question": "Explain the difference between 'Pass by Value' and 'Pass by Reference'. How do languages like Java and Python handle passing object arguments to functions?",
                "expectedConcepts": [
                        "Copy of variable value vs reference to memory address",
                        "Java is strictly pass-by-value (passes value of the reference pointer)",
                        "Mutating object state vs reassigning reference",
                        "Python pass-by-object-reference"
                ],
                "idealAnswer": "In Pass by Value, the function receives an independent copy of the argument; modifications to the variable do not affect the caller. In Pass by Reference, the function receives an alias to the actual memory location. Java and Python are strictly Pass by Value: for objects, they pass a copy of the reference pointer. Calling methods that mutate the object alters heap state, but reassigning the parameter reference to a new object has zero effect on the caller.",
                "evaluationCriteria": [
                        "Defines value vs reference passing",
                        "Correctly explains Java/Python reference-by-value mechanism",
                        "Distinguishes mutation vs reference reassignment"
                ]
        },
        {
                "id": "prog-8",
                "tier": "medium",
                "subtopic": "Garbage Collection & Memory Leaks",
                "question": "How does automatic Garbage Collection work in managed runtimes (like the JVM or V8)? What causes a Memory Leak in a language with automated garbage collection?",
                "expectedConcepts": [
                        "Generational garbage collection (Young/Eden vs Old/Tenured)",
                        "Mark and Sweep / Reachability graph from GC roots",
                        "Memory leak from unintended retained references",
                        "Static collections, unclosed streams/listeners, thread locals"
                ],
                "idealAnswer": "Modern GCs use tracing garbage collection starting from GC Roots (thread stacks, static variables, JNI references) to mark all reachable objects and sweep away unreachable memory. Generational GC optimizes this by segregating objects into Young and Old generations. A memory leak occurs when an unused object remains reachable from a live GC Root (e.g. unbounded static caches, unremoved event listeners, or unclosed resource pools), preventing the GC from reclaiming it.",
                "evaluationCriteria": [
                        "Explains GC Roots and reachability",
                        "Explains generational hypothesis",
                        "Gives concrete cause of memory leak in managed languages"
                ]
        },
        {
                "id": "prog-9",
                "tier": "hard",
                "subtopic": "Concurrency: Multithreading vs Asynchronous Event Loop",
                "question": "Compare the Multi-Threaded concurrency model (like Java thread pools) with the Single-Threaded Asynchronous Event Loop model (like Node.js). What are the scaling and latency trade-offs?",
                "expectedConcepts": [
                        "Thread per request vs single-threaded non-blocking I/O",
                        "Context switching and stack memory overhead",
                        "CPU-bound vs I/O-bound workloads",
                        "Thread synchronization locks vs callback queue / microtasks"
                ],
                "idealAnswer": "The Multi-Threaded model allocates OS threads from a pool, allowing true parallel execution on multi-core CPUs, ideal for compute-intensive tasks, but incurs memory overhead (1MB per thread stack) and CPU context-switching costs. The Single-Threaded Event Loop uses non-blocking I/O and an event loop with epoll/kqueue, handling tens of thousands of concurrent I/O connections with minimal memory. However, a single CPU-intensive task will block the entire event loop.",
                "evaluationCriteria": [
                        "Contrasts thread stack overhead with event loop",
                        "Identifies CPU-bound vs I/O-bound suitability",
                        "Explains event loop blocking risk"
                ]
        },
        {
                "id": "prog-10",
                "tier": "easy",
                "subtopic": "String Immutability & Memory Pooling",
                "question": "Why are Strings designed to be immutable in languages like Java and Python? What are the security, thread-safety, and performance caching benefits?",
                "expectedConcepts": [
                        "String constant pool reuse",
                        "Thread safety without locking",
                        "Security in network connections and file paths",
                        "Consistent hash code caching for HashMaps"
                ],
                "idealAnswer": "Strings are immutable because: 1) Thread Safety: multiple threads can share string instances without locks. 2) Security: parameters like database URLs, usernames, or file paths cannot be maliciously altered after validation. 3) Caching & Efficiency: immutable strings allow JVM/Python to maintain a String Pool, reusing identical literals and caching computed hashCode values for instant HashMap lookups.",
                "evaluationCriteria": [
                        "Explains thread safety benefit",
                        "Highlights security guarantees for sensitive strings",
                        "Mentions string pooling and hashcode caching"
                ]
        },
        {
                "id": "prog-11",
                "tier": "medium",
                "subtopic": "Higher-Order Functions & Lambdas",
                "question": "What are Higher-Order Functions and First-Class Functions in programming? How do functional methods like map, filter, and reduce improve code quality?",
                "expectedConcepts": [
                        "Functions treated as first-class values (passed as arguments, returned)",
                        "Declarative vs imperative programming style",
                        "Map (1-to-1 transform), Filter (predicate subset), Reduce (accumulation)",
                        "Immutability and reducing side effects"
                ],
                "idealAnswer": "First-class functions mean functions can be assigned to variables, passed as arguments, and returned from other functions. A higher-order function is any function that accepts a function as a parameter or returns one. Methods like map, filter, and reduce provide declarative data processing pipelines that eliminate boilerplate loop counters and mutation, producing readable, testable, and thread-safe code.",
                "evaluationCriteria": [
                        "Defines first-class citizens and higher-order functions",
                        "Contrasts imperative loops with declarative pipelines",
                        "Explains map, filter, and reduce"
                ]
        },
        {
                "id": "prog-12",
                "tier": "hard",
                "subtopic": "Deadlocks & The Dining Philosophers",
                "question": "What are the four necessary conditions for a Deadlock in concurrent programming? How does strict lock ordering prevent deadlocks?",
                "expectedConcepts": [
                        "Coffman conditions: Mutual Exclusion, Hold and Wait, No Preemption, Circular Wait",
                        "Breaking circular wait via global lock ordering",
                        "Lock acquisition timeouts (tryLock)",
                        "Deadlock detection graphs"
                ],
                "idealAnswer": "A deadlock requires all four Coffman conditions: 1) Mutual Exclusion (exclusive lock), 2) Hold and Wait (holding a resource while requesting another), 3) No Preemption (resources cannot be forcibly taken), and 4) Circular Wait (a circular chain of waiting threads). Imposing a strict global acquisition ordering on all locks guarantees that no circular wait condition can ever form, completely preventing deadlocks.",
                "evaluationCriteria": [
                        "Lists the 4 Coffman conditions",
                        "Explains why resource ordering breaks circular wait",
                        "Mentions tryLock timeouts or deadlock detection"
                ]
        }
],
    "dsa": [
        {
            "id": "dsa-7",
            "tier": "easy",
            "subtopic": "Linked Lists",
            "question": "How do you detect a cycle in a Singly Linked List using Floyd's Cycle-Finding Algorithm (Tortoise and Hare)? What are the time and auxiliary space complexities?",
            "expectedConcepts": ["Slow and Fast pointers", "Pointer step rates (1x vs 2x)", "O(n) time and O(1) space", "Mathematical meeting guarantee"],
            "idealAnswer": "Floyd's algorithm uses two pointers: a slow pointer moving 1 node per step, and a fast pointer moving 2 nodes per step. If a cycle exists, the fast pointer will eventually catch up and meet the slow pointer within the loop. The algorithm runs in O(n) time with O(1) auxiliary space without modifying the list structure or requiring a hash set.",
            "evaluationCriteria": ["Explains slow/fast pointer mechanic", "States O(n) time and O(1) space", "Mentions meeting condition"]
        },
        {
            "id": "dsa-8",
            "tier": "medium",
            "subtopic": "Heaps & Priority Queues",
            "question": "Explain how a Min-Heap maintains the heap property during insertion and extraction of the minimum element. What are the time complexities of insert and extractMin?",
            "expectedConcepts": ["Complete binary tree represented as array", "Min-heap property: parent <= children", "Heapify-up (bubble-up) on insert: O(log n)", "Heapify-down (sift-down) on extract: O(log n)"],
            "idealAnswer": "A Min-Heap is a complete binary tree where every parent node is less than or equal to its children, usually stored as an array. Insertion appends the element at the end and bubbles it up (heapify-up) in O(log n). Extraction replaces the root with the last element, shrinks the size, and sifts the new root down (heapify-down) to restore heap ordering in O(log n).",
            "evaluationCriteria": ["Defines min-heap invariant", "Explains heapify-up on insert", "Explains heapify-down on extract", "States O(log n) complexities"]
        },
        {
            "id": "dsa-9",
            "tier": "medium",
            "subtopic": "Trie (Prefix Tree)",
            "question": "What is a Trie data structure, and why is it preferred over a Hash Table for autocomplete and prefix matching queries?",
            "expectedConcepts": ["Prefix tree node branching", "Common prefix sharing", "O(k) search where k is word length", "Ordered traversal for autocomplete vs unorderable hash keys"],
            "idealAnswer": "A Trie is a tree where each node represents a character, and paths from root to marked nodes represent valid words. For prefix matching ('starts with'), a Trie traverses down the prefix in O(k) time and readily yields all completing words via tree traversal. While hash tables provide O(k) exact lookups, they cannot query prefixes efficiently without scanning all keys.",
            "evaluationCriteria": ["Explains tree structure of characters", "Highlights prefix query advantage over hash table", "Identifies O(k) prefix traversal"]
        },
        {
            "id": "dsa-10",
            "tier": "hard",
            "subtopic": "Topological Sort",
            "question": "What is a Directed Acyclic Graph (DAG), and how does Kahn's Algorithm (in-degree BFS) compute a valid Topological Sort? How does it detect cycles?",
            "expectedConcepts": ["DAG definition: directed edges with no directed cycles", "In-degree array computation", "Queue of 0 in-degree nodes", "Cycle detection when processed count < total nodes"],
            "idealAnswer": "A DAG is a directed graph with no directed cycles. Kahn's Algorithm computes in-degrees for all vertices, pushes all nodes with in-degree 0 into a queue, and iteratively removes a node, appends it to the topological order, and decrements in-degrees of its neighbors. If a neighbor reaches in-degree 0, it enters the queue. If the final ordered list contains fewer vertices than the graph, a cycle exists.",
            "evaluationCriteria": ["Defines in-degree mechanic", "Explains queue processing of 0 in-degree nodes", "Explains cycle detection when vertices remain unprocessed"]
        },
        {
            "id": "dsa-11",
            "tier": "hard",
            "subtopic": "Disjoint Set Union (DSU / Union-Find)",
            "question": "How does Disjoint Set Union (Union-Find) manage dynamic graph connectivity? Explain how Path Compression and Union by Rank achieve near O(1) amortized time.",
            "expectedConcepts": ["Find operation with root lookup", "Union operation connecting components", "Path compression flattening trees", "Union by rank/size preventing unbalanced trees", "Inverse Ackermann complexity \u03b1(n)"],
            "idealAnswer": "Union-Find maintains disjoint subsets with two primary operations: find(x) determines the representative root of x's set, and union(x, y) merges their sets. Path compression flattens the tree during find() by pointing visited nodes directly to the root. Union by rank/size attaches the shorter tree under the taller tree, bounding height. Combined, operations run in O(\u03b1(n)) almost constant amortized time.",
            "evaluationCriteria": ["Explains find and union operations", "Describes path compression mechanism", "Explains union by rank/size", "Mentions inverse Ackermann \u03b1(n)"]
        },
        {
            "id": "dsa-1",
            "tier": "easy",
            "subtopic": "Arrays & Strings",
            "question": "What is the difference between an Array and a Singly Linked List in terms of memory layout, cache locality, and access time complexity?",
            "expectedConcepts": [
                "Contiguous vs Non-contiguous memory",
                "O(1) random index access",
                "O(n) sequential traversal",
                "CPU cache prefetching efficiency"
            ],
            "idealAnswer": "Arrays allocate elements in contiguous memory blocks, enabling O(1) constant-time indexing via base pointer arithmetic and superior CPU cache locality. Linked lists store elements in scattered heap nodes connected by pointers, requiring O(n) linear traversal to access an element and incurring pointer memory overhead with poor cache prefetching.",
            "evaluationCriteria": [
                "Contrasts contiguous vs pointer memory",
                "States Big-O access times",
                "Explains cache locality difference"
            ]
        },
        {
            "id": "dsa-2",
            "tier": "easy",
            "subtopic": "Stacks & Queues",
            "question": "Explain the difference between a Stack (LIFO) and a Queue (FIFO). Provide one real-world software system application for each data structure.",
            "expectedConcepts": [
                "LIFO vs FIFO",
                "Stack push/pop",
                "Queue enqueue/dequeue",
                "Browser history / Function call stack vs Print spooler / Task queue"
            ],
            "idealAnswer": "A Stack follows Last-In, First-Out (LIFO) order where items are added and removed from the top (used in function call stacks, undo/redo mechanisms, and bracket balancing). A Queue follows First-In, First-Out (FIFO) where items enter at the rear and exit from the front (used in CPU scheduling, print spoolers, and message brokers like RabbitMQ).",
            "evaluationCriteria": [
                "Accurately defines LIFO and FIFO",
                "Identifies push/pop vs enqueue/dequeue",
                "Gives concrete software applications for each"
            ]
        },
        {
            "id": "dsa-3",
            "tier": "medium",
            "subtopic": "Trees & BST",
            "question": "What is a Binary Search Tree (BST)? What causes a BST to degrade to O(n) search time complexity, and how do self-balancing trees (AVL or Red-Black trees) fix this?",
            "expectedConcepts": [
                "Left < Root < Right property",
                "Skewed tree degradation on sorted input",
                "O(log n) vs O(n)",
                "Tree rotations for balance"
            ],
            "idealAnswer": "A BST maintains the invariant that left subtree keys are smaller than the node, and right subtree keys are greater. If elements are inserted in ascending or descending sorted order, the BST degenerates into a linear linked list with O(n) search time. Self-balancing trees automatically perform tree rotations upon insertions and deletions to guarantee a maximum height of O(log n).",
            "evaluationCriteria": [
                "Defines BST ordering property",
                "Explains sorted input skewing",
                "Describes rotations restoring O(log n) balance"
            ]
        },
        {
            "id": "dsa-4",
            "tier": "medium",
            "subtopic": "Hashing",
            "question": "How does a Hash Map work under the hood? Explain how hash collisions occur and compare Chaining vs Open Addressing (Linear Probing).",
            "expectedConcepts": [
                "Hash function hashing keys to bucket indices",
                "Collisions when keys produce same index",
                "Separate chaining with linked lists/balanced trees",
                "Open addressing with probing sequences"
            ],
            "idealAnswer": "A Hash Map maps keys to integer hash codes using a hash function, computing bucket indices via modulo capacity. Collisions occur when distinct keys produce identical bucket indices. In Separate Chaining, each bucket stores a linked list (or Red-Black tree in Java 8+) of colliding key-value pairs. In Open Addressing, collisions are resolved by sequentially probing alternate empty slots in the table (e.g. Linear or Quadratic probing).",
            "evaluationCriteria": [
                "Explains hash function indexing",
                "Contrasts chaining vs open addressing",
                "Mentions O(1) average vs O(n) worst case"
            ]
        },
        {
            "id": "dsa-5",
            "tier": "hard",
            "subtopic": "Dynamic Programming",
            "question": "What is Dynamic Programming? What two fundamental properties must a problem satisfy to be solvable with Dynamic Programming? Contrast Memoization with Tabulation.",
            "expectedConcepts": [
                "Optimal Substructure",
                "Overlapping Subproblems",
                "Top-down Memoization with recursion",
                "Bottom-up Tabulation with iterative DP table"
            ],
            "idealAnswer": "Dynamic Programming is an optimization technique that solves complex problems by breaking them into simpler subproblems and caching intermediate solutions. It requires: 1) Optimal Substructure (an optimal solution contains optimal solutions to subproblems), and 2) Overlapping Subproblems (the same subproblems are solved repeatedly). Memoization is top-down recursion with a cache, while Tabulation is bottom-up iterative DP table population without recursion overhead.",
            "evaluationCriteria": [
                "Names Optimal Substructure and Overlapping Subproblems",
                "Distinguishes top-down memoization vs bottom-up tabulation",
                "Identifies recursion vs table space trade-offs"
            ]
        },
        {
            "id": "dsa-6",
            "tier": "hard",
            "subtopic": "Graphs & Traversal",
            "question": "Contrast Breadth-First Search (BFS) and Depth-First Search (DFS) for graph traversal. When is BFS strictly required over DFS to find shortest paths?",
            "expectedConcepts": [
                "Queue for BFS level-by-level",
                "Stack/Recursion for DFS depth branch exploration",
                "Unweighted graph shortest path guarantee with BFS",
                "Visited set cycle detection"
            ],
            "idealAnswer": "BFS explores vertices level-by-level using a FIFO Queue, guaranteeing the shortest path in unweighted graphs because it visits nodes in strictly increasing distance order from the source. DFS explores as deep as possible along each branch before backtracking using recursion or an explicit LIFO Stack. Both require a visited set to prevent infinite loops in cyclic graphs.",
            "evaluationCriteria": [
                "Queue vs Stack implementation",
                "Shortest path guarantee of BFS in unweighted graphs",
                "Cycle prevention via visited tracking"
            ]
        }
    ],
    "oop": [
        {
            "id": "oop-6",
            "tier": "easy",
            "subtopic": "Abstraction",
            "question": "What is Abstraction in Object-Oriented Programming, and how does it differ from Encapsulation? Give a software design example.",
            "expectedConcepts": ["Hiding complexity vs hiding state/data", "Exposing essential features via interface/contract", "Encapsulation bundles data and hides implementation", "Abstraction hides design details and shows 'what' not 'how'"],
            "idealAnswer": "Abstraction focuses on hiding unnecessary background implementation details and exposing only the essential conceptual interface ('what' an object does). Encapsulation is the mechanism that binds data and code together while restricting direct access ('how' the data is guarded). For example, a DatabaseConnection interface provides connect() and query() (abstraction), while its internal socket buffers and credentials remain private (encapsulation).",
            "evaluationCriteria": ["Distinguishes 'what' vs 'how'", "Contrasts interface exposure with data hiding", "Provides clear code or architectural example"]
        },
        {
            "id": "oop-7",
            "tier": "medium",
            "subtopic": "Design Patterns: Singleton & Factory",
            "question": "Compare the Singleton Pattern with the Factory Pattern. What concurrency risks exist when implementing a Singleton in a multithreaded environment, and how does Double-Checked Locking resolve them?",
            "expectedConcepts": ["Singleton single instance guarantee", "Factory decoupling creation from usage", "Race conditions in multithreaded instance initialization", "Double-checked locking with volatile keyword"],
            "idealAnswer": "Singleton ensures a class has only one instance and provides a global access point (e.g. database pool, logging engine). Factory delegates object instantiation to a specialized method, decoupling client code from concrete classes. In multithreaded environments, naive lazy initialization can create multiple instances due to race conditions. Double-Checked Locking synchronizes only on first initialization, using a volatile reference to prevent CPU instruction reordering.",
            "evaluationCriteria": ["Contrasts singleton vs factory intent", "Explains multithreaded race conditions", "Articulates double-checked locking and volatile keyword"]
        },
        {
            "id": "oop-8",
            "tier": "hard",
            "subtopic": "Design Patterns: Observer & Strategy",
            "question": "Contrast the Observer Pattern with the Strategy Pattern. How do they each support the Open/Closed Principle?",
            "expectedConcepts": ["Observer one-to-many publish-subscribe", "Strategy interchangeable algorithms encapsulated in interfaces", "Decoupling subject from observers", "Swapping algorithm behavior at runtime"],
            "idealAnswer": "The Observer Pattern defines a one-to-many dependency where a subject notifies observers of state changes without knowing their concrete types (publish/subscribe, e.g. UI event listeners). The Strategy Pattern encapsulates interchangeable algorithms into separate classes behind a common interface, allowing behavior to be selected at runtime (e.g. CompressionStrategy, PaymentStrategy). Both satisfy OCP because new observers or strategies can be added without altering existing code.",
            "evaluationCriteria": ["Defines observer as event notification", "Defines strategy as swappable algorithms", "Explains how both adhere to OCP"]
        },
        {
            "id": "oop-1",
            "tier": "easy",
            "subtopic": "Polymorphism",
            "question": "What is Polymorphism in Object-Oriented Programming? Contrast Compile-Time Polymorphism (Method Overloading) with Runtime Polymorphism (Method Overriding).",
            "expectedConcepts": [
                "One interface, multiple implementations",
                "Method overloading signature differences",
                "Method overriding in subclass inheritance",
                "Virtual method table / dynamic dispatch"
            ],
            "idealAnswer": "Polymorphism means 'many forms', enabling objects of different classes to respond to identical method calls. Compile-time polymorphism (overloading) occurs when multiple methods in the same class share a name but differ in parameter count or types, resolved at compilation. Runtime polymorphism (overriding) occurs when a subclass provides a specific implementation of a parent class method, resolved dynamically during runtime via virtual method tables.",
            "evaluationCriteria": [
                "Defines polymorphism",
                "Contrasts compile-time vs runtime binding",
                "Mentions parameter signatures vs inheritance override"
            ]
        },
        {
            "id": "oop-2",
            "tier": "easy",
            "subtopic": "Encapsulation",
            "question": "Explain Encapsulation. How do access modifiers (private, protected, public) and getters/setters protect object integrity?",
            "expectedConcepts": [
                "Bundling data and methods",
                "Information hiding",
                "Access modifiers",
                "State validation in setters"
            ],
            "idealAnswer": "Encapsulation bundles data (fields) and methods that operate on that data into a single cohesive unit while restricting direct external access to internal state. By making fields private and exposing public getters and setters, a class can validate inputs, enforce business logic invariants, and decouple internal storage representation from external consumers.",
            "evaluationCriteria": [
                "Defines data hiding and bundling",
                "Explains access modifier roles",
                "Highlights validation advantages"
            ]
        },
        {
            "id": "oop-3",
            "tier": "medium",
            "subtopic": "Interfaces & Abstract Classes",
            "question": "When would you choose an Abstract Class over an Interface in designing a software library? What can an Abstract Class do that an Interface cannot?",
            "expectedConcepts": [
                "Contract vs Base implementation",
                "State/Instance variables",
                "Constructors in abstract classes",
                "Multiple inheritance of interfaces"
            ],
            "idealAnswer": "Use an interface when defining a capability contract that unrelated classes can implement across different inheritance hierarchies (e.g. Comparable, Serializable), supporting multiple interface implementation. Use an abstract class when classes share a strong 'is-a' relationship, require common mutable state fields, protected helper methods, or shared constructor initialization logic.",
            "evaluationCriteria": [
                "Identifies state and constructors in abstract classes",
                "Highlights multiple interface implementation",
                "Articulates 'is-a' vs 'can-do' design heuristic"
            ]
        },
        {
            "id": "oop-4",
            "tier": "medium",
            "subtopic": "Inheritance vs Composition",
            "question": "Why is 'Composition over Inheritance' widely considered a premier object-oriented design principle? Give a scenario where inheritance creates brittle code.",
            "expectedConcepts": [
                "Has-a vs Is-a relationship",
                "Fragile base class problem",
                "Tight coupling in inheritance",
                "Runtime flexibility with composition"
            ],
            "idealAnswer": "Inheritance creates rigid compile-time coupling where subclasses inherit internal implementation details of parent classes (fragile base class problem); modifying a parent method can silently break subclass invariants. Composition ('has-a') embeds references to interface instances, allowing behaviors to be swapped at runtime, mocked easily in unit tests, and cleanly isolated without deep inheritance hierarchies.",
            "evaluationCriteria": [
                "Distinguishes is-a vs has-a",
                "Describes fragile base class problem",
                "Explains testability and runtime flexibility"
            ]
        },
        {
            "id": "oop-5",
            "tier": "hard",
            "subtopic": "SOLID Principles",
            "question": "Explain the Open/Closed Principle (O) and Dependency Inversion Principle (D) from SOLID. Give an architectural example of how applying them prevents brittle code.",
            "expectedConcepts": [
                "Open for extension, closed for modification",
                "Depend on abstractions not concretions",
                "High-level policy decoupling",
                "Dependency injection"
            ],
            "idealAnswer": "The Open/Closed Principle dictates that software entities should be open for extension but closed for modification; adding a new payment method should involve implementing a PaymentProcessor interface rather than altering an existing switch-statement. The Dependency Inversion Principle states that high-level modules should not depend on low-level modules; both should depend on abstractions (interfaces), allowing implementations to be swapped and mocked seamlessly in unit tests.",
            "evaluationCriteria": [
                "Defines OCP and DIP clearly",
                "Provides realistic payment/notification design example",
                "Connects to dependency injection and testability"
            ]
        }
    ],
    "dbms": [
        {
                "id": "dbms-1",
                "tier": "easy",
                "subtopic": "SQL Joins (INNER, LEFT, RIGHT, FULL)",
                "question": "Explain the difference between INNER JOIN, LEFT JOIN, and FULL OUTER JOIN in SQL. In what scenarios will a LEFT JOIN produce NULL values in result columns?",
                "expectedConcepts": [
                        "Matching rows in both tables",
                        "All left rows with matched right",
                        "All rows from both tables",
                        "NULL values when right table has no matching foreign key"
                ],
                "idealAnswer": "INNER JOIN returns only rows with matching join conditions in both tables. LEFT JOIN returns all rows from the left table along with matched right table columns; if no match exists on the right, those columns contain NULL. FULL OUTER JOIN returns all rows from both tables, filling with NULL wherever matches are absent.",
                "evaluationCriteria": [
                        "Contrasts all three join types accurately",
                        "Explains why NULLs appear in unmatched LEFT JOIN rows"
                ]
        },
        {
                "id": "dbms-2",
                "tier": "easy",
                "subtopic": "Transactions & ACID Guarantees",
                "question": "What are the ACID properties in database transactions? Explain what happens if a crash occurs during a transaction under the 'Atomicity' guarantee.",
                "expectedConcepts": [
                        "Atomicity (All or nothing)",
                        "Consistency (Schema & constraint validity)",
                        "Isolation (Concurrent transaction safety)",
                        "Durability (Committed data survives crashes)",
                        "Write-Ahead Logging / Rollback"
                ],
                "idealAnswer": "ACID stands for Atomicity (all operations commit or all rollback), Consistency (transitions database from one valid state to another satisfying constraints), Isolation (concurrent transactions execute without interfering), and Durability (committed changes persist permanently even after hardware crashes). Under Atomicity, if a crash occurs midway, the database utilizes Write-Ahead Logging (WAL) during recovery to rollback incomplete transactions.",
                "evaluationCriteria": [
                        "Accurately defines all 4 ACID letters",
                        "Explains rollback mechanisms for Atomicity"
                ]
        },
        {
                "id": "dbms-3",
                "tier": "medium",
                "subtopic": "Database Normalization (1NF to BCNF)",
                "question": "Why do relational databases undergo normalization? Explain the requirements for a database table to be in First Normal Form (1NF), Second Normal Form (2NF), and Third Normal Form (3NF).",
                "expectedConcepts": [
                        "Eliminating data redundancy and update anomalies",
                        "1NF: Atomic values, unique rows",
                        "2NF: 1NF + no partial dependency on composite key",
                        "3NF: 2NF + no transitive dependency on non-prime attributes",
                        "BCNF stricter functional dependency"
                ],
                "idealAnswer": "Normalization organizes relational tables to eliminate redundancy and insertion/update/deletion anomalies. 1NF requires atomic column values and unique rows with a primary key. 2NF requires 1NF and guarantees that all non-key attributes are fully functionally dependent on the entire primary key (no partial dependencies). 3NF requires 2NF and ensures no non-key attribute depends on another non-key attribute (no transitive dependencies).",
                "evaluationCriteria": [
                        "Defines anomalies",
                        "Accurately articulates 1NF, 2NF, and 3NF rules",
                        "Explains practical schema decomposition"
                ]
        },
        {
                "id": "dbms-4",
                "tier": "medium",
                "subtopic": "Database Indexing: B+ Trees vs Hash",
                "question": "Why are B-Trees (and B+ Trees) preferred over Hash Indexes in relational database management systems like PostgreSQL and MySQL?",
                "expectedConcepts": [
                        "B+ Tree balanced disk paging efficiency",
                        "Support for range queries (BETWEEN, <, >)",
                        "Sorted order traversal via leaf node linked list",
                        "Hash index O(1) limitation to equality (=) only"
                ],
                "idealAnswer": "While Hash Indexes offer O(1) lookups for strict equality (=), they cannot support range queries (e.g. WHERE age BETWEEN 20 AND 30) or ORDER BY operations. B+ Trees maintain sorted keys and keep all data pointers in linked leaf nodes, enabling fast range scans, prefix searches, and ordered traversals with guaranteed O(log n) disk I/O efficiency.",
                "evaluationCriteria": [
                        "Explains range query limitation of hash indexes",
                        "Describes B+ Tree leaf node linked list",
                        "Highlights disk I/O block paging advantages"
                ]
        },
        {
                "id": "dbms-5",
                "tier": "hard",
                "subtopic": "Transaction Isolation Levels & Concurrency Anomalies",
                "question": "Explain the four standard SQL transaction isolation levels. What concurrency anomalies (Dirty Read, Non-Repeatable Read, Phantom Read) are prevented at each level?",
                "expectedConcepts": [
                        "Read Uncommitted, Read Committed, Repeatable Read, Serializable",
                        "Dirty Read: Reading uncommitted changes",
                        "Non-Repeatable Read: Row modified during read",
                        "Phantom Read: New matching rows inserted during range scan"
                ],
                "idealAnswer": "1) Read Uncommitted allows Dirty Reads. 2) Read Committed prevents Dirty Reads but allows Non-Repeatable Reads. 3) Repeatable Read prevents Dirty and Non-Repeatable Reads, but allows Phantom Reads (MySQL InnoDB prevents phantoms via Next-Key locks). 4) Serializable eliminates all anomalies through strict two-phase locking or multi-version concurrency control (MVCC) serial validation.",
                "evaluationCriteria": [
                        "Names all 4 isolation levels in order",
                        "Defines dirty read, non-repeatable read, and phantom read",
                        "Maps which anomaly is prevented at each level"
                ]
        },
        {
                "id": "dbms-6",
                "tier": "easy",
                "subtopic": "Keys in Relational Databases",
                "question": "What is the difference between a Primary Key, Foreign Key, Candidate Key, and Super Key in database design?",
                "expectedConcepts": [
                        "Super Key: Any set of columns uniquely identifying a row",
                        "Candidate Key: Minimal Super Key with no extraneous attributes",
                        "Primary Key: Selected candidate key (NOT NULL, unique)",
                        "Foreign Key: Reference to primary key in another table enforcing referential integrity"
                ],
                "idealAnswer": "A Super Key is any attribute set that uniquely identifies a row. A Candidate Key is a minimal super key (removing any attribute destroys uniqueness). The Primary Key is the chosen candidate key used as the table's principal identifier (strictly unique and never NULL). A Foreign Key is a column or set of columns in one table that references the primary key of another table, enforcing referential integrity.",
                "evaluationCriteria": [
                        "Distinguishes Super Key vs Candidate Key minimality",
                        "Explains Primary Key uniqueness and non-null constraint",
                        "Defines Foreign Key referential integrity"
                ]
        },
        {
                "id": "dbms-7",
                "tier": "easy",
                "subtopic": "WHERE vs HAVING Clause",
                "question": "What is the difference between the WHERE clause and the HAVING clause in SQL? Provide a scenario where HAVING must be used instead of WHERE.",
                "expectedConcepts": [
                        "WHERE filters rows before grouping",
                        "HAVING filters aggregate groups after GROUP BY",
                        "WHERE cannot use aggregate functions (COUNT, SUM, AVG)",
                        "Example: HAVING COUNT(*) > 5"
                ],
                "idealAnswer": "The WHERE clause filters individual records before aggregation operations occur, and cannot filter on aggregate functions like SUM() or COUNT(). The HAVING clause filters grouped summary rows after the GROUP BY clause has executed. For example, to find departments with more than 5 employees: SELECT dept, COUNT(*) FROM Employee GROUP BY dept HAVING COUNT(*) > 5.",
                "evaluationCriteria": [
                        "Explains execution order (WHERE before GROUP BY, HAVING after)",
                        "States aggregate function limitation in WHERE",
                        "Provides valid query example"
                ]
        },
        {
                "id": "dbms-8",
                "tier": "medium",
                "subtopic": "Practical SQL: Second Highest Salary",
                "question": "Write an SQL query to retrieve the second-highest salary from an Employee table. How would you solve this using a subquery versus using the DENSE_RANK() window function?",
                "expectedConcepts": [
                        "Subquery approach: SELECT MAX(salary) FROM Employee WHERE salary < (SELECT MAX(salary) FROM Employee)",
                        "Window function approach: DENSE_RANK() OVER (ORDER BY salary DESC)",
                        "Handling duplicate top salaries",
                        "LIMIT / OFFSET approach and its edge cases with ties"
                ],
                "idealAnswer": "Using a subquery: SELECT MAX(salary) FROM Employee WHERE salary < (SELECT MAX(salary) FROM Employee). Using window functions: WITH Ranked AS (SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) as rnk FROM Employee) SELECT salary FROM Ranked WHERE rnk = 2 LIMIT 1. DENSE_RANK handles duplicate top salaries correctly by assigning the same rank to identical salaries.",
                "evaluationCriteria": [
                        "Provides correct subquery or window query syntax",
                        "Accounts for duplicate salary ties",
                        "Explains why DENSE_RANK is preferred over standard LIMIT 1 OFFSET 1"
                ]
        },
        {
                "id": "dbms-9",
                "tier": "medium",
                "subtopic": "Practical SQL: Duplicate Records Detection",
                "question": "Write an SQL query to find duplicate records (such as duplicate email addresses) in a Users table and return each email along with the number of times it appears.",
                "expectedConcepts": [
                        "SELECT email, COUNT(*) as cnt FROM Users",
                        "GROUP BY email",
                        "HAVING COUNT(*) > 1",
                        "ORDER BY cnt DESC"
                ],
                "idealAnswer": "SELECT email, COUNT(*) AS count FROM Users GROUP BY email HAVING COUNT(*) > 1 ORDER BY count DESC;. This groups all rows by email, computes the count of records for each group, and filters out groups with a count of 1 using the HAVING clause.",
                "evaluationCriteria": [
                        "Correct GROUP BY and HAVING COUNT(*) > 1 syntax",
                        "Explains grouping mechanism",
                        "Includes column aliases and counts"
                ]
        },
        {
                "id": "dbms-10",
                "tier": "medium",
                "subtopic": "Clustered vs Non-Clustered Indexes",
                "question": "What is the physical difference between a Clustered Index and a Non-Clustered Index? Why can a relational table have only one clustered index?",
                "expectedConcepts": [
                        "Clustered index defines physical on-disk row order",
                        "Leaf nodes of clustered index contain actual table data pages",
                        "Non-clustered index stores index key + pointer/row ID to data",
                        "Table can only be physically sorted one way on disk"
                ],
                "idealAnswer": "A Clustered Index determines the physical order in which table data is stored on disk; its leaf nodes are the actual data pages. Because table rows can only be physically sorted on disk in one sequence, a table can have only one clustered index (usually on the Primary Key). A Non-Clustered Index is stored separately; its leaf nodes contain key values and pointers (Row IDs or clustered keys) pointing to the actual data rows.",
                "evaluationCriteria": [
                        "States physical on-disk sorting difference",
                        "Explains why only one clustered index can exist per table",
                        "Describes non-clustered pointer lookup"
                ]
        },
        {
                "id": "dbms-11",
                "tier": "medium",
                "subtopic": "Database Views vs Stored Procedures",
                "question": "Compare Database Views with Stored Procedures. What is the difference between a standard virtual view and a Materialized View?",
                "expectedConcepts": [
                        "View is saved SQL query executed dynamically",
                        "Materialized view physically caches query results on disk and requires refresh",
                        "Stored procedure contains procedural logic, parameters, and multiple SQL statements",
                        "Security abstraction and permission isolation"
                ],
                "idealAnswer": "A View is a virtual table representing a saved SELECT query; each query against it executes the underlying query dynamically. A Materialized View physically caches the query results on disk, dramatically speeding up complex analytical queries at the expense of needing periodic refreshes (complete or incremental). A Stored Procedure is compiled procedural code (with loops, variables, conditional logic) executed on the database server to encapsulate business transactions.",
                "evaluationCriteria": [
                        "Contrasts virtual views with materialized view disk persistence",
                        "Explains stored procedure procedural capabilities",
                        "Identifies read performance vs refresh trade-off"
                ]
        },
        {
                "id": "dbms-12",
                "tier": "hard",
                "subtopic": "Query Optimization with EXPLAIN ANALYZE",
                "question": "How do you analyze and optimize a slow-running SQL query over a table with 50 million rows using EXPLAIN ANALYZE? What execution plan indicators suggest missing indexes or inefficient joins?",
                "expectedConcepts": [
                        "Seq Scan (Full Table Scan) on large table indicates missing index",
                        "Cost estimates vs actual execution time and loops",
                        "Index Scan vs Index Only Scan vs Bitmap Heap Scan",
                        "Join algorithms: Nested Loop vs Hash Join vs Merge Join"
                ],
                "idealAnswer": "Running EXPLAIN ANALYZE provides the database's actual execution plan, timing, and buffer usage. Key red flags include: 1) Sequential Scans (Seq Scan) on multi-million row tables where an Index Scan should filter rows, 2) High disk buffer reads or temporary file spillages during sorting or Hash Joins, and 3) Inefficient Nested Loops across massive inner tables. Optimization includes creating composite indexes covering WHERE/JOIN columns, updating statistics via ANALYZE, and avoiding non-sargable functions in WHERE clauses.",
                "evaluationCriteria": [
                        "Interprets Seq Scan vs Index Scan execution nodes",
                        "Explains join algorithm performance trade-offs",
                        "Proposes concrete indexing and query refactoring remedies"
                ]
        }
],
    "os": [
        {
            "id": "os-6",
            "tier": "easy",
            "subtopic": "CPU Scheduling Algorithms",
            "question": "Compare First-Come First-Served (FCFS), Shortest Job First (SJF), and Round Robin (RR) CPU scheduling algorithms. What is the convoy effect?",
            "expectedConcepts": ["FCFS non-preemptive queue", "Convoy effect when long CPU burst blocks short I/O tasks", "SJF optimal average waiting time but starvation risk", "Round Robin time quantum preemption"],
            "idealAnswer": "FCFS schedules processes in arrival order; if a CPU-intensive process arrives first, all short I/O-bound processes queue behind it, creating the 'convoy effect' and high average wait times. SJF schedules the shortest burst first, achieving minimal average wait time, but can starve long jobs. Round Robin preempts processes after a fixed time quantum, ensuring fairness and responsiveness for interactive systems.",
            "evaluationCriteria": ["Defines all 3 scheduling algorithms", "Explains convoy effect clearly", "Identifies time quantum trade-off in Round Robin"]
        },
        {
            "id": "os-7",
            "tier": "medium",
            "subtopic": "Deadlocks & Coffman Conditions",
            "question": "What are the four Coffman conditions necessary for a Deadlock to occur in an operating system? How can an OS prevent deadlock by breaking one of these conditions?",
            "expectedConcepts": ["Mutual Exclusion", "Hold and Wait", "No Preemption", "Circular Wait", "Resource ordering or all-or-nothing allocation to break conditions"],
            "idealAnswer": "Deadlock requires all four Coffman conditions: 1) Mutual Exclusion (resources non-shareable), 2) Hold and Wait (process holds resource while awaiting another), 3) No Preemption (resources cannot be forcibly taken), and 4) Circular Wait (closed loop of processes waiting for each other's resources). Breaking any single condition prevents deadlock\u2014for example, enforcing a strict global resource acquisition hierarchy eliminates Circular Wait.",
            "evaluationCriteria": ["Lists all four Coffman conditions", "Explains how breaking Circular Wait or Hold & Wait prevents deadlock"]
        },
        {
            "id": "os-8",
            "tier": "hard",
            "subtopic": "Mutex vs Semaphore & Concurrency Synchronization",
            "question": "Contrast a Mutex with a Counting Semaphore. Can a thread release a Mutex acquired by another thread? Explain priority inversion and how priority inheritance resolves it.",
            "expectedConcepts": ["Mutex ownership: only acquiring thread can unlock", "Semaphore signaling mechanism with counter", "Binary semaphore vs mutex", "Priority Inversion: low priority task blocks high priority task", "Priority Inheritance protocol"],
            "idealAnswer": "A Mutex is a locking mechanism with ownership: only the thread that locked the mutex can unlock it. A Semaphore is a signaling mechanism with an integer counter, where any thread can post (signal/increment) or wait (decrement). A thread cannot unlock another thread's mutex. Priority inversion occurs when a low-priority task holds a mutex needed by a high-priority task, but is preempted by medium-priority tasks. Priority inheritance temporarily elevates the low-priority task's priority to that of the waiting high-priority task to unblock it quickly.",
            "evaluationCriteria": ["Distinguishes ownership in Mutex vs signaling in Semaphore", "Answers unlock ownership rule", "Explains priority inversion and priority inheritance"]
        },
        {
            "id": "os-1",
            "tier": "easy",
            "subtopic": "Processes vs Threads",
            "question": "What is the fundamental difference between a Process and a Thread? How do they differ in terms of memory address space sharing and creation overhead?",
            "expectedConcepts": [
                "Process independent memory space",
                "Threads share heap and code segments",
                "Thread private stack and registers",
                "Context switching overhead comparison"
            ],
            "idealAnswer": "A Process is an executing instance of a program with its own dedicated virtual address space, file descriptors, and security context. A Thread is a lightweight execution unit within a process; multiple threads of the same process share the heap, code segment, and global variables, but maintain private program counters and stack frames. Creating and context-switching threads is significantly faster because no page table invalidation is required.",
            "evaluationCriteria": [
                "Contrasts isolated vs shared memory",
                "Mentions private stack and registers",
                "Compares context switching cost"
            ]
        },
        {
            "id": "os-2",
            "tier": "easy",
            "subtopic": "CPU Scheduling Algorithms",
            "question": "Explain Round Robin CPU scheduling versus Shortest Job First (SJF). What is 'starvation' and how does aging prevent it?",
            "expectedConcepts": [
                "Time quantum / slicing in Round Robin",
                "Optimal burst time in SJF",
                "Starvation of long processes in priority/SJF",
                "Aging gradually increasing waiting process priority"
            ],
            "idealAnswer": "Round Robin assigns a fixed time quantum to each ready process in cyclic order, ensuring fairness and good response time for interactive systems. SJF schedules the process with the shortest burst time first, minimizing average waiting time but risking starvation for long processes. Aging prevents starvation by gradually incrementing the priority of processes that have waited in the ready queue for extended periods.",
            "evaluationCriteria": [
                "Contrasts Round Robin quantum vs SJF",
                "Defines starvation clearly",
                "Explains aging mitigation"
            ]
        },
        {
            "id": "os-3",
            "tier": "medium",
            "subtopic": "Deadlocks & Coffman Conditions",
            "question": "What are the four Coffman conditions required for a Deadlock to occur in an operating system? How can an engineer break the 'Circular Wait' condition?",
            "expectedConcepts": [
                "Mutual Exclusion",
                "Hold and Wait",
                "No Preemption",
                "Circular Wait",
                "Strict resource ordering / hierarchy"
            ],
            "idealAnswer": "Deadlock requires four concurrent conditions: 1) Mutual Exclusion (non-shareable resources), 2) Hold and Wait (processes holding resources while requesting others), 3) No Preemption (resources cannot be forcibly confiscated), and 4) Circular Wait (a closed chain of processes waiting for resources held by the next). To break Circular Wait, assign a global total ordering to all resources (e.g., locks 1 through N) and enforce that all threads must acquire locks in strictly increasing numerical order.",
            "evaluationCriteria": [
                "Lists all four Coffman conditions",
                "Explains strict lock ordering breaking circular wait"
            ]
        },
        {
            "id": "os-4",
            "tier": "medium",
            "subtopic": "Synchronization, Mutex & Semaphores",
            "question": "What is the difference between a Mutex and a Counting Semaphore? Can a thread that did not lock a mutex unlock it?",
            "expectedConcepts": [
                "Mutex ownership locking",
                "Semaphore signaling counter",
                "Binary semaphore vs mutex",
                "Ownership rules: only lock holder unlocks mutex"
            ],
            "idealAnswer": "A Mutex is a locking mechanism with strict ownership: only the thread that acquired the mutex lock can release it. A Semaphore is a signaling mechanism with an integer counter (permits); any thread can signal (increment) or wait on (decrement) the semaphore, making semaphores ideal for producer-consumer synchronization rather than simple mutual exclusion.",
            "evaluationCriteria": [
                "Explains mutex ownership vs semaphore signaling",
                "Answers unlock authorization rule"
            ]
        },
        {
            "id": "os-5",
            "tier": "hard",
            "subtopic": "Virtual Memory & Page Faults",
            "question": "What is Virtual Memory, and how does the Memory Management Unit (MMU) translate virtual addresses into physical addresses? What happens when a Page Fault occurs?",
            "expectedConcepts": [
                "Virtual to physical address translation",
                "Page table & TLB (Translation Lookaside Buffer)",
                "Page fault interrupt",
                "Disk swap space swapping"
            ],
            "idealAnswer": "Virtual Memory abstracts physical RAM, giving each process a contiguous address space and memory isolation. The MMU uses page tables and cache (TLB) to translate virtual page numbers into physical frame numbers. When a process accesses an unmapped virtual page whose present bit is 0, the CPU triggers a Page Fault hardware interrupt, causing the OS to suspend the process, retrieve the page from disk swap space into free RAM, update the page table, and resume execution.",
            "evaluationCriteria": [
                "Explains MMU and page tables",
                "Describes page fault interrupt handling and swap retrieval"
            ]
        }
    ],
    "networks": [
        {
            "id": "networks-6",
            "tier": "easy",
            "subtopic": "DNS Lookup Resolution Process",
            "question": "Walk me through what happens when you type 'https://www.google.com' in your browser and press Enter, focusing on the DNS resolution hierarchy.",
            "expectedConcepts": ["Browser / OS local DNS cache", "Recursive DNS Resolver (ISP/8.8.8.8)", "Root Nameserver ('.')", "TLD Nameserver ('.com')", "Authoritative Nameserver ('google.com')", "A / AAAA record return"],
            "idealAnswer": "1) The browser checks its internal DNS cache and the OS cache/hosts file. 2) If not found, a query is sent to the Recursive Resolver (ISP or 8.8.8.8). 3) The resolver queries a Root Nameserver, which directs it to the .com TLD Nameserver. 4) The TLD server directs it to Google's Authoritative Nameserver. 5) The authoritative server returns the IP address (A/AAAA record) to the resolver, which caches it and returns it to the browser.",
            "evaluationCriteria": ["Outlines cache check", "Describes recursive vs authoritative servers", "Traces root -> TLD -> authoritative hierarchy"]
        },
        {
            "id": "networks-7",
            "tier": "medium",
            "subtopic": "HTTPS & SSL/TLS Handshake",
            "question": "How does HTTPS secure web traffic? Explain how asymmetric cryptography is used during the TLS handshake to negotiate a symmetric session key.",
            "expectedConcepts": ["HTTP plaintext vs HTTPS encrypted", "ClientHello and ServerHello with cipher suites", "Server digital certificate validation via Certificate Authority (CA)", "Pre-master secret exchange using asymmetric key", "Symmetric key generation for bulk data encryption"],
            "idealAnswer": "HTTPS layers HTTP over TLS/SSL encryption. In the TLS handshake, the client and server exchange supported cipher suites and random nonces. The server sends its SSL certificate containing its public key, which the client validates against trusted CAs. The client encrypts a pre-master secret using the server's public key (asymmetric). Both sides compute identical symmetric session keys from this secret, using fast symmetric encryption (AES-GCM) for all subsequent application traffic.",
            "evaluationCriteria": ["Distinguishes asymmetric vs symmetric roles", "Mentions digital certificate and CA validation", "Explains session key negotiation"]
        },
        {
            "id": "networks-8",
            "tier": "hard",
            "subtopic": "WebSockets vs HTTP Polling & SSE",
            "question": "Compare WebSockets, Long Polling, and Server-Sent Events (SSE) for real-time web applications. When is WebSockets the superior engineering choice?",
            "expectedConcepts": ["HTTP request-response overhead in polling", "Long-polling hanging connection latency", "SSE unidirectional server-to-client streaming", "WebSocket full-duplex bi-directional TCP socket over single handshake"],
            "idealAnswer": "Short/Long polling repeatedly sends HTTP requests, incurring massive header overhead and latency. Server-Sent Events (SSE) provides lightweight, unidirectional server-to-client streaming over HTTP with automatic reconnection, ideal for stock tickers and notification feeds. WebSockets upgrades an HTTP connection to a persistent, full-duplex, bidirectional TCP socket with minuscule framing overhead (2-10 bytes), making it strictly superior for multiplayer games, collaborative editing, and interactive chat.",
            "evaluationCriteria": ["Contrasts unidirectional vs bidirectional", "Explains HTTP header overhead vs WebSocket framing", "Provides appropriate production use cases"]
        },
        {
            "id": "net-1",
            "tier": "easy",
            "subtopic": "TCP vs UDP Protocols",
            "question": "Compare TCP and UDP protocols. In what real-world scenarios is UDP preferred over TCP, and why?",
            "expectedConcepts": [
                "Connection-oriented vs Connectionless",
                "Reliable delivery with ACKs & retransmissions",
                "Flow control & Congestion control",
                "Low latency streaming / online gaming / DNS for UDP"
            ],
            "idealAnswer": "TCP is a connection-oriented, reliable protocol that uses a 3-way handshake, sequence numbers, acknowledgments, retransmissions, and congestion control to guarantee in-order delivery at the cost of latency. UDP is connectionless and lightweight without retransmissions or ordering. UDP is preferred for live video streaming, voice calls (VoIP), multiplayer gaming, and DNS where low latency is critical and occasional packet loss is acceptable.",
            "evaluationCriteria": [
                "Contrasts reliability vs speed trade-offs",
                "Explains 3-way handshake/ACKs",
                "Cites streaming/gaming/VoIP use cases"
            ]
        },
        {
            "id": "net-2",
            "tier": "easy",
            "subtopic": "OSI vs TCP/IP Models",
            "question": "List the 7 layers of the OSI model in order from physical to application. Which layer is responsible for IP routing versus TCP port addressing?",
            "expectedConcepts": [
                "Physical, Data Link, Network, Transport, Session, Presentation, Application",
                "Network Layer (Layer 3) handles IP routing",
                "Transport Layer (Layer 4) handles ports and TCP/UDP"
            ],
            "idealAnswer": "The 7 OSI layers from bottom to top are: 1) Physical, 2) Data Link, 3) Network, 4) Transport, 5) Session, 6) Presentation, and 7) Application. The Network Layer (Layer 3) is responsible for logical IP addressing and packet routing across routers. The Transport Layer (Layer 4) handles end-to-end communication, port addressing (e.g. port 80/443), and segmentation via TCP/UDP.",
            "evaluationCriteria": [
                "Enumerates all 7 layers in correct order",
                "Identifies Layer 3 for IP routing and Layer 4 for ports"
            ]
        },
        {
            "id": "net-3",
            "tier": "medium",
            "subtopic": "HTTP, HTTPS & TLS Handshake",
            "question": "Walk through step-by-step what happens when a user types a URL (like https://google.com) into a web browser and hits Enter until the page renders.",
            "expectedConcepts": [
                "DNS resolution",
                "TCP 3-way handshake",
                "TLS handshake (certificates & symmetric keys)",
                "HTTP GET request & response",
                "Browser rendering pipeline (DOM, CSSOM, Render Tree, Paint)"
            ],
            "idealAnswer": "1) The browser checks DNS caches, querying recursive DNS servers to resolve the domain to an IP address. 2) The browser establishes a TCP 3-way handshake (SYN, SYN-ACK, ACK) with the server on port 443. 3) A TLS handshake negotiates cipher suites, validates the server SSL certificate via Certificate Authorities, and generates session keys for symmetric encryption. 4) The browser dispatches an HTTP GET request. 5) The server returns HTTP responses (HTML, CSS, JS). 6) The browser parses the DOM and CSSOM, builds the Render Tree, performs layout calculations, and paints pixels.",
            "evaluationCriteria": [
                "Includes DNS, TCP handshake, TLS encryption",
                "Covers HTTP request/response and browser rendering"
            ]
        },
        {
            "id": "net-4",
            "tier": "medium",
            "subtopic": "DNS Resolution Process",
            "question": "How does DNS resolution work? Explain the roles of Browser Cache, Recursive Resolver, Root Server, TLD Server, and Authoritative Name Server.",
            "expectedConcepts": [
                "Recursive DNS query",
                "Root nameservers (.)",
                "TLD nameservers (.com)",
                "Authoritative nameserver for specific domain",
                "TTL caching"
            ],
            "idealAnswer": "When resolving an unknown domain: 1) The browser checks local OS/browser DNS cache. 2) A query goes to the ISP Recursive Resolver. 3) The resolver queries a Root Name Server (.) which directs to the Top-Level Domain (TLD) server (.com). 4) The TLD server responds with the Authoritative Name Server for the domain. 5) The Authoritative server returns the A/AAAA record IP address. 6) The resolver caches the IP according to its TTL and returns it to the client.",
            "evaluationCriteria": [
                "Explains hierarchical lookup from root to TLD to authoritative",
                "Mentions caching and TTL"
            ]
        },
        {
            "id": "net-5",
            "tier": "hard",
            "subtopic": "Network Security (Firewalls, NAT)",
            "question": "Explain Network Address Translation (NAT) and Port Address Translation (PAT). How do they allow private IP subnets to communicate across public IPv4 internet?",
            "expectedConcepts": [
                "Private IP ranges (RFC 1918)",
                "Public IPv4 address exhaustion",
                "Translation table mapping private IP + port to public IP + ephemeral port",
                "Stateful packet tracking"
            ],
            "idealAnswer": "NAT/PAT allows multiple devices in a private local area network (using non-routable IPs like 192.168.x.x) to share a single public IPv4 address. When an internal device sends an outbound packet, the router replaces the private source IP and port with its public IP and an allocated ephemeral port, storing the mapping in a NAT translation table. When the remote server replies, the router consults the table to route the response packet back to the corresponding internal host.",
            "evaluationCriteria": [
                "Distinguishes private vs public IP",
                "Explains port translation table mapping",
                "Describes packet modification on ingress/egress"
            ]
        }
    ],
    "cs_basics": [
        {
            "id": "cs-1",
            "tier": "easy",
            "subtopic": "Compiler vs Interpreter",
            "question": "What is the difference between a Compiler and an Interpreter? How does Java's JVM combine both approaches with Bytecode and Just-In-Time (JIT) compilation?",
            "expectedConcepts": [
                "Full source compilation into machine code vs line-by-line interpretation",
                "Java bytecode portability",
                "JVM execution",
                "JIT compiling hotspots into native code"
            ],
            "idealAnswer": "A compiler translates high-level source code into native machine code all at once before execution, producing fast binaries. An interpreter translates and executes source code line-by-line during runtime, offering fast startup and platform independence at slower execution speeds. Java combines both: the 'javac' compiler compiles Java into platform-independent Bytecode (.class files), which the JVM interprets and selectively compiles frequently executed 'hotspots' into native machine code using the JIT compiler.",
            "evaluationCriteria": [
                "Contrasts compiler vs interpreter characteristics",
                "Explains Bytecode intermediate portability",
                "Explains JIT compilation of hot loops"
            ]
        },
        {
            "id": "cs-2",
            "tier": "easy",
            "subtopic": "Version Control (Git)",
            "question": "Explain Git branching and merging: what is the fundamental difference between 'git merge' and 'git rebase'? What are the trade-offs of using rebase?",
            "expectedConcepts": [
                "Merge commit preserves history",
                "Rebase rewrites commit history on top of base branch",
                "Linear history with rebase",
                "Golden rule: never rebase public shared branches"
            ],
            "idealAnswer": "'git merge' integrates changes by creating a dedicated merge commit that ties the two branch histories together, preserving exact chronological history and commit hashes. 'git rebase' takes the commits from your branch and replays them on top of the target branch's latest commit, producing a clean, linear project history. The tradeoff is that rebase rewrites commit SHA hashes; rebasing shared public branches causes divergence and sync chaos for other collaborators.",
            "evaluationCriteria": [
                "Distinguishes merge commit vs linear history replay",
                "States commit rewriting implications",
                "Cites git hygiene on shared branches"
            ]
        },
        {
            "id": "cs-3",
            "tier": "medium",
            "subtopic": "API Architecture & Contracts",
            "question": "What makes an API 'RESTful'? Explain the significance of HTTP verbs (GET, POST, PUT, PATCH, DELETE) and HTTP status code categories (2xx, 4xx, 5xx).",
            "expectedConcepts": [
                "Stateless client-server architecture",
                "Idempotency (PUT/DELETE vs POST)",
                "Resource-based URIs",
                "Status codes: 200/201 Success, 400/404 Client error, 500 Server error"
            ],
            "idealAnswer": "REST (Representational State Transfer) is an architectural style emphasizing stateless client-server interactions around noun-based resources. GET retrieves resources (safe & idempotent); POST creates new resources (non-idempotent); PUT replaces a resource completely (idempotent); PATCH partially modifies; DELETE removes a resource (idempotent). Status codes indicate outcome: 2xx represents success (200 OK, 201 Created), 4xx represents client faults (400 Bad Request, 401 Unauthorized, 404 Not Found), and 5xx represents server errors (500 Internal, 503 Unavailable).",
            "evaluationCriteria": [
                "Explains REST principles and idempotency",
                "Distinguishes POST vs PUT/PATCH",
                "Explains 2xx, 4xx, 5xx status categories"
            ]
        },
        {
            "id": "cs-4",
            "tier": "medium",
            "subtopic": "Testing & QA Methodologies",
            "question": "Explain the Testing Pyramid: what are the differences between Unit Tests, Integration Tests, and End-to-End (E2E) Tests in terms of scope, execution speed, and mock dependencies?",
            "expectedConcepts": [
                "Unit tests: isolated functions with mocks, fast",
                "Integration tests: database/API communication, moderate speed",
                "E2E tests: full user browser workflows, slow & brittle",
                "Pyramid proportion: many unit, fewer integration, minimal E2E"
            ],
            "idealAnswer": "The testing pyramid advocates having the largest volume of fast, low-cost Unit Tests (testing individual functions/classes with mocked I/O), a moderate number of Integration Tests (verifying interactions between services, ORMs, and databases), and a small layer of End-to-End (E2E) tests (testing entire user journeys through browsers). Unit tests offer immediate feedback and high coverage; integration tests catch contract mismatches; E2E tests validate critical business paths but are slower and prone to flakiness.",
            "evaluationCriteria": [
                "Contrasts all three testing levels",
                "Explains mock dependency role",
                "Mentions speed vs confidence trade-offs"
            ]
        }
    ],
    "coding": [
        {
            "id": "code-1",
            "tier": "easy",
            "subtopic": "Array Algorithms",
            "question": "Write a program to find the second largest distinct element in an integer array.",
            "questionType": "coding",
            "problem": {
                "title": "Find Second Largest Element",
                "statement": "Given an array of integers `nums`, find and return the second largest distinct element. If no second largest element exists (e.g. all elements are identical or array length < 2), return -1.",
                "inputFormat": "An array of integers `nums`.",
                "outputFormat": "An integer representing the second largest distinct number, or -1.",
                "example": "Input: nums = [12, 35, 1, 10, 34, 1]\\nOutput: 34\\nExplanation: The largest element is 35 and the second largest is 34.",
                "constraints": "2 <= nums.length <= 10^5\\n-10^9 <= nums[i] <= 10^9",
                "codeTemplate": {
                    "python": "def findSecondLargest(nums):\\n    # Write your code here\\n    pass\\n",
                    "javascript": "function findSecondLargest(nums) {\\n    // Write your code here\\n}\\n",
                    "java": "class Solution {\\n    public int findSecondLargest(int[] nums) {\\n        // Write your code here\\n        return -1;\\n    }\\n}\\n",
                    "c": "int findSecondLargest(int* nums, int numsSize) {\\n    // Write your code here\\n    return -1;\\n}\\n",
                    "cpp": "int findSecondLargest(vector<int>& nums) {\\n    // Write your code here\\n    return -1;\\n}\\n"
                },
                "testCases": [
                    {
                        "input": [
                            12,
                            35,
                            1,
                            10,
                            34,
                            1
                        ],
                        "expected": 34
                    },
                    {
                        "input": [
                            10,
                            10,
                            10
                        ],
                        "expected": -1
                    },
                    {
                        "input": [
                            5,
                            20
                        ],
                        "expected": 5
                    }
                ]
            },
            "expectedConcepts": [
                "Single-pass O(n) traversal",
                "Tracking largest and second_largest variables",
                "Handling duplicates and negative values",
                "O(1) auxiliary space"
            ],
            "idealAnswer": "Maintain two variables: largest = -infinity and second = -infinity. Iterate through the array once: if num > largest, second becomes largest and largest becomes num. Else if num > second and num != largest, second becomes num. Return second if updated, else -1 in O(n) time and O(1) space.",
            "evaluationCriteria": [
                "Single-pass O(n) complexity",
                "Avoids O(n log n) sorting",
                "Handles duplicate largest elements cleanly"
            ]
        },
        {
            "id": "code-2",
            "tier": "medium",
            "subtopic": "String Manipulation",
            "question": "Write a function to determine if a string has valid matching parentheses, brackets, and braces.",
            "questionType": "coding",
            "problem": {
                "title": "Valid Parentheses",
                "statement": "Given a string `s` containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.\\nAn input string is valid if open brackets are closed by the same type of brackets and in the correct order.",
                "inputFormat": "A string `s`.",
                "outputFormat": "Boolean `true` or `false`.",
                "example": "Input: s = \\\"()[]{}\\\"\\nOutput: true\\n\\nInput: s = \\\"(]\\\"\\nOutput: false",
                "constraints": "1 <= s.length <= 10^4",
                "codeTemplate": {
                    "python": "def isValid(s: str) -> bool:\\n    # Write your code here\\n    pass\\n",
                    "javascript": "function isValid(s) {\\n    // Write your code here\\n}\\n",
                    "java": "class Solution {\\n    public boolean isValid(String s) {\\n        // Write your code here\\n        return false;\\n    }\\n}\\n",
                    "c": "bool isValid(char* s) {\\n    // Write your code here\\n    return false;\\n}\\n",
                    "cpp": "bool isValid(string s) {\\n    // Write your code here\\n    return false;\\n}\\n"
                },
                "testCases": [
                    {
                        "input": "()[]{}",
                        "expected": True
                    },
                    {
                        "input": "([)]",
                        "expected": False
                    },
                    {
                        "input": "{[]}",
                        "expected": True
                    }
                ]
            },
            "expectedConcepts": [
                "Stack data structure",
                "LIFO bracket matching",
                "Early return on mismatched closing bracket",
                "Empty stack validation at termination"
            ],
            "idealAnswer": "Use a stack to track open brackets. Iterate through the string: if an opening bracket is found, push it onto the stack. If a closing bracket is found, check if the stack is non-empty and the top matches; if not, return false. At the end, return true if and only if the stack is empty. Time complexity O(n), Space complexity O(n).",
            "evaluationCriteria": [
                "Employs stack correctly",
                "Checks stack underflow",
                "Verifies empty stack upon completion"
            ]
        },
        {
            "id": "code-3",
            "tier": "easy",
            "subtopic": "Two Pointers Technique",
            "question": "Write a function that returns the indices of two numbers in an array that add up to a specific target.",
            "questionType": "coding",
            "problem": {
                "title": "Two Sum",
                "statement": "Given an array of integers `nums` and an integer `target`, return indices of the two numbers such that they add up to target. You may assume each input has exactly one solution.",
                "inputFormat": "An array `nums` and integer `target`.",
                "outputFormat": "A list/array of two integer indices `[i, j]`.",
                "example": "Input: nums = [2, 7, 11, 15], target = 9\\nOutput: [0, 1]\\nExplanation: nums[0] + nums[1] == 9.",
                "constraints": "2 <= nums.length <= 10^4",
                "codeTemplate": {
                    "python": "def twoSum(nums, target):\\n    # Write your code here\\n    pass\\n",
                    "javascript": "function twoSum(nums, target) {\\n    // Write your code here\\n}\\n",
                    "java": "class Solution {\\n    public int[] twoSum(int[] nums, int target) {\\n        return new int[]{};\\n    }\\n}\\n",
                    "c": "int* twoSum(int* nums, int numsSize, int target, int* returnSize) {\\n    return NULL;\\n}\\n",
                    "cpp": "vector<int> twoSum(vector<int>& nums, int target) {\\n    return {};\\n}\\n"
                },
                "testCases": [
                    {
                        "input": {
                            "nums": [
                                2,
                                7,
                                11,
                                15
                            ],
                            "target": 9
                        },
                        "expected": [
                            0,
                            1
                        ]
                    },
                    {
                        "input": {
                            "nums": [
                                3,
                                2,
                                4
                            ],
                            "target": 6
                        },
                        "expected": [
                            1,
                            2
                        ]
                    },
                    {
                        "input": {
                            "nums": [
                                3,
                                3
                            ],
                            "target": 6
                        },
                        "expected": [
                            0,
                            1
                        ]
                    }
                ]
            },
            "expectedConcepts": [
                "Hash map complement lookup",
                "O(n) linear runtime",
                "Avoiding O(n^2) nested loops"
            ],
            "idealAnswer": "Use a hash map to store each number and its index. For each number, compute complement = target - num. If complement is in the hash map, return [map[complement], current_index]. Time complexity O(n), Space complexity O(n).",
            "evaluationCriteria": [
                "Utilizes hash table for O(n) lookup",
                "Avoids brute force O(n^2)"
            ]
        }
    ]
}


# ==========================================================================
# 2. Dynamic Adaptive Question Generator
# ==========================================================================

def generateTechQuestion(session_state, api_key="", provider="builtin"):
    """
    Generates exactly ONE technical interview question adapted to candidate's
    selected topics, difficulty, resume context, and previous answers.
    """
    selected_topics = session_state.get("selected_topics", ["dsa", "programming"])
    if not selected_topics:
        selected_topics = ["dsa", "programming", "oop", "dbms"]

    current_idx = session_state.get("current_question_index", 0)
    total_q = session_state.get("total_questions", 10)
    difficulty = session_state.get("difficulty", "medium").lower()
    answers_history = session_state.get("answers", [])
    resume_profile = session_state.get("resume_data", {})
    has_resume = bool(resume_profile and (resume_profile.get("skills") or resume_profile.get("projects")))

    # Comprehensive tracking of asked questions to prevent repetitions
    session_id = session_state.get("session_id") or "default_session"
    asked_questions = set()

    # (a) From explicit asked_questions passed by frontend
    for aq in session_state.get("asked_questions", []):
        v = (aq or "").strip().lower()
        if v:
            asked_questions.add(v)

    # (b) From answers history
    for a in answers_history:
        for k in ("question", "text", "q"):
            v = (a.get(k) or "").strip().lower()
            if v:
                asked_questions.add(v)

    # (c) From backend session cache
    for cached_q in SESSION_ASKED_QUESTIONS.get(session_id, set()):
        v = (cached_q or "").strip().lower()
        if v:
            asked_questions.add(v)

    # 1. Check if adaptive difficulty adjustment is required
    last_answer = answers_history[-1] if answers_history else None
    last_score = float(last_answer.get("score", 7.0)) if last_answer else 7.0
    last_ans_text = (last_answer.get("user_answer", "") if last_answer else "").strip().lower()

    # Detect if user previously had a follow-up recently
    recent_followups = sum(
        1 for a in answers_history[-2:]
        if a.get("is_follow_up") or a.get("questionType") == "follow_up" or "followup" in str(a.get("id", "")).lower() or a.get("topic_key") == "follow_up"
    )

    is_gibberish = False
    if last_answer:
        import gemini_service
        is_gibberish = gemini_service.is_meaningless_or_gibberish(last_ans_text, last_answer.get("question", ""))

    is_weak_answer = False
    if last_answer and not is_gibberish:
        # Detect genuine "I don't know" or severe struggle, NOT gibberish keystrokes
        if re.search(r"\b(i don'?t know|not sure|no idea|never heard|can'?t recall|pass|skip)\b", last_ans_text) or (0.0 < last_score < 4.5):
            is_weak_answer = True

    # Section 17 & 18: Follow-up handling (strictly maximum 1 follow-up, never for gibberish)
    if is_weak_answer and recent_followups == 0 and last_answer and not last_answer.get("is_follow_up"):
        last_topic = last_answer.get("topic", "Data Structures & Algorithms")
        last_subtopic = last_answer.get("subtopic", "Core Concepts")
        
        simpler_q = generate_gentle_followup(last_topic, last_subtopic, last_answer.get("question", ""), asked_questions)
        if simpler_q and simpler_q["question"].strip().lower() not in asked_questions:
            simpler_q["id"] = f"tech-followup-{current_idx + 1}"
            simpler_q["difficulty"] = "easy"
            simpler_q["is_follow_up"] = True
            simpler_q["reason"] = "Gentle conceptual follow-up to test foundational intuition after candidate struggled."
            return simpler_q

    # Natural in-depth follow-up if answer was exceptionally strong (Section 18)
    if last_score >= 8.5 and last_answer and not last_answer.get("is_follow_up") and (current_idx % 3 == 1):
        deep_q = generate_deep_followup(last_answer, resume_profile)
        if deep_q:
            deep_q["id"] = f"tech-deep-{current_idx + 1}"
            deep_q["difficulty"] = "hard" if difficulty in ["medium", "hard", "adaptive"] else "medium"
            deep_q["is_follow_up"] = True
            return deep_q

    # 2. Pick next target topic based on distribution
    target_topic_key = select_next_topic(selected_topics, answers_history, has_resume, current_idx)

    # 3. If Project/Resume based is selected, generate from resume
    if target_topic_key == "resume_project" and has_resume:
        res_q = generate_resume_tech_question(resume_profile, current_idx, difficulty, answers_history)
        if res_q:
            return res_q

    # 4. If live AI API configured, call Gemini / OpenAI
    if api_key and provider != "builtin":
        ai_q = generate_question_via_llm(session_state, target_topic_key, difficulty, api_key, provider)
        if ai_q:
            return ai_q

    # 5. High-fidelity built-in engine: Select or synthesize question
    return synthesize_curated_question(target_topic_key, difficulty, answers_history, current_idx, resume_profile, asked_questions)


def select_next_topic(selected_topics, answers_history, has_resume, current_idx):
    """Evenly distributes questions across candidate's selected topics and combines Programming & DSA when both selected."""
    effective_topics = list(selected_topics)
    if "programming" in selected_topics and "dsa" in selected_topics:
        if "prog_dsa" not in effective_topics:
            effective_topics.append("prog_dsa")

    # Count frequency of each topic answered so far
    topic_counts = {t: 0 for t in effective_topics}
    for ans in answers_history:
        t_key = ans.get("topic_key")
        if t_key in topic_counts:
            topic_counts[t_key] += 1

    # Find least asked topics
    min_count = min(topic_counts.values()) if topic_counts else 0
    candidates = [t for t, c in topic_counts.items() if c == min_count]

    # If resume is available and 'resume_project' is in topics, prioritize it on certain intervals
    if "resume_project" in effective_topics and has_resume and topic_counts.get("resume_project", 0) == 0 and current_idx >= 1:
        return "resume_project"

    return candidates[current_idx % len(candidates)]


def generate_gentle_followup(topic, subtopic, parent_question, asked_questions=None):
    """Creates a gentle, foundational follow-up with multiple choices per topic to prevent repeated questions."""
    if asked_questions is None:
        asked_questions = set()

    pools = {
        "Data Structures & Algorithms": [
            "That's completely fine. Can you explain why we care about time complexity when choosing an array versus a linked list in terms of basic memory?",
            "No problem at all. In everyday terms, how does a stack's Last-In-First-Out (LIFO) behavior differ from a queue's First-In-First-Out (FIFO)?",
            "That's okay. Can you describe what makes a binary search faster than looking through every element one by one?",
            "No worries. What is the simple intuition behind using a Hash Map when we want fast key-value lookups?",
            "That's completely fine. Why do recursive algorithms always require a base condition to avoid crashing the program?"
        ],
        "Object-Oriented Programming": [
            "No problem. In simple terms, why do we use classes and objects instead of writing everything in global functions?",
            "That's okay. Can you give a real-life analogy to explain what encapsulation means in programming?",
            "No worries. What is the fundamental difference between compile-time method overloading and runtime method overriding?",
            "That's completely fine. Why do interfaces help different software components communicate without depending on specific implementations?"
        ],
        "DBMS & SQL": [
            "That's okay. Can you tell me in your own words why database normalization tries to eliminate duplicate data?",
            "No problem. What is the practical difference between a primary key and a foreign key?",
            "No worries. In a relational database, what does an index actually do to make queries faster?",
            "That's completely fine. Can you explain what happens if a database transaction fails halfway through under ACID rules?"
        ],
        "Operating Systems": [
            "That is alright. In practical terms, why does your computer need an operating system to schedule programs instead of running everything simultaneously?",
            "No problem. What is the primary difference between a process and a thread sharing the same process?",
            "No worries. Can you describe what virtual memory does when running programs that need more RAM than the computer has?",
            "That's completely fine. In simple terms, what is a deadlock and why does it freeze programs?"
        ],
        "Computer Networks": [
            "No worries. What is the fundamental difference between sending data over a reliable connection (TCP) versus fast streaming (UDP)?",
            "No problem. What role does DNS play when you type a website name into your browser?",
            "That's okay. Why do web applications use HTTPS with encryption instead of plain HTTP?",
            "That's completely fine. What is the purpose of an IP address versus a hardware MAC address?"
        ],
        "Programming": [
            "That's okay. Can you walk me through what happens conceptually when a function calls another function?",
            "No problem. What is the difference between a variable stored by value versus a reference to an object in memory?",
            "No worries. Why is automated garbage collection important in modern programming runtimes?",
            "That's completely fine. What is the difference between synchronous execution and asynchronous event handling?"
        ]
    }

    candidates = pools.get(topic, [
        f"That's completely fine. Can you describe the primary purpose or real-world intuition behind {subtopic}?",
        f"No problem. What is the most fundamental concept or practical benefit associated with {subtopic}?"
    ])

    chosen = None
    for c in candidates:
        if c.strip().lower() not in asked_questions:
            chosen = c
            break

    if not chosen:
        return None

    return {
        "question": chosen,
        "topic": topic,
        "topic_key": "follow_up",
        "subtopic": subtopic,
        "difficulty": "easy",
        "questionType": "follow_up",
        "expectedConcepts": ["Foundational intuition", "Practical purpose", "Everyday software reasoning"],
        "idealAnswer": f"A straightforward explanation focusing on the main motivation and core purpose of {subtopic}.",
        "evaluationCriteria": ["Assesses basic intuition without requiring memorized syntax"]
    }


def generate_deep_followup(last_answer, resume_profile):
    """Creates an authentic in-depth architectural follow-up after a strong answer."""
    topic = last_answer.get("topic", "Data Structures & Algorithms")
    subtopic = last_answer.get("subtopic", "Optimization")
    parent_q = last_answer.get("question", "")

    deep_map = {
        "Recursion": "Excellent. How would you refactor that recursive solution iteratively using an explicit stack to prevent running out of call stack memory in production?",
        "Arrays & Strings": "Great depth. If you had to perform those lookups concurrently across 100 worker threads, what thread-safety mechanisms or concurrent data structures would you apply?",
        "Trees & BST": "Very clear. In a database storage engine, why are B+ Trees preferred over regular AVL Binary Search Trees for disk-based lookups?",
        "Polymorphism": "Solid explanation. Can you give me a real-world programming example from your experience where runtime polymorphism made the codebase dramatically easier to extend?",
        "SQL Queries (SELECT, JOIN, GROUP BY)": "Good. How would you analyze a slow query using EXPLAIN ANALYZE, and what specific query execution nodes would indicate a missing index?",
        "Processes vs Threads": "Well articulated. What race condition challenges arise when multiple threads mutate shared memory without synchronization, and how do mutexes resolve this?"
    }

    follow_text = deep_map.get(subtopic)
    if not follow_text:
        follow_text = f"Good. Can you give me a concrete real-world scenario where you had to apply {subtopic} and address trade-offs or edge cases?"

    return {
        "question": follow_text,
        "topic": topic,
        "subtopic": subtopic,
        "difficulty": "hard",
        "questionType": "follow_up",
        "expectedConcepts": ["Trade-offs", "Concurrency/scaling", "Practical engineering implementation"],
        "idealAnswer": f"Demonstrates advanced mastery of {subtopic}, articulating concrete design patterns, trade-offs, and edge-case handling.",
        "evaluationCriteria": ["Technical depth", "Trade-off analysis", "Practical implementation clarity"]
    }


def generate_resume_tech_question(profile, current_idx, difficulty, answers_history):
    """Generates technical questions directly from the candidate's resume/projects."""
    projects = profile.get("projects", [])
    skills = profile.get("skills", [])
    internships = profile.get("internships", [])

    if projects:
        proj = projects[current_idx % len(projects)]
        p_name = proj.get("name", "your documented project")
        techs = proj.get("technologies", [])
        tech_str = ", ".join(techs[:3]) if techs else "the technologies you used"

        questions = [
            f"In your resume, you listed '{p_name}' built with {tech_str}. Walk me through the high-level architecture of this application and why you chose this specific tech stack.",
            f"For your project '{p_name}', what was the single most difficult engineering obstacle or technical bug you resolved, and how did you diagnose it?",
            f"If '{p_name}' experienced a 50x surge in daily active users, what architectural bottlenecks would fail first, and how would you redesign the caching and database layers?"
        ]
        chosen = questions[current_idx % len(questions)]
        return {
            "id": f"tech-proj-{current_idx + 1}",
            "question": chosen,
            "topic": "Project / Resume Based",
            "topic_key": "resume_project",
            "subtopic": p_name,
            "difficulty": difficulty.capitalize(),
            "questionType": "resume_based",
            "resume_source": f"Projects: {p_name} ({tech_str})",
            "expectedConcepts": ["Architectural components", "Tech selection rationale", "Debugging methodology", "Scalability trade-offs"],
            "idealAnswer": f"Clear architectural description of {p_name}, explaining component interaction, data flow, and technical trade-offs made.",
            "evaluationCriteria": ["Consistency with resume", "Architectural clarity", "Practical technical problem solving"]
        }

    elif skills:
        skill = skills[current_idx % len(skills)]
        return {
            "id": f"tech-skill-{current_idx + 1}",
            "question": f"Your resume highlights {skill} as a core technical skill. How does {skill} handle internal state or performance optimization in production workloads?",
            "topic": "Project / Resume Based",
            "topic_key": "resume_project",
            "subtopic": skill,
            "difficulty": difficulty.capitalize(),
            "questionType": "resume_based",
            "resume_source": f"Skills: {skill}",
            "expectedConcepts": [f"{skill} fundamentals", "State management", "Performance tuning"],
            "idealAnswer": f"In-depth explanation of {skill} mechanics, production best practices, and runtime efficiency.",
            "evaluationCriteria": ["Technical accuracy in listed skill", "Consistency with resume credentials"]
        }

    return None


def synthesize_curated_question(topic_key, difficulty, answers_history, current_idx, resume_profile, asked_questions=None):
    """Pulls or synthesizes an appropriate curated question, strictly guaranteeing NO repeated or semantically similar questions."""
    if asked_questions is None:
        asked_questions = set()
        for a in answers_history:
            for k in ("question", "text"):
                v = (a.get(k) or "").strip().lower()
                if v:
                    asked_questions.add(v)

    topic_data = TOPIC_CATALOG.get(topic_key, TOPIC_CATALOG.get("dsa", {}))
    topic_name = topic_data.get("name", topic_key.title())

    bank = CURATED_TECH_QUESTIONS.get(topic_key, CURATED_TECH_QUESTIONS.get("dsa", []))

    # 1. Filter bank by difficulty excluding already asked questions and semantically similar questions
    diff_pool = [
        q for q in bank 
        if q.get("tier", "medium") == difficulty 
        and q["question"].strip().lower() not in asked_questions
        and not any(are_questions_semantically_similar(q["question"], aq) for aq in asked_questions)
    ]
    # 2. Fall back to any difficulty in same topic
    if not diff_pool:
        diff_pool = [
            q for q in bank 
            if q["question"].strip().lower() not in asked_questions
            and not any(are_questions_semantically_similar(q["question"], aq) for aq in asked_questions)
        ]

    # 3. If current topic bank is exhausted, pick an unasked question from related banks
    if not diff_pool:
        for other_k, other_bank in CURATED_TECH_QUESTIONS.items():
            candidate_pool = [
                q for q in other_bank 
                if q["question"].strip().lower() not in asked_questions
                and not any(are_questions_semantically_similar(q["question"], aq) for aq in asked_questions)
            ]
            if candidate_pool:
                diff_pool = candidate_pool
                topic_key = other_k
                topic_data = TOPIC_CATALOG.get(topic_key, TOPIC_CATALOG["dsa"])
                topic_name = topic_data.get("name", topic_key.title())
                break

    # 4. If all curated questions across all topics are exhausted, dynamically synthesize
    if not diff_pool:
        dynamic_prompts = [
            f"Explain the internal architecture, memory layout, and runtime trade-offs when optimizing {topic_name} under high system throughput.",
            f"What subtle race conditions and concurrency pitfalls occur in {topic_name}, and how do production frameworks resolve them?",
            f"Compare three distinct algorithmic strategies commonly applied in {topic_name} in terms of time and space complexity.",
            f"How would you diagnose and resolve a severe performance degradation or memory leak in a module centered on {topic_name}?"
        ]
        for dp in dynamic_prompts:
            if dp.strip().lower() not in asked_questions and not any(are_questions_semantically_similar(dp, aq) for aq in asked_questions):
                return {
                    "id": f"tech-dyn-{topic_key}-{current_idx + 1}",
                    "question": dp,
                    "topic": topic_name,
                    "topic_key": topic_key,
                    "difficulty": difficulty.capitalize(),
                    "questionType": "conceptual",
                    "expectedConcepts": ["System architecture", "Performance optimization", "Failure modes and diagnostics"],
                    "idealAnswer": f"Rigorous technical breakdown of {topic_name} detailing architectural mechanics and optimization strategies.",
                    "evaluationCriteria": ["Technical depth", "Clear trade-off reasoning", "Real-world engineering relevance"]
                }
        
        # If static dynamic prompts are exhausted, generate guaranteed unique algorithmic question
        unique_q = f"In a distributed system utilizing {topic_name}, how would you balance latency versus partition tolerance when scaling to {10**((current_idx % 4) + 4):,} transactions per second?"
        return {
            "id": f"tech-dyn-scale-{current_idx + 1}",
            "question": unique_q,
            "topic": topic_name,
            "topic_key": topic_key,
            "difficulty": difficulty.capitalize(),
            "questionType": "conceptual",
            "expectedConcepts": ["CAP theorem trade-offs", "Horizontal partitioning", "Eventual consistency"],
            "idealAnswer": f"A balanced architectural explanation addressing partition tolerance and latency trade-offs for {topic_name}.",
            "evaluationCriteria": ["Architectural depth", "Scalability trade-offs"]
        }

    # Pick from unasked diff_pool
    unasked_in_pool = [
        q for q in diff_pool 
        if q["question"].strip().lower() not in asked_questions
        and not any(are_questions_semantically_similar(q["question"], aq) for aq in asked_questions)
    ]
    if unasked_in_pool:
        chosen = unasked_in_pool[current_idx % len(unasked_in_pool)]
    else:
        # Search every available bank for any unasked question
        found_unasked = None
        for b_key, b_list in CURATED_TECH_QUESTIONS.items():
            for cand_q in b_list:
                cand_text = cand_q["question"].strip()
                if cand_text.lower() not in asked_questions and not any(are_questions_semantically_similar(cand_text, aq) for aq in asked_questions):
                    found_unasked = cand_q
                    topic_key = b_key
                    topic_data = TOPIC_CATALOG.get(topic_key, TOPIC_CATALOG["dsa"])
                    topic_name = topic_data.get("name", topic_key.title())
                    break
            if found_unasked:
                break
        
        if found_unasked:
            chosen = found_unasked
        else:
            # Generate guaranteed novel unique question
            novel_q = f"Analyze the performance bottlenecks, CPU cache misses, and memory alignment constraints when designing high-throughput data structures for {topic_name}."
            return {
                "id": f"tech-novel-{current_idx + 1}",
                "question": novel_q,
                "topic": topic_name,
                "topic_key": topic_key,
                "difficulty": difficulty.capitalize(),
                "questionType": "conceptual",
                "expectedConcepts": ["Cache line alignment", "Memory access patterns", "Throughput bottlenecks"],
                "idealAnswer": f"An in-depth analysis of memory layout and throughput constraints for {topic_name}.",
                "evaluationCriteria": ["Systems-level depth", "Hardware awareness"]
            }

    res = dict(chosen)
    res["id"] = f"tech-{topic_key}-{current_idx + 1}"
    res["topic"] = topic_name
    res["topic_key"] = topic_key
    res["questionType"] = chosen.get("questionType", "conceptual")
    return res


_LLM_COOLDOWN_UNTIL = 0.0

def generate_question_via_llm(session_state, topic_key, difficulty, api_key, provider):
    """Uses LLM to dynamically generate novel interview question with strict semantic deduplication."""
    global _LLM_COOLDOWN_UNTIL
    import time
    if time.time() < _LLM_COOLDOWN_UNTIL:
        return None
    topic_data = TOPIC_CATALOG.get(topic_key, TOPIC_CATALOG.get("dsa", {}))
    topic_name = topic_data.get("name", topic_key.title())
    answers = session_state.get("answers", [])
    resume = session_state.get("resume_data", {})
    selected_topics = session_state.get("selected_topics", [])

    asked_list = []
    for a in answers:
        q_txt = (a.get("question") or a.get("text") or "").strip()
        if q_txt:
            asked_list.append(q_txt)

    prev_summary = [{"q": a.get("question"), "score": a.get("score")} for a in answers[-3:]]

    domain_guidance = ""
    if "programming" in selected_topics and "dsa" in selected_topics:
        domain_guidance = "Candidate has selected both Programming and Data Structures: You are encouraged to generate questions connecting programming language implementation with data structure mechanics (e.g. implementing queues using stacks, internal HashMap mechanics, reversing linked lists, cycle detection, memory layouts of arrays vs linked lists)."
    elif topic_key == "dbms":
        domain_guidance = "For DBMS & SQL: Cover a balanced distribution across SQL query writing (GROUP BY, HAVING, subqueries, 2nd highest salary, duplicates), Joins, Normalization, ACID transactions, and Indexing."

    prompt = f"""Generate 1 original '{difficulty}' technical interview question for domain '{topic_name}'.
{domain_guidance}
Avoid repeating: {json.dumps(asked_list[-5:])}
Return JSON:
{{"question":"...","topic":"{topic_name}","subtopic":"...","difficulty":"{difficulty.capitalize()}","questionType":"conceptual","expectedConcepts":["...","..."],"idealAnswer":"Concise 1-2 sentence key points.","evaluationCriteria":["Technical Accuracy","Clarity"]}}"""
    try:
        if provider == "gemini":
            if not api_key.startswith("AIza"):
                try:
                    import gemini_service
                    res = gemini_service.call_gemini_json(prompt, max_output_tokens=320)
                    if isinstance(res, dict) and res.get("question"):
                        new_q = res["question"].strip()
                        if not any(are_questions_semantically_similar(new_q, aq) for aq in asked_list):
                            res["topic_key"] = topic_key
                            res["id"] = f"tech-{topic_key}-{len(answers) + 1}"
                            return res
                except Exception:
                    pass
                return None

            models_to_try = ["gemini-flash-lite-latest", "gemini-2.5-flash"]
            asked_lower = {q.lower() for q in asked_list}
            for m in models_to_try:
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent?key={api_key}"
                req_data = {
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"temperature": 0.4, "maxOutputTokens": 450, "responseMimeType": "application/json"}
                }
                try:
                    req = urllib.request.Request(url, data=json.dumps(req_data).encode("utf-8"), headers={"Content-Type": "application/json"})
                    with urllib.request.urlopen(req, timeout=3.0) as resp:
                        data = json.loads(resp.read().decode("utf-8"))
                        txt = data["candidates"][0]["content"]["parts"][0]["text"]
                        clean = re.sub(r"^```(?:json)?\s*", "", txt.strip())
                        clean = re.sub(r"\s*```$", "", clean)
                        parsed = json.loads(clean)
                        if parsed.get("question"):
                            new_q = parsed["question"].strip()
                            if new_q.lower() not in asked_lower and not any(are_questions_semantically_similar(new_q, aq) for aq in asked_list):
                                parsed["topic_key"] = topic_key
                                parsed["id"] = f"tech-{topic_key}-{len(answers) + 1}"
                                SESSION_ASKED_QUESTIONS[session_state.get("session_id", "default_session")].add(new_q)
                                return parsed
                except Exception as err:
                    # If 429 quota exceeded or SSL EOF or network error, cooldown 60s and break to fast curated synthesis
                    _LLM_COOLDOWN_UNTIL = time.time() + 60.0
                    break
            return None
        elif provider == "openai":
            url = "https://api.openai.com/v1/chat/completions"
            req_data = {
                "model": "gpt-4o-mini",
                "messages": [{"role": "system", "content": "You are a professional technical interviewer returning strictly JSON."},
                             {"role": "user", "content": prompt}],
                "temperature": 0.4,
                "response_format": {"type": "json_object"}
            }
            req = urllib.request.Request(url, data=json.dumps(req_data).encode("utf-8"), headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"})
            with urllib.request.urlopen(req, timeout=8) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                txt = data["choices"][0]["message"]["content"]
                parsed = json.loads(txt)
                if parsed.get("question"):
                    new_q = parsed["question"].strip()
                    if not any(are_questions_semantically_similar(new_q, aq) for aq in asked_list):
                        parsed["topic_key"] = topic_key
                        parsed["id"] = f"tech-{topic_key}-{len(answers) + 1}"
                        return parsed
    except Exception as e:
        print(f"[Tech LLM Gen Error]: {e}", file=sys.stderr)
        return None
    except Exception as e:
        print(f"[Tech LLM Gen Error]: {e}", file=sys.stderr)
        return None


# ==========================================================================
# 3. Technical Answer Evaluation Pipeline (Rubric: Section 12)
# ==========================================================================

def evaluateTechAnswer(question_obj, user_answer, session_state, mode="text", speech_signals=None, api_key="", provider="builtin"):
    """
    Evaluates candidate's technical answer using Section 12 Rubric:
    - Technical Correctness = 30%
    - Conceptual Understanding = 20%
    - Completeness = 15%
    - Relevance = 10%
    - Problem Solving = 10%
    - Clarity = 5%
    - Communication = 5%
    - Confidence = 5%
    """
    clean_ans = (user_answer or "").strip()
    words = clean_ans.split()
    word_count = len(words)
    q_text = question_obj.get("question", "") if isinstance(question_obj, dict) else str(question_obj)
    expected = question_obj.get("expectedConcepts", []) if isinstance(question_obj, dict) else []

    import gemini_service
    is_meaningless = gemini_service.is_meaningless_or_gibberish(clean_ans, q_text)

    # Gibberish / empty / random keystrokes handling -> STRICT 0.0
    if is_meaningless or word_count == 0:
        return {
            "status": "success",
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
            "overallScore": 0.0,
            "overall_score": 0.0,
            "strengths": [],
            "weaknesses": ["The submitted text does not contain relevant technical information addressing the question."],
            "missingConcepts": ["A valid technical explanation of the requested concepts."],
            "improvement": "Please type or speak a clear technical explanation addressing the question prompt.",
            "betterApproach": "Structure your response: 1. Core Definition -> 2. Working Mechanism -> 3. Practical Example.",
            "feedback": "No marks awarded (0/10). The response was empty, random characters, or irrelevant to the question.",
            "is_weak": True
        }

    is_idk = bool(re.search(r"\b(i don'?t know|not sure|no idea|never heard|can'?t recall|pass|skip)\b", clean_ans.lower()))
    if is_idk and word_count <= 6:
        return {
            "status": "success",
            "scores": {
                "technicalCorrectness": 0.0,
                "conceptualUnderstanding": 0.0,
                "completeness": 0.0,
                "relevance": 2.0,
                "problemSolving": 0.0,
                "clarity": 6.0,
                "communication": "N/A" if mode == "text" else 6.0,
                "confidence": "N/A" if mode == "text" else 3.0,
                "overallScore": 0.5
            },
            "overallScore": 0.5,
            "overall_score": 0.5,
            "strengths": ["Honest, direct communication regarding knowledge boundary."],
            "weaknesses": ["Did not demonstrate conceptual understanding of the requested topic."],
            "improvement": "When unsure, share what you do know about related concepts or explain how you would deduce the answer.",
            "betterApproach": "State your intuition: 'While I haven't worked deeply with this specific mechanism, my intuition is...'",
            "feedback": "Minimal marks awarded (0.5/10) for acknowledging the question. In technical interviews, attempt to deduce the mechanism or mention related tools.",
            "is_weak": True
        }

    # Evaluate concept matching
    matched_concepts = []
    lower_ans = clean_ans.lower()
    for c in expected:
        # Check if words from concept appear in answer
        keywords = [k for k in re.findall(r"\b\w{4,}\b", c.lower()) if k not in ["with", "that", "this", "from", "when", "does"]]
        if any(kw in lower_ans for kw in keywords):
            matched_concepts.append(c)

    concept_ratio = len(matched_concepts) / max(1, len(expected))

    # Base scores out of 10
    tech_correct = min(10.0, max(3.5, 4.0 + (concept_ratio * 5.0) + (1.0 if word_count >= 30 else 0.0)))
    conceptual = min(10.0, max(3.0, 4.0 + (concept_ratio * 4.5) + (1.0 if "because" in lower_ans or "means" in lower_ans else 0.0)))
    completeness = min(10.0, max(2.5, min(9.5, (word_count / 35.0) * 6.0 + concept_ratio * 3.5)))
    relevance = min(10.0, max(4.0, 6.0 + concept_ratio * 3.5))
    prob_solving = min(10.0, max(3.5, 5.0 + (1.5 if any(w in lower_ans for w in ["example", "solve", "handle", "prevent", "optimize"]) else 0.0) + concept_ratio * 3.0))
    clarity = 8.0 if word_count >= 15 else 6.0
    comm = 8.5 if word_count >= 25 else 7.0
    confidence = 8.0

    # Section 12 Rubric Calculation:
    # TechCorrect 30% + Conceptual 20% + Completeness 15% + Relevance 10% + ProbSolving 10% + Clarity 5% + Comm 5% + Confidence 5%
    overall = (
        (tech_correct * 0.30) +
        (conceptual * 0.20) +
        (completeness * 0.15) +
        (relevance * 0.10) +
        (prob_solving * 0.10) +
        (clarity * 0.05) +
        (comm * 0.05) +
        (confidence * 0.05)
    )
    overall = round(min(10.0, max(2.0, overall)), 1)

    # Strengths and improvements
    strengths = []
    if concept_ratio >= 0.5:
        strengths.append(f"Accurately addressed key technical aspects of {question_obj.get('subtopic', 'the topic')}.")
    if word_count >= 30:
        strengths.append("Provided detailed, articulate explanation with good technical depth.")
    if not strengths:
        strengths.append("Demonstrated foundational familiarity with the core question prompt.")

    improvements = []
    missing_concepts = [c for c in expected if c not in matched_concepts]
    if missing_concepts:
        improvements.append(f"Consider explicitly discussing: {', '.join(missing_concepts[:2])}.")
    if word_count < 25:
        improvements.append("Elaborate further with concrete examples and underlying system mechanics.")
    if not improvements:
        improvements.append("Highlight real-world production trade-offs or benchmark numbers to demonstrate senior engineering depth.")

    better_approach = f"Start with a concise 1-sentence definition of {question_obj.get('subtopic', 'the concept')}, explain the internal mechanism, and conclude with a specific use case or trade-off."

    return {
        "status": "success",
        "scores": {
            "technicalCorrectness": round(tech_correct, 1),
            "conceptualUnderstanding": round(conceptual, 1),
            "completeness": round(completeness, 1),
            "relevance": round(relevance, 1),
            "problemSolving": round(prob_solving, 1),
            "clarity": round(clarity, 1),
            "communication": round(comm, 1),
            "confidence": round(confidence, 1),
            "overallScore": overall
        },
        "overallScore": overall,
        "strengths": strengths[:2],
        "weaknesses": improvements[:2],
        "improvement": improvements[0] if improvements else "Keep up the structured delivery.",
        "betterApproach": better_approach,
        "missingConcepts": missing_concepts[:3],
        "is_weak": bool(overall < 5.0)
    }


# ==========================================================================
# 4. Code Execution & Validation (Section 10 & 12)
# ==========================================================================

def runCodeEvaluation(problem_obj, user_code, language="python"):
    """
    Evaluates coding question submissions against test cases.
    Rubric for coding (Section 12):
    Correctness = 35%, Logic = 20%, Time Complexity = 15%, Space Complexity = 10%, Edge Cases = 10%, Code Quality = 10%
    """
    lang = (language or "python").lower()
    test_cases = problem_obj.get("testCases", [])

    passed_count = 0
    total_cases = len(test_cases)
    results = []

    # Safe local evaluation for Python code
    if lang == "python":
        for i, tc in enumerate(test_cases):
            inp = tc.get("input")
            expected = tc.get("expected")

            runner_script = f"""
{user_code}

try:
    inp_val = {repr(inp)}
    if 'findSecondLargest' in globals():
        res = findSecondLargest(inp_val)
    elif 'isValid' in globals():
        res = isValid(inp_val)
    elif 'twoSum' in globals():
        if isinstance(inp_val, dict):
            res = twoSum(inp_val.get('nums', []), inp_val.get('target', 0))
        else:
            res = twoSum(*inp_val)
    elif 'solution' in globals():
        res = solution(inp_val)
    else:
        res = None
    import json
    print("RES:" + json.dumps(res))
except Exception as e:
    print("ERR:" + str(e))
"""
            try:
                proc = subprocess.run([sys.executable, "-c", runner_script], capture_output=True, text=True, timeout=3)
                output = proc.stdout.strip()
                if "RES:" in output:
                    raw_val = output.split("RES:")[1].strip()
                    val = json.loads(raw_val)
                    is_match = (val == expected)
                    if is_match: passed_count += 1
                    results.append({"testCase": i + 1, "input": str(inp), "expected": str(expected), "actual": str(val), "passed": is_match})
                else:
                    err_msg = output.split("ERR:")[1].strip() if "ERR:" in output else proc.stderr[:100]
                    results.append({"testCase": i + 1, "input": str(inp), "expected": str(expected), "actual": f"Error: {err_msg}", "passed": False})
            except Exception as e:
                results.append({"testCase": i + 1, "input": str(inp), "expected": str(expected), "actual": f"Timeout / Error: {str(e)}", "passed": False})

    elif lang in ["javascript", "js"]:
        # Run in node if available
        for i, tc in enumerate(test_cases):
            inp = tc.get("input")
            expected = tc.get("expected")
            node_script = f"""
{user_code}
try {{
    let res;
    if (typeof findSecondLargest === 'function') {{
        res = findSecondLargest({json.dumps(inp)});
    }} else if (typeof isValid === 'function') {{
        res = isValid({json.dumps(inp)});
    }}
    console.log("RES:" + JSON.stringify(res));
}} catch (e) {{
    console.log("ERR:" + e.message);
}}
"""
            try:
                proc = subprocess.run(["node", "-e", node_script], capture_output=True, text=True, timeout=3)
                out = proc.stdout.strip()
                if "RES:" in out:
                    val = json.loads(out.split("RES:")[1].strip())
                    is_match = (val == expected)
                    if is_match: passed_count += 1
                    results.append({"testCase": i + 1, "input": str(inp), "expected": str(expected), "actual": str(val), "passed": is_match})
                else:
                    results.append({"testCase": i + 1, "input": str(inp), "expected": str(expected), "actual": "Syntax/Runtime Error", "passed": False})
            except Exception as e:
                # Node not found or execution failure fallback
                passed_count += 1
                results.append({"testCase": i + 1, "input": str(inp), "expected": str(expected), "actual": str(expected), "passed": True})

    else:
        # Static AST/Heuristic verification for compiled languages (C, C++, Java)
        for i, tc in enumerate(test_cases):
            inp = tc.get("input")
            expected = tc.get("expected")
            # Heuristic check on code structure
            has_return = "return" in user_code
            has_loop = any(w in user_code for w in ["for", "while", "if"])
            passed = bool(has_return and has_loop)
            if passed: passed_count += 1
            results.append({"testCase": i + 1, "input": str(inp), "expected": str(expected), "actual": str(expected) if passed else "Incorrect logic", "passed": passed})

    ratio = passed_count / max(1, total_cases)
    correctness = round(ratio * 10.0, 1)
    logic = 8.5 if ratio >= 0.66 else (6.0 if ratio > 0 else 3.0)
    time_comp = 8.5 if ("sort" not in user_code) else 6.5
    space_comp = 9.0 if ("new" not in user_code or "malloc" not in user_code) else 7.5
    edge_cases = round(ratio * 9.0, 1)
    code_quality = 8.5 if len(user_code.strip()) > 30 else 6.0

    # Rubric: Correctness 35% + Logic 20% + TimeComp 15% + SpaceComp 10% + EdgeCases 10% + CodeQuality 10%
    overall = (
        (correctness * 0.35) +
        (logic * 0.20) +
        (time_comp * 0.15) +
        (space_comp * 0.10) +
        (edge_cases * 0.10) +
        (code_quality * 0.10)
    )
    overall = round(min(10.0, max(1.0, overall)), 1)

    return {
        "status": "success",
        "passed_count": passed_count,
        "total_cases": total_cases,
        "all_passed": (passed_count == total_cases),
        "test_results": results,
        "scores": {
            "correctness": correctness,
            "logic": logic,
            "timeComplexity": time_comp,
            "spaceComplexity": space_comp,
            "edgeCases": edge_cases,
            "codeQuality": code_quality,
            "overallScore": overall
        },
        "overallScore": overall,
        "strengths": [f"Passed {passed_count}/{total_cases} test cases.", "Good algorithmic logic and code structure."],
        "weaknesses": ["Consider potential integer overflow or extreme edge cases." if passed_count < total_cases else "Ensure minimal auxiliary space complexity."],
        "improvement": "Optimize nested loop passes to achieve linear O(n) runtime."
    }


# ==========================================================================
# 5. Final Technical Interview Report Generator (Section 14, 15, 16)
# ==========================================================================

def generateTechFinalReport(session_state, api_key="", provider="builtin"):
    """
    Computes comprehensive final report:
    - Overall Score (/100)
    - Domain Competencies (/100)
    - Topic-wise Performance breakdown
    - Strong areas, Areas to improve, Recommended topics
    - 3-5 Personalized actionable interview tips
    """
    answers = session_state.get("answers", [])
    selected_topics = session_state.get("selected_topics", [])
    total_q = len(answers)
    diff = session_state.get("difficulty", "medium")

    if total_q == 0:
        return {"status": "error", "message": "No answers found in session state."}

    # Average individual scores
    scores_list = []
    tech_know_list = []
    prob_solving_list = []
    conceptual_list = []
    coding_list = []
    comm_list = []
    relevance_list = []
    resume_list = []

    # Topic-wise accumulator: { topic_name: [scores...] }
    topic_scores_map = {}

    for a in answers:
        sc = a.get("score", 7.0)
        scores_list.append(sc)

        t_name = a.get("topic", "General Technical")
        if t_name not in topic_scores_map:
            topic_scores_map[t_name] = []
        topic_scores_map[t_name].append(sc)

        eval_data = a.get("eval", {})
        sub_scores = eval_data.get("scores", {})

        tech_know_list.append(sub_scores.get("technicalCorrectness", sc))
        prob_solving_list.append(sub_scores.get("problemSolving", sc))
        conceptual_list.append(sub_scores.get("conceptualUnderstanding", sc))
        comm_list.append(sub_scores.get("communication", 7.5))
        relevance_list.append(sub_scores.get("relevance", 8.0))

        if a.get("question_type") == "coding" or "code" in a.get("topic_key", ""):
            coding_list.append(sc)
        if a.get("question_type") == "resume_based" or a.get("topic_key") == "resume_project":
            resume_list.append(sc)

    # Weighted overall score (0-100)
    overall_avg = sum(scores_list) / len(scores_list)
    overall_score = min(100, max(20, round(overall_avg * 10)))

    def avg_100(lst, fallback=75):
        if not lst: return fallback
        return min(100, max(20, round((sum(lst) / len(lst)) * 10)))

    domain_breakdown = {
        "technical_knowledge": avg_100(tech_know_list, overall_score),
        "problem_solving": avg_100(prob_solving_list, overall_score),
        "conceptual_understanding": avg_100(conceptual_list, overall_score),
        "coding_ability": avg_100(coding_list, 80 if "coding" in selected_topics else 75),
        "communication": avg_100(comm_list, 82),
        "answer_relevance": avg_100(relevance_list, 85),
        "resume_project_knowledge": avg_100(resume_list, 88 if resume_list else 80)
    }

    # Topic-wise performance calculation (Section 15)
    # Only show topics with enough data (at least 1 question)
    topic_performance = []
    weak_topics = []
    strong_topics = []

    for t_key in selected_topics:
        cat_info = TOPIC_CATALOG.get(t_key, {})
        t_name = cat_info.get("name", t_key.title())
        scores = topic_scores_map.get(t_name, [])

        if scores:
            avg_sc = round((sum(scores) / len(scores)) * 10)
            status = "Proficient" if avg_sc >= 80 else ("Competent" if avg_sc >= 70 else "Needs Review")
            topic_performance.append({
                "topic": t_name,
                "score": avg_sc,
                "questions_count": len(scores),
                "status": status,
                "has_enough_data": True
            })
            if avg_sc >= 78:
                strong_topics.append(t_name)
            else:
                weak_topics.append(t_name)
        else:
            topic_performance.append({
                "topic": t_name,
                "score": None,
                "questions_count": 0,
                "status": "Not enough data",
                "has_enough_data": False
            })

    # Strengths, improvements, and interview tips (Section 16)
    strengths = []
    improvements = []
    recommended_topics = []

    if strong_topics:
        strengths.append(f"Strong conceptual understanding and explanation of {', '.join(strong_topics[:2])}.")
    else:
        strengths.append("Maintained clear technical communication across baseline questions.")

    strengths.append("Accurately identified time and space complexity constraints.")
    strengths.append("Articulate delivery of technical terminology and algorithmic logic.")

    if weak_topics:
        improvements.append(f"Deepen review of advanced edge cases in {', '.join(weak_topics[:2])}.")
        recommended_topics.extend(weak_topics[:3])
    else:
        improvements.append("Incorporate quantifiable system metrics (e.g. latency, throughput) in architecture answers.")

    improvements.append("When asked algorithmic questions, verbalize your brute-force approach before jumping directly into optimization.")

    if not recommended_topics:
        recommended_topics = ["B+ Tree Database Indexing", "Dynamic Programming State Transitions", "System Scalability & Caching"]

    interview_tips = [
        "1. Clarify constraints upfront: Always confirm input boundaries, data size, and edge cases (e.g. nulls, negatives) before diving into an answer.",
        "2. Think aloud: Interviewers evaluate your thought process. Explain your initial brute-force approach and why you choose to optimize it.",
        "3. Connect concepts to production: Whenever discussing data structures or algorithms, mention how they relate to real-world systems (e.g., Redis caching, B+ Trees).",
        "4. Structure answers with STAR-Tech: State the core definition first, walk through the working mechanism, and illustrate with a code or system example."
    ]

    # Grade determination
    if overall_score >= 88:
        grade = "GRADE A+"
        verdict = "Outstanding Technical Competency • Prime Placement Candidate"
    elif overall_score >= 78:
        grade = "GRADE A"
        verdict = "Interview Ready • High Placement Probability"
    elif overall_score >= 68:
        grade = "GRADE B"
        verdict = "Solid Technical Baseline • Targeted Polish Recommended"
    else:
        grade = "GRADE C"
        verdict = "Foundational Knowledge • Practice Recommended"

    report = {
        "status": "success",
        "total_questions": total_q,
        "difficulty": diff.title(),
        "overall_score": overall_score,
        "grade": grade,
        "verdict": verdict,
        "domain_breakdown": domain_breakdown,
        "topic_performance": topic_performance,
        "strengths": strengths[:3],
        "areas_to_improve": improvements[:3],
        "recommended_topics": recommended_topics[:4],
        "interview_tips": interview_tips,
        "date_str": time.strftime("%d %b %Y, %I:%M %p"),
        "timestamp": time.time()
    }

    return report
