// Runs in Node after the spec, so messages appear in the terminal even when
// browser-side beforeEach setup fails. Does not change test results.
function printMember4Results(spec, results, log = console.log) {
    if (!/(^|[\\/])member4\.cy\.js$/.test(spec.relative || spec.name || '')) return;
    log('\n=== Member 4: failure and skip reasons ===');
    if (!results || !Array.isArray(results.tests)) {
        log('[RUN ERROR] Test results unavailable. Check the Cypress error above.');
        return;
    }

    const messageFor = (test) => {
        const attempts = test.attempts || [];
        const error = attempts.length ? attempts[attempts.length - 1].error : null;
        return error && (error.message || error.name);
    };
    const setupFailure = results.tests.find((test) =>
        test.state === 'failed' && /before each|before all|beforeEach|beforeAll|hook/i.test(messageFor(test) || '')
    );
    const setupReason = setupFailure && messageFor(setupFailure);
    let issues = 0;
    for (const test of results.tests) {
        const title = Array.isArray(test.title) ? test.title.join(' > ') : test.title;
        if (test.state === 'failed') {
            issues++;
            log(`\n[FAIL] ${title}\nReason: ${messageFor(test) || 'No error detail supplied; inspect the Cypress output and screenshot.'}`);
            if (/TC-M4-004/.test(title) && /success|failure/.test(messageFor(test) || '')) {
                log('Hint: This case expects experience outside 0-60 to be rejected. The current submission handler does not validate that range.');
            }
        } else if (test.state === 'skipped' || test.state === 'pending') {
            issues++;
            const reason = setupReason
                ? `Shared setup failed in "${Array.isArray(setupFailure.title) ? setupFailure.title.join(' > ') : setupFailure.title}".\nSetup error: ${setupReason}`
                : messageFor(test) || 'Cypress did not supply a skip reason. Check for it.skip(), this.skip(), filtering, or a hook failure in the output above.';
            log(`\n[${test.state.toUpperCase()}] ${title}\nReason: ${reason}`);
        }
    }
    if (!issues) log('All Member 4 tests passed. No failed or skipped tests.');
    if (results.error) log(`\n[RUN ERROR] ${results.error}`);
    log('=== End Member 4 reasons ===\n');
}

module.exports = { printMember4Results };
