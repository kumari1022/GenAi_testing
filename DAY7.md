Role: You are a Senior QA Engineer working at an Indian e-commerce company with 10 years of experience.

Context: In an e commerce application, an admin can update existing product details whenever incorrect information needs correction or new features need to be added. The admin can edit product information and click the Update button to save the changes. If modifications are no need, the admin can leave the existing details unchanged.

Task: Write test cases to verify the Update Product Details functionality.

Constraints:
1. Generate exactly 20 test cases.
2. Include at least 7 negative test cases and the remaining positive test cases.
3. Product description must not exceed 1000 words.
4. Cover product name, description, price, stock, category and additional features.
5. Include valid, invalid, empty and unchanged input scenarios.
6. Verify successful updates and appropriate validation messages.

Output Format: Use a Markdown table with these columns:
 Test Case ID
 Scenario
 Title
 Precondition
 Steps
 Test Data
 Expected Result
 Actual Result

Example:
T001 | Update product details by adding extra features | Update product details | Admin is logged in and Update button is active | Open application , Navigate to product , Click Edit , Add features , Click Update | Valid product details with description below 1000 words | Product details updated successfully | NOT EXECUTED
------------------------------------------------------------------------------------------------------------------
**practical activity**
Task: rewrite weak prompt
01-college admission chatbot
Weak prompt - Tell me about admission.
Task:
  -Define Roles
  -Provide college related information
  -Define the suitable output formAT.
Prompt:
role:your are a college query helper
context:
       College admission starts in the june
       for admission we need documents like addhar card,Ration card,pervious study certificates
       Admissions closes end of the june
       from 9.30 to 4.30 any time you can report
Output Format:
      The output must be in the form of seperate sepaerate points
02-cUSTOMER SUPPORT ASSISTANCE
Weak prompt-Help the customer with their problem
Task:
   -Define Customeer support role
   -specify the company's product or service context.
   -Define how to troubleshoot customer problems.
   -Restrict unsupported solutions.
   -Define response structure and escalation rules.
Prompt:
    Role:you are a customer support helper
    context:OPPO provides Android smartphones running ColorOS across multiple product lines.
    troubleshoot problems:Deeply apologize the customer for inconvinenece,ask for the problem if the problem is vague then ask 1-2 times for clarification of the problem,then give the steps to resolve the problem,then verify customer satisfied or not
    Restriction:donot give the false promises,donot guess the defect,donot give high risk steps
    format:give the details in a important stap by stap bullet points 
---------------------------------------------------------------------------------------------------
Requirements:
    1.valid username with password login 
    2.If user not registered then need to register
    3.Selected items should be added to the cart by using cart button
    4.All items in the cart should be visible and total will be correct
    5.After clicking the check out the page must be redirect to the payment page
    6.The paynow button redirect to payment methods.
**Version 1:**
Role: You are a Senior QA Engineer working at an  e-commerce company with 10 years of experience.

Context: In an e commerce application,an user must login with valid credentials if account not created then create the account first ,After clicking on the cart the items must be added to the cart successfully,then click on the check out then it should be redirect to the payment page,After click on the paynow he should be able to see the payment methods and place an order.

Task: Write test cases to login , added to the cart and checkout.

Constraints:
1. Generate exactly 20 test cases.
2. Include at least 7 negative test cases and the remaining positive test cases.
3. Include valid username and Invalid password,invalid username with valid password and valid username and valid password
4.must follow the above rules

Output Format: Use a json format with these keys:
 Test Case ID
 Scenario
 Title
 Precondition
 Steps
 Test Data
 Expected Result
 Actual Result

Example:
{
      "Test Case ID": "TC001",
      "Scenario": "Login",
      "Title": "Login with valid username and valid password",
      "Precondition": "User must be registered",
      "Steps": ["Open application", "Click Login", "Enter valid username and password", "Click Login button"],
      "Test Data": Username ,Password,
      "Expected Result": "User should login successfully",
      "Actual Result": "NOT EXECUTED"
}
**Ai Response:**

{
  "project": "E-commerce Application",
  "module": "Login, Registration, Add to Cart, Checkout and Payment",
  "total_test_cases": 20,
  "positive_test_cases": 12,
  "negative_test_cases": 8,
  "test_cases": [
    {
      "Test Case ID": "TC001",
      "Scenario": "Login",
      "Title": "Login with valid username and valid password",
      "Precondition": "User must be registered",
      "Steps": ["Open application", "Click Login", "Enter valid username and password", "Click Login button"],
      "Test Data": "Username: kumari123, Password: Kumari@123",
      "Expected Result": "User should login successfully and redirect to home page",
      "Actual Result": "NOT EXECUTED",
      "Type": "Positive"
    },
    {
      "Test Case ID": "TC002",
      "Scenario": "Login",
      "Title": "Login with valid username and invalid password",
      "Precondition": "User must be registered",
      "Steps": ["Open application", "Click Login", "Enter valid username and invalid password", "Click Login"],
      "Test Data": "Username: kumari123, Password: Wrong@123",
      "Expected Result": "Error message should be displayed and login must fail",
      "Actual Result": "NOT EXECUTED",
      "Type": "Negative"
    },
    {
      "Test Case ID": "TC003",
      "Scenario": "Login",
      "Title": "Login with invalid username and valid password",
      "Precondition": "Application must be available",
      "Steps": ["Open application", "Click Login", "Enter invalid username and valid password", "Click Login"],
      "Test Data": "Username: wrong123, Password: Kumari@123",
      "Expected Result": "Error message should be displayed and login must fail",
      "Actual Result": "NOT EXECUTED",
      "Type": "Negative"
    },
    {
      "Test Case ID": "TC004",
      "Scenario": "Login",
      "Title": "Login with invalid username and invalid password",
      "Precondition": "Application must be available",
      "Steps": ["Open application", "Click Login", "Enter invalid username and password", "Click Login"],
      "Test Data": "Username: wrong123, Password: Wrong@123",
      "Expected Result": "Appropriate error message should be displayed",
      "Actual Result": "NOT EXECUTED",
      "Type": "Negative"
    },
    {
      "Test Case ID": "TC005",
      "Scenario": "Login",
      "Title": "Login without entering username and password",
      "Precondition": "Application must be available",
      "Steps": ["Open application", "Click Login", "Leave both fields empty", "Click Login"],
      "Test Data": "Username: Blank, Password: Blank",
      "Expected Result": "Validation messages should be displayed",
      "Actual Result": "NOT EXECUTED",
      "Type": "Negative"
    },
    {
      "Test Case ID": "TC006",
      "Scenario": "Registration",
      "Title": "Register a new user with valid details",
      "Precondition": "User must not be registered",
      "Steps": ["Open application", "Click Register", "Enter valid details", "Click Submit"],
      "Test Data": "Username: newuser123, Password: New@12345, Email: newuser@gmail.com",
      "Expected Result": "Account should be created successfully",
      "Actual Result": "NOT EXECUTED",
      "Type": "Positive"
    },
    {
      "Test Case ID": "TC007",
      "Scenario": "Registration",
      "Title": "Register with an existing username",
      "Precondition": "Username must already exist",
      "Steps": ["Open application", "Click Register", "Enter existing username and other details", "Click Submit"],
      "Test Data": "Username: kumari123",
      "Expected Result": "Error message should indicate that username already exists",
      "Actual Result": "NOT EXECUTED",
      "Type": "Negative"
    },
    {
      "Test Case ID": "TC008",
      "Scenario": "Registration",
      "Title": "Register without entering mandatory details",
      "Precondition": "Application must be available",
      "Steps": ["Open application", "Click Register", "Leave mandatory fields empty", "Click Submit"],
      "Test Data": "All fields: Blank",
      "Expected Result": "Validation messages should be displayed and registration must fail",
      "Actual Result": "NOT EXECUTED",
      "Type": "Negative"
    },
    {
      "Test Case ID": "TC009",
      "Scenario": "Add to Cart",
      "Title": "Add a single product to the cart",
      "Precondition": "User must be logged in and product must be available",
      "Steps": ["Open product page", "Select a product", "Click Add to Cart", "Open cart"],
      "Test Data": "Product: Mobile, Price: 15000",
      "Expected Result": "Selected product should be added and displayed in the cart",
      "Actual Result": "NOT EXECUTED",
      "Type": "Positive"
    },
    {
      "Test Case ID": "TC010",
      "Scenario": "Add to Cart",
      "Title": "Add multiple products to the cart",
      "Precondition": "User must be logged in and products must be available",
      "Steps": ["Open product page", "Select multiple products", "Click Add to Cart for each product", "Open cart"],
      "Test Data": "Mobile: 15000, Headphones: 2000, Mouse: 500",
      "Expected Result": "All selected products should be added and displayed in the cart",
      "Actual Result": "NOT EXECUTED",
      "Type": "Positive"
    },
    {
      "Test Case ID": "TC011",
      "Scenario": "Add to Cart",
      "Title": "Add product without logging in",
      "Precondition": "User must not be logged in",
      "Steps": ["Open application", "Select a product", "Click Add to Cart"],
      "Test Data": "Product: Mobile",
      "Expected Result": "Application should ask the user to login or register",
      "Actual Result": "NOT EXECUTED",
      "Type": "Negative"
    },
    {
      "Test Case ID": "TC012",
      "Scenario": "Add to Cart",
      "Title": "Add an unavailable product to the cart",
      "Precondition": "Product must be out of stock",
      "Steps": ["Open product page", "Select unavailable product", "Click Add to Cart"],
      "Test Data": "Product: Out-of-stock Laptop",
      "Expected Result": "Product should not be added and an appropriate message should be displayed",
      "Actual Result": "NOT EXECUTED",
      "Type": "Negative"
    },
    {
      "Test Case ID": "TC013",
      "Scenario": "Cart Validation",
      "Title": "Verify all selected products are visible in the cart",
      "Precondition": "User must be logged in and multiple products must be added",
      "Steps": ["Add multiple products", "Click Cart", "Verify product names and quantities"],
      "Test Data": "Mobile, Headphones, Mouse",
      "Expected Result": "All selected products with correct details should be visible",
      "Actual Result": "NOT EXECUTED",
      "Type": "Positive"
    },
    {
      "Test Case ID": "TC014",
      "Scenario": "Cart Validation",
      "Title": "Verify the correct total price in the cart",
      "Precondition": "Multiple products must be added",
      "Steps": ["Add products to cart", "Open cart", "Calculate total price", "Compare displayed total"],
      "Test Data": "15000 + 2000 + 500",
      "Expected Result": "Total amount should be displayed correctly as 17500",
      "Actual Result": "NOT EXECUTED",
      "Type": "Positive"
    },
    {
      "Test Case ID": "TC015",
      "Scenario": "Cart Validation",
      "Title": "Verify cart when no products are added",
      "Precondition": "User must be logged in and cart must be empty",
      "Steps": ["Login", "Click Cart without adding products"],
      "Test Data": "Empty cart",
      "Expected Result": "Empty cart message should be displayed and checkout should not proceed",
      "Actual Result": "NOT EXECUTED",
      "Type": "Negative"
    },
    {
      "Test Case ID": "TC016",
      "Scenario": "Checkout",
      "Title": "Navigate to payment page by clicking Checkout",
      "Precondition": "User must be logged in and cart must contain products",
      "Steps": ["Open Cart", "Verify selected products", "Click Checkout"],
      "Test Data": "Cart containing Mobile: 15000",
      "Expected Result": "User should be redirected to the payment page",
      "Actual Result": "NOT EXECUTED",
      "Type": "Positive"
    },
    {
      "Test Case ID": "TC017",
      "Scenario": "Checkout",
      "Title": "Click Checkout with an empty cart",
      "Precondition": "User must be logged in and cart must be empty",
      "Steps": ["Open Cart", "Click Checkout"],
      "Test Data": "Empty cart",
      "Expected Result": "User should not be redirected to payment page and an appropriate message should be displayed",
      "Actual Result": "NOT EXECUTED",
      "Type": "Negative"
    },
    {
      "Test Case ID": "TC018",
      "Scenario": "Payment",
      "Title": "Verify Pay Now button navigation",
      "Precondition": "User must be on the payment page",
      "Steps": ["Open payment page", "Verify order amount", "Click Pay Now"],
      "Test Data": "Total amount: 17500",
      "Expected Result": "User should be redirected to the available payment methods page",
      "Actual Result": "NOT EXECUTED",
      "Type": "Positive"
    },
    {
      "Test Case ID": "TC019",
      "Scenario": "Payment",
      "Title": "Verify available payment methods",
      "Precondition": "User must click Pay Now",
      "Steps": ["Navigate to payment page", "Click Pay Now", "Verify available payment options"],
      "Test Data": "UPI, Credit Card, Debit Card, Net Banking",
      "Expected Result": "Available payment methods should be displayed correctly",
      "Actual Result": "NOT EXECUTED",
      "Type": "Positive"
    },
    {
      "Test Case ID": "TC020",
      "Scenario": "Payment",
      "Title": "Proceed without selecting a payment method",
      "Precondition": "User must be on the payment methods page",
      "Steps": ["Click Pay Now", "Do not select any payment method", "Click Place Order"],
      "Test Data": "Payment method: Not selected",
      "Expected Result": "Validation message should be displayed and order should not be placed",
      "Actual Result": "NOT EXECUTED",
      "Type": "Negative"
    }
  ]
}

**Version 2:**
Role:
You are a Senior QA Engineer working at an e-commerce company with 10 years of experience in manual and automated functional testing.

Context
In an e-commerce web application, the end-to-end user journey works as follows:
Registration & Login: A user must log in with valid credentials. If they do not have an account, they must register/create an account first.
Add to Cart:Once logged in (or browsing), clicking "Add to Cart" adds the selected item(s) to the shopping cart and updates the cart count/total.
Checkout & Payment:Clicking "Checkout" redirects the user to the payment page. Clicking "Pay Now" displays available payment methods (UPI, Credit/Debit Card, Net Banking, COD) and allows the user to place the order successfully.

Task: Write test cases to login , added to the cart and checkout.

Constraints:
1. Generate exactly 20 test cases.
2. Include at least 7 negative test cases and the remaining positive test cases.
3. Include valid username and Invalid password,invalid username with valid password and valid username and valid password,blank password and blank username.
4.must follow the above rules

Output Format: Use a json format with these keys:
 Test Case ID
 Scenario
 Title
 Precondition
 Steps
 Test Data
 Expected Result
 Actual Result

Example:
{
      "Test Case ID": "TC001",
      "Scenario": "Login",
      "Title": "Login with valid username and valid password",
      "Precondition": "User must be registered",
      "Steps": ["Open application", "Click Login", "Enter valid username and password", "Click Login button"],
      "Test Data": Username ,Password,
      "Expected Result": "User should login successfully",
      "Actual Result": "NOT EXECUTED"
}

**Ai Response**

```json
[
  {
    "Test Case ID": "TC001",
    "Scenario": "Login",
    "Title": "Login with valid username and valid password",
    "Precondition": "User must be registered",
    "Steps": [
      "Open the application",
      "Click Login",
      "Enter valid username",
      "Enter valid password",
      "Click Login button"
    ],
    "Test Data": {
      "Username": "user123@gmail.com",
      "Password": "Test@123"
    },
    "Expected Result": "User should login successfully and navigate to the home page",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC002",
    "Scenario": "Login",
    "Title": "Login with valid username and invalid password",
    "Precondition": "User must be registered",
    "Steps": [
      "Open the application",
      "Click Login",
      "Enter valid username",
      "Enter invalid password",
      "Click Login button"
    ],
    "Test Data": {
      "Username": "user123@gmail.com",
      "Password": "Wrong@123"
    },
    "Expected Result": "An error message should be displayed and login should be denied",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC003",
    "Scenario": "Login",
    "Title": "Login with invalid username and valid password",
    "Precondition": "Application must be available",
    "Steps": [
      "Open the application",
      "Click Login",
      "Enter invalid username",
      "Enter valid password",
      "Click Login button"
    ],
    "Test Data": {
      "Username": "invalid@gmail.com",
      "Password": "Test@123"
    },
    "Expected Result": "An error message should be displayed and login should fail",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC004",
    "Scenario": "Login",
    "Title": "Login with blank username",
    "Precondition": "User must be on the Login page",
    "Steps": [
      "Open the application",
      "Click Login",
      "Leave username blank",
      "Enter valid password",
      "Click Login button"
    ],
    "Test Data": {
      "Username": "",
      "Password": "Test@123"
    },
    "Expected Result": "Username required validation message should be displayed",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC005",
    "Scenario": "Login",
    "Title": "Login with blank password",
    "Precondition": "User must be registered",
    "Steps": [
      "Open the application",
      "Click Login",
      "Enter valid username",
      "Leave password blank",
      "Click Login button"
    ],
    "Test Data": {
      "Username": "user123@gmail.com",
      "Password": ""
    },
    "Expected Result": "Password required validation message should be displayed",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC006",
    "Scenario": "Login",
    "Title": "Login with blank username and password",
    "Precondition": "User must be on the Login page",
    "Steps": [
      "Open the application",
      "Click Login",
      "Leave username and password blank",
      "Click Login button"
    ],
    "Test Data": {
      "Username": "",
      "Password": ""
    },
    "Expected Result": "Required field validation messages should be displayed for both fields",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC007",
    "Scenario": "Login",
    "Title": "Login with invalid email format",
    "Precondition": "User must be on the Login page",
    "Steps": [
      "Open the application",
      "Click Login",
      "Enter invalid email format",
      "Enter password",
      "Click Login button"
    ],
    "Test Data": {
      "Username": "user123gmail.com",
      "Password": "Test@123"
    },
    "Expected Result": "Invalid email format validation message should be displayed",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC008",
    "Scenario": "Login",
    "Title": "Login with username containing leading and trailing spaces",
    "Precondition": "User must be registered",
    "Steps": [
      "Open the application",
      "Click Login",
      "Enter username with spaces",
      "Enter valid password",
      "Click Login button"
    ],
    "Test Data": {
      "Username": " user123@gmail.com ",
      "Password": "Test@123"
    },
    "Expected Result": "Application should handle surrounding spaces correctly and authenticate the valid user",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC009",
    "Scenario": "Add to Cart",
    "Title": "Add a single product to cart",
    "Precondition": "User must be logged in and product must be available",
    "Steps": [
      "Open the application",
      "Select a product",
      "Click Add to Cart",
      "Open the shopping cart"
    ],
    "Test Data": {
      "Product": "Laptop",
      "Quantity": 1
    },
    "Expected Result": "Selected product should be added to the cart and cart count should increase by one",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC010",
    "Scenario": "Add to Cart",
    "Title": "Add multiple products to cart",
    "Precondition": "User must be on the product page",
    "Steps": [
      "Select the first product",
      "Click Add to Cart",
      "Select the second product",
      "Click Add to Cart",
      "Open the cart"
    ],
    "Test Data": {
      "Products": ["Laptop", "Mouse"],
      "Quantity": 1
    },
    "Expected Result": "Both products should be added and cart count and total should be updated correctly",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC011",
    "Scenario": "Add to Cart",
    "Title": "Add the same product multiple times",
    "Precondition": "Product must be available",
    "Steps": [
      "Open product page",
      "Click Add to Cart multiple times",
      "Open shopping cart"
    ],
    "Test Data": {
      "Product": "Headphones",
      "Quantity": 3
    },
    "Expected Result": "Cart should display the correct product quantity and updated total",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC012",
    "Scenario": "Add to Cart",
    "Title": "Add an out-of-stock product to cart",
    "Precondition": "Product must be marked as out of stock",
    "Steps": [
      "Open the application",
      "Search for an out-of-stock product",
      "Click Add to Cart"
    ],
    "Test Data": {
      "Product": "Out-of-stock Laptop"
    },
    "Expected Result": "Product should not be added to cart and an out-of-stock message should be displayed",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC013",
    "Scenario": "Add to Cart",
    "Title": "Add product without logging in",
    "Precondition": "User must be logged out and product must be available",
    "Steps": [
      "Open the application",
      "Select a product",
      "Click Add to Cart",
      "Check the shopping cart"
    ],
    "Test Data": {
      "Product": "Mobile Phone"
    },
    "Expected Result": "Product should be added to the cart if guest shopping is supported, otherwise login should be requested",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC014",
    "Scenario": "Add to Cart",
    "Title": "Add product with invalid quantity",
    "Precondition": "User must be on the product page",
    "Steps": [
      "Select a product",
      "Enter quantity as zero or negative",
      "Click Add to Cart"
    ],
    "Test Data": {
      "Product": "Keyboard",
      "Quantity": -1
    },
    "Expected Result": "Invalid quantity should be rejected and product should not be added with an invalid quantity",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC015",
    "Scenario": "Checkout",
    "Title": "Proceed to checkout with products in cart",
    "Precondition": "User must be logged in and cart must contain products",
    "Steps": [
      "Open shopping cart",
      "Verify product details and total",
      "Click Checkout"
    ],
    "Test Data": {
      "Product": "Laptop",
      "Quantity": 1
    },
    "Expected Result": "User should be redirected to the checkout or payment page",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC016",
    "Scenario": "Checkout",
    "Title": "Proceed to checkout with empty cart",
    "Precondition": "Shopping cart must be empty",
    "Steps": [
      "Open the application",
      "Open shopping cart",
      "Click Checkout"
    ],
    "Test Data": {
      "Cart": "Empty"
    },
    "Expected Result": "Checkout should be prevented and an empty cart message should be displayed",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC017",
    "Scenario": "Payment",
    "Title": "Display all available payment methods",
    "Precondition": "User must be logged in and have products in cart",
    "Steps": [
      "Open shopping cart",
      "Click Checkout",
      "Click Pay Now",
      "View available payment methods"
    ],
    "Test Data": {
      "Payment Methods": ["UPI", "Credit/Debit Card", "Net Banking", "COD"]
    },
    "Expected Result": "All supported payment methods should be displayed",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC018",
    "Scenario": "Payment",
    "Title": "Place order successfully using UPI",
    "Precondition": "User must be on the payment page",
    "Steps": [
      "Click Pay Now",
      "Select UPI",
      "Enter valid UPI details",
      "Complete payment"
    ],
    "Test Data": {
      "Payment Method": "UPI",
      "UPI ID": "test@upi"
    },
    "Expected Result": "Payment should be successful and order confirmation should be displayed",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC019",
    "Scenario": "Payment",
    "Title": "Place order using Cash on Delivery",
    "Precondition": "User must be on the payment page and COD must be available",
    "Steps": [
      "Click Pay Now",
      "Select Cash on Delivery",
      "Confirm the order"
    ],
    "Test Data": {
      "Payment Method": "COD"
    },
    "Expected Result": "Order should be placed successfully and confirmation should be displayed",
    "Actual Result": "NOT EXECUTED"
  },
  {
    "Test Case ID": "TC020",
    "Scenario": "Payment",
    "Title": "Place order with invalid payment details",
    "Precondition": "User must be on the payment page",
    "Steps": [
      "Click Pay Now",
      "Select Credit/Debit Card",
      "Enter invalid card details",
      "Click Pay"
    ],
    "Test Data": {
      "Payment Method": "Credit/Debit Card",
      "Card Number": "1234",
      "CVV": "12"
    },
    "Expected Result": "Payment should fail and an appropriate validation or error message should be displayed. Order should not be confirmed",
    "Actual Result": "NOT EXECUTED"
  }
]
```
