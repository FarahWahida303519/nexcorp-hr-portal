# NexCorp HR Requirements Traceability Matrix

Employee Registration and Management Portal

The matrix links each requirement or test basis to its test case, expected behaviour, recorded result and defect reference. It covers 47 unique test case design IDs across six modules. Results reflect the supplied test case document; they are not new test executions.

## Traceability conventions

Existing requirement and test case IDs are preserved. REQ-M1-01 to REQ-M1-15 are assigned here because the Personal Information and Directory cases have a test basis but no explicit requirement ID. Positive and negative scenarios sharing a test case ID remain together, with their results listed separately.

Pass means the source records a matching result. Not executed means the scenario has no recorded execution. A failed test setup does not establish a product validation defect. A dash in the defect column means no defect ID was supplied, including some failed scenarios.

## Design coverage summary

| Module | Requirement mappings | Unique test case IDs |
| --- | --- | --- |
| Personal Information and Employee Directory | 15 | 15 |
| Employment and Professional Profile | 5 | 5 |
| Login Authentication and Security | 6 | 6 |
| Corporate Credentials and Security | 9 | 9 |
| Address Details | 4 | 4 |
| Staff Sign Up | 8 | 8 |
| Total | 47 | 47 |

All 47 mapped requirement/test-basis entries have a designed test case (100% mapping coverage). This is not 100% execution or pass coverage, and does not claim coverage of every requirement in the wider test plan.

## Personal Information and Employee Directory

Source PDF physical pages 41-45. Test case design identifiers are used for traceability.

| Requirement ID | Requirement or test basis | Test Case ID | Scenario and expected result | Recorded result | Defect ID |
| --- | --- | --- | --- | --- | --- |
| REQ-M1-01 | First name accepts valid text and rejects empty, numeric and whitespace values. | TC-M1-001 | Valid name included in request; invalid names blocked. | Valid: Pass; invalid: Pass. | - |
| REQ-M1-02 | Last name accepts valid text and rejects empty, numeric and whitespace values. | TC-M1-002 | Valid name included in request; invalid names blocked. | Valid: Pass; invalid: Pass. | - |
| REQ-M1-03 | Email accepts valid format and rejects empty or malformed input. | TC-M1-003 | Valid email included in request; invalid email blocked. | Valid: Pass; invalid: Pass. | - |
| REQ-M1-04 | Personal fields remain available and retain entered values after Next and Back. | TC-M1-004 | Display fields and preserve original values during navigation. | Display/retention: Pass; additional data-loss scenario: Not executed. | - |
| REQ-M1-05 | Only one gender can be selected. | TC-M1-005 | Selecting Female clears Male; simultaneous selections prevented. | Selection change: Pass; simultaneous-selection scenario: Not executed. | - |
| REQ-M1-06 | Nationality options retain the selected value. | TC-M1-006 | US, CA and UK accepted; unsupported ZZ rejected if validation is required. | Supported options: Pass; unsupported value: Not executed; rule unconfirmed. | - |
| REQ-M1-07 | Middle name accepts valid text and rejects numeric input. | TC-M1-007 | Louise accepted; 213123 blocked with validation message. | Valid: Not executed; numeric rejection: Conditional failure, submission verification needed. | DEF-M1-001 |
| REQ-M1-08 | Directory displays employee records, counts and loading feedback. | TC-M1-008 | Records and empty state display correctly; network failure shows error. | Normal/empty responses: Pass; network failure: Pass. | - |
| REQ-M1-09 | Directory supports search and reset. | TC-M1-009 | Name, ID, job and email find Sarah; clear restores all; no match shows zero. | Matching/reset: Pass; no match: Pass. | - |
| REQ-M1-10 | Department and combined filters return matching employees. | TC-M1-010 | HR returns Adam; reset returns all; Sarah + HR returns zero. | Matching/reset: Pass; no-match combination: Pass. | - |
| REQ-M1-11 | Employee dossier opens correct details and closes. | TC-M1-011 | Sarah dossier opens/closes; unknown ID must not show unrelated details. | Known ID: Pass; unknown ID: Not executed. | - |
| REQ-M1-12 | Refresh loads updated records and handles errors. | TC-M1-012 | Updated response shows Adam only; failed refresh shows loading error. | Updated response: Pass; failed refresh: Not executed. | - |
| REQ-M1-13 | Offboarding respects confirmation and cancellation. | TC-M1-013 | Confirm sends DELETE and updates list; Cancel sends no DELETE. | Confirm: Pass; Cancel: Pass. | - |
| REQ-M1-14 | CSV export includes records and handles an empty directory. | TC-M1-014 | Correct filename, headers and records; empty list shows alert. | Records: Pass; empty list: Pass. | - |
| REQ-M1-15 | Directory links to registration and requires authentication. | TC-M1-015 | Register opens Step 1; unauthenticated directory access redirects to login. | Registration navigation: Pass; access control: Not executed. | - |

## Employment and Professional Profile

Source PDF physical pages 46-50. Test case design identifiers are used for traceability.

| Requirement ID | Requirement or test basis | Test Case ID | Scenario and expected result | Recorded result | Defect ID |
| --- | --- | --- | --- | --- | --- |
| REQ-M4-01 | Occupation title appears accurately in Review; proposed rule rejects symbols-only input. | TC-M4-001 | Software Engineer displayed; 123@!# rejected with validation. | Valid: Pass; invalid: Fail. No defect ID supplied. | - |
| REQ-M4-02 | Company name persists between Profile and Review; proposed rule rejects symbols-only input. | TC-M4-002 | Finance retained; 123@!# rejected with validation. | Valid: Pass; invalid: Fail. No defect ID supplied. | - |
| REQ-M4-03 | Experience accepts values in range 0 to 60 and rejects out-of-range input. | TC-M4-003 | 5 accepted; -5 rejected and submission blocked. | Valid: Pass; invalid: Fail as recorded; actual result addresses nonnumeric input instead. | - |
| REQ-M4-04 | Salary accepts numeric input and prevents nonnumeric input. | TC-M4-004 | 5000 permits successful submission; Five Thousand rejected. | Valid: source status is "Valid"; actual reports success. Invalid: Fail as recorded, but actual reports input prevention. | - |
| REQ-M4-05 | Bio persists between Profile and Review; proposed rule rejects symbols-only input. | TC-M4-005 | Bio retained; invalid bio produces validation and blocks registration. | Valid: Pass; invalid: Fail as recorded. Input is Empty but scenario/actual describe symbols-only text. | - |

## Login Authentication and Security

Source PDF physical pages 51-56. Test case design identifiers are used for traceability.

| Requirement ID | Requirement or test basis | Test Case ID | Scenario and expected result | Recorded result | Defect ID |
| --- | --- | --- | --- | --- | --- |
| REQ-LOGIN-01 | Login requires email and password. | TC-LOGIN-001 | Valid credentials open home; empty fields show validation and create no session. | Valid: Not executed; empty fields: Pass. | - |
| REQ-LOGIN-02 | Registered credentials authenticate; incorrect or unregistered credentials are rejected. | TC-LOGIN-002 | Correct credentials accepted; incorrect credentials show error. | Valid: Not executed in this row; invalid: Pass. Valid login also referenced in TC-LOGIN-005. | - |
| REQ-LOGIN-03 | Login processes normal input and does not authenticate SQL-like input. | TC-LOGIN-003 | Normal credentials accepted; SQL-like strings denied. | Normal input: Not executed; SQL-like input: Pass. | - |
| REQ-LOGIN-04 | Login password is masked. | TC-LOGIN-004 | Password input type hides characters and prevents plaintext display. | Masking: Pass; separate plaintext-condition row: Not executed. | - |
| REQ-LOGIN-05 | Valid login creates a session; authenticated identity is not persisted in localStorage. | TC-LOGIN-005 | Login establishes session; identity key expected to be null. | Login: Pass (source states implied evidence); localStorage security check: Fail. | DEF-001 |
| REQ-LOGIN-06 | Home page requires an authenticated user. | TC-LOGIN-006 | Logged-in user sees home; logged-out direct access redirects to login. | Authenticated access: Not executed; unauthenticated access: Pass. | - |

## Corporate Credentials and Security

Source PDF physical pages 57-64. Test case design identifiers are used for traceability.

| Requirement ID | Requirement or test basis | Test Case ID | Scenario and expected result | Recorded result | Defect ID |
| --- | --- | --- | --- | --- | --- |
| REQ-SEC-01 | Corporate username accepts valid input and rejects blank input. | TC-SEC-001 | alex.tan accepted; blank username blocks progress. | Valid: Pass; blank: Not executed. | - |
| REQ-SEC-02 | System password is masked. | TC-SEC-002 | Password type hides characters; plaintext must not appear. | Masking: Pass; separate plaintext-condition row: Not executed. | - |
| REQ-SEC-03 | Matching passwords permit progress; mismatches are rejected. | TC-SEC-003 | Matching values accepted; mismatch shows error and blocks progress. | Matching: Not executed; mismatch: test failed before Step 2. Validation unverified. | DEF-002 |
| REQ-SEC-04 | Strong passwords are accepted and weak passwords rejected. | TC-SEC-004 | Pass@1234 accepted; 123 rejected with strength error. | Strong: Not executed; weak: test failed before Step 2. Validation unverified. | DEF-003 |
| REQ-SEC-05 | Security question can be selected and missing selection is rejected. | TC-SEC-005 | Selected option displayed; no selection blocks progress. | Selection: Pass; missing: Not executed. | - |
| REQ-SEC-06 | Security answer is accepted and blank answer rejected. | TC-SEC-006 | Blue retained; empty answer blocks progress. | Valid: Pass; blank: Not executed. | - |
| REQ-SEC-07 | 2FA toggle changes state correctly. | TC-SEC-007 | Enable then disable; each click changes state without sticking. | Enable/disable: Pass; separate stuck-state scenario: Not executed. | - |
| REQ-SEC-08 | Text input accepts normal text and handles script input safely. | TC-SEC-008 | Normal text retained; script escaped or rejected without execution. | Normal text: Not executed; script input: Pass as recorded. | - |
| REQ-SEC-09 | Text input accepts normal text and treats SQL-like input as plain text. | TC-SEC-009 | Normal text retained; SQL-like string causes no error or data impact. | Normal text: Not executed; SQL-like input: Pass as recorded. | - |

## Address Details

Source PDF physical pages 65-70. Test case design identifiers are used for traceability.

| Requirement ID | Requirement or test basis | Test Case ID | Scenario and expected result | Recorded result | Defect ID |
| --- | --- | --- | --- | --- | --- |
| REQ-ADDRS-01 | Street Line 1 is optional and retained in registration requests; reject <, > and ! under the requested validation rule. | TC-ADDRS-001 | Valid street1 preserved in both mocked requests; invalid symbols block requests. | Valid: Pass; invalid: Pass. Mocked requests only. | - |
| REQ-ADDRS-02 | Street Line 2 is optional and retained in registration requests; reject <, > and ! under the requested validation rule. | TC-ADDRS-002 | Valid street2 preserved in both mocked requests; invalid symbols block requests. | Valid: Pass; invalid: Pass. Mocked requests only. | - |
| REQ-ADDRS-03 | City is optional and retained in registration requests; reject <, > and ! under the requested validation rule. | TC-ADDRS-003 | Valid city preserved in both mocked requests; invalid symbols block requests. | Valid: Pass; invalid: Pass. Mocked requests only. | - |
| REQ-ADDRS-04 | State or Province is optional and retained in registration requests; reject <, > and ! under the requested validation rule. | TC-ADDRS-004 | Valid state preserved in both mocked requests; invalid symbols block requests. | Valid: Pass; invalid: Pass. Mocked requests only. | - |

## Staff Sign Up

Source PDF physical pages 71-74. Test case design identifiers are used for traceability.

| Requirement ID | Requirement or test basis | Test Case ID | Scenario and expected result | Recorded result | Defect ID |
| --- | --- | --- | --- | --- | --- |
| REQ-SU-01 | Full name must not be empty. | TC-SU-001 | Valid name creates account and redirects; empty name rejected without storage. | Valid: Pass; invalid: Pass. Execution aliases TC-SU-001 and TC-SU-002. | - |
| REQ-SU-02 | Corporate email must have a valid format. | TC-SU-002 | Valid email creates account; malformed email rejected without storage. | Valid: Pass; invalid: Pass. Execution aliases TC-SU-001 and TC-SU-003. | - |
| REQ-SU-03 | Password must contain at least 6 characters. | TC-SU-003 | abc123 accepted; abc12 rejected without creating an account. | Valid: Pass; invalid: Pass. Execution aliases TC-SU-006 and TC-SU-004. | - |
| REQ-SU-04 | Confirmation password must match password. | TC-SU-004 | Matching values accepted; mismatched confirmation rejected. | Valid: Pass; invalid: Pass. Execution aliases TC-SU-001 and TC-SU-005. | - |
| REQ-SU-05 | Registered email must be unique. | TC-SU-005 | Duplicate email shows error; stored account count remains one. | Pass; execution alias M3-SIGN-007. | - |
| REQ-SU-06 | Password and confirmation inputs are masked. | TC-SU-006 | Both inputs have type password. | Pass; execution alias M3-SIGN-008. | - |
| REQ-SU-07 | Plaintext passwords must not persist in browser storage. | TC-SU-007 | Submitted password absent from users localStorage. | Fail; password readable in storage. Execution alias M3-SIGN-009. | DEF-SU-001 |
| REQ-SU-08 | Submitted script text must not execute immediately. | TC-SU-008 | No alert and visible feedback after signup payload. | Pass; execution alias M3-SIGN-010. Does not establish downstream XSS safety. | - |

## Items requiring reconciliation

TC-M1-007 records a conditional failure for numeric middle names. Confirm submission acceptance before treating DEF-M1-001 as a confirmed validation defect.

TC-M4-001, TC-M4-002 and TC-M4-005 include proposed validation rules. Their applicability should be agreed before evaluating compliance. The invalid M4 bio input is listed as Empty while the scenario and actual result refer to symbols-only text.

TC-M4-003 has an out-of-range numeric test but a nonnumeric-input requirement and actual result. TC-M4-004 records Valid as a status for its positive case and Fail for a negative case whose actual result says nonnumeric input was prevented. Preserve these entries for review rather than silently changing their outcomes.

DEF-002 and DEF-003 identify test failures reaching Step 2. Password mismatch and strength validation remain unverified.

Staff signup execution aliases differ from the design IDs in several Actual Result cells. The RTM keeps the design ID as the primary identifier and includes the reported execution alias in the result.

Mocked directory and address tests verify simulated responses or request payloads. They do not establish real database persistence. Dashboard statistics and network failure during registration have no dedicated design IDs in this supplied case set and need separate coverage review.

## References

ASSIGNMENT 2 SOFTWARE TESTING.docx.pdf, Test Case Design Items, physical PDF pages 41-74. Requirement and test case mappings and recorded results.

STTPK3023 TEST CASE DESIGN (4).docx, Requirement Traceability and Test Coverage Summary. RTM column structure and coverage concept.
