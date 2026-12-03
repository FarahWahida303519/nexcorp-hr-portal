from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path

# Each record preserves the document's design ID; execution aliases are notes.
groups = [
('Personal Information and Employee Directory', 'M1', '41-45', [
('First name accepts valid text and rejects empty, numeric and whitespace values.','Valid name included in request; invalid names blocked.','Valid: Pass; invalid: Pass.','-'),
('Last name accepts valid text and rejects empty, numeric and whitespace values.','Valid name included in request; invalid names blocked.','Valid: Pass; invalid: Pass.','-'),
('Email accepts valid format and rejects empty or malformed input.','Valid email included in request; invalid email blocked.','Valid: Pass; invalid: Pass.','-'),
('Personal fields remain available and retain entered values after Next and Back.','Display fields and preserve original values during navigation.','Display/retention: Pass; additional data-loss scenario: Not executed.','-'),
('Only one gender can be selected.','Selecting Female clears Male; simultaneous selections prevented.','Selection change: Pass; simultaneous-selection scenario: Not executed.','-'),
('Nationality options retain the selected value.','US, CA and UK accepted; unsupported ZZ rejected if validation is required.','Supported options: Pass; unsupported value: Not executed; rule unconfirmed.','-'),
('Middle name accepts valid text and rejects numeric input.','Louise accepted; 213123 blocked with validation message.','Valid: Not executed; numeric rejection: Conditional failure, submission verification needed.','DEF-M1-001'),
('Directory displays employee records, counts and loading feedback.','Records and empty state display correctly; network failure shows error.','Normal/empty responses: Pass; network failure: Pass.','-'),
('Directory supports search and reset.','Name, ID, job and email find Sarah; clear restores all; no match shows zero.','Matching/reset: Pass; no match: Pass.','-'),
('Department and combined filters return matching employees.','HR returns Adam; reset returns all; Sarah + HR returns zero.','Matching/reset: Pass; no-match combination: Pass.','-'),
('Employee dossier opens correct details and closes.','Sarah dossier opens/closes; unknown ID must not show unrelated details.','Known ID: Pass; unknown ID: Not executed.','-'),
('Refresh loads updated records and handles errors.','Updated response shows Adam only; failed refresh shows loading error.','Updated response: Pass; failed refresh: Not executed.','-'),
('Offboarding respects confirmation and cancellation.','Confirm sends DELETE and updates list; Cancel sends no DELETE.','Confirm: Pass; Cancel: Pass.','-'),
('CSV export includes records and handles an empty directory.','Correct filename, headers and records; empty list shows alert.','Records: Pass; empty list: Pass.','-'),
('Directory links to registration and requires authentication.','Register opens Step 1; unauthenticated directory access redirects to login.','Registration navigation: Pass; access control: Not executed.','-')]),
('Employment and Professional Profile','M4','46-50',[
('Occupation title appears accurately in Review; proposed rule rejects symbols-only input.','Software Engineer displayed; 123@!# rejected with validation.','Valid: Pass; invalid: Fail. No defect ID supplied.','-'),
('Company name persists between Profile and Review; proposed rule rejects symbols-only input.','Finance retained; 123@!# rejected with validation.','Valid: Pass; invalid: Fail. No defect ID supplied.','-'),
('Experience accepts values in range 0 to 60 and rejects out-of-range input.','5 accepted; -5 rejected and submission blocked.','Valid: Pass; invalid: Fail as recorded; actual result addresses nonnumeric input instead.','-'),
('Salary accepts numeric input and prevents nonnumeric input.','5000 permits successful submission; Five Thousand rejected.','Valid: source status is "Valid"; actual reports success. Invalid: Fail as recorded, but actual reports input prevention.','-'),
('Bio persists between Profile and Review; proposed rule rejects symbols-only input.','Bio retained; invalid bio produces validation and blocks registration.','Valid: Pass; invalid: Fail as recorded. Input is Empty but scenario/actual describe symbols-only text.','-')]),
('Login Authentication and Security','LOGIN','51-56',[
('Login requires email and password.','Valid credentials open home; empty fields show validation and create no session.','Valid: Not executed; empty fields: Pass.','-'),
('Registered credentials authenticate; incorrect or unregistered credentials are rejected.','Correct credentials accepted; incorrect credentials show error.','Valid: Not executed in this row; invalid: Pass. Valid login also referenced in TC-LOGIN-005.','-'),
('Login processes normal input and does not authenticate SQL-like input.','Normal credentials accepted; SQL-like strings denied.','Normal input: Not executed; SQL-like input: Pass.','-'),
('Login password is masked.','Password input type hides characters and prevents plaintext display.','Masking: Pass; separate plaintext-condition row: Not executed.','-'),
('Valid login creates a session; authenticated identity is not persisted in localStorage.','Login establishes session; identity key expected to be null.','Login: Pass (source states implied evidence); localStorage security check: Fail.','DEF-001'),
('Home page requires an authenticated user.','Logged-in user sees home; logged-out direct access redirects to login.','Authenticated access: Not executed; unauthenticated access: Pass.','-')]),
('Corporate Credentials and Security','SEC','57-64',[
('Corporate username accepts valid input and rejects blank input.','alex.tan accepted; blank username blocks progress.','Valid: Pass; blank: Not executed.','-'),
('System password is masked.','Password type hides characters; plaintext must not appear.','Masking: Pass; separate plaintext-condition row: Not executed.','-'),
('Matching passwords permit progress; mismatches are rejected.','Matching values accepted; mismatch shows error and blocks progress.','Matching: Not executed; mismatch: test failed before Step 2. Validation unverified.','DEF-002'),
('Strong passwords are accepted and weak passwords rejected.','Pass@1234 accepted; 123 rejected with strength error.','Strong: Not executed; weak: test failed before Step 2. Validation unverified.','DEF-003'),
('Security question can be selected and missing selection is rejected.','Selected option displayed; no selection blocks progress.','Selection: Pass; missing: Not executed.','-'),
('Security answer is accepted and blank answer rejected.','Blue retained; empty answer blocks progress.','Valid: Pass; blank: Not executed.','-'),
('2FA toggle changes state correctly.','Enable then disable; each click changes state without sticking.','Enable/disable: Pass; separate stuck-state scenario: Not executed.','-'),
('Text input accepts normal text and handles script input safely.','Normal text retained; script escaped or rejected without execution.','Normal text: Not executed; script input: Pass as recorded.','-'),
('Text input accepts normal text and treats SQL-like input as plain text.','Normal text retained; SQL-like string causes no error or data impact.','Normal text: Not executed; SQL-like input: Pass as recorded.','-')]),
('Address Details','ADDRS','65-70',[
(f'{label} is optional and retained in registration requests; reject <, > and ! under the requested validation rule.',f'Valid {field} preserved in both mocked requests; invalid symbols block requests.','Valid: Pass; invalid: Pass. Mocked requests only.','-') for label,field in [('Street Line 1','street1'),('Street Line 2','street2'),('City','city'),('State or Province','state')]]),
('Staff Sign Up','SU','71-74',[
('Full name must not be empty.','Valid name creates account and redirects; empty name rejected without storage.','Valid: Pass; invalid: Pass. Execution aliases TC-SU-001 and TC-SU-002.','-'),
('Corporate email must have a valid format.','Valid email creates account; malformed email rejected without storage.','Valid: Pass; invalid: Pass. Execution aliases TC-SU-001 and TC-SU-003.','-'),
('Password must contain at least 6 characters.','abc123 accepted; abc12 rejected without creating an account.','Valid: Pass; invalid: Pass. Execution aliases TC-SU-006 and TC-SU-004.','-'),
('Confirmation password must match password.','Matching values accepted; mismatched confirmation rejected.','Valid: Pass; invalid: Pass. Execution aliases TC-SU-001 and TC-SU-005.','-'),
('Registered email must be unique.','Duplicate email shows error; stored account count remains one.','Pass; execution alias M3-SIGN-007.','-'),
('Password and confirmation inputs are masked.','Both inputs have type password.','Pass; execution alias M3-SIGN-008.','-'),
('Plaintext passwords must not persist in browser storage.','Submitted password absent from users localStorage.','Fail; password readable in storage. Execution alias M3-SIGN-009.','DEF-SU-001'),
('Submitted script text must not execute immediately.','No alert and visible feedback after signup payload.','Pass; execution alias M3-SIGN-010. Does not establish downstream XSS safety.','-')])]

out=Path('output/doc'); out.mkdir(parents=True,exist_ok=True)
d=Document(); sec=d.sections[0]; sec.orientation=WD_ORIENT.LANDSCAPE
sec.page_width=Inches(11.69); sec.page_height=Inches(8.27)
sec.top_margin=sec.bottom_margin=Inches(.55); sec.left_margin=sec.right_margin=Inches(.55)
for name in ['Normal','Title','Heading 1','Heading 2']:
 s=d.styles[name]; s.font.name='Calibri'; s.font.color.rgb=RGBColor(0,0,0)
d.styles['Normal'].font.size=Pt(10)
d.styles['Normal'].paragraph_format.space_after=Pt(5)
d.add_paragraph('NexCorp HR Requirements Traceability Matrix','Title')
d.add_paragraph('Employee Registration and Management Portal')
d.add_paragraph('The matrix links each requirement or test basis to its test case, expected behaviour, recorded result and defect reference. It covers 47 unique test case design IDs across six modules. Results reflect the supplied test case document; they are not new test executions.')
d.add_heading('Traceability conventions',1)
d.add_paragraph('Existing requirement and test case IDs are preserved. REQ-M1-01 to REQ-M1-15 are assigned here because the Personal Information and Directory cases have a test basis but no explicit requirement ID. Positive and negative scenarios sharing a test case ID remain together, with their results listed separately.')
d.add_paragraph('Pass means the source records a matching result. Not executed means the scenario has no recorded execution. A failed test setup does not establish a product validation defect. A dash in the defect column means no defect ID was supplied, including some failed scenarios.')
d.add_heading('Design coverage summary',1)
t=d.add_table(rows=1,cols=3); t.rows[0].cells[0].text='Module'; t.rows[0].cells[1].text='Requirement mappings'; t.rows[0].cells[2].text='Unique test case IDs'
for name,prefix,pages,rows in groups:
 c=t.add_row().cells; c[0].text=name;c[1].text=str(len(rows));c[2].text=str(len(rows))
c=t.add_row().cells;c[0].text='Total';c[1].text='47';c[2].text='47'
d.add_paragraph('All 47 mapped requirement/test-basis entries have a designed test case (100% mapping coverage). This is not 100% execution or pass coverage, and does not claim coverage of every requirement in the wider test plan.')
for name,prefix,pages,rows in groups:
 d.add_page_break();d.add_heading(name,1)
 d.add_paragraph(f'Source PDF physical pages {pages}. Test case design identifiers are used for traceability.')
 table=d.add_table(rows=1,cols=6);table.autofit=False
 headers=['Requirement ID','Requirement or test basis','Test Case ID','Scenario and expected result','Recorded result','Defect ID']
 widths=[1.05,2.25,1.10,2.25,2.85,1.09]
 for c,h,w in zip(table.rows[0].cells,headers,widths): c.text=h;c.width=Inches(w)
 for i,(req,expected,result,defect) in enumerate(rows,1):
  cells=table.add_row().cells
  values=[f'REQ-{prefix}-{i:02}',req,f'TC-{prefix}-{i:03}',expected,result,defect]
  for c,v,w in zip(cells,values,widths):c.text=v;c.width=Inches(w)
 d.add_paragraph('')
d.add_page_break();d.add_heading('Items requiring reconciliation',1)
for text in [
'TC-M1-007 records a conditional failure for numeric middle names. Confirm submission acceptance before treating DEF-M1-001 as a confirmed validation defect.',
'TC-M4-001, TC-M4-002 and TC-M4-005 include proposed validation rules. Their applicability should be agreed before evaluating compliance. The invalid M4 bio input is listed as Empty while the scenario and actual result refer to symbols-only text.',
'TC-M4-003 has an out-of-range numeric test but a nonnumeric-input requirement and actual result. TC-M4-004 records Valid as a status for its positive case and Fail for a negative case whose actual result says nonnumeric input was prevented. Preserve these entries for review rather than silently changing their outcomes.',
'DEF-002 and DEF-003 identify test failures reaching Step 2. Password mismatch and strength validation remain unverified.',
'Staff signup execution aliases differ from the design IDs in several Actual Result cells. The RTM keeps the design ID as the primary identifier and includes the reported execution alias in the result.',
'Mocked directory and address tests verify simulated responses or request payloads. They do not establish real database persistence. Dashboard statistics and network failure during registration have no dedicated design IDs in this supplied case set and need separate coverage review.'
]:d.add_paragraph(text,style='Normal')
d.add_heading('References',1)
d.add_paragraph('ASSIGNMENT 2 SOFTWARE TESTING.docx.pdf, Test Case Design Items, physical PDF pages 41-74. Requirement and test case mappings and recorded results.')
d.add_paragraph('STTPK3023 TEST CASE DESIGN (4).docx, Requirement Traceability and Test Coverage Summary. RTM column structure and coverage concept.')
for table in d.tables:
 for ri,row in enumerate(table.rows):
  trpr=row._tr.get_or_add_trPr()
  if ri==0:
   el=OxmlElement('w:tblHeader');trpr.append(el)
  for cell in row.cells:
   tcpr=cell._tc.get_or_add_tcPr();shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'DCE6F1' if ri==0 else ('F5F7FA' if ri%2==0 else 'FFFFFF'));tcpr.append(shade)
   borders=OxmlElement('w:tcBorders')
   for edge in ['top','left','bottom','right']:
    e=OxmlElement('w:'+edge);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'4');e.set(qn('w:color'),'D9D9D9');borders.append(e)
   tcpr.append(borders)
   for p in cell.paragraphs:
    p.paragraph_format.space_after=Pt(4);p.paragraph_format.space_before=Pt(4)
    for run in p.runs: run.font.size=Pt(9);run.bold=ri==0
d.save(out/'NexCorp_HR_RTM.docx')
print('Saved',out/'NexCorp_HR_RTM.docx','with',sum(len(g[3]) for g in groups),'mappings')
