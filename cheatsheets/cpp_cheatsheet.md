# C++ Complete Cheatsheet — Basics to Advanced

---

## Table of Contents
1. [Program Structure & Basics](#1-program-structure--basics)
2. [Data Types & Variables](#2-data-types--variables)
3. [Operators](#3-operators)
4. [Control Flow](#4-control-flow)
5. [Functions](#5-functions)
6. [Pointers & References](#6-pointers--references)
7. [Arrays & Strings](#7-arrays--strings)
8. [OOP — Classes & Objects](#8-oop--classes--objects)
9. [Constructors & Destructors](#9-constructors--destructors)
10. [Inheritance](#10-inheritance)
11. [Polymorphism & Virtual Functions](#11-polymorphism--virtual-functions)
12. [Encapsulation & Abstraction](#12-encapsulation--abstraction)
13. [Friend Functions & Classes](#13-friend-functions--classes)
14. [Operator Overloading](#14-operator-overloading)
15. [Templates](#15-templates)
16. [STL — Standard Template Library](#16-stl--standard-template-library)
17. [Exception Handling](#17-exception-handling)
18. [File I/O](#18-file-io)
19. [Modern C++ (C++11/14/17)](#19-modern-c-c111417)
20. [Memory Management](#20-memory-management)
21. [Enums](#21-enums)
22. [Namespaces](#22-namespaces)
23. [Preprocessor Directives](#23-preprocessor-directives)
24. [Quick Reference Tables](#24-quick-reference-tables)

---

## 1. Program Structure & Basics

```cpp
// Single-line comment
/* Multi-line
   comment */

#include <iostream>     // Standard I/O
#include <string>       // String class
#include <vector>       // Dynamic arrays
using namespace std;    // Avoid writing std:: everywhere

int main() {            // Entry point — every program starts here
    cout << "Hello, World!" << endl;   // Output
    cout << "Hello\n";                 // \n is faster than endl (no flush)
    
    int x;
    cin >> x;           // Input
    
    return 0;           // 0 = success, anything else = error
}
```

### Common Header Files
| Header | Contents |
|--------|----------|
| `<iostream>` | cin, cout, cerr |
| `<string>` | string class |
| `<vector>` | vector container |
| `<map>` | map, unordered_map |
| `<set>` | set, unordered_set |
| `<algorithm>` | sort, find, min, max |
| `<cmath>` | sqrt, pow, abs, floor |
| `<cstring>` | strlen, strcpy (C-style) |
| `<fstream>` | file I/O |
| `<sstream>` | string streams |
| `<climits>` | INT_MAX, INT_MIN |

---

## 2. Data Types & Variables

```cpp
// Integer types
int         a = 42;             // 4 bytes, -2B to 2B
short       b = 100;            // 2 bytes
long        c = 100000L;        // 4 or 8 bytes
long long   d = 9000000000LL;  // 8 bytes
unsigned int e = 42u;           // no negative values, 0 to 4B

// Floating point
float       f = 3.14f;          // 4 bytes, ~7 decimal digits
double      g = 3.14159265;     // 8 bytes, ~15 decimal digits
long double h = 3.14L;          // 12-16 bytes

// Other types
char        ch = 'A';           // 1 byte, single character
bool        flag = true;        // true / false
auto        x = 42;             // compiler deduces type (int here)
auto        y = 3.14;           // deduces double
auto        z = "hello";        // deduces const char*

// Constants
const int MAX = 100;            // cannot be changed
constexpr int SIZE = 256;       // evaluated at compile time (faster)
#define PI 3.14159              // preprocessor constant (no type safety)

// Type sizes (may vary by platform)
sizeof(int);        // returns bytes: 4
sizeof(double);     // 8
sizeof(char);       // 1

// Type casting
int i = (int)3.9;              // C-style cast → 3 (truncates)
int j = static_cast<int>(3.9); // C++ style cast (preferred)
double k = static_cast<double>(5) / 2;  // 2.5, not 2

// Limits
#include <climits>
cout << INT_MAX;    // 2147483647
cout << INT_MIN;    // -2147483648
cout << DBL_MAX;    // ~1.7e308
```

### Variable Scope
```cpp
int globalVar = 100;        // global — accessible everywhere

int main() {
    int localVar = 50;      // local — only in this function
    
    {
        int innerVar = 10;  // only in this block
        cout << innerVar;   // OK
        cout << localVar;   // OK (outer scope visible)
        cout << ::globalVar; // :: accesses global explicitly
    }
    // innerVar doesn't exist here
    
    static int counter = 0; // initialized once, persists between calls
    counter++;
}
```

---

## 3. Operators

```cpp
// Arithmetic
int a = 10, b = 3;
a + b   // 13
a - b   // 7
a * b   // 30
a / b   // 3  (integer division — truncates!)
a % b   // 1  (modulus / remainder)

10.0 / 3    // 3.333... (float division when at least one is float)

// Assignment
a = 5;      // assign
a += 3;     // a = a + 3
a -= 2;     // a = a - 2
a *= 4;     // a = a * 4
a /= 2;     // a = a / 2
a %= 3;     // a = a % 3

// Increment / Decrement
a++;        // post-increment: use a, then increment
++a;        // pre-increment: increment, then use
a--;        // post-decrement
--a;        // pre-decrement

// Comparison (returns bool)
a == b      // equal
a != b      // not equal
a > b       // greater than
a < b       // less than
a >= b      // greater than or equal
a <= b      // less than or equal

// Logical
true && false   // AND → false
true || false   // OR  → true
!true           // NOT → false

// Bitwise
a & b       // AND
a | b       // OR
a ^ b       // XOR
~a          // NOT (flip all bits)
a << 2      // left shift (multiply by 2^2 = 4)
a >> 1      // right shift (divide by 2)

// Ternary
int max = (a > b) ? a : b;   // if a>b return a, else b

// Comma operator
int x = (1, 2, 3);    // x = 3 (last value)

// Operator precedence (high to low, simplified)
// ()  →  !  ~  ++  --  (unary)  →  *  /  %  →  +  -
// →  <<  >>  →  <  <=  >  >=  →  ==  !=  →  &&  →  ||  →  ?:  →  =
```

---

## 4. Control Flow

```cpp
// IF / ELSE IF / ELSE
int score = 85;
if (score >= 90) {
    cout << "A";
} else if (score >= 80) {
    cout << "B";
} else if (score >= 70) {
    cout << "C";
} else {
    cout << "F";
}

// SWITCH — works with int, char, enum
char grade = 'B';
switch (grade) {
    case 'A':
        cout << "Excellent";
        break;              // IMPORTANT: without break, falls through!
    case 'B':
    case 'C':               // B and C share this block
        cout << "Good";
        break;
    default:
        cout << "Unknown";
}

// FOR LOOP
for (int i = 0; i < 5; i++) {
    cout << i << " ";       // 0 1 2 3 4
}

// RANGE-BASED FOR (like Python's for x in list)
int arr[] = {1, 2, 3, 4, 5};
for (int x : arr) {
    cout << x << " ";
}
// With reference (modify elements)
for (int& x : arr) {
    x *= 2;
}

// WHILE LOOP
int i = 0;
while (i < 5) {
    cout << i++;
}

// DO-WHILE — always runs at least once
int n;
do {
    cin >> n;
} while (n <= 0);   // keep asking until positive

// BREAK and CONTINUE
for (int i = 0; i < 10; i++) {
    if (i == 3) continue;   // skip 3
    if (i == 7) break;      // stop at 7
    cout << i << " ";       // 0 1 2 4 5 6
}

// GOTO (avoid — bad practice)
goto label;
label: cout << "jumped here";
```

---

## 5. Functions

```cpp
// BASIC FUNCTION
// returnType functionName(parameters)
int add(int a, int b) {
    return a + b;
}

// VOID FUNCTION (no return value)
void greet(string name) {
    cout << "Hello, " << name << endl;
}

// DEFAULT PARAMETERS (must be at the end)
int power(int base, int exp = 2) {   // default exp = 2
    int result = 1;
    for (int i = 0; i < exp; i++) result *= base;
    return result;
}
power(3);       // 9  (uses default)
power(3, 3);    // 27 (overrides default)

// PASS BY VALUE — copy is made, original unchanged
void doubleIt(int x) {
    x *= 2;     // only local copy changes
}

// PASS BY REFERENCE — original is modified
void doubleRef(int& x) {
    x *= 2;     // changes the original!
}

// PASS BY POINTER
void doublePtr(int* x) {
    *x *= 2;    // dereference and modify
}

int val = 5;
doubleIt(val);      // val = 5 (unchanged)
doubleRef(val);     // val = 10
doublePtr(&val);    // val = 20

// CONST REFERENCE — efficient (no copy) but cannot modify
void print(const string& s) {
    cout << s;
    // s = "changed";  // ERROR
}

// FUNCTION OVERLOADING — same name, different parameters
int    add(int a, int b)       { return a + b; }
double add(double a, double b) { return a + b; }
int    add(int a, int b, int c){ return a + b + c; }

add(1, 2);          // calls int version
add(1.5, 2.5);      // calls double version
add(1, 2, 3);       // calls 3-param version

// INLINE FUNCTION — hint to paste code instead of calling
inline int square(int x) { return x * x; }

// RECURSION
int factorial(int n) {
    if (n <= 1) return 1;           // base case
    return n * factorial(n - 1);   // recursive case
}

// FUNCTION POINTER
int multiply(int a, int b) { return a * b; }
int (*funcPtr)(int, int) = multiply;   // pointer to function
cout << funcPtr(3, 4);   // 12

// LAMBDA (anonymous function — C++11)
auto square = [](int x) { return x * x; };
cout << square(5);   // 25

auto add = [](int a, int b) -> int { return a + b; };
```

---

## 6. Pointers & References

```cpp
int x = 42;

// POINTER — stores a memory address
int* ptr = &x;      // ptr holds the address of x
cout << ptr;        // prints address: 0x61ff08
cout << *ptr;       // dereference: prints value 42
*ptr = 100;         // changes x to 100 through pointer

// NULL POINTER (always initialize!)
int* p = nullptr;   // C++11 (preferred)
int* q = NULL;      // old style

if (ptr != nullptr) {
    cout << *ptr;   // safe to dereference
}

// POINTER ARITHMETIC
int arr[] = {10, 20, 30, 40};
int* p2 = arr;          // points to arr[0]
cout << *p2;            // 10
cout << *(p2 + 1);      // 20 (moves 1 int forward)
p2++;                   // now points to arr[1]

// REFERENCE — alias for an existing variable
int& ref = x;   // ref IS x (not a copy)
ref = 200;      // x is now 200
cout << x;      // 200

// DIFFERENCES: Pointer vs Reference
// Pointers: can be null, can be reassigned, needs * to dereference
// References: cannot be null, cannot be reassigned, automatic dereference

// DOUBLE POINTER (pointer to pointer)
int** dptr = &ptr;
cout << **dptr;     // 42 (double dereference)

// POINTER TO CONST (cannot change value through pointer)
const int* cptr = &x;
// *cptr = 5;     // ERROR
cptr = &y;        // OK, can point to different address

// CONST POINTER (cannot change address)
int* const cptr2 = &x;
*cptr2 = 5;        // OK, can change value
// cptr2 = &y;    // ERROR, cannot change address

// CONST POINTER TO CONST (fully locked)
const int* const cptr3 = &x;
// Neither address nor value can change

// DYNAMIC MEMORY
int* heap = new int(42);        // allocate single int
int* arr2 = new int[10];        // allocate array of 10 ints
arr2[0] = 5;                    // use like normal array

delete heap;                    // free single
delete[] arr2;                  // free array (must use [])
heap = nullptr;                 // good practice
arr2 = nullptr;

// smart pointers (C++11) — auto memory management
#include <memory>
unique_ptr<int> uptr = make_unique<int>(42);  // auto-deletes
shared_ptr<int> sptr = make_shared<int>(42);  // reference counted
// No need to delete!
```

---

## 7. Arrays & Strings

```cpp
// C-STYLE ARRAYS
int arr[5] = {1, 2, 3, 4, 5};
int arr2[5] = {};               // all zeros
int arr3[] = {1, 2, 3};        // size deduced (3)

cout << arr[0];                 // 1 (0-indexed)
cout << sizeof(arr)/sizeof(arr[0]);  // size = 5

// 2D ARRAY
int matrix[3][4] = {
    {1, 2, 3, 4},
    {5, 6, 7, 8},
    {9, 10, 11, 12}
};
cout << matrix[1][2];           // 7

// C-STYLE STRINGS (char arrays — avoid if possible)
char str[] = "Hello";           // null-terminated automatically
char str2[10];
strcpy(str2, "World");          // copy
strcat(str, " World");          // concatenate
strlen(str);                    // length (not including \0)
strcmp("abc", "abc");           // 0 if equal

// C++ STRING CLASS (use this instead!)
#include <string>
string s1 = "Hello";
string s2 = "World";
string s3 = s1 + " " + s2;     // concatenation: "Hello World"

s1.length();         // or s1.size() → 5
s1.empty();          // false
s1[0];               // 'H'
s1.at(0);            // 'H' (with bounds checking)
s1.substr(1, 3);     // "ell" (start, length)
s1.find("ll");       // 2 (index) or string::npos if not found
s1.replace(0, 5, "Hi");        // "Hi World"
s1.insert(5, "!!!");            // insert at index
s1.erase(5, 3);                 // erase 3 chars from index 5
s1.append(" World");            // add to end
s1.compare(s2);                 // 0 if equal
s1.c_str();                     // convert to C-style char*

// String input (whole line including spaces)
string line;
getline(cin, line);

// String conversion
to_string(42);                  // int → string
stoi("42");                     // string → int
stod("3.14");                   // string → double
stol("100");                    // string → long

// String streams
#include <sstream>
stringstream ss;
ss << "Value: " << 42;
string result = ss.str();       // "Value: 42"

int num;
stringstream ss2("123");
ss2 >> num;                     // num = 123
```

---

## 8. OOP — Classes & Objects

```cpp
class Car {
// ACCESS SPECIFIERS:
// private   — only accessible inside the class (default)
// protected — accessible inside class + derived classes
// public    — accessible from anywhere

private:
    string brand;           // data members (attributes)
    int speed;
    static int totalCars;   // shared by ALL Car objects

public:
    // Inline member function (defined inside class body)
    string getBrand() { return brand; }   // getter

    // Setter with validation
    void setSpeed(int s) {
        if (s >= 0 && s <= 300)
            speed = s;
    }

    // Static member function — belongs to class, not object
    // Cannot use 'this' or non-static members
    static int getTotalCars() { return totalCars; }

    // Non-inline — declared here, defined outside with ::
    void accelerate(int amount);
    void display() const;   // const method — cannot modify object
};

// Static member must be defined outside
int Car::totalCars = 0;

// Non-inline function definition using scope resolution ::
void Car::accelerate(int amount) {
    speed += amount;
    if (speed > 300) speed = 300;
}

void Car::display() const {
    cout << brand << " going " << speed << " km/h" << endl;
}

int main() {
    // Stack-based object (auto-destroyed at end of scope)
    Car c1;

    // Heap-based object (manually managed)
    Car* c2 = new Car();
    c2->display();      // use -> for pointer
    delete c2;

    // Access static without object
    cout << Car::getTotalCars();

    // this pointer — points to current object
    // Used inside member functions to refer to calling object
}
```

### The `this` Pointer
```cpp
class Box {
private:
    int width;
public:
    Box& setWidth(int width) {
        this->width = width;    // this->width is member, width is parameter
        return *this;           // return reference to self (enables chaining)
    }

    Box& setColor(string color) {
        // ...
        return *this;
    }
};

// Method Chaining (fluent interface)
Box b;
b.setWidth(10).setColor("red");   // chaining works because of return *this
```

---

## 9. Constructors & Destructors

```cpp
class Person {
private:
    string name;
    int age;
    int* scores;    // dynamic memory

public:
    // ── DEFAULT (ZERO-PARAMETER) CONSTRUCTOR ──
    Person() {
        name = "Unknown";
        age = 0;
        scores = new int[10]();
        cout << "Default constructor called\n";
    }

    // ── PARAMETERIZED CONSTRUCTOR ──
    Person(string n, int a) {
        name = n;
        age = a;
        scores = new int[10]();
        cout << "Parameterized constructor called\n";
    }

    // ── INITIALIZER LIST (preferred — faster) ──
    // Initializes directly instead of default-init then assign
    Person(string n, int a, int* s)
        : name(n), age(a), scores(new int[10]()) {
        cout << "Initializer list constructor\n";
    }

    // ── COPY CONSTRUCTOR ──
    // Called when: Person p2 = p1;  or  Person p2(p1);  or pass by value
    Person(const Person& other) {
        name = other.name;
        age = other.age;
        scores = new int[10];               // deep copy — allocate NEW memory
        for (int i = 0; i < 10; i++)
            scores[i] = other.scores[i];   // copy values
        cout << "Copy constructor called\n";
    }

    // ── DESTRUCTOR ──
    // Called when: object goes out of scope, or delete is called
    ~Person() {
        delete[] scores;    // free dynamic memory!
        cout << "Destructor called for " << name << "\n";
    }

    // ── ASSIGNMENT OPERATOR ──
    Person& operator=(const Person& other) {
        if (this != &other) {               // self-assignment check
            name = other.name;
            age = other.age;
            delete[] scores;                // free old memory
            scores = new int[10];           // allocate new
            for (int i = 0; i < 10; i++)
                scores[i] = other.scores[i];
        }
        return *this;
    }

    void display() { cout << name << ", " << age << endl; }
};

int main() {
    Person p1;                    // default constructor
    Person p2("Alice", 25);       // parameterized
    Person p3 = p2;               // copy constructor (not assignment)
    Person p4;
    p4 = p2;                      // assignment operator (p4 already exists)

    {
        Person temp("Bob", 30);   // constructor
    }                             // destructor called here (end of scope)

    Person* heap = new Person("Charlie", 35);
    delete heap;                  // destructor called here
}

// ── CONSTRUCTOR DELEGATION (C++11) ──
class Rectangle {
    int w, h;
public:
    Rectangle(int w, int h) : w(w), h(h) {}
    Rectangle() : Rectangle(1, 1) {}        // delegates to above
    Rectangle(int side) : Rectangle(side, side) {}  // delegates
};
```

### Private Constructor — Singleton Pattern
```cpp
class Singleton {
private:
    static Singleton* instance;
    Singleton() {}          // private — nobody outside can call this
    ~Singleton() {}

public:
    static Singleton* getInstance() {
        if (!instance)
            instance = new Singleton();
        return instance;
    }
};
Singleton* Singleton::instance = nullptr;

// Singleton* s = new Singleton();   // ERROR! Constructor is private
Singleton* s = Singleton::getInstance();    // correct way
```

---

## 10. Inheritance

```cpp
// BASE CLASS (Parent)
class Animal {
protected:           // accessible in derived classes (not outside)
    string name;
    int age;

public:
    Animal(string n, int a) : name(n), age(a) {}

    void eat() { cout << name << " is eating\n"; }
    void sleep() { cout << name << " is sleeping\n"; }

    virtual void speak() {   // virtual = can be overridden
        cout << name << " makes a sound\n";
    }

    virtual ~Animal() {}     // ALWAYS virtual destructor in base class
};

// DERIVED CLASS (Child) — public inheritance
class Dog : public Animal {
private:
    string breed;

public:
    // Must call base constructor via initializer list
    Dog(string n, int a, string b) : Animal(n, a), breed(b) {}

    // OVERRIDE base class method
    void speak() override {  // override keyword = safety check
        cout << name << " barks! Woof!\n";
    }

    void fetch() { cout << name << " fetches the ball!\n"; }
};

class Cat : public Animal {
public:
    Cat(string n, int a) : Animal(n, a) {}

    void speak() override {
        cout << name << " meows!\n";
    }
};

// MULTIPLE INHERITANCE
class FlyingAnimal {
public:
    void fly() { cout << "Flying!\n"; }
};

class Duck : public Animal, public FlyingAnimal {
public:
    Duck(string n, int a) : Animal(n, a) {}
    void speak() override { cout << "Quack!\n"; }
};

int main() {
    Dog d("Rex", 3, "Labrador");
    d.eat();     // inherited from Animal
    d.speak();   // overridden: "Rex barks!"
    d.fetch();   // Dog's own method

    Duck duck("Donald", 5);
    duck.fly();  // from FlyingAnimal
    duck.speak();

    // Access base class version explicitly
    d.Animal::speak();   // "Rex makes a sound"
}
```

### Inheritance Types
```cpp
class Base { public: int pub; protected: int prot; private: int priv; };

class PublicDerived    : public    Base { /* pub→pub, prot→prot, priv→hidden */ };
class ProtectedDerived : protected Base { /* pub→prot, prot→prot, priv→hidden */ };
class PrivateDerived   : private   Base { /* pub→priv, prot→priv, priv→hidden */ };
```

---

## 11. Polymorphism & Virtual Functions

```cpp
class Shape {
public:
    // Pure virtual function — makes class ABSTRACT (cannot instantiate)
    virtual double area() const = 0;
    virtual double perimeter() const = 0;
    virtual void draw() const { cout << "Drawing a shape\n"; }
    virtual ~Shape() {}
};

class Circle : public Shape {
    double radius;
public:
    Circle(double r) : radius(r) {}
    double area() const override { return 3.14159 * radius * radius; }
    double perimeter() const override { return 2 * 3.14159 * radius; }
    void draw() const override { cout << "Drawing circle\n"; }
};

class Rectangle : public Shape {
    double w, h;
public:
    Rectangle(double w, double h) : w(w), h(h) {}
    double area() const override { return w * h; }
    double perimeter() const override { return 2 * (w + h); }
    void draw() const override { cout << "Drawing rectangle\n"; }
};

int main() {
    // POLYMORPHISM — base pointer, derived object
    Shape* shapes[3];
    shapes[0] = new Circle(5);
    shapes[1] = new Rectangle(4, 6);
    shapes[2] = new Circle(3);

    for (int i = 0; i < 3; i++) {
        shapes[i]->draw();                    // calls correct version at RUNTIME
        cout << "Area: " << shapes[i]->area() << endl;
    }

    // Shape s;   // ERROR! Cannot instantiate abstract class

    // Cleanup
    for (int i = 0; i < 3; i++) delete shapes[i];

    // RUNTIME TYPE IDENTIFICATION
    Shape* s = new Circle(5);
    Circle* c = dynamic_cast<Circle*>(s);   // safe downcast
    if (c) cout << "It's a circle!\n";
    delete s;
}
```

### Virtual vs Non-Virtual
```cpp
class Base {
public:
    void nonVirtual() { cout << "Base nonVirtual\n"; }
    virtual void isVirtual() { cout << "Base virtual\n"; }
};

class Derived : public Base {
public:
    void nonVirtual() { cout << "Derived nonVirtual\n"; }    // hides, doesn't override
    void isVirtual() override { cout << "Derived virtual\n"; }
};

Base* b = new Derived();
b->nonVirtual();   // "Base nonVirtual" — decided at COMPILE time
b->isVirtual();    // "Derived virtual" — decided at RUNTIME (vtable)
```

---

## 12. Encapsulation & Abstraction

```cpp
// ENCAPSULATION — data + functions bundled, data hidden
class BankAccount {
private:
    double balance;         // hidden from outside
    string pin;

public:
    BankAccount(double initial, string p) : balance(initial), pin(p) {}

    bool deposit(double amount) {
        if (amount > 0) { balance += amount; return true; }
        return false;
    }

    bool withdraw(string enteredPin, double amount) {
        if (enteredPin != pin) { cout << "Wrong PIN\n"; return false; }
        if (amount > balance) { cout << "Insufficient funds\n"; return false; }
        balance -= amount;
        return true;
    }

    double getBalance(string enteredPin) const {
        if (enteredPin != pin) return -1;
        return balance;
    }
};

// ABSTRACTION — pure virtual / abstract interface
class DatabaseConnection {
public:
    virtual bool connect(string host, string password) = 0;
    virtual bool disconnect() = 0;
    virtual bool query(string sql) = 0;
    virtual ~DatabaseConnection() {}
};

class MySQLConnection : public DatabaseConnection {
public:
    bool connect(string host, string password) override { /* MySQL specific */ return true; }
    bool disconnect() override { return true; }
    bool query(string sql) override { /* run SQL */ return true; }
};
```

---

## 13. Friend Functions & Classes

```cpp
class Rectangle {
private:
    double width, height;

public:
    Rectangle(double w, double h) : width(w), height(h) {}

    // Grant access to this external function
    friend double calcDiagonal(const Rectangle& r);

    // Grant access to entire class
    friend class RectangleUtils;
};

// Friend function — NOT a member, but can access private
double calcDiagonal(const Rectangle& r) {
    return sqrt(r.width * r.width + r.height * r.height);
}

// Friend class — all its methods can access private members
class RectangleUtils {
public:
    void scale(Rectangle& r, double factor) {
        r.width *= factor;
        r.height *= factor;
    }
    double aspect(const Rectangle& r) {
        return r.width / r.height;
    }
};

// Friend is one-way and must be declared inside the class granting access
// If A befriends B, B can access A's private — but A cannot access B's private
```

---

## 14. Operator Overloading

```cpp
class Vector2D {
public:
    double x, y;
    Vector2D(double x = 0, double y = 0) : x(x), y(y) {}

    // + operator
    Vector2D operator+(const Vector2D& other) const {
        return Vector2D(x + other.x, y + other.y);
    }

    // - operator
    Vector2D operator-(const Vector2D& other) const {
        return Vector2D(x - other.x, y - other.y);
    }

    // * scalar
    Vector2D operator*(double scalar) const {
        return Vector2D(x * scalar, y * scalar);
    }

    // == comparison
    bool operator==(const Vector2D& other) const {
        return x == other.x && y == other.y;
    }

    // [] access
    double operator[](int index) const {
        return (index == 0) ? x : y;
    }

    // ++ prefix
    Vector2D& operator++() {
        x++; y++;
        return *this;
    }

    // << output (friend needed to access cout)
    friend ostream& operator<<(ostream& os, const Vector2D& v) {
        os << "(" << v.x << ", " << v.y << ")";
        return os;
    }

    // >> input
    friend istream& operator>>(istream& is, Vector2D& v) {
        is >> v.x >> v.y;
        return is;
    }
};

int main() {
    Vector2D v1(1, 2), v2(3, 4);
    Vector2D v3 = v1 + v2;             // (4, 6)
    Vector2D v4 = v1 * 3.0;            // (3, 6)
    cout << v3 << endl;                 // (4, 6)
    cout << (v1 == v2) << endl;        // 0 (false)
}
```

---

## 15. Templates

```cpp
// FUNCTION TEMPLATE — works with any type
template <typename T>
T maxOf(T a, T b) {
    return (a > b) ? a : b;
}

maxOf(3, 5);            // T = int, returns 5
maxOf(3.14, 2.71);      // T = double
maxOf('a', 'z');        // T = char

// MULTIPLE TYPE PARAMS
template <typename T, typename U>
void display(T a, U b) {
    cout << a << " and " << b << endl;
}

// CLASS TEMPLATE
template <typename T>
class Stack {
private:
    vector<T> data;

public:
    void push(T val) { data.push_back(val); }
    void pop()       { if (!data.empty()) data.pop_back(); }
    T top()          { return data.back(); }
    bool empty()     { return data.empty(); }
    int size()       { return data.size(); }
};

Stack<int> intStack;
Stack<string> strStack;

intStack.push(1);
intStack.push(2);
cout << intStack.top();  // 2

// TEMPLATE SPECIALIZATION — custom behavior for specific type
template <>
class Stack<bool> {
    // Different implementation for bool (space optimized)
};

// NON-TYPE TEMPLATE PARAMETER
template <typename T, int SIZE>
class FixedArray {
    T data[SIZE];
public:
    T& operator[](int i) { return data[i]; }
    int size() { return SIZE; }
};

FixedArray<int, 10> arr;   // compile-time size
```

---

## 16. STL — Standard Template Library

### Vectors (Dynamic Arrays)
```cpp
#include <vector>
vector<int> v = {1, 2, 3, 4, 5};

v.push_back(6);         // add to end
v.pop_back();           // remove from end
v.insert(v.begin()+2, 99);  // insert 99 at index 2
v.erase(v.begin()+1);  // erase index 1
v.size();               // number of elements
v.empty();              // true if empty
v.clear();              // remove all
v.front();              // first element
v.back();               // last element
v[2];                   // access by index (no bounds check)
v.at(2);                // access with bounds check (throws exception)
v.resize(10);           // resize
v.reserve(100);         // pre-allocate capacity (no resize)

// 2D vector
vector<vector<int>> matrix(3, vector<int>(4, 0)); // 3x4, all zeros

// Iterating
for (int x : v) cout << x;             // range-based
for (auto it = v.begin(); it != v.end(); ++it)
    cout << *it;                        // iterator style
```

### Map (Key-Value, Sorted)
```cpp
#include <map>
map<string, int> scores;

scores["Alice"] = 95;
scores["Bob"] = 87;
scores.insert({"Charlie", 78});

scores["Alice"];                    // 95
scores.count("Alice");              // 1 (exists) or 0 (doesn't)
scores.find("Bob") != scores.end(); // true = found

for (auto& [key, val] : scores) {  // C++17 structured bindings
    cout << key << ": " << val << "\n";
}

scores.erase("Bob");
scores.size();

// unordered_map — O(1) average, no ordering
#include <unordered_map>
unordered_map<string, int> umap;
```

### Set (Unique Sorted Values)
```cpp
#include <set>
set<int> s = {3, 1, 4, 1, 5, 9, 2, 6};  // {1, 2, 3, 4, 5, 6, 9} auto-sorted, no dups

s.insert(7);
s.erase(3);
s.count(5);             // 1 or 0
s.find(5) != s.end();   // found

// unordered_set — O(1) average
#include <unordered_set>
unordered_set<string> words;
```

### Stack & Queue
```cpp
#include <stack>
stack<int> st;
st.push(1); st.push(2); st.push(3);
st.top();       // 3
st.pop();       // removes 3
st.empty();     // false
st.size();      // 2

#include <queue>
queue<int> q;
q.push(1); q.push(2); q.push(3);
q.front();      // 1 (first in)
q.back();       // 3 (last in)
q.pop();        // removes 1 (FIFO)
```

### Algorithms
```cpp
#include <algorithm>
vector<int> v = {5, 3, 1, 4, 2};

sort(v.begin(), v.end());                        // ascending: 1 2 3 4 5
sort(v.begin(), v.end(), greater<int>());        // descending: 5 4 3 2 1
sort(v.begin(), v.end(), [](int a, int b){ return a > b; }); // custom

auto it = find(v.begin(), v.end(), 3);           // find value
int idx = distance(v.begin(), it);               // get index

binary_search(v.begin(), v.end(), 3);            // true (sorted first!)
lower_bound(v.begin(), v.end(), 3);              // iterator to first >=3
upper_bound(v.begin(), v.end(), 3);              // iterator to first >3

*min_element(v.begin(), v.end());                // minimum value
*max_element(v.begin(), v.end());                // maximum value

reverse(v.begin(), v.end());                     // reverse in place
count(v.begin(), v.end(), 3);                    // count occurrences

// Remove duplicates (must sort first)
sort(v.begin(), v.end());
v.erase(unique(v.begin(), v.end()), v.end());

// Transform (like Python's map)
transform(v.begin(), v.end(), v.begin(), [](int x){ return x*2; });

// Accumulate (like Python's sum/reduce)
#include <numeric>
int sum = accumulate(v.begin(), v.end(), 0);     // sum starting from 0
```

---

## 17. Exception Handling

```cpp
#include <stdexcept>

// TRY-CATCH
try {
    int a = 10, b = 0;
    if (b == 0) throw runtime_error("Division by zero!");
    cout << a / b;
}
catch (const runtime_error& e) {
    cout << "Error: " << e.what() << endl;
}
catch (const exception& e) {     // catch all standard exceptions
    cout << "Exception: " << e.what() << endl;
}
catch (...) {                     // catch EVERYTHING (last resort)
    cout << "Unknown exception!" << endl;
}

// THROW different types
throw 42;                                   // throw int
throw "error message";                      // throw const char*
throw runtime_error("bad input");           // standard exception
throw invalid_argument("negative value");
throw out_of_range("index too large");

// CUSTOM EXCEPTION CLASS
class InsufficientFundsException : public exception {
private:
    double amount;
public:
    InsufficientFundsException(double amt) : amount(amt) {}
    const char* what() const noexcept override {
        return "Insufficient funds for withdrawal";
    }
    double getAmount() { return amount; }
};

void withdraw(double balance, double amount) {
    if (amount > balance)
        throw InsufficientFundsException(amount);
}

try {
    withdraw(100.0, 500.0);
} catch (const InsufficientFundsException& e) {
    cout << e.what() << " Tried: " << e.getAmount() << endl;
}

// NOEXCEPT — promise function won't throw
int add(int a, int b) noexcept { return a + b; }
```

---

## 18. File I/O

```cpp
#include <fstream>

// WRITING TO FILE
ofstream outFile("data.txt");           // creates/overwrites
ofstream appendFile("data.txt", ios::app);  // append mode

if (outFile.is_open()) {
    outFile << "Line 1\n";
    outFile << "Name: " << "Alice" << ", Age: " << 25 << "\n";
    outFile.close();
}

// READING FROM FILE
ifstream inFile("data.txt");

if (inFile.is_open()) {
    string line;
    while (getline(inFile, line)) {
        cout << line << "\n";
    }
    inFile.close();
}

// Read word by word
string word;
while (inFile >> word) {
    cout << word << " ";
}

// BINARY FILE
ofstream binOut("data.bin", ios::binary);
int nums[] = {1, 2, 3, 4, 5};
binOut.write(reinterpret_cast<char*>(nums), sizeof(nums));
binOut.close();

ifstream binIn("data.bin", ios::binary);
int read[5];
binIn.read(reinterpret_cast<char*>(read), sizeof(read));

// FILE POSITION
inFile.seekg(0, ios::beg);     // seek to beginning
inFile.seekg(0, ios::end);     // seek to end
inFile.tellg();                 // get current position
```

---

## 19. Modern C++ (C++11/14/17)

```cpp
// AUTO — type deduction
auto x = 42;                    // int
auto y = 3.14;                  // double
auto z = vector<int>{1,2,3};   // vector<int>
auto it = v.begin();            // iterator type

// RANGE-BASED FOR
for (const auto& item : container) { /* ... */ }

// NULLPTR
int* p = nullptr;               // safer than NULL

// LAMBDA EXPRESSIONS
auto add = [](int a, int b) { return a + b; };
auto capture = [x, y]() { return x + y; };   // capture by value
auto captureRef = [&x]() { x++; };            // capture by reference
auto captureAll = [=]() { return x + y; };   // capture all by value
auto captureAllRef = [&]() { x++; y++; };    // capture all by reference

// SMART POINTERS
#include <memory>
unique_ptr<int> u = make_unique<int>(42);   // exclusive ownership
unique_ptr<int> u2 = move(u);               // transfer ownership (u is null after)

shared_ptr<int> s = make_shared<int>(42);   // shared ownership (ref counted)
shared_ptr<int> s2 = s;                     // ref count = 2
weak_ptr<int> w = s;                        // non-owning reference (no ref count)

// MOVE SEMANTICS
string str = "hello";
string str2 = move(str);   // str is now empty, str2 has "hello" (no copy)

// RVALUE REFERENCES
void process(string&& s) {   // takes temporary / moved value
    cout << s;
}

// STRUCTURED BINDINGS (C++17)
auto [x2, y2] = make_pair(1, 2);   // x2=1, y2=2
map<string,int> m = {{"a",1},{"b",2}};
for (auto& [key, val] : m) {
    cout << key << ": " << val;
}

// IF WITH INITIALIZER (C++17)
if (auto it = m.find("a"); it != m.end()) {
    cout << it->second;
}

// CONSTEXPR
constexpr int factorial(int n) {
    return n <= 1 ? 1 : n * factorial(n-1);
}
constexpr int f5 = factorial(5);   // computed at compile time!

// INITIALIZER LIST
#include <initializer_list>
void printAll(initializer_list<int> values) {
    for (int v : values) cout << v << " ";
}
printAll({1, 2, 3, 4, 5});

// UNIFORM INITIALIZATION (brace init)
int x3{42};
string s3{"hello"};
vector<int> v3{1, 2, 3};

// OVERRIDE and FINAL
class Base { virtual void foo() {} };
class Der : public Base {
    void foo() override {}      // must match a virtual in base
};
class Sealed final : public Base {   // cannot inherit from Sealed
    void foo() override final {}     // cannot override in subclasses
};
```

---

## 20. Memory Management

```cpp
// STACK vs HEAP summary
// Stack: Fast, auto-managed, limited size, LIFO
// Heap:  Flexible, manual management, large, slower

// NEW / DELETE
int* p = new int;           // uninitialized
int* p2 = new int(5);       // initialized to 5
int* arr = new int[10];     // array of 10
int* arr2 = new int[10]();  // array, zero-initialized

delete p;                   // single
delete[] arr;               // array (MUST use [])

// MEMORY LEAKS — forgetting to delete
void leak() {
    int* p = new int(42);
    // forgot delete p; → memory leaked!
}

// DANGLING POINTER — using after delete
int* dp = new int(5);
delete dp;
dp = nullptr;               // set to null to prevent accidental use
// *dp = 10;                // would crash without nullptr check

// DOUBLE DELETE — deleting twice (crash)
// delete dp;               // ERROR if already deleted

// SMART POINTER PATTERNS
#include <memory>

// unique_ptr — single owner, auto-delete
{
    unique_ptr<int> u = make_unique<int>(42);
    // auto-deleted at end of scope
}

// shared_ptr — multiple owners
shared_ptr<int> s1 = make_shared<int>(10);
{
    shared_ptr<int> s2 = s1;   // ref count = 2
}   // ref count = 1 (s2 gone)
// ref count = 0 when s1 goes out of scope → auto-deleted

// weak_ptr — observer, doesn't affect ref count
weak_ptr<int> wp = s1;
if (auto locked = wp.lock()) {   // check if still alive
    cout << *locked;
}

// RULE OF THREE (if you define one, define all three)
// 1. Destructor
// 2. Copy Constructor
// 3. Copy Assignment Operator
// (when class manages raw memory)

// RULE OF FIVE (C++11, add move semantics)
// + 4. Move Constructor
// + 5. Move Assignment Operator
```

---

## 21. Enums

```cpp
// OLD-STYLE ENUM — names pollute global scope
enum Color { RED, GREEN, BLUE };     // RED = 0, GREEN = 1, BLUE = 2
enum Status { OK, ERROR };

Color c = RED;
int val = RED;       // implicit conversion (risky!)
// Color c2 = ERROR; // no type check!

// ENUM CLASS (C++11) — scoped and type-safe
enum class TrafficLight { RED, YELLOW, GREEN };
enum class Fruit { APPLE, BANANA, MANGO };

TrafficLight light = TrafficLight::RED;
Fruit f = Fruit::APPLE;

// No conflict! TrafficLight::RED ≠ Fruit::APPLE
// No implicit int conversion

int i = static_cast<int>(light);  // explicit cast needed

// CUSTOM VALUES
enum class HttpStatus {
    OK          = 200,
    NOT_FOUND   = 404,
    SERVER_ERROR = 500
};

// CUSTOM UNDERLYING TYPE
enum class SmallEnum : uint8_t {  // uses 1 byte instead of 4
    A = 1,
    B = 2,
    C = 3
};

switch (light) {
    case TrafficLight::RED:    cout << "Stop!";    break;
    case TrafficLight::YELLOW: cout << "Caution!"; break;
    case TrafficLight::GREEN:  cout << "Go!";      break;
}
```

---

## 22. Namespaces

```cpp
// NAMESPACE — avoids naming conflicts
namespace Math {
    const double PI = 3.14159;
    double square(double x) { return x * x; }

    namespace Trig {               // nested namespace
        double sin(double x) { /* ... */ return 0; }
    }
}

namespace Physics {
    double square(double x) { return x * x; }  // no conflict!
}

// Using full path
cout << Math::PI;
Math::square(5);
Math::Trig::sin(0.5);

// USING DECLARATION — import one name
using Math::PI;
cout << PI;         // no Math:: needed

// USING DIRECTIVE — import everything (use sparingly!)
using namespace std;
cout << "no std:: needed";

// ANONYMOUS NAMESPACE — visible only in this file (like static for files)
namespace {
    int privateHelper() { return 42; }
}

// NAMESPACE ALIAS
namespace M = Math;
M::square(5);       // shorter alias

// INLINE NAMESPACE (C++11) — contents accessible from outer namespace
namespace v2 {
    inline namespace impl {
        void func() {}
    }
}
v2::func();   // works because impl is inline
```

---

## 23. Preprocessor Directives

```cpp
// INCLUDE
#include <iostream>       // system header
#include "myfile.h"       // local header

// DEFINE (macro)
#define PI 3.14159
#define MAX(a,b) ((a) > (b) ? (a) : (b))   // function-like macro

// UNDEF
#undef PI

// CONDITIONAL COMPILATION
#ifdef DEBUG
    cout << "Debug mode!\n";
#endif

#ifndef MYHEADER_H     // include guard
#define MYHEADER_H
    // header content here
#endif

#if defined(_WIN32)
    // Windows code
#elif defined(__linux__)
    // Linux code
#else
    // Other
#endif

// PRAGMA
#pragma once           // alternative include guard (non-standard but widely supported)
#pragma comment(lib, "opengl32.lib")

// PREDEFINED MACROS
__FILE__               // current filename
__LINE__               // current line number
__DATE__               // compilation date
__TIME__               // compilation time
__cplusplus            // C++ version (201703L for C++17)
```

---

## 24. Quick Reference Tables

### Access Specifiers
| Specifier | Inside Class | Derived Class | Outside |
|-----------|:---:|:---:|:---:|
| `private` | ✅ | ❌ | ❌ |
| `protected` | ✅ | ✅ | ❌ |
| `public` | ✅ | ✅ | ✅ |

### Inheritance Access
| Base \ Inheritance | public | protected | private |
|---|---|---|---|
| public member | public | protected | private |
| protected member | protected | protected | private |
| private member | hidden | hidden | hidden |

### Pointer Cheat Sheet
| Syntax | Meaning |
|--------|---------|
| `int* p` | pointer to int |
| `*p` | dereference (get value) |
| `&x` | address of x |
| `p->member` | access member via pointer |
| `p[i]` | same as `*(p+i)` |
| `nullptr` | null pointer (safe empty) |
| `new T` | allocate on heap |
| `delete p` | free heap memory |
| `delete[] p` | free heap array |

### Common Containers
| Container | Access | Insert | Delete | Ordered |
|-----------|--------|--------|--------|---------|
| `vector` | O(1) | O(1) back | O(n) | yes (index) |
| `list` | O(n) | O(1) | O(1) | yes (insertion) |
| `map` | O(log n) | O(log n) | O(log n) | by key |
| `unordered_map` | O(1) avg | O(1) avg | O(1) avg | no |
| `set` | O(log n) | O(log n) | O(log n) | sorted |
| `stack` | O(1) top | O(1) push | O(1) pop | LIFO |
| `queue` | O(1) front | O(1) push | O(1) pop | FIFO |

### C++ vs Python Quick Compare
| Feature | Python | C++ |
|---------|--------|-----|
| Variable type | Dynamic | Static |
| Memory | Auto GC | Manual (or smart ptr) |
| Indentation | Syntax | Style only |
| `__init__` | Constructor | `ClassName()` |
| `__del__` | Destructor | `~ClassName()` |
| `__str__` | `operator<<` (with friend) | |
| List | `list` | `vector<T>` |
| Dict | `dict` | `map<K,V>` |
| Set | `set` | `set<T>` |
| Lambda | `lambda x: x*2` | `[](int x){ return x*2; }` |
| Class attr | `ClassName.attr` | `static` member |
| Inheritance | `class B(A)` | `class B : public A` |
| `isinstance` | `isinstance(x, T)` | `dynamic_cast<T*>(x)` |
| Try/except | `try: except:` | `try { } catch() {}` |

### Most Common Errors & Fixes
| Error | Cause | Fix |
|-------|-------|-----|
| Segfault | Null/dangling ptr dereference | Check `nullptr`, initialize pointers |
| Memory leak | `new` without `delete` | Use smart pointers |
| Stack overflow | Infinite recursion | Add correct base case |
| Undefined behavior | Uninitialized variable | Always initialize variables |
| Dangling reference | Returning local variable ref | Return by value or use heap |
| `delete` without `[]` | `delete arr` instead of `delete[] arr` | Use `delete[]` for arrays |
| Ambiguous overload | Multiple matching functions | Use explicit cast |

---

> **Compiled for C++17 | Focus areas: OOP, Memory, STL, Modern C++**
>
> *Tip: When in doubt, compile with `g++ -std=c++17 -Wall -Wextra file.cpp`*
