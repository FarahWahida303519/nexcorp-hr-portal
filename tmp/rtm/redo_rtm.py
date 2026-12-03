from pathlib import Path
exec(Path('tmp/rtm/build_rtm.py').read_text().split("out=Path('output/doc')")[0])
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
scenarios=[
 [('Valid first name','Pass'),('Empty, numeric or whitespace first name','Pass')],
 [('Valid last name','Pass'),('Empty, numeric or whitespace last name','Pass')],
 [('Valid email','Pass'),('Empty or malformed email','Pass')],
 [('Personal fields and navigation retention','Pass'),('Additional check for lost or changed values','Not executed')],
 [('Change gender selection','Pass'),('Attempt simultaneous gender selection','Not executed')],
 [('Supported nationality selection','Pass'),('Unsupported nationality value','Not executed')],
 [('Valid middle name','Not executed'),('Numeric middle name','Conditional failure')],
 [('Load records and empty directory','Pass'),('Failed directory request','Pass')],
 [('Search by name, ID, job or email and reset','Pass'),('Search with no matching records','Pass')],
 [('Department filtering and matching combined filters','Pass'),('Combined filters with no match','Pass')],
 [('Open and close employee dossier','Pass'),('Open unknown employee ID','Not executed')],
 [('Refresh updated records','Pass'),('Refresh request fails','Not executed')],
 [('Confirm offboarding','Pass'),('Cancel offboarding','Pass')],
 [('Export employee records to CSV','Pass'),('Export empty directory','Pass')],
 [('Navigate to employee registration','Pass'),('Open directory without authentication','Not executed')],
 [('Valid occupation title in review','Pass'),('Reject symbols-only occupation title','Fail')],
 [('Retain company name after navigation','Pass'),('Reject symbols-only company name','Fail')],
 [('Experience within 0 to 60','Pass'),('Experience below minimum (-5)','Fail*')],
 [('Numeric salary','Valid*'),('Nonnumeric salary','Fail*')],
 [('Retain employee bio after navigation','Pass'),('Invalid employee bio','Fail*')],
 [('Login with email and password','Not executed'),('Empty email and password','Pass')],
 [('Registered valid credentials','Not executed'),('Unregistered or incorrect credentials','Pass')],
 [('Normal login input','Not executed'),('SQL-like login input','Pass')],
 [('Masked password field','Pass'),('Separate plaintext display condition','Not executed')],
 [('Valid login establishes session','Pass'),('Check identity persistence in localStorage','Fail')],
 [('Authenticated home page access','Not executed'),('Unauthenticated home page access','Pass')],
 [('Valid corporate username','Pass'),('Blank corporate username','Not executed')],
 [('Masked system password','Pass'),('Separate plaintext display condition','Not executed')],
 [('Matching password confirmation','Not executed'),('Mismatched password confirmation','Fail - setup')],
 [('Strong password','Not executed'),('Weak password','Fail - setup')],
 [('Select security question','Pass'),('No security question selected','Not executed')],
 [('Valid security answer','Pass'),('Blank security answer','Not executed')],
 [('Enable and disable 2FA','Pass'),('Check for stuck toggle state','Not executed')],
 [('Normal text input','Not executed'),('Script input handling','Pass')],
 [('Normal text input','Not executed'),('SQL-like input handling','Pass')],
 [('Valid Street Line 1 request payload','Pass'),('Street Line 1 with <, > and !','Pass')],
 [('Valid Street Line 2 request payload','Pass'),('Street Line 2 with <, > and !','Pass')],
 [('Valid City request payload','Pass'),('City with <, > and !','Pass')],
 [('Valid State or Province request payload','Pass'),('State or Province with <, > and !','Pass')],
 [('Valid full name','Pass'),('Empty full name','Pass')],
 [('Valid corporate email','Pass'),('Malformed corporate email','Pass')],
 [('Password of at least 6 characters','Pass'),('Password below 6 characters','Pass')],
 [('Matching password confirmation','Pass'),('Mismatched password confirmation','Pass')],
 [('Duplicate registered email','Pass')],
 [('Password and confirmation masking','Pass')],
 [('Plaintext password persistence in browser storage','Fail')],
 [('Immediate script nonexecution during signup','Pass')]
]
d=Document();s=d.sections[0];s.orientation=WD_ORIENT.LANDSCAPE;s.page_width=Inches(11.69);s.page_height=Inches(8.27)
s.top_margin=s.bottom_margin=Inches(.6);s.left_margin=s.right_margin=Inches(.6)
for name in ['Normal','Title','Heading 1']:
 st=d.styles[name];st.font.name='Arial';st.font.color.rgb=RGBColor(0,0,0)
d.styles['Normal'].font.size=Pt(10)
d.styles['Normal'].paragraph_format.space_after=Pt(6)
d.add_paragraph('Requirements Traceability Matrix','Title')
d.add_paragraph('NexCorp HR Employee Registration and Management Portal')
d.add_paragraph('This matrix shows the relationship between requirements, test cases, test scenarios and recorded results.')
table=d.add_table(rows=1,cols=5);table.autofit=False
widths=[1.25,3.6,1.35,2.8,1.49]
for c,t,w in zip(table.rows[0].cells,['Requirement ID','Requirement','Test Case ID','Test Scenario','Result'],widths):c.text=t;c.width=Inches(w)
idx=0;count=0;ids=set()
for module,prefix,pages,records in groups:
 for i,(req,expected,result,defect) in enumerate(records,1):
  tc=f'TC-{prefix}-{i:03}';ids.add(tc)
  for scenario,status in scenarios[idx]:
   row=table.add_row()
   for c,v,w in zip(row.cells,[f'REQ-{prefix}-{i:02}',req,tc,scenario,status],widths):c.text=v;c.width=Inches(w)
   count+=1
  idx+=1
assert idx==47 and len(ids)==47 and count==90
for ri,row in enumerate(table.rows):
 pr=row._tr.get_or_add_trPr();keep=OxmlElement('w:cantSplit');pr.append(keep)
 if ri==0:pr.append(OxmlElement('w:tblHeader'))
 for cell in row.cells:
  cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
  for p in cell.paragraphs:
   p.paragraph_format.space_before=Pt(7);p.paragraph_format.space_after=Pt(7)
   for run in p.runs:run.font.size=Pt(10);run.bold=ri==0
  borders=OxmlElement('w:tcBorders')
  for edge in ['top','left','bottom','right']:
   e=OxmlElement('w:'+edge);e.set(qn('w:val'),'nil');borders.append(e)
  cell._tc.get_or_add_tcPr().append(borders)
d.add_paragraph('')
d.add_paragraph('Notes',style='Heading 1')
for t in [
'REQ-M1-01 to REQ-M1-15 are assigned traceability IDs because those source cases do not provide explicit requirement IDs. All existing test case IDs are preserved. Repeated IDs distinguish separate scenarios within the same source case.',
'Results are transcribed from the supplied document. Not executed does not mean Pass. Conditional failure for TC-M1-007 requires confirmation that submission accepts numeric middle names.',
'* TC-M4-003 contains inconsistent requirement, input and actual-result wording. TC-M4-004 records the positive status as Valid and the negative status as Fail even though its actual result reports input prevention. TC-M4-005 lists Empty input while its scenario and actual result discuss symbols-only text. These entries require reconciliation.',
'Fail - setup means the test did not reach Step 2; the mismatch and weak-password rules remain unverified (TC-SEC-003 and TC-SEC-004).',
'Address cases use mocked requests. Script nonexecution in the signup case does not prove downstream XSS safety. Proposed symbols-only rejection rules in the Profile module require agreement.',
'Coverage: 47 unique test case design IDs and 90 scenario rows. This is design mapping coverage, not a claim that every scenario passed or that all wider test plan requirements are covered.',
'Sources: ASSIGNMENT 2 SOFTWARE TESTING.docx.pdf, physical pages 41-74; STTPK3023 TEST CASE DESIGN (4).docx, Requirement Traceability example.'
]:d.add_paragraph(t)
out=Path('output/doc/NexCorp_HR_RTM_Revised.docx');d.save(out)
print(f'Saved {out}; {len(ids)} unique test case IDs; {count} scenario rows; five columns.')
