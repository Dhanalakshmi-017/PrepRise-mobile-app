expanded_questions = {
    "programming": [
        {
            "id": "prog-1",
            "tier": "easy",
            "subtopic": "Recursion",
            "question": "What is recursion in programming, and why is a base case strictly mandatory to prevent stack overflow errors?",
            "expectedConcepts": ["Base condition termination", "Call stack frames", "Call stack overflow", "Function calling itself"],
            "idealAnswer": "Recursion occurs when a function calls itself directly or indirectly. A base case is essential because without a termination condition, recursive calls continue allocating stack memory frames indefinitely until available memory is exhausted, throwing a Stack Overflow error.",
            "evaluationCriteria": ["Defines recursion accurately", "Explains call stack frames", "States base case role in preventing infinite recursion"]
        },
        {
            "id": "prog-2",
            "tier": "easy",
            "subtopic": "Pointers & Memory",
            "question": "Explain the difference between pass-by-value and pass-by-reference. How does mutating a parameter inside a function behave under each mechanism?",
            "expectedConcepts": ["Copy of value", "Memory address reference", "Mutation impact on caller", "Primitive vs Object references"],
            "idealAnswer": "In pass-by-value, a copy of the actual argument value is passed to the function parameter, so modifications inside do not affect the original variable. In pass-by-reference, the memory address of the argument is passed, meaning any changes to the parameter directly modify the original variable in the caller's scope.",
            "evaluationCriteria": ["Distinguishes copy vs reference", "Addresses caller variable mutation", "Gives clean examples"]
        },
        {
            "id": "prog-3",
            "tier": "medium",
            "subtopic": "Exception Handling",
            "question": "How does structured exception handling (try-catch-finally) work? What is the guarantee provided by the 'finally' block?",
            "expectedConcepts": ["Exception propagation", "Catch block handling", "Finally guaranteed execution", "Resource cleanup/closing"],
            "idealAnswer": "When code inside a 'try' block throws an exception, normal execution halts and control jumps to a matching 'catch' block. The 'finally' block is guaranteed to execute regardless of whether an exception occurred, was caught, or even if an early return was invoked, making it ideal for deterministic cleanup like closing file handles and database connections.",
            "evaluationCriteria": ["Explains try-catch flow", "States finally execution guarantee", "Mentions resource deallocation use cases"]
        },
        {
            "id": "prog-4",
            "tier": "medium",
            "subtopic": "Variables & Data Types",
            "question": "What is the difference between strongly typed and weakly typed languages, and between statically typed and dynamically typed languages?",
            "expectedConcepts": ["Compile-time vs runtime type checking", "Implicit type coercion / casting", "Type safety", "C++/Java vs Python/JavaScript examples"],
            "idealAnswer": "Static vs Dynamic typing refers to WHEN types are checked: statically typed languages (Java, C++) check types at compile-time, while dynamically typed languages (Python, JS) check types at runtime. Strong vs Weak typing refers to HOW STRICTLY types are enforced: strong languages forbid implicit operations between incompatible types (Python errors on '5' + 5), while weak languages permit implicit coercions ('5' + 5 becomes '55' in JS).",
            "evaluationCriteria": ["Distinguishes static/dynamic vs strong/weak", "Explains compile-time vs runtime checking", "Mentions implicit coercion"]
        },
        {
            "id": "prog-5",
            "tier": "hard",
            "subtopic": "Pointers & Memory",
            "question": "What causes memory leaks in managed languages (like Java/Python) that feature automatic Garbage Collection? Give a real-world scenario.",
            "expectedConcepts": ["Reachable unneeded references", "Static collections/caches", "Unregistered event listeners", "Garbage collector roots"],
            "idealAnswer": "Memory leaks in garbage-collected environments occur when unused objects remain reachable from active GC Roots through unintended strong references. Common examples include unbounded static collections used as caches without eviction policies, unclosed database/network connections, and event listeners or observer subscriptions that are never unregistered.",
            "evaluationCriteria": ["Explains GC reachability vs abandonment", "Identifies static collections/listeners", "Describes detection or prevention strategy"]
        },
        {
            "id": "prog-6",
            "tier": "hard",
            "subtopic": "Debugging & Concurrency",
            "question": "What is a race condition in multi-threaded programming, and how does volatile memory access differ from synchronized critical sections?",
            "expectedConcepts": ["Concurrent read/modify/write", "Thread interleaving", "Volatile CPU cache visibility", "Mutex / Synchronized mutual exclusion & atomicity"],
            "idealAnswer": "A race condition occurs when concurrent threads access and modify shared state without synchronization, making final output dependent on nondeterministic thread scheduling. The volatile keyword guarantees visibility (changes written by one thread are immediately visible across CPU caches to other threads) but does NOT provide atomicity. Synchronized critical sections guarantee both mutual exclusion (atomicity) and visibility by acquiring an exclusive lock.",
            "evaluationCriteria": ["Defines race condition clearly", "Distinguishes volatile visibility vs lock atomicity"]
        }
    ],
    "dsa": [
        {
            "id": "dsa-1",
            "tier": "easy",
            "subtopic": "Arrays & Strings",
            "question": "What is the difference between an Array and a Singly Linked List in terms of memory layout, cache locality, and access time complexity?",
            "expectedConcepts": ["Contiguous vs Non-contiguous memory", "O(1) random index access", "O(n) sequential traversal", "CPU cache prefetching efficiency"],
            "idealAnswer": "Arrays allocate elements in contiguous memory blocks, enabling O(1) constant-time indexing via base pointer arithmetic and superior CPU cache locality. Linked lists store elements in scattered heap nodes connected by pointers, requiring O(n) linear traversal to access an element and incurring pointer memory overhead with poor cache prefetching.",
            "evaluationCriteria": ["Contrasts contiguous vs pointer memory", "States Big-O access times", "Explains cache locality difference"]
        },
        {
            "id": "dsa-2",
            "tier": "easy",
            "subtopic": "Stacks & Queues",
            "question": "Explain the difference between a Stack (LIFO) and a Queue (FIFO). Provide one real-world software system application for each data structure.",
            "expectedConcepts": ["LIFO vs FIFO", "Stack push/pop", "Queue enqueue/dequeue", "Browser history / Function call stack vs Print spooler / Task queue"],
            "idealAnswer": "A Stack follows Last-In, First-Out (LIFO) order where items are added and removed from the top (used in function call stacks, undo/redo mechanisms, and bracket balancing). A Queue follows First-In, First-Out (FIFO) where items enter at the rear and exit from the front (used in CPU scheduling, print spoolers, and message brokers like RabbitMQ).",
            "evaluationCriteria": ["Accurately defines LIFO and FIFO", "Identifies push/pop vs enqueue/dequeue", "Gives concrete software applications for each"]
        },
        {
            "id": "dsa-3",
            "tier": "medium",
            "subtopic": "Trees & BST",
            "question": "What is a Binary Search Tree (BST)? What causes a BST to degrade to O(n) search time complexity, and how do self-balancing trees (AVL or Red-Black trees) fix this?",
            "expectedConcepts": ["Left < Root < Right property", "Skewed tree degradation on sorted input", "O(log n) vs O(n)", "Tree rotations for balance"],
            "idealAnswer": "A BST maintains the invariant that left subtree keys are smaller than the node, and right subtree keys are greater. If elements are inserted in ascending or descending sorted order, the BST degenerates into a linear linked list with O(n) search time. Self-balancing trees automatically perform tree rotations upon insertions and deletions to guarantee a maximum height of O(log n).",
            "evaluationCriteria": ["Defines BST ordering property", "Explains sorted input skewing", "Describes rotations restoring O(log n) balance"]
        },
        {
            "id": "dsa-4",
            "tier": "medium",
            "subtopic": "Hashing",
            "question": "How does a Hash Map work under the hood? Explain how hash collisions occur and compare Chaining vs Open Addressing (Linear Probing).",
            "expectedConcepts": ["Hash function hashing keys to bucket indices", "Collisions when keys produce same index", "Separate chaining with linked lists/balanced trees", "Open addressing with probing sequences"],
            "idealAnswer": "A Hash Map maps keys to integer hash codes using a hash function, computing bucket indices via modulo capacity. Collisions occur when distinct keys produce identical bucket indices. In Separate Chaining, each bucket stores a linked list (or Red-Black tree in Java 8+) of colliding key-value pairs. In Open Addressing, collisions are resolved by sequentially probing alternate empty slots in the table (e.g. Linear or Quadratic probing).",
            "evaluationCriteria": ["Explains hash function indexing", "Contrasts chaining vs open addressing", "Mentions O(1) average vs O(n) worst case"]
        },
        {
            "id": "dsa-5",
            "tier": "hard",
            "subtopic": "Dynamic Programming",
            "question": "What is Dynamic Programming? What two fundamental properties must a problem satisfy to be solvable with Dynamic Programming? Contrast Memoization with Tabulation.",
            "expectedConcepts": ["Optimal Substructure", "Overlapping Subproblems", "Top-down Memoization with recursion", "Bottom-up Tabulation with iterative DP table"],
            "idealAnswer": "Dynamic Programming is an optimization technique that solves complex problems by breaking them into simpler subproblems and caching intermediate solutions. It requires: 1) Optimal Substructure (an optimal solution contains optimal solutions to subproblems), and 2) Overlapping Subproblems (the same subproblems are solved repeatedly). Memoization is top-down recursion with a cache, while Tabulation is bottom-up iterative DP table population without recursion overhead.",
            "evaluationCriteria": ["Names Optimal Substructure and Overlapping Subproblems", "Distinguishes top-down memoization vs bottom-up tabulation", "Identifies recursion vs table space trade-offs"]
        },
        {
            "id": "dsa-6",
            "tier": "hard",
            "subtopic": "Graphs & Traversal",
            "question": "Contrast Breadth-First Search (BFS) and Depth-First Search (DFS) for graph traversal. When is BFS strictly required over DFS to find shortest paths?",
            "expectedConcepts": ["Queue for BFS level-by-level", "Stack/Recursion for DFS depth branch exploration", "Unweighted graph shortest path guarantee with BFS", "Visited set cycle detection"],
            "idealAnswer": "BFS explores vertices level-by-level using a FIFO Queue, guaranteeing the shortest path in unweighted graphs because it visits nodes in strictly increasing distance order from the source. DFS explores as deep as possible along each branch before backtracking using recursion or an explicit LIFO Stack. Both require a visited set to prevent infinite loops in cyclic graphs.",
            "evaluationCriteria": ["Queue vs Stack implementation", "Shortest path guarantee of BFS in unweighted graphs", "Cycle prevention via visited tracking"]
        }
    ],
    "oop": [
        {
            "id": "oop-1",
            "tier": "easy",
            "subtopic": "Polymorphism",
            "question": "What is Polymorphism in Object-Oriented Programming? Contrast Compile-Time Polymorphism (Method Overloading) with Runtime Polymorphism (Method Overriding).",
            "expectedConcepts": ["One interface, multiple implementations", "Method overloading signature differences", "Method overriding in subclass inheritance", "Virtual method table / dynamic dispatch"],
            "idealAnswer": "Polymorphism means 'many forms', enabling objects of different classes to respond to identical method calls. Compile-time polymorphism (overloading) occurs when multiple methods in the same class share a name but differ in parameter count or types, resolved at compilation. Runtime polymorphism (overriding) occurs when a subclass provides a specific implementation of a parent class method, resolved dynamically during runtime via virtual method tables.",
            "evaluationCriteria": ["Defines polymorphism", "Contrasts compile-time vs runtime binding", "Mentions parameter signatures vs inheritance override"]
        },
        {
            "id": "oop-2",
            "tier": "easy",
            "subtopic": "Encapsulation",
            "question": "Explain Encapsulation. How do access modifiers (private, protected, public) and getters/setters protect object integrity?",
            "expectedConcepts": ["Bundling data and methods", "Information hiding", "Access modifiers", "State validation in setters"],
            "idealAnswer": "Encapsulation bundles data (fields) and methods that operate on that data into a single cohesive unit while restricting direct external access to internal state. By making fields private and exposing public getters and setters, a class can validate inputs, enforce business logic invariants, and decouple internal storage representation from external consumers.",
            "evaluationCriteria": ["Defines data hiding and bundling", "Explains access modifier roles", "Highlights validation advantages"]
        },
        {
            "id": "oop-3",
            "tier": "medium",
            "subtopic": "Interfaces & Abstract Classes",
            "question": "When would you choose an Abstract Class over an Interface in designing a software library? What can an Abstract Class do that an Interface cannot?",
            "expectedConcepts": ["Contract vs Base implementation", "State/Instance variables", "Constructors in abstract classes", "Multiple inheritance of interfaces"],
            "idealAnswer": "Use an interface when defining a capability contract that unrelated classes can implement across different inheritance hierarchies (e.g. Comparable, Serializable), supporting multiple interface implementation. Use an abstract class when classes share a strong 'is-a' relationship, require common mutable state fields, protected helper methods, or shared constructor initialization logic.",
            "evaluationCriteria": ["Identifies state and constructors in abstract classes", "Highlights multiple interface implementation", "Articulates 'is-a' vs 'can-do' design heuristic"]
        },
        {
            "id": "oop-4",
            "tier": "medium",
            "subtopic": "Inheritance vs Composition",
            "question": "Why is 'Composition over Inheritance' widely considered a premier object-oriented design principle? Give a scenario where inheritance creates brittle code.",
            "expectedConcepts": ["Has-a vs Is-a relationship", "Fragile base class problem", "Tight coupling in inheritance", "Runtime flexibility with composition"],
            "idealAnswer": "Inheritance creates rigid compile-time coupling where subclasses inherit internal implementation details of parent classes (fragile base class problem); modifying a parent method can silently break subclass invariants. Composition ('has-a') embeds references to interface instances, allowing behaviors to be swapped at runtime, mocked easily in unit tests, and cleanly isolated without deep inheritance hierarchies.",
            "evaluationCriteria": ["Distinguishes is-a vs has-a", "Describes fragile base class problem", "Explains testability and runtime flexibility"]
        },
        {
            "id": "oop-5",
            "tier": "hard",
            "subtopic": "SOLID Principles",
            "question": "Explain the Open/Closed Principle (O) and Dependency Inversion Principle (D) from SOLID. Give an architectural example of how applying them prevents brittle code.",
            "expectedConcepts": ["Open for extension, closed for modification", "Depend on abstractions not concretions", "High-level policy decoupling", "Dependency injection"],
            "idealAnswer": "The Open/Closed Principle dictates that software entities should be open for extension but closed for modification; adding a new payment method should involve implementing a PaymentProcessor interface rather than altering an existing switch-statement. The Dependency Inversion Principle states that high-level modules should not depend on low-level modules; both should depend on abstractions (interfaces), allowing implementations to be swapped and mocked seamlessly in unit tests.",
            "evaluationCriteria": ["Defines OCP and DIP clearly", "Provides realistic payment/notification design example", "Connects to dependency injection and testability"]
        }
    ],
    "dbms": [
        {
            "id": "dbms-1",
            "tier": "easy",
            "subtopic": "SQL Queries (SELECT, JOIN, GROUP BY)",
            "question": "Explain the difference between INNER JOIN, LEFT JOIN, and FULL OUTER JOIN in SQL. In what scenarios will a LEFT JOIN produce NULL values in result columns?",
            "expectedConcepts": ["Matching rows in both tables", "All left rows with matched right", "All rows from both tables", "NULL values when right table has no matching foreign key"],
            "idealAnswer": "INNER JOIN returns only rows with matching join conditions in both tables. LEFT JOIN returns all rows from the left table along with matched right table columns; if no match exists on the right, those columns contain NULL. FULL OUTER JOIN returns all rows from both tables, filling with NULL wherever matches are absent.",
            "evaluationCriteria": ["Contrasts all three join types accurately", "Explains why NULLs appear in unmatched LEFT JOIN rows"]
        },
        {
            "id": "dbms-2",
            "tier": "easy",
            "subtopic": "Transactions & ACID",
            "question": "What are the ACID properties in database transactions? Explain what happens if a crash occurs during a transaction under the 'Atomicity' guarantee.",
            "expectedConcepts": ["Atomicity (All or nothing)", "Consistency (Schema & constraint validity)", "Isolation (Concurrent transaction safety)", "Durability (Committed data survives crashes)", "Write-Ahead Logging / Rollback"],
            "idealAnswer": "ACID stands for Atomicity (all operations commit or all rollback), Consistency (transitions database from one valid state to another satisfying constraints), Isolation (concurrent transactions execute without interfering), and Durability (committed changes persist permanently even after hardware crashes). Under Atomicity, if a crash occurs midway, the database utilizes Write-Ahead Logging (WAL) during recovery to rollback incomplete transactions.",
            "evaluationCriteria": ["Accurately defines all 4 ACID letters", "Explains rollback mechanisms for Atomicity"]
        },
        {
            "id": "dbms-3",
            "tier": "medium",
            "subtopic": "Normalization (1NF-3NF)",
            "question": "Why do relational databases undergo normalization? Explain the requirements for a database table to be in First Normal Form (1NF), Second Normal Form (2NF), and Third Normal Form (3NF).",
            "expectedConcepts": ["Eliminating data redundancy and update anomalies", "1NF: Atomic values, unique rows", "2NF: 1NF + no partial dependency on composite key", "3NF: 2NF + no transitive dependency on non-prime attributes"],
            "idealAnswer": "Normalization organizes relational tables to eliminate redundancy and insertion/update/deletion anomalies. 1NF requires atomic column values and unique rows with a primary key. 2NF requires 1NF and guarantees that all non-key attributes are fully functionally dependent on the entire primary key (no partial dependencies). 3NF requires 2NF and ensures no non-key attribute depends on another non-key attribute (no transitive dependencies).",
            "evaluationCriteria": ["Defines anomalies", "Accurately articulates 1NF, 2NF, and 3NF rules"]
        },
        {
            "id": "dbms-4",
            "tier": "medium",
            "subtopic": "Indexing & B-Trees",
            "question": "How do Database Indexes (specifically B+ Tree indexes) speed up query lookups? Why does adding multiple indexes penalize INSERT, UPDATE, and DELETE operations?",
            "expectedConcepts": ["B+ Tree logarithmic search", "Disk I/O reduction", "Leaf node sequential pointers", "Index tree rebalancing and page splits on writes"],
            "idealAnswer": "B+ Tree indexes store sorted column keys in a balanced tree where leaf nodes contain pointers to table records or data pages. Instead of scanning entire tables in O(n) disk I/O, queries traverse the tree in O(log n) lookups. However, every INSERT, UPDATE, or DELETE requires the database engine to update and rebalance every associated B+ Tree index, incurring write I/O amplification and page split overhead.",
            "evaluationCriteria": ["Explains B+ Tree logarithmic traversal vs full scan", "Identifies index maintenance and page splits on writes"]
        },
        {
            "id": "dbms-5",
            "tier": "hard",
            "subtopic": "Concurrency & Locks",
            "question": "What are Database Transaction Isolation Levels? Explain the differences between Dirty Read, Non-Repeatable Read, and Phantom Read anomalies.",
            "expectedConcepts": ["Read Uncommitted, Read Committed, Repeatable Read, Serializable", "Dirty Read (uncommitted data)", "Non-Repeatable Read (modified rows)", "Phantom Read (inserted/deleted rows)"],
            "idealAnswer": "SQL defines 4 isolation levels: Read Uncommitted, Read Committed, Repeatable Read, and Serializable. A Dirty Read occurs when a transaction reads uncommitted data that is later rolled back. A Non-Repeatable Read happens when a transaction re-reads a row and finds data modified by another committed transaction. A Phantom Read occurs when re-executing a range query returns newly inserted rows matching the filter that were committed concurrently.",
            "evaluationCriteria": ["Names isolation levels in ascending order", "Precisely distinguishes dirty read, non-repeatable read, and phantom read"]
        }
    ],
    "os": [
        {
            "id": "os-1",
            "tier": "easy",
            "subtopic": "Processes vs Threads",
            "question": "What is the fundamental difference between a Process and a Thread? How do they differ in terms of memory address space sharing and creation overhead?",
            "expectedConcepts": ["Process independent memory space", "Threads share heap and code segments", "Thread private stack and registers", "Context switching overhead comparison"],
            "idealAnswer": "A Process is an executing instance of a program with its own dedicated virtual address space, file descriptors, and security context. A Thread is a lightweight execution unit within a process; multiple threads of the same process share the heap, code segment, and global variables, but maintain private program counters and stack frames. Creating and context-switching threads is significantly faster because no page table invalidation is required.",
            "evaluationCriteria": ["Contrasts isolated vs shared memory", "Mentions private stack and registers", "Compares context switching cost"]
        },
        {
            "id": "os-2",
            "tier": "easy",
            "subtopic": "CPU Scheduling Algorithms",
            "question": "Explain Round Robin CPU scheduling versus Shortest Job First (SJF). What is 'starvation' and how does aging prevent it?",
            "expectedConcepts": ["Time quantum / slicing in Round Robin", "Optimal burst time in SJF", "Starvation of long processes in priority/SJF", "Aging gradually increasing waiting process priority"],
            "idealAnswer": "Round Robin assigns a fixed time quantum to each ready process in cyclic order, ensuring fairness and good response time for interactive systems. SJF schedules the process with the shortest burst time first, minimizing average waiting time but risking starvation for long processes. Aging prevents starvation by gradually incrementing the priority of processes that have waited in the ready queue for extended periods.",
            "evaluationCriteria": ["Contrasts Round Robin quantum vs SJF", "Defines starvation clearly", "Explains aging mitigation"]
        },
        {
            "id": "os-3",
            "tier": "medium",
            "subtopic": "Deadlocks & Coffman Conditions",
            "question": "What are the four Coffman conditions required for a Deadlock to occur in an operating system? How can an engineer break the 'Circular Wait' condition?",
            "expectedConcepts": ["Mutual Exclusion", "Hold and Wait", "No Preemption", "Circular Wait", "Strict resource ordering / hierarchy"],
            "idealAnswer": "Deadlock requires four concurrent conditions: 1) Mutual Exclusion (non-shareable resources), 2) Hold and Wait (processes holding resources while requesting others), 3) No Preemption (resources cannot be forcibly confiscated), and 4) Circular Wait (a closed chain of processes waiting for resources held by the next). To break Circular Wait, assign a global total ordering to all resources (e.g., locks 1 through N) and enforce that all threads must acquire locks in strictly increasing numerical order.",
            "evaluationCriteria": ["Lists all four Coffman conditions", "Explains strict lock ordering breaking circular wait"]
        },
        {
            "id": "os-4",
            "tier": "medium",
            "subtopic": "Synchronization, Mutex & Semaphores",
            "question": "What is the difference between a Mutex and a Counting Semaphore? Can a thread that did not lock a mutex unlock it?",
            "expectedConcepts": ["Mutex ownership locking", "Semaphore signaling counter", "Binary semaphore vs mutex", "Ownership rules: only lock holder unlocks mutex"],
            "idealAnswer": "A Mutex is a locking mechanism with strict ownership: only the thread that acquired the mutex lock can release it. A Semaphore is a signaling mechanism with an integer counter (permits); any thread can signal (increment) or wait on (decrement) the semaphore, making semaphores ideal for producer-consumer synchronization rather than simple mutual exclusion.",
            "evaluationCriteria": ["Explains mutex ownership vs semaphore signaling", "Answers unlock authorization rule"]
        },
        {
            "id": "os-5",
            "tier": "hard",
            "subtopic": "Virtual Memory & Page Faults",
            "question": "What is Virtual Memory, and how does the Memory Management Unit (MMU) translate virtual addresses into physical addresses? What happens when a Page Fault occurs?",
            "expectedConcepts": ["Virtual to physical address translation", "Page table & TLB (Translation Lookaside Buffer)", "Page fault interrupt", "Disk swap space swapping"],
            "idealAnswer": "Virtual Memory abstracts physical RAM, giving each process a contiguous address space and memory isolation. The MMU uses page tables and cache (TLB) to translate virtual page numbers into physical frame numbers. When a process accesses an unmapped virtual page whose present bit is 0, the CPU triggers a Page Fault hardware interrupt, causing the OS to suspend the process, retrieve the page from disk swap space into free RAM, update the page table, and resume execution.",
            "evaluationCriteria": ["Explains MMU and page tables", "Describes page fault interrupt handling and swap retrieval"]
        }
    ],
    "networks": [
        {
            "id": "net-1",
            "tier": "easy",
            "subtopic": "TCP vs UDP Protocols",
            "question": "Compare TCP and UDP protocols. In what real-world scenarios is UDP preferred over TCP, and why?",
            "expectedConcepts": ["Connection-oriented vs Connectionless", "Reliable delivery with ACKs & retransmissions", "Flow control & Congestion control", "Low latency streaming / online gaming / DNS for UDP"],
            "idealAnswer": "TCP is a connection-oriented, reliable protocol that uses a 3-way handshake, sequence numbers, acknowledgments, retransmissions, and congestion control to guarantee in-order delivery at the cost of latency. UDP is connectionless and lightweight without retransmissions or ordering. UDP is preferred for live video streaming, voice calls (VoIP), multiplayer gaming, and DNS where low latency is critical and occasional packet loss is acceptable.",
            "evaluationCriteria": ["Contrasts reliability vs speed trade-offs", "Explains 3-way handshake/ACKs", "Cites streaming/gaming/VoIP use cases"]
        },
        {
            "id": "net-2",
            "tier": "easy",
            "subtopic": "OSI vs TCP/IP Models",
            "question": "List the 7 layers of the OSI model in order from physical to application. Which layer is responsible for IP routing versus TCP port addressing?",
            "expectedConcepts": ["Physical, Data Link, Network, Transport, Session, Presentation, Application", "Network Layer (Layer 3) handles IP routing", "Transport Layer (Layer 4) handles ports and TCP/UDP"],
            "idealAnswer": "The 7 OSI layers from bottom to top are: 1) Physical, 2) Data Link, 3) Network, 4) Transport, 5) Session, 6) Presentation, and 7) Application. The Network Layer (Layer 3) is responsible for logical IP addressing and packet routing across routers. The Transport Layer (Layer 4) handles end-to-end communication, port addressing (e.g. port 80/443), and segmentation via TCP/UDP.",
            "evaluationCriteria": ["Enumerates all 7 layers in correct order", "Identifies Layer 3 for IP routing and Layer 4 for ports"]
        },
        {
            "id": "net-3",
            "tier": "medium",
            "subtopic": "HTTP, HTTPS & TLS Handshake",
            "question": "Walk through step-by-step what happens when a user types a URL (like https://google.com) into a web browser and hits Enter until the page renders.",
            "expectedConcepts": ["DNS resolution", "TCP 3-way handshake", "TLS handshake (certificates & symmetric keys)", "HTTP GET request & response", "Browser rendering pipeline (DOM, CSSOM, Render Tree, Paint)"],
            "idealAnswer": "1) The browser checks DNS caches, querying recursive DNS servers to resolve the domain to an IP address. 2) The browser establishes a TCP 3-way handshake (SYN, SYN-ACK, ACK) with the server on port 443. 3) A TLS handshake negotiates cipher suites, validates the server SSL certificate via Certificate Authorities, and generates session keys for symmetric encryption. 4) The browser dispatches an HTTP GET request. 5) The server returns HTTP responses (HTML, CSS, JS). 6) The browser parses the DOM and CSSOM, builds the Render Tree, performs layout calculations, and paints pixels.",
            "evaluationCriteria": ["Includes DNS, TCP handshake, TLS encryption", "Covers HTTP request/response and browser rendering"]
        },
        {
            "id": "net-4",
            "tier": "medium",
            "subtopic": "DNS Resolution Process",
            "question": "How does DNS resolution work? Explain the roles of Browser Cache, Recursive Resolver, Root Server, TLD Server, and Authoritative Name Server.",
            "expectedConcepts": ["Recursive DNS query", "Root nameservers (.)", "TLD nameservers (.com)", "Authoritative nameserver for specific domain", "TTL caching"],
            "idealAnswer": "When resolving an unknown domain: 1) The browser checks local OS/browser DNS cache. 2) A query goes to the ISP Recursive Resolver. 3) The resolver queries a Root Name Server (.) which directs to the Top-Level Domain (TLD) server (.com). 4) The TLD server responds with the Authoritative Name Server for the domain. 5) The Authoritative server returns the A/AAAA record IP address. 6) The resolver caches the IP according to its TTL and returns it to the client.",
            "evaluationCriteria": ["Explains hierarchical lookup from root to TLD to authoritative", "Mentions caching and TTL"]
        },
        {
            "id": "net-5",
            "tier": "hard",
            "subtopic": "Network Security (Firewalls, NAT)",
            "question": "Explain Network Address Translation (NAT) and Port Address Translation (PAT). How do they allow private IP subnets to communicate across public IPv4 internet?",
            "expectedConcepts": ["Private IP ranges (RFC 1918)", "Public IPv4 address exhaustion", "Translation table mapping private IP + port to public IP + ephemeral port", "Stateful packet tracking"],
            "idealAnswer": "NAT/PAT allows multiple devices in a private local area network (using non-routable IPs like 192.168.x.x) to share a single public IPv4 address. When an internal device sends an outbound packet, the router replaces the private source IP and port with its public IP and an allocated ephemeral port, storing the mapping in a NAT translation table. When the remote server replies, the router consults the table to route the response packet back to the corresponding internal host.",
            "evaluationCriteria": ["Distinguishes private vs public IP", "Explains port translation table mapping", "Describes packet modification on ingress/egress"]
        }
    ],
    "cs_basics": [
        {
            "id": "cs-1",
            "tier": "easy",
            "subtopic": "Compiler vs Interpreter",
            "question": "What is the difference between a Compiler and an Interpreter? How does Java's JVM combine both approaches with Bytecode and Just-In-Time (JIT) compilation?",
            "expectedConcepts": ["Full source compilation into machine code vs line-by-line interpretation", "Java bytecode portability", "JVM execution", "JIT compiling hotspots into native code"],
            "idealAnswer": "A compiler translates high-level source code into native machine code all at once before execution, producing fast binaries. An interpreter translates and executes source code line-by-line during runtime, offering fast startup and platform independence at slower execution speeds. Java combines both: the 'javac' compiler compiles Java into platform-independent Bytecode (.class files), which the JVM interprets and selectively compiles frequently executed 'hotspots' into native machine code using the JIT compiler.",
            "evaluationCriteria": ["Contrasts compiler vs interpreter characteristics", "Explains Bytecode intermediate portability", "Explains JIT compilation of hot loops"]
        },
        {
            "id": "cs-2",
            "tier": "easy",
            "subtopic": "Version Control (Git)",
            "question": "Explain Git branching and merging: what is the fundamental difference between 'git merge' and 'git rebase'? What are the trade-offs of using rebase?",
            "expectedConcepts": ["Merge commit preserves history", "Rebase rewrites commit history on top of base branch", "Linear history with rebase", "Golden rule: never rebase public shared branches"],
            "idealAnswer": "'git merge' integrates changes by creating a dedicated merge commit that ties the two branch histories together, preserving exact chronological history and commit hashes. 'git rebase' takes the commits from your branch and replays them on top of the target branch's latest commit, producing a clean, linear project history. The tradeoff is that rebase rewrites commit SHA hashes; rebasing shared public branches causes divergence and sync chaos for other collaborators.",
            "evaluationCriteria": ["Distinguishes merge commit vs linear history replay", "States commit rewriting implications", "Cites git hygiene on shared branches"]
        },
        {
            "id": "cs-3",
            "tier": "medium",
            "subtopic": "API Architecture & Contracts",
            "question": "What makes an API 'RESTful'? Explain the significance of HTTP verbs (GET, POST, PUT, PATCH, DELETE) and HTTP status code categories (2xx, 4xx, 5xx).",
            "expectedConcepts": ["Stateless client-server architecture", "Idempotency (PUT/DELETE vs POST)", "Resource-based URIs", "Status codes: 200/201 Success, 400/404 Client error, 500 Server error"],
            "idealAnswer": "REST (Representational State Transfer) is an architectural style emphasizing stateless client-server interactions around noun-based resources. GET retrieves resources (safe & idempotent); POST creates new resources (non-idempotent); PUT replaces a resource completely (idempotent); PATCH partially modifies; DELETE removes a resource (idempotent). Status codes indicate outcome: 2xx represents success (200 OK, 201 Created), 4xx represents client faults (400 Bad Request, 401 Unauthorized, 404 Not Found), and 5xx represents server errors (500 Internal, 503 Unavailable).",
            "evaluationCriteria": ["Explains REST principles and idempotency", "Distinguishes POST vs PUT/PATCH", "Explains 2xx, 4xx, 5xx status categories"]
        },
        {
            "id": "cs-4",
            "tier": "medium",
            "subtopic": "Testing & QA Methodologies",
            "question": "Explain the Testing Pyramid: what are the differences between Unit Tests, Integration Tests, and End-to-End (E2E) Tests in terms of scope, execution speed, and mock dependencies?",
            "expectedConcepts": ["Unit tests: isolated functions with mocks, fast", "Integration tests: database/API communication, moderate speed", "E2E tests: full user browser workflows, slow & brittle", "Pyramid proportion: many unit, fewer integration, minimal E2E"],
            "idealAnswer": "The testing pyramid advocates having the largest volume of fast, low-cost Unit Tests (testing individual functions/classes with mocked I/O), a moderate number of Integration Tests (verifying interactions between services, ORMs, and databases), and a small layer of End-to-End (E2E) tests (testing entire user journeys through browsers). Unit tests offer immediate feedback and high coverage; integration tests catch contract mismatches; E2E tests validate critical business paths but are slower and prone to flakiness.",
            "evaluationCriteria": ["Contrasts all three testing levels", "Explains mock dependency role", "Mentions speed vs confidence trade-offs"]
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
                    {"input": [12, 35, 1, 10, 34, 1], "expected": 34},
                    {"input": [10, 10, 10], "expected": -1},
                    {"input": [5, 20], "expected": 5}
                ]
            },
            "expectedConcepts": ["Single-pass O(n) traversal", "Tracking largest and second_largest variables", "Handling duplicates and negative values", "O(1) auxiliary space"],
            "idealAnswer": "Maintain two variables: largest = -infinity and second = -infinity. Iterate through the array once: if num > largest, second becomes largest and largest becomes num. Else if num > second and num != largest, second becomes num. Return second if updated, else -1 in O(n) time and O(1) space.",
            "evaluationCriteria": ["Single-pass O(n) complexity", "Avoids O(n log n) sorting", "Handles duplicate largest elements cleanly"]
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
                    {"input": "()[]{}", "expected": True},
                    {"input": "([)]", "expected": False},
                    {"input": "{[]}", "expected": True}
                ]
            },
            "expectedConcepts": ["Stack data structure", "LIFO bracket matching", "Early return on mismatched closing bracket", "Empty stack validation at termination"],
            "idealAnswer": "Use a stack to track open brackets. Iterate through the string: if an opening bracket is found, push it onto the stack. If a closing bracket is found, check if the stack is non-empty and the top matches; if not, return false. At the end, return true if and only if the stack is empty. Time complexity O(n), Space complexity O(n).",
            "evaluationCriteria": ["Employs stack correctly", "Checks stack underflow", "Verifies empty stack upon completion"]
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
                    {"input": {"nums": [2, 7, 11, 15], "target": 9}, "expected": [0, 1]},
                    {"input": {"nums": [3, 2, 4], "target": 6}, "expected": [1, 2]},
                    {"input": {"nums": [3, 3], "target": 6}, "expected": [0, 1]}
                ]
            },
            "expectedConcepts": ["Hash map complement lookup", "O(n) linear runtime", "Avoiding O(n^2) nested loops"],
            "idealAnswer": "Use a hash map to store each number and its index. For each number, compute complement = target - num. If complement is in the hash map, return [map[complement], current_index]. Time complexity O(n), Space complexity O(n).",
            "evaluationCriteria": ["Utilizes hash table for O(n) lookup", "Avoids brute force O(n^2)"]
        }
    ]
}

# Update tech_interview_service.py with expanded questions
with open("tech_interview_service.py", "r", encoding="utf-8") as f:
    service_code = f.read()

import json
json_str = json.dumps(expanded_questions, indent=4)
# Replace CURATED_TECH_QUESTIONS = { ... } in tech_interview_service.py
start_idx = service_code.find("CURATED_TECH_QUESTIONS = {")
end_marker = "# ==========================================================================\n# 2. Dynamic Adaptive Question Generator"
end_idx = service_code.find(end_marker)

if start_idx != -1 and end_idx != -1:
    new_service_code = service_code[:start_idx] + "CURATED_TECH_QUESTIONS = " + json_str + "\n\n\n" + service_code[end_idx:]
    with open("tech_interview_service.py", "w", encoding="utf-8") as f:
        f.write(new_service_code)
    print("Successfully expanded curated question banks in tech_interview_service.py!")
else:
    print("Failed to find replacement markers in tech_interview_service.py")
