# MEU GYM Management System

A professional desktop application for managing gym employees and customers with a GUI-based interface. Built with Python and Tkinter, this system provides complete management functionality for gym operations.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Architecture](#architecture)
- [Data Models](#data-models)
- [GUI Screens](#gui-screens)
- [Employee Management](#employee-management)
- [Customer Management](#customer-management)
- [Data Persistence](#data-persistence)
- [Configuration](#configuration)
- [Code Examples](#code-examples)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## Overview

MEU GYM Management System is a comprehensive desktop application designed to streamline gym operations. It provides an intuitive GUI for managing employee information, customer accounts, subscriptions, and financial transactions. The system uses JSON for persistent data storage and implements a role-based interface structure.

## Features

✨ **Employee Management**
- Add/Remove employees
- Track employee positions and shifts
- Manage employee bonuses
- Calculate automatic salary adjustments
- View complete employee roster

✨ **Customer Management**
- Add/Remove customers
- Manage subscription types (Platinum, Gold, Silver)
- Track payment status and owed amounts
- Apply gym-wide discounts
- Monitor customer information

💰 **Financial Management**
- Automatic salary calculation based on position
- Bonus system for employees
- Subscription pricing for customers
- Discount management system
- Payment tracking

🔒 **Security**
- Password-protected login
- Secure access with hardcoded admin credentials
- Session management

📊 **Data Management**
- Persistent JSON storage
- Automatic data saving on exit
- Data validation
- Error handling with user feedback

🎨 **User Interface**
- Clean, intuitive GUI
- Multi-frame navigation
- Tabbed interface for management operations
- Scrollable data tables with sorting
- Responsive design

## Requirements

- **Python** - 3.7 or later
- **Tkinter** - Usually included with Python
- **Standard Library** - json, pathlib (no external dependencies)
- **OS** - Windows, macOS, or Linux
- **Memory** - Minimum 100MB

## Installation

1. **Clone the repository**
```bash
git clone https://github.com/hamzahmed5/-GUI-Gym.git
cd GUI-Gym
```

2. **Verify Python installation**
```bash
# Check Python version
python --version
# or
python3 --version
```

3. **Run the application**
```bash
# Windows
python Gym.py

# macOS/Linux
python3 Gym.py
```

## Usage

### Starting the Application

```bash
python Gym.py
```

### Login

1. Launch the application
2. Enter the default password: `admin123`
3. Click "Login"

### Main Navigation

After login, you can navigate through:
- **Employee Management** - Manage gym staff
- **Customer Management** - Manage gym members
- **Logout** - Return to login screen

## Architecture

### Application Structure

```
MEU_GYM (Main Application)
│
├── StartPage
│   └── Password Authentication
│
├── MainMenu
│   ├── Employee Management
│   ├── Customer Management
│   └── Logout
│
├── EmployeeMenu
│   ├── Show Employees
│   └── Edit Employees
│       ├── Add Employee
│       ├── Remove Employee
│       └── Set Bonus
│
└── CustomerMenu
    ├── Show Customers
    └── Edit Customers
        ├── Add Customer
        ├── Remove Customer
        └── Set Discount
```

### MVC-Style Pattern

```
Data Layer (Models)
├── Person (Base Class)
├── Employee
└── Customer

Presentation Layer (GUI)
├── StartPage
├── MainMenu
├── EmployeeMenu
├── CustomerMenu
├── ShowEmployees
├── EditEmployees
├── ShowCustomers
└── EditCustomers

Application Layer
└── MEU_GYM (Tkinter Root)
```

## Data Models

### Person (Base Class)

Represents a person in the system:
```python
class Person:
    - name: str
    - age: int
    - id: str
    - to_dict(): Convert to dictionary
    - from_dict(): Create from dictionary
```

### Employee (Inherits from Person)

Represents a gym employee:
```python
class Employee(Person):
    - position: str (Public Coach, Private Coach, Boxing Coach, Manager)
    - shift: str (8 AM - 4 PM, 4 PM - 12 AM)
    - bonus: float (default 0)
    - salary: float (calculated automatically)
    
    Position Limits:
    - Public Coach: 20 max
    - Private Coach: 5 max
    - Boxing Coach: 5 max
    - Manager: 2 max
    
    Salary Rates:
    - Public Coach: $600/month
    - Private Coach: $700/month
    - Boxing Coach: $700/month
    - Manager: $1200/month
```

**Methods:**
- `set_bonus(amount)` - Set employee bonus
- `_update_salary()` - Recalculate salary with bonus

### Customer (Inherits from Person)

Represents a gym customer:
```python
class Customer(Person):
    - subscription_type: str (Platinum, Gold, Silver)
    - paid_amount: float
    - owed_amount: float (calculated automatically)
    - discount: float (class variable, applies to all)
    
    Subscription Rates:
    - Platinum: $100/month
    - Gold: $60/month
    - Silver: $30/month
```

**Methods:**
- `calculate_owed_amount()` - Calculate balance after discount
- `set_discount(discount)` - Apply gym-wide discount

## GUI Screens

### 1. Start Page - Login Screen

**Purpose:** Authenticate user access

**Components:**
- Title: "MEU GYM"
- Password entry field
- Login button
- Status message display

**Features:**
- Password validation
- Error feedback
- Field clearing on failed login

### 2. Main Menu

**Purpose:** Primary navigation hub

**Options:**
- Employee Management
- Customer Management
- Logout

### 3. Employee Menu

**Purpose:** Employee management hub

**Options:**
- Show Employees
- Edit Employees
- Back to Main Menu

### 4. Show Employees

**Purpose:** Display employee roster

**Features:**
- Scrollable table with 7 columns:
  - Index, ID, Name, Age, Position, Shift, Salary, Bonus
- Refresh button to reload data
- Back button for navigation
- Automatic formatting of currency values

### 5. Edit Employees (Tabbed Interface)

**Tab 1: Add Employee**
- Name input
- Age input
- ID input
- Position dropdown (4 options)
- Shift dropdown (2 options)
- Auto-calculated salary
- Add button with validation

**Tab 2: Remove Employee**
- Employee ID input
- Search and remove functionality
- Confirmation message

**Tab 3: Set Bonus**
- Employee ID input
- Bonus amount input
- Real-time salary recalculation
- Success feedback

### 6. Customer Menu

**Purpose:** Customer management hub

**Options:**
- Show Customers
- Edit Customers
- Back to Main Menu

### 7. Show Customers

**Purpose:** Display customer roster

**Features:**
- Scrollable table with 6 columns:
  - Index, ID, Name, Age, Subscription, Paid, Owed
- Owed amount indicators (Owes/Credit/Paid in full)
- Refresh button
- Back button

### 8. Edit Customers (Tabbed Interface)

**Tab 1: Add Customer**
- Name input
- Age input
- ID input
- Subscription dropdown (3 options)
- Paid amount input
- Auto-calculated owed amount
- Add button

**Tab 2: Remove Customer**
- Customer ID input
- Search and remove functionality
- Confirmation message

**Tab 3: Set Discount**
- Display current discount percentage
- New discount percentage input (0-100)
- Apply to all customers
- Real-time owed amount recalculation

## Employee Management

### Adding an Employee

```
1. Click "Employee Management" → "Edit Employees"
2. Select "Add Employee" tab
3. Fill in details:
   - Name: Employee full name
   - Age: Employee age
   - ID: Unique identifier
   - Position: Select from dropdown
   - Shift: Choose time slot
4. Click "Add Employee"
5. Confirmation message appears
```

**Salary Calculation:**
```
Salary = Base Salary (by position) + Bonus
```

### Setting Bonuses

```
1. Navigate to "Edit Employees" → "Set Bonus" tab
2. Enter Employee ID
3. Enter Bonus Amount ($)
4. Click "Set Bonus"
5. Salary updates automatically
```

### Removing Employees

```
1. Navigate to "Edit Employees" → "Remove Employee" tab
2. Enter Employee ID
3. Click "Remove Employee"
4. Confirmation message appears
```

## Customer Management

### Adding a Customer

```
1. Click "Customer Management" → "Edit Customers"
2. Select "Add Customer" tab
3. Fill in details:
   - Name: Customer full name
   - Age: Customer age
   - ID: Unique identifier
   - Subscription: Select from dropdown
   - Paid Amount: Amount already paid ($)
4. Click "Add Customer"
5. Confirmation message appears
```

**Owed Amount Calculation:**
```
Owed = (Subscription Price × (1 - Discount/100)) - Paid Amount
```

### Setting Discounts

```
1. Navigate to "Edit Customers" → "Set Discount" tab
2. Enter New Discount (0-100)
3. Click "Set Discount"
4. Updates all customers' balances automatically
5. Confirmation message appears
```

**Discount Application:**
```
Discounted Price = Base Price × (1 - Discount/100)
New Owed = Discounted Price - Paid Amount
```

### Removing Customers

```
1. Navigate to "Edit Customers" → "Remove Customer" tab
2. Enter Customer ID
3. Click "Remove Customer"
4. Confirmation message appears
```

## Data Persistence

### File Structure

```
project_root/
├── Gym.py
└── data/
    ├── employees.json
    └── customers.json
```

### JSON Format

**employees.json:**
```json
[
  {
    "name": "John Doe",
    "age": 28,
    "id": "E001",
    "position": "Public Coach",
    "shift": "8 AM - 4 PM",
    "bonus": 50.0,
    "salary": 650.0
  }
]
```

**customers.json:**
```json
[
  {
    "name": "Jane Smith",
    "age": 30,
    "id": "C001",
    "subscription_type": "Gold",
    "paid_amount": 40.0,
    "discount": 10
  }
]
```

### Auto-Save Features

- Data saves automatically on application exit
- Data loads automatically on application startup
- Manual save occurs when closing the app
- Data directory created automatically

## Configuration

### Security

**Default Login Credentials:**
```
Password: admin123
```

**To Change Password:**
Edit the following in `StartPage.check_password()`:
```python
if self.password_entry.get() == "admin123":  # Change this
```

### Salary Configuration

Edit `Employee.SALARY_RATES` to modify base salaries:
```python
SALARY_RATES = {
    "Public Coach": 600,      # Base salary
    "Private Coach": 700,
    "Boxing Coach": 700,
    "Manager": 1200
}
```

### Position Limits

Edit `Employee.POSITION_LIMITS` to change max employees per position:
```python
POSITION_LIMITS = {
    "Public Coach": 20,       # Max employees
    "Private Coach": 5,
    "Boxing Coach": 5,
    "Manager": 2
}
```

### Subscription Pricing

Edit `Customer.SUBSCRIPTION_RATES` to modify prices:
```python
SUBSCRIPTION_RATES = {
    "Platinum": 100,          # Monthly price
    "Gold": 60,
    "Silver": 30
}
```

## Code Examples

### Example 1: Add an Employee Programmatically

```python
from Gym import Employee

# Create new employee
emp = Employee(
    name="Alice Johnson",
    age=28,
    id="E002",
    position="Private Coach",
    shift="4 PM - 12 AM"
)

# Add to list
employees.append(emp)

# Save to file
Employee.save_all(employees)

# Set bonus
emp.set_bonus(100)
```

### Example 2: Add a Customer and Calculate Owed Amount

```python
from Gym import Customer

# Create new customer
cust = Customer(
    name="Bob Wilson",
    age=35,
    id="C002",
    subscription_type="Platinum",
    paid_amount=80.0
)

# Add to list
customers.append(cust)

# Customer owed: $100 - $80 = $20

# Apply discount
Customer.set_discount(10)  # 10% discount

# New owed: ($100 × 0.9) - $80 = -$10 (credit)
```

### Example 3: Load Data and Display

```python
from Gym import Employee, Customer

# Load all employees
all_employees = Employee.load_all()

# Display employee info
for emp in all_employees:
    print(f"{emp.name} - {emp.position}: ${emp.salary}")

# Load all customers
all_customers = Customer.load_all()

# Display customer info
for cust in all_customers:
    print(f"{cust.name} - {cust.subscription_type}: ${cust.owed_amount} owed")
```

## Troubleshooting

### Issue: "Module not found: tkinter"

**Solution:**
```bash
# Ubuntu/Debian
sudo apt-get install python3-tk

# Fedora/RHEL
sudo dnf install python3-tkinter

# macOS (Homebrew)
brew install python-tk@3.9
```

### Issue: "data directory not found"

**Solution:**
- The `data/` directory is created automatically on first run
- Ensure write permissions in the project directory

### Issue: "Employee/Customer not found"

**Solution:**
- Verify the ID matches exactly
- IDs are case-sensitive
- Check the employee/customer list first

### Issue: Data not saving

**Solution:**
- Ensure you have write permissions in the project directory
- Check disk space availability
- Exit the application properly (don't force close)

### Issue: Login password doesn't work

**Solution:**
- Default password is `admin123` (case-sensitive)
- No extra spaces allowed
- Check Caps Lock

## Features Roadmap

- [ ] **Database Integration** - Replace JSON with SQLite/MySQL
- [ ] **User Roles** - Admin, Manager, Trainer roles with permissions
- [ ] **Attendance Tracking** - Track member check-ins
- [ ] **Class Management** - Schedule and manage gym classes
- [ ] **Billing System** - Automated invoice generation
- [ ] **Reports** - Generate financial and employee reports
- [ ] **Backup System** - Automatic data backup
- [ ] **Email Notifications** - Send payment reminders
- [ ] **Multi-language Support** - Support multiple languages
- [ ] **Dark Mode** - Theme customization
- [ ] **Equipment Management** - Track gym equipment
- [ ] **Search Function** - Advanced search capabilities
- [ ] **Data Export** - Export to Excel/PDF
- [ ] **Admin Panel** - Enhanced administration tools

## Technical Details

### Technologies Used

- **Language:** Python 3.7+
- **GUI Framework:** Tkinter
- **Data Storage:** JSON
- **File Handling:** pathlib

### Object-Oriented Concepts

- **Inheritance:** Employee and Customer extend Person
- **Polymorphism:** `to_dict()` and `from_dict()` implementations
- **Encapsulation:** Private methods like `_update_salary()`
- **Class Variables:** Discount shared across all Customer instances

### Design Patterns

- **MVC-Style:** Separation of data models and GUI
- **Singleton-like:** Single application instance
- **Factory Pattern:** `from_dict()` for object creation
- **Repository Pattern:** Load/save methods for persistence

## Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -m 'Add improvement'`)
4. Push to the branch (`git push origin feature/improvement`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

---

**Project Type**: Desktop Application | Gym Management  
**Author**: [Your Name]  
**Created**: 2025  
**Status**: ✅ Fully Functional  
**Version**: 1.0.0

### Key Features Summary

| Feature | Status | Details |
|---------|--------|---------|
| Employee CRUD | ✅ | Add, View, Edit, Delete |
| Customer CRUD | ✅ | Add, View, Edit, Delete |
| Salary Management | ✅ | Auto-calculation with bonuses |
| Subscription Management | ✅ | 3 tiers with pricing |
| Discount System | ✅ | Gym-wide discount application |
| Data Persistence | ✅ | JSON file storage |
| Login Security | ✅ | Password authentication |
| GUI Interface | ✅ | Tkinter-based desktop app |

---

**Getting Help:**
- Check the Troubleshooting section
- Review code examples
- Create an issue on GitHub
- Contact the development team
