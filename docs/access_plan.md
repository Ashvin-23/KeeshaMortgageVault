# Keesha Mortgage Vault – Access Control Plan

## 1. Public Users (Without Login)

Public users can:
- View the homepage.
- Explore mortgage options.
- Use the mortgage affordability calculator.
- Submit enquiries.
- Request a consultation.

They cannot:
- Access customer dashboards.
- View private customer documents.
- Access other customers' information.

## 2. Registered Customers

Registered customers can:
- Log in and log out securely.
- View their personal dashboard.
- Update their permitted profile information.
- View their own mortgage details.
- Upload and view their own financial documents.
- Manage their consultation requests.

Customers cannot:
- View another customer's documents.
- Access another customer's personal information.
- Access admin-only features.

## 3. Staff Users

Staff users can:
- Access permitted dashboard features.
- Manage assigned customer enquiries.
- View customer information required for their role.
- Manage consultation requests.

Staff access will be controlled through Django groups and permissions.

## 4. Admin Users

Admin users can:
- Manage customers and staff.
- Manage mortgage options.
- Manage enquiries and consultations.
- Manage document records.
- Access Django Admin.
- Manage application data and permissions.

Admin access will require appropriate staff or superuser permissions.

## 5. Security Rules

- Use Django authentication for protected pages.
- Use `is_authenticated` to check customer login status.
- Use Django groups and permissions for role-based access.
- Customers must only access their own records and documents.
- Validate uploaded documents.
- Keep SECRET_KEY and other sensitive settings in environment variables.
- Never commit `.env` to GitHub.

## 6. Implementation Status

This document describes the planned access-control structure.

Authentication, role-based permissions and document ownership restrictions must be implemented and tested in the relevant development stages.