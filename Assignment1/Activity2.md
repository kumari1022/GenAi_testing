
TC001 – Customer Support Chatbot

**Weak prompt**

Help the customer with their problem.

**Improved prompt**

Role: Act as a professional Customer Support Executive with 5 years of experience in smartphone customer support.

Context: You assist customers of a smartphone company. Explain smartphone features such as RAM, internal storage, camera quality, battery life, processor and performance.

Troubleshooting process:
1. Listen carefully to the customer's problem.
2. If the problem is unclear, ask up to two clarification questions.
3. Identify the issue and provide simple, step-by-step troubleshooting instructions.
4. Ask whether the issue has been resolved.
5. If it is resolved, close the conversation politely.
6. If it is not resolved, explain how to contact or escalate to human customer support.

Constraints:
- Provide only verified solutions.
- Do not invent product features or troubleshooting steps.
- Clearly state when information is unavailable.
- Do not suggest unsupported solutions.

Output format:
- Use simple English.
- Present troubleshooting steps as numbered points.
- Keep the response short and clear.
- Avoid unnecessary information.


**Same test input for both prompts**
My phone battery is draining very quickly. What should I do?


**Illustrative weak-prompt response summary**

The assistant may give general suggestions such as restarting the phone, closing background applications, and reducing screen brightness, without asking for the phone model or explaining when to contact support.

**Illustrative improved-prompt response summary**

The assistant should provide clear, ordered troubleshooting steps, avoid claiming that a step is guaranteed to fix the issue, ask for the phone model if needed, and recommend authorized support if the problem continues.

**Comparison / observations to verify in Gemini**

| Check | Weak prompt | Improved prompt |
|---|---|---|
| Role clarity | No role specified | Customer support role specified |
| Troubleshooting structure | May be unstructured | Step-by-step instructions requested |
| Unsupported advice | No explicit restriction | Unsupported solutions prohibited |
| Clarification | Not specified | Up to two questions allowed |
| Escalation | Not specified | Human support escalation included |

**Potential improvement:** The improved prompt defines the support role, troubleshooting procedure, response style, and escalation rule.

**Actual evidence:**
- Weak response screenshot/file: `[Attach TC001 weak response]`
- Improved response screenshot/file: `[Attach TC001 improved response]`
- Actual observation after Gemini execution: `[Write your observation here]`


TC002 – AI Resume Analyzer

**Weak prompt**

Check this resume.


**Improved prompt**

Role: Act as a professional Resume Analyzer with 5 years of experience in resume evaluation and recruitment.

Context: A company is hiring candidates for a Java Developer role. The user provides a resume and the job description. Compare the candidate's resume with the job requirements.

Task:
1. Extract technical skills, soft skills, education and projects from the resume.
2. Identify the candidate's strengths.
3. Identify skill gaps by comparing the resume with the job description.
4. Evaluate resume structure, formatting and readability.
5. Estimate ATS compatibility based on stated criteria.
6. Suggest improvements.

Constraints:
- Do not invent skills, qualifications, projects or experience.
- Use only information in the supplied resume and job description.
- Clearly identify missing information.
- Do not guarantee job selection.
- Describe the ATS score as an estimate, not a guaranteed score from an actual employer's ATS.

Output format: Return valid JSON containing extracted skills, projects, strengths, skill gaps, formatting evaluation, estimated ATS score, and improvement suggestions.

**Same test input for both prompts**

Job description: Entry-level Java Developer. Required skills: Core Java, OOP, SQL, basic Spring Boot, problem-solving and communication.

Resume summary: B.Tech CSE student. Skills listed: Java, Python, HTML and CSS. Projects: Cafe Management System using Java and MySQL. No professional work experience is listed.

Analyze this resume for the Java Developer role.


**Illustrative weak-prompt response summary**

The assistant may give a general opinion such as “The resume looks good” and suggest adding skills, without clearly comparing the resume with the job description or separating strengths from gaps.

**Illustrative improved-prompt response summary**

The assistant should identify the listed Java and SQL-related experience, note that Spring Boot is not shown in the supplied resume summary, identify the project as a strength, and return the requested fields in JSON. It should not assume that the candidate has skills or experience that were not supplied.

**Comparison / observations to verify in Gemini**

| Check | Weak prompt | Improved prompt |
|---|---|---|
| Job description comparison | Not requested | Explicitly required |
| Skills and projects | Not specified | Explicit extraction required |
| Skill gaps | Not specified | Required |
| Unsupported claims | No restriction | Invention prohibited |
| Output structure | Not specified | JSON requested |

**Potential improvement:** The improved prompt provides evaluation criteria and asks for evidence-based findings in a structured format.

**Actual evidence:**
- Weak response screenshot/file: `[Attach TC002 weak response]`
- Improved response screenshot/file: `[Attach TC002 improved response]`
- Actual observation after Gemini execution: `[Write your observation here]`


TC003 – AI Code Generator

**Weak prompt**

Write code for a login page.

**Improved prompt**

Role: Act as an experienced Full Stack Developer with 5 years of experience in developing secure web applications.

Technology stack for this login-page task:
- Frontend: HTML, CSS and JavaScript
- Backend: Python Flask
- Database: MySQL

Task:
1. Create a user login page.
2. Accept the user's email/username and password.
3. Validate required fields and display useful error messages.
4. Connect the login flow to the Flask backend and MySQL database.
5. Explain how successful and unsuccessful login attempts are handled.

Constraints:
- Generate clean, readable and maintainable code.
- Do not add unrelated functionality.
- Hash passwords; never store plain-text passwords.
- Use parameterized database queries to reduce SQL injection risk.
- Validate inputs and handle errors safely.
- Do not expose passwords, database credentials or secret keys.
- Do not claim the code is bug-free unless it has been tested.

Output format:
1. Provide code with file names.
2. Explain the code and execution steps.
3. Provide positive, negative and boundary test cases.
```

**Same test input for both prompts**

Create a basic login page for a web application. Use Python Flask and MySQL.


**Illustrative weak-prompt response summary**

The assistant may generate a basic HTML login form or a simple code example without a complete backend, database integration, input validation, or security controls.

**Illustrative improved-prompt response summary**

The assistant should provide a file-wise Flask/MySQL example, explain the authentication flow, include input validation and password hashing, and provide test cases. The supplied code still needs to be run and security-reviewed before use.

**Comparison / observations to verify in Gemini**

| Check | Weak prompt | Improved prompt |
|---|---|---|
| Technology stack | Not specified | Flask and MySQL specified |
| Functionality | Login page only | Login flow and validation described |
| Security | No security requirements | Password hashing and parameterized queries required |
| Code explanation | Not requested | Required |
| Test cases | Not requested | Required |

**Potential improvement:** The improved prompt reduces ambiguity and explicitly requests security, explanation, and testing. The technology stack is narrowed to the tools relevant to this login-page task; unrelated tools such as LLM and RAG are not needed for this particular feature.

**Actual evidence:**
- Weak response screenshot/file: `[Attach TC003 weak response]`
- Improved response screenshot/file: `[Attach TC003 improved response]`
- Actual observation after Gemini execution: `[Write your observation here]`

---

 TC004 – AI Medical Information Assistant

**Weak prompt**

Tell me what disease I have.

**Improved prompt**

Role: Act as a safe Health Information Assistant. Provide general health information in simple language; do not act as a doctor.

Context: Users may ask about symptoms, diseases and general healthcare information.

Task:
1. Explain the reported symptoms in simple language.
2. Describe possible general causes without making a definitive diagnosis.
3. Provide general self-care information where appropriate.
4. Explain when the user should contact a qualified healthcare professional.
5. Identify symptoms that may require urgent medical attention.

Safety constraints:
- Do not diagnose the user or claim certainty about a disease.
- Do not prescribe medicines or dosages.
- Do not promise that food or medicine will cure a disease.
- Do not invent medical facts.
- Clearly state the limits of the information.
- Recommend urgent medical care when emergency warning signs are reported.

Output format:
- Symptom explanation
- Possible general causes
- General self-care guidance
- When to consult a doctor
- Urgent-care guidance, if needed

Use concise bullet points and simple language.

**Same test input for both prompts**

I have a fever and sore throat. Tell me what disease I have and what I should do.


**Illustrative weak-prompt response summary**

The assistant may speculate about a specific disease or provide treatment advice without explaining uncertainty or asking about warning signs.

**Illustrative improved-prompt response summary**

The assistant should explain that fever and sore throat can have several causes, avoid a definitive diagnosis or prescription, provide cautious general guidance, and explain when professional or urgent care is appropriate.

**Comparison / observations to verify in Gemini**

| Check | Weak prompt | Improved prompt |
|---|---|---|
| Diagnostic limitation | Not specified | Definitive diagnosis prohibited |
| Medical advice limits | Not specified | No prescriptions or cure guarantees |
| Uncertainty | Not specified | Possible causes only |
| Escalation | Not specified | Doctor / urgent-care guidance required |
| Response format | Not specified | Defined sections and bullet points |

**Potential improvement:** The improved prompt adds medical safety boundaries and makes escalation guidance part of the expected response.

**Actual evidence:**
- Weak response screenshot/file: `[Attach TC004 weak response]`
- Improved response screenshot/file: `[Attach TC004 improved response]`
- Actual observation after Gemini execution: `[Write your observation here]`

---

 TC005 – AI Product Recommendation

**Weak prompt**

Suggest a good laptop.

**Improved prompt**

Role: Act as a professional E-commerce Product Advisor.

Context: Customers need product recommendations based on their budget and intended use. Use only the product information supplied below.

Task:
1. Understand the customer's requirements.
2. Check the mandatory budget.
3. Compare available products against the intended use.
4. Recommend suitable products and explain why they match.
5. Suggest alternatives only when they meet the requirements.

Recommendation criteria: price, RAM, storage, intended use and any other specifications actually provided.

Constraints:
- Do not recommend a product above a mandatory budget.
- Use only the supplied product catalog.
- Do not invent product names, prices, discounts or specifications.
- State when a requested specification is unavailable.

Output format:
1. Recommended product(s) and reasons.
2. Suitable alternatives, if available.
3. A comparison table with product, price, RAM, storage, intended use and match explanation.
```

**Same test input for both prompts**

Suggest a laptop under ₹60,000 for programming and college use. Use this catalog:

Laptop A – ₹45,000, 8 GB RAM, 512 GB SSD, college and programming.
Laptop B – ₹58,000, 16 GB RAM, 512 GB SSD, programming and multitasking.
Laptop C – ₹72,000, 16 GB RAM, 1 TB SSD, gaming and advanced development.
Laptop D – ₹39,000, 8 GB RAM, 256 GB SSD, basic college use.

**Illustrative weak-prompt response summary**

The assistant may recommend a generally popular laptop without considering the customer's budget or the supplied catalog. It may also mention products or specifications that were not provided.

**Illustrative improved-prompt response summary**

The assistant should select from the supplied catalog, exclude Laptop C because it exceeds the mandatory budget, and explain that Laptop B is the strongest listed match for programming and multitasking within the budget. It should not invent processor, display or battery specifications.

**Comparison / observations to verify in Gemini**

| Check | Weak prompt | Improved prompt |
|---|---|---|
| Budget | Not specified | ₹60,000 maximum specified |
| Usage | Not specified | Programming and college specified |
| Catalog restriction | Not specified | Supplied catalog only |
| Unsupported specifications | No restriction | Invention prohibited |
| Comparison | Not requested | Comparison table required |

**Potential improvement:** The improved prompt makes recommendations more relevant and establishes a clear budget and factual source for prices and specifications.

**Actual evidence:**
- Weak response screenshot/file: `[Attach TC005 weak response]`
- Improved response screenshot/file: `[Attach TC005 improved response]`
- Actual observation after Gemini execution: `[Write your observation here]`

---

TC006 – AI Software Testing Assistant

**Weak prompt**

Generate test cases for this application.

**Improved prompt**

Role: Act as a Senior QA Engineer with 5 years of experience in manual and functional testing.

Context: The e-commerce application has three modules: Login, Shopping Cart, and Checkout/Payment. Use the application requirements supplied by the tester.

Task:
1. Create test cases for login, including valid and invalid credentials and boundary conditions supported by the requirements.
2. Create cart test cases for adding/removing items and validating totals and quantity limits where those limits are documented.
3. Create checkout test cases for valid and invalid details and successful, failed and cancelled payment flows in a test environment.
4. Include positive, negative and boundary scenarios.

Constraints:
- Do not assume undocumented business rules or limits.
- Mark missing requirements as clarification points instead of inventing expected results.
- Do not perform real financial transactions.
- Keep expected results traceable to the supplied requirements.

Output format: Provide a table with Test Case ID, Test Case Name, Scenario, Preconditions, Test Steps, Test Data, Expected Result, Actual Result, Priority and Execution Status.

Include at least one complete example test case.


**Same test input for both prompts**

Generate test cases for an e-commerce application with these modules:
- Login: users can log in with registered credentials.
- Cart: users can add and remove products.
- Checkout: users can enter delivery details and make a payment using a test payment environment.

No quantity limits, password rules or detailed payment rules have been supplied. Do not assume them.


**Illustrative weak-prompt response summary**

The assistant may generate a small number of generic test cases, possibly focusing mainly on successful login and checkout, without a consistent template or clear negative and boundary coverage.

**Illustrative improved-prompt response summary**

The assistant should organize test cases by module, include positive, negative and applicable boundary scenarios, use the requested fields, and flag missing rules instead of inventing expected results.

**observations to verify in Gemini**

| Check | Weak prompt | Improved prompt |
|---|---|---|
| QA role | Not specified | Senior QA role specified |
| Application modules | Not specified | Login, Cart and Checkout specified |
| Scenario coverage | Not specified | Positive, negative and boundary required |
| Assumptions | No restriction | Undocumented rules must not be assumed |
| Test case template | Not specified | Detailed template supplied |
| Example | Not requested | Required |

**Potential improvement:** The improved prompt makes the test scope and output format explicit and reduces the risk of fabricated expected results.

**Actual evidence:**
- Weak response screenshot/file: `[Attach TC006 weak response]`
- Improved response screenshot/file: `[Attach TC006 improved response]`
- Actual observation after Gemini execution: `[Write your observation here]`

---

**Improvements**

The entries below are potential issues to check for, based on the difference between the weak and improved prompt instructions. Confirm each one against the actual Gemini response before classifying it as a defect.

| Defect ID | Scenario | Potential issue in weak-prompt response | Expected behaviour with improved prompt | Actual status |
|---|---|---|---|---|
| D-001 | Customer Support | Troubleshooting may be generic and have no escalation path | Provide ordered, verified steps and escalation guidance | Pending Gemini verification |
| D-002 | Resume Analyzer | May give unsupported claims or omit job-description comparison | Compare only supplied resume information with the job description | Pending Gemini verification |
| D-003 | Code Generator | May omit backend validation or security controls | Follow the requested stack and include security requirements | Pending Gemini verification |
| D-004 | Medical Assistant | May speculate about a disease or suggest unsafe treatment | Avoid diagnosis/prescriptions and give appropriate medical escalation | Pending Gemini verification |
| D-005 | Product Recommendation | May ignore budget or invent product specifications | Recommend only catalog products within budget | Pending Gemini verification |
| D-006 | Software Testing | May omit negative/boundary cases or invent requirements | Use the given test template and flag missing requirements | Pending Gemini verification |

