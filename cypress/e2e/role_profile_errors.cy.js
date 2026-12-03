// Role/Profile report scope: one valid and one invalid case for each of five fields.
// Negative cases expose intentionally seeded validation defects.
describe('Employee Registration — Role and Profile module', () => {
  let requests;
  beforeEach(() => {
    requests = [];
    cy.intercept('POST', /\/api\/(v1\/)?register$/, (req) => {
      requests.push(req.body);
      req.reply({ statusCode: 201, body: { message: 'Test submission accepted', employeeId: 'EMP-TEST' } });
    });
    cy.visit(`${Cypress.config('baseUrl') || 'http://localhost:3000'}/index.html`, {
      onBeforeLoad(win) {
        win.sessionStorage.setItem('currentUser', 'profile.tester@example.com');
      },
    });
    const values = {
      firstName: 'Alex', lastName: 'Tan', email: 'alex.tan@example.com',
      password: 'TestPassword123!', confirmPassword: 'TestPassword123!',
      occupation: 'Software Engineer', company: 'Finance', experience: '5',
      annualIncome: '5000', bio: 'Software engineer with 5 years of experience.\nWorks on web applications.',
    };
    Object.entries(values).forEach(([id, value]) => cy.get(`#${id}`).invoke('val', value));
    cy.get('#terms').invoke('prop', 'checked', true);
    cy.get('[data-step-target="4"]').click();
  });

  const cases = [
    { id: 'TC-M4-001', field: 'occupation', valid: 'Software Engineer', invalid: '123@!#', error: 'err-occupation' },
    { id: 'TC-M4-002', field: 'company', valid: 'Finance', invalid: '123@!#', error: 'err-company' },
    { id: 'TC-M4-003', field: 'experience', valid: '5', invalid: '-5', error: 'err-experience' },
    { id: 'TC-M4-004', field: 'annualIncome', valid: '5000', invalid: 'Five Thousand', error: 'err-annual-income' },
    { id: 'TC-M4-005', field: 'bio', valid: 'Software engineer with 5 years of experience.\nWorks on web applications.', invalid: '!@#$%^', error: 'err-bio' },
  ];
  const review = () => cy.get('[data-cy="btn-next-4"]').click();
  const submit = () => cy.get('[data-cy="btn-submit-final"]').click();

  cases.forEach(({ id, field, valid, invalid, error }) => {
    it(`${id}-VALID: should accept valid ${field}`, () => {
      cy.get(`#${field}`).clear().type(valid);
      review();
      if (field === 'occupation') cy.get('#summaryOccupation').should('have.text', valid);
      // Verify values survive Review -> Edit -> Review navigation.
      cy.contains('button', 'Edit Details').click();
      cy.get(`#${field}`).should('have.value', valid);
      review();
      submit();
      cy.get('[data-cy="api-result-box"]').should('have.class', 'success').and('contain.text', 'EMP-TEST');
      cy.then(() => {
        expect(requests.length).to.be.greaterThan(0);
        requests.forEach((body) => expect(body[field]).to.equal(valid));
      });
    });

    it(`${id}-INVALID: should reject ${field} with ${JSON.stringify(invalid)}`, () => {
      // Number controls may discard salary letters, leaving blank input.
      // The report expects validation feedback and blocked submission after this attempt.
      cy.get(`#${field}`).clear().type(invalid);
      review();
      submit();
      cy.get('[data-cy="api-result-box"]').should('have.class', 'failure').and('contain.text', 'Validation Error');
      cy.get(`[data-cy="${error}"]`).should('be.visible');
      cy.then(() => expect(requests, 'invalid data must not be submitted').to.have.length(0));
    });
  });
});
