import re

# 1. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

java_screen = """
    <!-- ==================== SCREEN 8: JAVA INTERVIEW QUESTIONS ==================== -->
    <section class="screen" id="screen-java-interview">
      <div class="cosmic-bg">
        <div class="planet planet--orange planet--top-left"></div>
        <div class="planet planet--purple planet--mid-right"></div>
        <div class="sparkle sparkle--1">✦</div>
        <div class="sparkle sparkle--2">✦</div>
        <div class="sparkle sparkle--3">✦</div>
        <div class="sparkle sparkle--4">✦</div>
      </div>

      <div class="screen__content screen__content--interview">
        <!-- Header -->
        <header class="header header--inner">
          <div class="logo">
            <span class="logo__star">✦</span>
            <span class="logo__name">PrepRise</span>
          </div>
          <button class="btn-back" onclick="goBack()" title="Back">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
              <line x1="19" y1="12" x2="5" y2="12"/>
              <polyline points="12 19 5 12 12 5"/>
            </svg>
          </button>
        </header>

        <!-- Hero Banner Matching Screenshot -->
        <div class="interview-hero">
          <div class="interview-hero__content">
            <div class="interview-hero__meta">
              <span class="interview-date-tag">
                <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <rect x="3" y="4" width="18" height="18" rx="2" ry="2"/>
                  <line x1="16" y1="2" x2="16" y2="6"/>
                  <line x1="8" y1="2" x2="8" y2="6"/>
                  <line x1="3" y1="10" x2="21" y2="10"/>
                </svg>
                26 December, 2024 (Last Updated)
              </span>
              <span class="interview-count-badge">25 Programs</span>
            </div>
            <h1 class="interview-hero__title">Top Java Programming Interview Questions for Freshers</h1>
            <p class="interview-hero__sub">Practice top asked Java interview coding questions and answers with complete solutions.</p>
          </div>
          <div class="interview-hero__badge">
            <div class="interview-logo-badge" style="display:flex; justify-content:center; align-items:center;">
                <svg width="60" height="60" viewBox="0 0 64 64" fill="none">
                  <circle cx="32" cy="32" r="30" fill="rgba(16, 185, 129, 0.2)" stroke="#10b981" stroke-width="1.5"/>
                  <circle cx="28" cy="28" r="16" fill="#10b981"/>
                  <path d="M 28 44 Q 18 44 14 50 Q 16 40 28 44" fill="#10b981"/>
                  <text x="28" y="34" font-family="'Plus Jakarta Sans', sans-serif" font-weight="900" font-size="12" fill="#020204" text-anchor="middle">Java</text>
                  <circle cx="42" cy="42" r="14" fill="#10b981"/>
                  <path d="M 42 56 Q 34 56 30 60 Q 32 52 42 56" fill="#10b981"/>
                  <text x="42" y="46" font-family="monospace" font-weight="900" font-size="14" fill="#020204" text-anchor="middle">☕</text>
                </svg>
            </div>
          </div>
        </div>

        <!-- Filter & Search Bar -->
        <div class="interview-control-bar">
          <div class="interview-search-wrapper">
            <svg class="search-icon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <circle cx="11" cy="11" r="8"/>
              <line x1="21" y1="21" x2="16.65" y2="16.65"/>
            </svg>
            <input type="text" id="java-interview-search-input" placeholder="Search 25 interview questions..." oninput="filterJavaInterviewList(this.value)">
          </div>
          <div class="interview-category-pills" id="java-interview-category-pills">
            <button class="cat-pill cat-pill--active" onclick="setJavaInterviewCategory('All', this)">All (25)</button>
            <button class="cat-pill" onclick="setJavaInterviewCategory('Basics', this)">Basics</button>
            <button class="cat-pill" onclick="setJavaInterviewCategory('Numbers', this)">Numbers</button>
            <button class="cat-pill" onclick="setJavaInterviewCategory('Array', this)">Array</button>
            <button class="cat-pill" onclick="setJavaInterviewCategory('Strings', this)">Strings</button>
            <button class="cat-pill" onclick="setJavaInterviewCategory('OOPs', this)">OOPs</button>
            <button class="cat-pill" onclick="setJavaInterviewCategory('Exceptions', this)">Exceptions</button>
            <button class="cat-pill" onclick="setJavaInterviewCategory('Multithreading', this)">Multithreading</button>
          </div>
        </div>

        <!-- 25 Interview Questions List -->
        <div class="interview-list" id="java-interview-list">
          <!-- Dynamically populated from javaInterviewQuestions dataset -->
        </div>

        <!-- End of Practice Set Footer -->
        <div class="mcq-footer">
          <p class="mcq-footer__reach">You've reached the end of the Java Interview Questions!</p>
          <p class="mcq-footer__cheer">Great job! <span class="text-orange">Keep practicing</span> to master your interviews.</p>
          <button class="cta-button cta-button--full" onclick="document.getElementById('screen-java-interview').scrollTo({top: 0, behavior: 'smooth'});">
            <span class="cta-button__text">Back to Top</span>
            <span class="cta-button__arrow">↑</span>
          </button>
        </div>
      </div>
    </section>
"""

if 'id="screen-java-interview"' not in html:
    html = html.replace('  </div>\n\n  <script src="app.js', java_screen + '  </div>\n\n  <script src="app.js')
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)


# 2. Update app.js
with open('app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

# Add navigation routing
if 'targetScreenId === \'screen-java-interview\'' not in app_js:
    app_js = app_js.replace("  if (targetScreenId === 'screen-c-interview') {\n    renderCInterviewList();\n  }", "  if (targetScreenId === 'screen-c-interview') {\n    renderCInterviewList();\n  }\n  if (targetScreenId === 'screen-java-interview') {\n    renderJavaInterviewList();\n  }")

# Add click event to mode select logic for Java Interview MCQs
# It should map Java -> Interview MCQs -> screen-java-interview
if "if (selectedLanguage === 'java' && selectedMode === 'interview-mcq') {" not in app_js:
    app_js = app_js.replace("if (selectedLanguage === 'c' && selectedMode === 'interview-mcq') {\n      targetScreen = 'screen-c-interview';\n    }", "if (selectedLanguage === 'c' && selectedMode === 'interview-mcq') {\n      targetScreen = 'screen-c-interview';\n    }\n    if (selectedLanguage === 'java' && selectedMode === 'interview-mcq') {\n      targetScreen = 'screen-java-interview';\n    }")


# Add Java data
java_data = '''
// Java Interview Questions Dataset
const javaInterviewQuestions = [
  {
    id: 1,
    title: "1. Even or Odd",
    question: "Write a Java program to check whether a given number is even or odd.",
    category: "Basics",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a number: ");
        int n = sc.nextInt();

        if (n % 2 == 0)
            System.out.println("Even");
        else
            System.out.println("Odd");
    }
}`,
    output: `Enter a number: 4
Even`
  },
  {
    id: 2,
    title: "2. Largest of Three Numbers",
    question: "Write a Java program to find the largest among three numbers.",
    category: "Basics",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter three numbers: ");
        int a = sc.nextInt();
        int b = sc.nextInt();
        int c = sc.nextInt();

        if (a >= b && a >= c)
            System.out.println("Largest = " + a);
        else if (b >= a && b >= c)
            System.out.println("Largest = " + b);
        else
            System.out.println("Largest = " + c);
    }
}`,
    output: `Enter three numbers: 10 20 15
Largest = 20`
  },
  {
    id: 3,
    title: "3. Prime Number",
    question: "Write a Java program to check whether a number is prime.",
    category: "Basics",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a number: ");
        int n = sc.nextInt();

        boolean prime = true;

        if (n <= 1)
            prime = false;

        for (int i = 2; i < n; i++) {
            if (n % i == 0) {
                prime = false;
                break;
            }
        }

        if (prime)
            System.out.println("Prime");
        else
            System.out.println("Not Prime");
    }
}`,
    output: `Enter a number: 7
Prime`
  },
  {
    id: 4,
    title: "4. Factorial",
    question: "Write a Java program to find the factorial of a number.",
    category: "Basics",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a number: ");
        int n = sc.nextInt();

        int fact = 1;

        for (int i = 1; i <= n; i++) {
            fact = fact * i;
        }

        System.out.println("Factorial = " + fact);
    }
}`,
    output: `Enter a number: 5
Factorial = 120`
  },
  {
    id: 5,
    title: "5. Fibonacci Series",
    question: "Write a Java program to generate Fibonacci series up to N terms.",
    category: "Basics",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter number of terms: ");
        int n = sc.nextInt();

        int a = 0;
        int b = 1;

        for (int i = 1; i <= n; i++) {
            System.out.print(a + " ");

            int c = a + b;
            a = b;
            b = c;
        }
    }
}`,
    output: `Enter number of terms: 5
0 1 1 2 3 `
  },
  {
    id: 6,
    title: "6. Palindrome Number",
    question: "Write a Java program to check whether a number is a palindrome.",
    category: "Numbers",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a number: ");
        int n = sc.nextInt();

        int temp = n;
        int reverse = 0;

        while (n != 0) {
            int digit = n % 10;
            reverse = reverse * 10 + digit;
            n = n / 10;
        }

        if (temp == reverse)
            System.out.println("Palindrome");
        else
            System.out.println("Not Palindrome");
    }
}`,
    output: `Enter a number: 121
Palindrome`
  },
  {
    id: 7,
    title: "7. Armstrong Number",
    question: "Write a Java program to check whether a number is an Armstrong number.",
    category: "Numbers",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a number: ");
        int n = sc.nextInt();

        int temp = n;
        int sum = 0;

        while (temp != 0) {
            int digit = temp % 10;
            sum = sum + digit * digit * digit;
            temp = temp / 10;
        }

        if (sum == n)
            System.out.println("Armstrong Number");
        else
            System.out.println("Not Armstrong Number");
    }
}`,
    output: `Enter a number: 153
Armstrong Number`
  },
  {
    id: 8,
    title: "8. Reverse a Number",
    question: "Write a Java program to reverse a given number.",
    category: "Numbers",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a number: ");
        int n = sc.nextInt();

        int reverse = 0;

        while (n != 0) {
            int digit = n % 10;
            reverse = reverse * 10 + digit;
            n = n / 10;
        }

        System.out.println("Reverse = " + reverse);
    }
}`,
    output: `Enter a number: 1234
Reverse = 4321`
  },
  {
    id: 9,
    title: "9. Sum of Digits",
    question: "Write a Java program to find the sum of digits of a number.",
    category: "Numbers",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a number: ");
        int n = sc.nextInt();

        int sum = 0;

        while (n != 0) {
            int digit = n % 10;
            sum = sum + digit;
            n = n / 10;
        }

        System.out.println("Sum = " + sum);
    }
}`,
    output: `Enter a number: 123
Sum = 6`
  },
  {
    id: 10,
    title: "10. Multiplication Table",
    question: "Write a Java program to print the multiplication table of a given number.",
    category: "Numbers",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a number: ");
        int n = sc.nextInt();

        for (int i = 1; i <= 10; i++) {
            System.out.println(n + " x " + i + " = " + (n * i));
        }
    }
}`,
    output: `Enter a number: 5
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
5 x 4 = 20
5 x 5 = 25
5 x 6 = 30
5 x 7 = 35
5 x 8 = 40
5 x 9 = 45
5 x 10 = 50`
  },
  {
    id: 11,
    title: "11. Largest Element in Array",
    question: "Write a Java program to find the largest element in an array.",
    category: "Array",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter size: ");
        int n = sc.nextInt();

        int[] a = new int[n];

        System.out.println("Enter elements:");

        for (int i = 0; i < n; i++) {
            a[i] = sc.nextInt();
        }

        int largest = a[0];

        for (int i = 1; i < n; i++) {
            if (a[i] > largest)
                largest = a[i];
        }

        System.out.println("Largest = " + largest);
    }
}`,
    output: `Enter size: 3
Enter elements:
5 2 9
Largest = 9`
  },
  {
    id: 12,
    title: "12. Sort Array",
    question: "Write a Java program to sort an array in ascending order.",
    category: "Array",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter size: ");
        int n = sc.nextInt();

        int[] a = new int[n];

        System.out.println("Enter elements:");

        for (int i = 0; i < n; i++)
            a[i] = sc.nextInt();

        for (int i = 0; i < n - 1; i++) {
            for (int j = i + 1; j < n; j++) {

                if (a[i] > a[j]) {
                    int temp = a[i];
                    a[i] = a[j];
                    a[j] = temp;
                }
            }
        }

        System.out.println("Sorted Array:");

        for (int i = 0; i < n; i++)
            System.out.print(a[i] + " ");
    }
}`,
    output: `Enter size: 4
Enter elements:
4 1 3 2
Sorted Array:
1 2 3 4 `
  },
  {
    id: 13,
    title: "13. Linear Search",
    question: "Write a Java program to search an element in an array using linear search.",
    category: "Array",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter size: ");
        int n = sc.nextInt();

        int[] a = new int[n];

        for (int i = 0; i < n; i++)
            a[i] = sc.nextInt();

        System.out.print("Enter element to search: ");
        int key = sc.nextInt();

        boolean found = false;

        for (int i = 0; i < n; i++) {
            if (a[i] == key) {
                System.out.println("Element found at position " + (i + 1));
                found = true;
                break;
            }
        }

        if (!found)
            System.out.println("Element not found");
    }
}`,
    output: `Enter size: 3
10 20 30
Enter element to search: 20
Element found at position 2`
  },
  {
    id: 14,
    title: "14. Matrix Addition",
    question: "Write a Java program to add two matrices.",
    category: "Array",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter rows: ");
        int r = sc.nextInt();

        System.out.print("Enter columns: ");
        int c = sc.nextInt();

        int[][] a = new int[r][c];
        int[][] b = new int[r][c];
        int[][] sum = new int[r][c];

        System.out.println("Enter first matrix:");

        for (int i = 0; i < r; i++)
            for (int j = 0; j < c; j++)
                a[i][j] = sc.nextInt();

        System.out.println("Enter second matrix:");

        for (int i = 0; i < r; i++)
            for (int j = 0; j < c; j++)
                b[i][j] = sc.nextInt();

        for (int i = 0; i < r; i++)
            for (int j = 0; j < c; j++)
                sum[i][j] = a[i][j] + b[i][j];

        System.out.println("Result:");

        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++)
                System.out.print(sum[i][j] + " ");

            System.out.println();
        }
    }
}`,
    output: `Enter rows: 2
Enter columns: 2
Enter first matrix:
1 2
3 4
Enter second matrix:
5 6
7 8
Result:
6 8 
10 12 `
  },
  {
    id: 15,
    title: "15. Reverse a String",
    question: "Write a Java program to reverse a string without using a built-in reverse method.",
    category: "Strings",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a string: ");
        String str = sc.nextLine();

        String reverse = "";

        for (int i = str.length() - 1; i >= 0; i--) {
            reverse = reverse + str.charAt(i);
        }

        System.out.println("Reverse = " + reverse);
    }
}`,
    output: `Enter a string: hello
Reverse = olleh`
  },
  {
    id: 16,
    title: "16. String Palindrome",
    question: "Write a Java program to check whether a string is a palindrome.",
    category: "Strings",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a string: ");
        String str = sc.nextLine();

        String reverse = "";

        for (int i = str.length() - 1; i >= 0; i--) {
            reverse = reverse + str.charAt(i);
        }

        if (str.equals(reverse))
            System.out.println("Palindrome");
        else
            System.out.println("Not Palindrome");
    }
}`,
    output: `Enter a string: madam
Palindrome`
  },
  {
    id: 17,
    title: "17. Count Vowels and Consonants",
    question: "Write a Java program to count vowels and consonants in a string.",
    category: "Strings",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a string: ");
        String str = sc.nextLine();

        int vowels = 0;
        int consonants = 0;

        str = str.toLowerCase();

        for (int i = 0; i < str.length(); i++) {
            char ch = str.charAt(i);

            if (ch >= 'a' && ch <= 'z') {
                if (ch == 'a' || ch == 'e' || ch == 'i' ||
                    ch == 'o' || ch == 'u')
                    vowels++;
                else
                    consonants++;
            }
        }

        System.out.println("Vowels = " + vowels);
        System.out.println("Consonants = " + consonants);
    }
}`,
    output: `Enter a string: Java
Vowels = 2
Consonants = 2`
  },
  {
    id: 18,
    title: "18. StringBuffer Operations",
    question: "Write a Java program to demonstrate StringBuffer operations such as append, insert, delete and reverse.",
    category: "Strings",
    code: `class Main {
    public static void main(String[] args) {

        StringBuffer sb = new StringBuffer("Hello");

        sb.append(" Java");
        System.out.println("Append: " + sb);

        sb.insert(6, "World ");
        System.out.println("Insert: " + sb);

        sb.delete(6, 12);
        System.out.println("Delete: " + sb);

        sb.reverse();
        System.out.println("Reverse: " + sb);
    }
}`,
    output: `Append: Hello Java
Insert: Hello World Java
Delete: Hello Java
Reverse: avaJ olleH`
  },
  {
    id: 19,
    title: "19. Class and Object",
    question: "Write a Java program to create a Student class with roll number, name and marks and display the details.",
    category: "OOPs",
    code: `import java.util.*;

class Student {
    int rollNo;
    String name;
    float marks;

    void display() {
        System.out.println("Roll No = " + rollNo);
        System.out.println("Name = " + name);
        System.out.println("Marks = " + marks);
    }
}

class Main {
    public static void main(String[] args) {

        Student s = new Student();

        s.rollNo = 101;
        s.name = "Dhanalakshmi";
        s.marks = 95.5f;

        s.display();
    }
}`,
    output: `Roll No = 101
Name = Dhanalakshmi
Marks = 95.5`
  },
  {
    id: 20,
    title: "20. Constructor Overloading",
    question: "Write a Java program to demonstrate constructor overloading.",
    category: "OOPs",
    code: `class Student {

    int rollNo;
    String name;

    Student() {
        rollNo = 0;
        name = "Unknown";
    }

    Student(int r) {
        rollNo = r;
        name = "Unknown";
    }

    Student(int r, String n) {
        rollNo = r;
        name = n;
    }

    void display() {
        System.out.println(rollNo + " " + name);
    }
}

class Main {
    public static void main(String[] args) {

        Student s1 = new Student();
        Student s2 = new Student(101);
        Student s3 = new Student(102, "Dhanalakshmi");

        s1.display();
        s2.display();
        s3.display();
    }
}`,
    output: `0 Unknown
101 Unknown
102 Dhanalakshmi`
  },
  {
    id: 21,
    title: "21. Method Overloading",
    question: "Write a Java program to demonstrate method overloading.",
    category: "OOPs",
    code: `class Calculator {

    int add(int a, int b) {
        return a + b;
    }

    int add(int a, int b, int c) {
        return a + b + c;
    }

    double add(double a, double b) {
        return a + b;
    }
}

class Main {
    public static void main(String[] args) {

        Calculator c = new Calculator();

        System.out.println(c.add(10, 20));
        System.out.println(c.add(10, 20, 30));
        System.out.println(c.add(10.5, 20.5));
    }
}`,
    output: `30
60
31.0`
  },
  {
    id: 22,
    title: "22. Single Inheritance",
    question: "Write a Java program to demonstrate single inheritance using Employee and Manager.",
    category: "OOPs",
    code: `class Employee {

    String name = "Dhanalakshmi";

    void displayEmployee() {
        System.out.println("Employee Name = " + name);
    }
}

class Manager extends Employee {

    void displayManager() {
        System.out.println("Manager Class");
    }
}

class Main {
    public static void main(String[] args) {

        Manager m = new Manager();

        m.displayEmployee();
        m.displayManager();
    }
}`,
    output: `Employee Name = Dhanalakshmi
Manager Class`
  },
  {
    id: 23,
    title: "23. Method Overriding",
    question: "Write a Java program to demonstrate method overriding.",
    category: "OOPs",
    code: `class Animal {

    void sound() {
        System.out.println("Animal makes sound");
    }
}

class Dog extends Animal {

    @Override
    void sound() {
        System.out.println("Dog barks");
    }
}

class Main {
    public static void main(String[] args) {

        Dog d = new Dog();

        d.sound();
    }
}`,
    output: `Dog barks`
  },
  {
    id: 24,
    title: "24. Division by Zero",
    question: "Write a Java program to handle division by zero using try, catch and finally.",
    category: "Exceptions",
    code: `import java.util.*;

class Main {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.print("Enter first number: ");
        int a = sc.nextInt();

        System.out.print("Enter second number: ");
        int b = sc.nextInt();

        try {
            int result = a / b;
            System.out.println("Result = " + result);
        }
        catch (ArithmeticException e) {
            System.out.println("Cannot divide by zero");
        }
        finally {
            System.out.println("Program completed");
        }
    }
}`,
    output: `Enter first number: 10
Enter second number: 0
Cannot divide by zero
Program completed`
  },
  {
    id: 25,
    title: "25. Create Thread Using Thread Class",
    question: "Write a Java program to create and execute a thread using the Thread class.",
    category: "Multithreading",
    code: `class MyThread extends Thread {

    public void run() {

        for (int i = 1; i <= 5; i++) {
            System.out.println("Thread: " + i);
        }
    }
}

class Main {
    public static void main(String[] args) {

        MyThread t = new MyThread();

        t.start();
    }
}`,
    output: `Thread: 1
Thread: 2
Thread: 3
Thread: 4
Thread: 5`
  }
];

let activeJavaInterviewCategory = 'All';

function renderJavaInterviewList() {
  const container = document.getElementById('java-interview-list');
  if (!container) return;
  
  container.innerHTML = '';
  
  const filtered = javaInterviewQuestions.filter(q => {
    return activeJavaInterviewCategory === 'All' || q.category === activeJavaInterviewCategory;
  });
  
  if (filtered.length === 0) {
    container.innerHTML = '<div class="no-results">No questions found. Try a different category or search.</div>';
    return;
  }
  
  filtered.forEach(q => {
    const card = document.createElement('div');
    card.className = 'interview-card';
    
    // Convert newlines in code and output to proper HTML
    const formattedCode = q.code ? q.code.replace(/</g, '&lt;').replace(/>/g, '&gt;') : '';
    const formattedOutput = q.output ? q.output.replace(/</g, '&lt;').replace(/>/g, '&gt;') : '';
    
    let outputHtml = '';
    if (q.output) {
      outputHtml = `
      <div class="interview-output">
        <div class="output-header">
          <span class="output-icon">▶</span>
          <span class="output-title">Output</span>
        </div>
        <pre class="output-content"><code>${formattedOutput}</code></pre>
      </div>`;
    }

    card.innerHTML = `
      <div class="interview-card__header">
        <h3 class="interview-card__title">${q.title}</h3>
        <span class="interview-card__tag">${q.category}</span>
      </div>
      <div class="interview-card__body">
        <p class="interview-card__q"><strong>Question:</strong> ${q.question}</p>
        <div class="interview-card__code">
          <div class="code-header">
            <span class="code-lang-tag">Java Language</span>
            <button class="btn-copy" onclick="copyCode(this)" title="Copy Code">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <rect x="9" y="9" width="13" height="13" rx="2" ry="2"/>
                <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>
              </svg>
            </button>
          </div>
          <pre><code>${formattedCode}</code></pre>
        </div>
        ${outputHtml}
      </div>
    `;
    container.appendChild(card);
  });
}

window.setJavaInterviewCategory = function(cat, btnElement) {
  activeJavaInterviewCategory = cat;
  
  // Update active pill styling
  const pills = document.querySelectorAll('#java-interview-category-pills .cat-pill');
  pills.forEach(p => p.classList.remove('cat-pill--active'));
  btnElement.classList.add('cat-pill--active');
  
  // Clear search input if any
  const searchInput = document.getElementById('java-interview-search-input');
  if (searchInput) searchInput.value = '';
  
  renderJavaInterviewList();
};

window.filterJavaInterviewList = function(query) {
  query = query.toLowerCase();
  const container = document.getElementById('java-interview-list');
  if (!container) return;
  
  // Reset category to All visually if searching
  if (query.trim() !== '') {
    activeJavaInterviewCategory = 'All';
    const pills = document.querySelectorAll('#java-interview-category-pills .cat-pill');
    pills.forEach(p => p.classList.remove('cat-pill--active'));
    pills[0].classList.add('cat-pill--active');
  }
  
  const filtered = javaInterviewQuestions.filter(q => {
    return q.title.toLowerCase().includes(query) || 
           q.question.toLowerCase().includes(query) || 
           q.code.toLowerCase().includes(query);
  });
  
  container.innerHTML = '';
  
  if (filtered.length === 0) {
    container.innerHTML = '<div class="no-results">No questions found matching your search.</div>';
    return;
  }
  
  filtered.forEach(q => {
    const card = document.createElement('div');
    card.className = 'interview-card';
    
    const formattedCode = q.code ? q.code.replace(/</g, '&lt;').replace(/>/g, '&gt;') : '';
    const formattedOutput = q.output ? q.output.replace(/</g, '&lt;').replace(/>/g, '&gt;') : '';
    
    let outputHtml = '';
    if (q.output) {
      outputHtml = `
      <div class="interview-output">
        <div class="output-header">
          <span class="output-icon">▶</span>
          <span class="output-title">Output</span>
        </div>
        <pre class="output-content"><code>${formattedOutput}</code></pre>
      </div>`;
    }

    card.innerHTML = `
      <div class="interview-card__header">
        <h3 class="interview-card__title">${q.title}</h3>
        <span class="interview-card__tag">${q.category}</span>
      </div>
      <div class="interview-card__body">
        <p class="interview-card__q"><strong>Question:</strong> ${q.question}</p>
        <div class="interview-card__code">
          <div class="code-header">
            <span class="code-lang-tag">Java Language</span>
            <button class="btn-copy" onclick="copyCode(this)" title="Copy Code">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <rect x="9" y="9" width="13" height="13" rx="2" ry="2"/>
                <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>
              </svg>
            </button>
          </div>
          <pre><code>${formattedCode}</code></pre>
        </div>
        ${outputHtml}
      </div>
    `;
    container.appendChild(card);
  });
};
'''

if 'const javaInterviewQuestions' not in app_js:
    app_js += '\n' + java_data
    
    with open('app.js', 'w', encoding='utf-8') as f:
        f.write(app_js)

print("Java Interview screen patched successfully!")
