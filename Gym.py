import tkinter as tk
from tkinter import ttk, messagebox
import json
from pathlib import Path

# Data Models
class Person:
    def __init__(self, name, age, id):
        self.name = str(name)
        self.age = int(age)
        self.id = str(id)
    
    def to_dict(self):
        return {
            'name': self.name,
            'age': self.age,
            'id': self.id
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(data['name'], data['age'], data['id'])

class Employee(Person):
    POSITION_LIMITS = {
        "Public Coach": 20,
        "Private Coach": 5,
        "Boxing Coach": 5,
        "Manager": 2
    }
    
    SALARY_RATES = {
        "Public Coach": 600,
        "Private Coach": 700,
        "Boxing Coach": 700,
        "Manager": 1200
    }
    
    DATA_FILE = Path("data/employees.json")
    
    def __init__(self, name, age, id, position, shift):
        super().__init__(name, age, id)
        self.position = str(position)
        self.shift = str(shift)
        self.bonus = 0
        self._update_salary()
    
    def _update_salary(self):
        self.salary = self.SALARY_RATES.get(self.position, 0) + self.bonus
    
    def set_bonus(self, bonus):
        self.bonus = float(bonus)
        self._update_salary()
    
    def to_dict(self):
        data = super().to_dict()
        data.update({
            'position': self.position,
            'shift': self.shift,
            'bonus': self.bonus,
            'salary': self.salary
        })
        return data
    
    @classmethod
    def from_dict(cls, data):
        employee = cls(
            data['name'],
            data['age'],
            data['id'],
            data['position'],
            data['shift']
        )
        employee.set_bonus(data['bonus'])
        return employee
    
    @classmethod
    def load_all(cls):
        try:
            cls.DATA_FILE.parent.mkdir(exist_ok=True)
            with open(cls.DATA_FILE, 'r') as f:
                return [cls.from_dict(data) for data in json.load(f)]
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    @classmethod
    def save_all(cls, employees):
        data = [emp.to_dict() for emp in employees]
        cls.DATA_FILE.parent.mkdir(exist_ok=True)
        with open(cls.DATA_FILE, 'w') as f:
            json.dump(data, f, indent=2)

class Customer(Person):
    SUBSCRIPTION_RATES = {
        "Platinum": 100,
        "Gold": 60,
        "Silver": 30
    }
    
    DATA_FILE = Path("data/customers.json")
    
    discount = 0
    
    def __init__(self, name, age, id, subscription_type, paid_amount):
        super().__init__(name, age, id)
        self.subscription_type = subscription_type
        self.paid_amount = float(paid_amount)
        self.calculate_owed_amount()
    
    def calculate_owed_amount(self):
        base_cost = self.SUBSCRIPTION_RATES[self.subscription_type]
        discounted_cost = base_cost * (1 - self.__class__.discount / 100)
        self.owed_amount = discounted_cost - self.paid_amount
    
    @classmethod
    def set_discount(cls, discount):
        cls.discount = float(discount)
        for customer in cls.load_all():
            customer.calculate_owed_amount()
        cls.save_all(cls.load_all())
    
    def to_dict(self):
        data = super().to_dict()
        data.update({
            'subscription_type': self.subscription_type,
            'paid_amount': self.paid_amount,
            'discount': self.__class__.discount
        })
        return data
    
    @classmethod
    def from_dict(cls, data):
        cls.discount = data.get('discount', 0)
        customer = cls(
            data['name'],
            data['age'],
            data['id'],
            data['subscription_type'],
            data['paid_amount']
        )
        return customer
    
    @classmethod
    def load_all(cls):
        try:
            cls.DATA_FILE.parent.mkdir(exist_ok=True)
            with open(cls.DATA_FILE, 'r') as f:
                return [cls.from_dict(data) for data in json.load(f)]
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    
    @classmethod
    def save_all(cls, customers):
        data = [cust.to_dict() for cust in customers]
        cls.DATA_FILE.parent.mkdir(exist_ok=True)
        with open(cls.DATA_FILE, 'w') as f:
            json.dump(data, f, indent=2)

# GUI Application
class MEU_GYM(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("MEU GYM Management System")
        self.geometry("800x600")
        
        # Load data
        self.employees = Employee.load_all()
        self.customers = Customer.load_all()
        
        # Setup UI
        self._setup_ui()
        
        # Bind close event
        self.protocol("WM_DELETE_WINDOW", self.on_close)
    
    def _setup_ui(self):
        self.container = tk.Frame(self)
        self.container.pack(side='top', fill='both', expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)
        
        self.frames = {}
        
        for F in (StartPage, MainMenu, EmployeeMenu, CustomerMenu, 
                 ShowEmployees, EditEmployees, ShowCustomers, EditCustomers):
            frame = F(self.container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        
        self.show_frame(StartPage)
    
    def show_frame(self, cont):
        frame = self.frames[cont]
        if hasattr(frame, 'refresh'):
            frame.refresh()
        frame.tkraise()
    
    def save_data(self):
        Employee.save_all(self.employees)
        Customer.save_all(self.customers)
    
    def on_close(self):
        self.save_data()
        self.destroy()

# GUI Views
class StartPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        label = tk.Label(self, text="MEU GYM", font=("Verdana", 20))
        label.pack(pady=30, padx=10)
        
        tk.Label(self, text="Enter Password:").pack()
        self.password_entry = tk.Entry(self, show="*")
        self.password_entry.pack(pady=5)
        
        tk.Button(self, text="Login", command=self.check_password).pack(pady=10)
        
        self.status_label = tk.Label(self, text="", fg="red")
        self.status_label.pack()
    
    def check_password(self):
        if self.password_entry.get() == "admin123":
            self.controller.show_frame(MainMenu)
        else:
            self.status_label.config(text="Incorrect password", fg="red")
            self.password_entry.delete(0, tk.END)

class MainMenu(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        tk.Label(self, text="Main Menu", font=("Verdana", 16)).pack(pady=20)
        
        tk.Button(self, text="Employee Management", 
                command=lambda: controller.show_frame(EmployeeMenu)).pack(pady=10)
        
        tk.Button(self, text="Customer Management", 
                command=lambda: controller.show_frame(CustomerMenu)).pack(pady=10)
        
        tk.Button(self, text="Logout", 
                command=lambda: controller.show_frame(StartPage)).pack(pady=20)

class EmployeeMenu(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        tk.Label(self, text="Employee Menu", font=("Verdana", 16)).pack(pady=20)
        
        tk.Button(self, text="Show Employees", 
                command=lambda: controller.show_frame(ShowEmployees)).pack(pady=10)
        
        tk.Button(self, text="Edit Employees", 
                command=lambda: controller.show_frame(EditEmployees)).pack(pady=10)
        
        tk.Button(self, text="Back to Main Menu", 
                command=lambda: controller.show_frame(MainMenu)).pack(pady=20)

class ShowEmployees(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        tk.Label(self, text="Employee List", font=("Verdana", 16)).pack(pady=10)
        
        tree_frame = tk.Frame(self)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        scroll_y = tk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        scroll_x = tk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        
        self.tree = ttk.Treeview(tree_frame, 
                               columns=("ID", "Name", "Age", "Position", "Shift", "Salary", "Bonus"), 
                               yscrollcommand=scroll_y.set,
                               xscrollcommand=scroll_x.set)
        
        scroll_y.config(command=self.tree.yview)
        scroll_x.config(command=self.tree.xview)
        
        self.tree.heading("#0", text="Index")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Age", text="Age")
        self.tree.heading("Position", text="Position")
        self.tree.heading("Shift", text="Shift")
        self.tree.heading("Salary", text="Salary")
        self.tree.heading("Bonus", text="Bonus")
        
        self.tree.column("#0", width=50)
        self.tree.column("ID", width=100)
        self.tree.column("Name", width=150)
        self.tree.column("Age", width=50)
        self.tree.column("Position", width=120)
        self.tree.column("Shift", width=120)
        self.tree.column("Salary", width=80)
        self.tree.column("Bonus", width=80)
        
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        button_frame = tk.Frame(self)
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="Refresh", command=self.refresh).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Back", 
                 command=lambda: controller.show_frame(EmployeeMenu)).pack(side=tk.LEFT, padx=5)
        
        self.refresh()
    
    def refresh(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for i, emp in enumerate(self.controller.employees, 1):
            self.tree.insert("", tk.END, text=str(i), values=(
                emp.id, emp.name, emp.age, emp.position, 
                emp.shift, f"${emp.salary:.2f}", f"${emp.bonus:.2f}"
            ))

class EditEmployees(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        tk.Label(self, text="Employee Management", font=("Verdana", 16)).pack(pady=10)
        
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Add Employee Tab
        self.add_tab = tk.Frame(self.notebook)
        self.notebook.add(self.add_tab, text="Add Employee")
        self._setup_add_tab()
        
        # Remove Employee Tab
        self.remove_tab = tk.Frame(self.notebook)
        self.notebook.add(self.remove_tab, text="Remove Employee")
        self._setup_remove_tab()
        
        # Set Bonus Tab
        self.bonus_tab = tk.Frame(self.notebook)
        self.notebook.add(self.bonus_tab, text="Set Bonus")
        self._setup_bonus_tab()
        
        tk.Button(self, text="Back", 
                command=lambda: controller.show_frame(EmployeeMenu)).pack(pady=10)
    
    def _setup_add_tab(self):
        form_frame = tk.Frame(self.add_tab)
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="Name:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.name_entry = tk.Entry(form_frame)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Age:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
        self.age_entry = tk.Entry(form_frame)
        self.age_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="ID:").grid(row=2, column=0, padx=5, pady=5, sticky=tk.W)
        self.id_entry = tk.Entry(form_frame)
        self.id_entry.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Position:").grid(row=3, column=0, padx=5, pady=5, sticky=tk.W)
        self.position_var = tk.StringVar()
        self.position_dropdown = ttk.Combobox(
            form_frame,
            textvariable=self.position_var,
            values=list(Employee.POSITION_LIMITS.keys()),
            state="readonly"
        )
        self.position_dropdown.grid(row=3, column=1, padx=5, pady=5)
        self.position_dropdown.current(0)
        
        tk.Label(form_frame, text="Shift:").grid(row=4, column=0, padx=5, pady=5, sticky=tk.W)
        self.shift_var = tk.StringVar()
        self.shift_dropdown = ttk.Combobox(
            form_frame,
            textvariable=self.shift_var,
            values=["8 AM - 4 PM", "4 PM - 12 AM"],
            state="readonly"
        )
        self.shift_dropdown.grid(row=4, column=1, padx=5, pady=5)
        self.shift_dropdown.current(0)
        
        tk.Button(form_frame, text="Add Employee", 
                command=self._add_employee).grid(row=5, columnspan=2, pady=10)
    
    def _add_employee(self):
        try:
            name = self.name_entry.get()
            age = self.age_entry.get()
            id = self.id_entry.get()
            position = self.position_var.get()
            shift = self.shift_var.get()
            
            new_employee = Employee(name, age, id, position, shift)
            self.controller.employees.append(new_employee)
            messagebox.showinfo("Success", "Employee added successfully!")
            
            self.name_entry.delete(0, tk.END)
            self.age_entry.delete(0, tk.END)
            self.id_entry.delete(0, tk.END)
            
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def _setup_remove_tab(self):
        form_frame = tk.Frame(self.remove_tab)
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="Employee ID:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.remove_id_entry = tk.Entry(form_frame)
        self.remove_id_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Button(form_frame, text="Remove Employee", 
                command=self._remove_employee).grid(row=1, columnspan=2, pady=10)
    
    def _remove_employee(self):
        emp_id = self.remove_id_entry.get()
        if not emp_id:
            messagebox.showerror("Error", "Please enter an employee ID")
            return
        
        for i, emp in enumerate(self.controller.employees):
            if emp.id == emp_id:
                removed = self.controller.employees.pop(i)
                messagebox.showinfo("Success", f"Employee {removed.name} removed")
                self.remove_id_entry.delete(0, tk.END)
                return
        
        messagebox.showerror("Error", "Employee not found")
    
    def _setup_bonus_tab(self):
        form_frame = tk.Frame(self.bonus_tab)
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="Employee ID:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.bonus_id_entry = tk.Entry(form_frame)
        self.bonus_id_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Bonus Amount:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
        self.bonus_amount_entry = tk.Entry(form_frame)
        self.bonus_amount_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Button(form_frame, text="Set Bonus", 
                command=self._set_bonus).grid(row=2, columnspan=2, pady=10)
    
    def _set_bonus(self):
        emp_id = self.bonus_id_entry.get()
        bonus = self.bonus_amount_entry.get()
        
        if not emp_id or not bonus:
            messagebox.showerror("Error", "Please fill all fields")
            return
        
        try:
            bonus = float(bonus)
            for emp in self.controller.employees:
                if emp.id == emp_id:
                    emp.set_bonus(bonus)
                    messagebox.showinfo("Success", f"Bonus set for {emp.name}")
                    self.bonus_id_entry.delete(0, tk.END)
                    self.bonus_amount_entry.delete(0, tk.END)
                    return
            
            messagebox.showerror("Error", "Employee not found")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid bonus amount")

class CustomerMenu(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        tk.Label(self, text="Customer Menu", font=("Verdana", 16)).pack(pady=20)
        
        tk.Button(self, text="Show Customers", 
                command=lambda: controller.show_frame(ShowCustomers)).pack(pady=10)
        
        tk.Button(self, text="Edit Customers", 
                command=lambda: controller.show_frame(EditCustomers)).pack(pady=10)
        
        tk.Button(self, text="Back to Main Menu", 
                command=lambda: controller.show_frame(MainMenu)).pack(pady=20)

class ShowCustomers(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        tk.Label(self, text="Customer List", font=("Verdana", 16)).pack(pady=10)
        
        tree_frame = tk.Frame(self)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        scroll_y = tk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        scroll_x = tk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        
        self.tree = ttk.Treeview(tree_frame, 
                               columns=("ID", "Name", "Age", "Subscription", "Paid", "Owed"), 
                               yscrollcommand=scroll_y.set,
                               xscrollcommand=scroll_x.set)
        
        scroll_y.config(command=self.tree.yview)
        scroll_x.config(command=self.tree.xview)
        
        self.tree.heading("#0", text="Index")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Age", text="Age")
        self.tree.heading("Subscription", text="Subscription")
        self.tree.heading("Paid", text="Paid")
        self.tree.heading("Owed", text="Owed")
        
        self.tree.column("#0", width=50)
        self.tree.column("ID", width=100)
        self.tree.column("Name", width=150)
        self.tree.column("Age", width=50)
        self.tree.column("Subscription", width=120)
        self.tree.column("Paid", width=80)
        self.tree.column("Owed", width=80)
        
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        button_frame = tk.Frame(self)
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="Refresh", command=self.refresh).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Back", 
                 command=lambda: controller.show_frame(CustomerMenu)).pack(side=tk.LEFT, padx=5)
        
        self.refresh()
    
    def refresh(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for i, cust in enumerate(self.controller.customers, 1):
            owed_text = f"${abs(cust.owed_amount):.2f}"
            if cust.owed_amount > 0:
                owed_text += " (Owes)"
            elif cust.owed_amount < 0:
                owed_text += " (Credit)"
            else:
                owed_text = "Paid in full"
            
            self.tree.insert("", tk.END, text=str(i), values=(
                cust.id,
                cust.name,
                cust.age,
                cust.subscription_type,
                f"${cust.paid_amount:.2f}",
                owed_text
            ))

class EditCustomers(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        
        tk.Label(self, text="Customer Management", font=("Verdana", 16)).pack(pady=10)
        
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Add Customer Tab
        self.add_tab = tk.Frame(self.notebook)
        self.notebook.add(self.add_tab, text="Add Customer")
        self._setup_add_tab()
        
        # Remove Customer Tab
        self.remove_tab = tk.Frame(self.notebook)
        self.notebook.add(self.remove_tab, text="Remove Customer")
        self._setup_remove_tab()
        
        # Set Discount Tab
        self.discount_tab = tk.Frame(self.notebook)
        self.notebook.add(self.discount_tab, text="Set Discount")
        self._setup_discount_tab()
        
        tk.Button(self, text="Back", 
                command=lambda: controller.show_frame(CustomerMenu)).pack(pady=10)
    
    def _setup_add_tab(self):
        form_frame = tk.Frame(self.add_tab)
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="Name:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.cust_name_entry = tk.Entry(form_frame)
        self.cust_name_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Age:").grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
        self.cust_age_entry = tk.Entry(form_frame)
        self.cust_age_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="ID:").grid(row=2, column=0, padx=5, pady=5, sticky=tk.W)
        self.cust_id_entry = tk.Entry(form_frame)
        self.cust_id_entry.grid(row=2, column=1, padx=5, pady=5)
        
        tk.Label(form_frame, text="Subscription:").grid(row=3, column=0, padx=5, pady=5, sticky=tk.W)
        self.subscription_var = tk.StringVar()
        self.subscription_dropdown = ttk.Combobox(
            form_frame,
            textvariable=self.subscription_var,
            values=list(Customer.SUBSCRIPTION_RATES.keys()),
            state="readonly"
        )
        self.subscription_dropdown.grid(row=3, column=1, padx=5, pady=5)
        self.subscription_dropdown.current(0)
        
        tk.Label(form_frame, text="Paid Amount:").grid(row=4, column=0, padx=5, pady=5, sticky=tk.W)
        self.paid_amount_entry = tk.Entry(form_frame)
        self.paid_amount_entry.grid(row=4, column=1, padx=5, pady=5)
        
        tk.Button(form_frame, text="Add Customer", 
                command=self._add_customer).grid(row=5, columnspan=2, pady=10)
    
    def _add_customer(self):
        try:
            name = self.cust_name_entry.get()
            age = self.cust_age_entry.get()
            id = self.cust_id_entry.get()
            subscription = self.subscription_var.get()
            paid = self.paid_amount_entry.get()
            
            new_customer = Customer(name, age, id, subscription, paid)
            self.controller.customers.append(new_customer)
            messagebox.showinfo("Success", "Customer added successfully!")
            
            self.cust_name_entry.delete(0, tk.END)
            self.cust_age_entry.delete(0, tk.END)
            self.cust_id_entry.delete(0, tk.END)
            self.paid_amount_entry.delete(0, tk.END)
            
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def _setup_remove_tab(self):
        form_frame = tk.Frame(self.remove_tab)
        form_frame.pack(pady=10)
        
        tk.Label(form_frame, text="Customer ID:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.remove_cust_id_entry = tk.Entry(form_frame)
        self.remove_cust_id_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Button(form_frame, text="Remove Customer", 
                command=self._remove_customer).grid(row=1, columnspan=2, pady=10)
    
    def _remove_customer(self):
        cust_id = self.remove_cust_id_entry.get()
        if not cust_id:
            messagebox.showerror("Error", "Please enter a customer ID")
            return
        
        for i, cust in enumerate(self.controller.customers):
            if cust.id == cust_id:
                removed = self.controller.customers.pop(i)
                messagebox.showinfo("Success", f"Customer {removed.name} removed")
                self.remove_cust_id_entry.delete(0, tk.END)
                return
        
        messagebox.showerror("Error", "Customer not found")
    
    def _setup_discount_tab(self):
        form_frame = tk.Frame(self.discount_tab)
        form_frame.pack(pady=10)
        
        self.current_discount_label = tk.Label(form_frame, 
                                             text=f"Current Discount: {Customer.discount}%")
        self.current_discount_label.grid(row=0, columnspan=2, pady=5)
        
        tk.Label(form_frame, text="New Discount (%):").grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
        self.new_discount_entry = tk.Entry(form_frame)
        self.new_discount_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Button(form_frame, text="Set Discount", 
                command=self._set_discount).grid(row=2, columnspan=2, pady=10)
    
    def _set_discount(self):
        try:
            discount = float(self.new_discount_entry.get())
            if 0 <= discount <= 100:
                Customer.set_discount(discount)
                self.current_discount_label.config(
                    text=f"Current Discount: {Customer.discount}%")
                messagebox.showinfo("Success", "Discount updated for all customers")
                self.new_discount_entry.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "Discount must be between 0 and 100")
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")

# Run the application
if __name__ == "__main__":
    app = MEU_GYM()
    try:
        app.mainloop()
    except KeyboardInterrupt:
        app.save_data()