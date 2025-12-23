# NGO Management App

A web application to manage an NGO. It uses Python for the backend, flat files to store the data, and the Flask framework.

## Core Functional Requirements

The system must support specific functionalities for different user types (managers, donors, and volunteers).

### 1. User and Access Management
- **User Registration and Authentication:** The system must allow different users (managers, donors, volunteers) to register and log in securely with unique credentials.
- **Role-Based Access Control:** The application should restrict access to certain functions based on user roles (e.g., only managers can access detailed financial reports or update project statuses).
- **Profile Management:** Users should be able to view and update their personal information and preferences (e.g., donation frequency for donors).

### 2. Fundraising and Donor Management
- **Online Donation Portal:** The web application must provide a secure and user-friendly interface for one-time or recurring donations.
- **Payment Gateway Integration:** The system needs to integrate with popular, secure payment gateways (e.g., PayPal, Stripe) to process transactions smoothly.
- **Donation Tracking and History:** The system should automatically record all donations, issue receipts (potentially as PDFs), and allow donors to view their donation history.
- **Donor Communication:** The application should enable the sending of automated confirmation emails and allow managers to send targeted communications to donors.

### 3. Volunteer and Member Management
- **Volunteer Registration:** Potential volunteers should be able to register their interest and skills through online forms.
- **Availability and Scheduling:** The system should allow volunteers to update their availability and allow managers to schedule shifts or task assignments.
- **Communication Tools:** Integrated messaging or email tools to communicate updates, event details, and other relevant information to volunteers.

### 4. Project and Case Management
- **Project Planning and Tracking:** Managers should be able to create, plan, and monitor the progress of various projects and initiatives, including defined goals and milestones.
- **Resource Allocation:** The system should track the allocation and utilization of resources (funds, volunteers, items) for specific projects.
- **Beneficiary Management:** The application can store and manage data on beneficiaries (e.g., students receiving aid), including their performance or needs, to track the NGO's impact.

### 5. Financial Management and Reporting
- **Expense Tracking:** The system must maintain a detailed record of all expenditures in the current year.
- **Fund Estimates and Budgeting:** Managers should be able to get estimates of funds needed for future operations and manage budgets.
- **Automated Reporting:** The system should generate audit-ready financial statements, impact reports, and compliance documents for stakeholders and regulatory bodies.
- **Transparency Dashboard:** A public-facing section of the website that showcases financial reports and project updates to build trust with the audience.

### 6. Content and Event Management
- **Content Management System (CMS):** A user-friendly CMS (like WordPress) to manage and update website content, news, and impact stories without technical expertise.
- **Event Management:** Tools to showcase upcoming events, manage registrations, and track participation.
- **SEO and Accessibility:** The website content and structure must be optimized for search engines and comply with accessibility standards (WCAG, ADA) to reach a broader audience.

## Deployment Guide

### Data Storage

**Note:** This application uses a file-based data storage system for simplicity. This approach is not recommended for production environments due to potential performance and security issues. For a more robust and scalable application, consider using a database like PostgreSQL or MySQL.

### Sample Data

To populate the application with sample data, run the following command from the root of the project:

```bash
python seed.py
```

This will create sample users, projects, volunteers, and donations.

### Production Deployment (Linux/macOS)

To deploy this application in a production environment (Linux/macOS), follow these steps:

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/shrikarak/ngo-management-app.git
    cd ngo-management-app
    ```

2.  **Create a virtual environment:**

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    pip install gunicorn
    ```

4.  **Run the application with Gunicorn:**

    ```bash
    gunicorn --bind 0.0.0.0:8000 run:app
    ```

    This will start a production-ready web server on port 8000. You can access the application at `http://<your-server-ip>:8000`.

### Production Deployment (Windows)

To deploy this application in a production environment (Windows), follow these steps:

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/shrikarak/ngo-management-app.git
    cd ngo-management-app
    ```

2.  **Create a virtual environment:**

    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    pip install waitress
    ```

4.  **Run the application with Waitress:**

    ```bash
    waitress-serve --listen=0.0.0.0:8000 run:app
    ```

    This will start a production-ready web server on port 8000. You can access the application at `http://<your-server-ip>:8000`.
