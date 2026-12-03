# NexCorp HR Portal

Employee registration and management with Cypress automated testing.

[Introduction](#introduction) · [Features](#features) · [Installation](#installation) · [Testing](#testing) · [Reports](#reports)

## Introduction

NexCorp HR Portal is a web-based application developed for an academic Software Testing project. HR staff can register employees through a five-step form, manage employee records, and view workforce statistics.

The interface uses HTML, CSS, and JavaScript. Express on Node.js provides the REST API, and SQLite stores employee records. Cypress automates browser tests, while Mochawesome generates HTML reports with result charts.

The current version includes intentionally seeded Role and Profile validation defects for testing and defect analysis. Use fictional data in this local demonstration application.

## Features

| Functional area | Capabilities |
| --- | --- |
| HR staff login | Login, demo access, browser-stored login state, and logout |
| HR staff signup | Required information, email format, password confirmation, and duplicate-email checks |
| Personal information | Employee names, contact details, date of birth, gender, nationality, and identification |
| Employee credentials | Username, password, confirmation, security question/answer, and recorded 2FA preference |
| Address details | Street address, city, state, postal code, and country |
| Role and Profile | Occupation, company, experience, salary, currency, technical skill, biography, and terms |
| Review and submission | Summary, return-to-edit navigation, API submission, and status feedback |
| Employee directory | Search, department filtering, dossiers, refresh, CSV export, and confirmed deletion |
| HR dashboard | Employee and department totals, average experience, recorded 2FA preference adoption, and recent registrations |

**Onboarding flow:** Personal Information → Credentials → Address → Role and Profile → Review and Submit.

## Installation

Install Node.js and npm, clone this repository, and open its root directory in a terminal. Install the locked dependencies:

```sh
npm ci
```

Start the application from the repository root:

```sh
node server.js
```

Open [http://localhost:3000](http://localhost:3000). Port `3000` must be available. The server creates `users.db` in the working directory if needed and initializes the employee table.

Use **Auto-fill HR Admin Credentials** on the login page, or create a staff account through **Sign up**. The dashboard's **Load Sample Employees** button adds demonstration records; repeated requests can create duplicates.

Keep the server running while using the portal or running Cypress.

## Data Storage

- HR staff accounts are stored in the current browser's `localStorage`.
- Login identity is stored in `sessionStorage` and `localStorage`.
- Employee onboarding records are stored in SQLite through the Express API.

Staff accounts and employee records are separate. Clearing browser storage affects staff accounts and login state independently of the employee database.

## Testing

In a second terminal, open Cypress:

```sh
npm run cypress:open
```

Choose **E2E Testing**, select a browser, and open the required spec. Chrome and Cypress's bundled Electron browser can be used for E2E execution.

Run the full collection of specs:

```sh
npm test -- --config baseUrl=http://localhost:3000
```

The collection contains older, diagnostic, and defect-detection specs. Its results must be assessed separately from the focused module run.



## Reports

After the focused run, open:

```text
cypress/reports/role-profile/role-profile.html
```

The same folder contains the raw `role-profile.json` results. Failed assertions produce a nonzero exit code even when report generation succeeds.

To regenerate the standalone graph from the JSON, install Python and Matplotlib, then run:

```sh
python -m pip install matplotlib
python cypress/profile_results_graph.py
```

The output is `cypress/reports/role-profile/role-profile-results.png`. Regenerate it after each run to keep the graph consistent with the results.

### Cypress Cloud

Set `CYPRESS_RECORD_KEY` in your shell or CI environment to a valid key for the project configured in `cypress.config.js`, then run:

```sh
npm run test:profile:report -- --record
```

Local runs do not automatically update Cypress Cloud. Keep Record Keys private and out of source control.

## Project Structure

```text
├── home.html                 # Dashboard
├── login.html                # HR staff login
├── signup.html               # HR staff signup
├── index.html                # Five-step onboarding form
├── directory.html            # Employee directory and export
├── router.js                 # Login-state checks and step navigation
├── script.js                 # Review, validation, and submission
├── server.js                 # Express API and SQLite initialization
├── modern.css                # Shared interface styles
├── cypress.config.js         # Test and reporter configuration
└── cypress/
    ├── e2e/                  # Automated test specs
    ├── reports/              # Generated HTML and JSON reports
    ├── screenshots/          # Failure evidence
    ├── support/              # Cypress support files
    └── profile_results_graph.py
```

Start the portal with the root `server.js`. `app.js` and `cypress/e2e/server.js` contain earlier implementations and are not the current application entry point.

m/evershopcommerce/evershop). NexCorp HR Portal is a separate academic project.
