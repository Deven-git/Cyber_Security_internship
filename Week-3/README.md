# Week 3: Web Vulnerabilities (OWASP)
## Project: SQL Injection Exploit & Fix

---

## Project Overview
This project demonstrates a real-world **SQL Injection vulnerability** using a deliberately vulnerable application (**DVWA – Damn Vulnerable Web Application**) and then fixes the vulnerability using **Prepared Statements (Parameterized Queries)**.

The goal is to understand:
- How SQL Injection works
- Why unsafe query construction is dangerous
- How secure coding practices prevent Injection attacks

This project is aligned with **OWASP Top 10 – A03:2021 Injection**.

---

## 🛠 Tech Stack
- **Operating System:** Kali Linux  
- **Web Server:** Apache  
- **Database:** MySQL / MariaDB  
- **Language:** PHP, SQL  
- **Vulnerable App:** DVWA (Local Lab)

---

## Objectives
- Demonstrate SQL Injection on a local vulnerable application
- Understand the root cause of the vulnerability
- Compare **string concatenation** vs **parameterized queries**
- Patch the vulnerability using **Prepared Statements**
- Apply secure coding practices

---

## Vulnerability Demonstration

### Vulnerable Code Pattern
```php
$id = $_GET['id'];
$query = "SELECT first_name, last_name FROM users WHERE user_id = '$id'";

Issue
User input is directly concatenated into the SQL query, allowing attackers to inject malicious SQL code.

SQL Injection Exploit

Injection Payload
1' OR '1'='1

Resulting Query
SELECT first_name, last_name FROM users WHERE user_id = '1' OR '1'='1';

Impact
Authentication bypass
Unauthorized data access
Full database exposure risk

# Fix: Prepared Statements (Secure Coding)
Secure Code Implementation
$id = $_GET['id'];
$stmt = $conn->prepare("SELECT first_name, last_name FROM users WHERE user_id = ?");
$stmt->bind_param("i", $id);
$stmt->execute();
$result = $stmt->get_result();

# Why This Fix Works
    SQL logic and user input are separated.
    User input is treated strictly as data.
    SQL commands cannot be injected.
    Prevents execution of malicious payloads.
    