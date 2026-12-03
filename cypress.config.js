const { defineConfig } = require("cypress");

module.exports = defineConfig({
    projectId: 'din1bh',
    reporter: 'mochawesome',
    reporterOptions: {
        reportDir: 'cypress/reports',
        overwrite: false,
        html: true,
        json: true,
        charts: true,
        reportPageTitle: 'Assignment 1 - Cypress Test Report'
    },
    e2e: {
        setupNodeEvents(on, config) {
            const { printMember4Results } = require('./cypress/member4-terminal-report');
            on('after:spec', (spec, results) => printMember4Results(spec, results));
        },
    },
    component: {
        devServer: {
            framework: "next",
            bundler: "webpack",
        },
    },
});
