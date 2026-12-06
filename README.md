# appsec-analyzer examples

Example security assessments produced by [appsec-analyzer](https://github.com/appsec-foundry/appsec-analyzer). Each assessment is a self-contained HTML report with architecture, findings, evidence, and proposed mitigations.

| Project | Assessment depth | Runtime | Estimated cost (USD) | Findings | Report |
|---|---|---|---|---|---|
| [OWASP Juice Shop](https://github.com/juice-shop/juice-shop) | standard | 37 min | 18.15 | 118 | [HTML](juice-shop/appsec-assessment-juice-shop-standard.html) |
| [DVWA](https://github.com/digininja/DVWA) | standard | 15 min | 5.97 | 60 | [HTML](dvwa/appsec-assessment-dvwa-standard.html) |

OWASP Juice Shop is a deliberately vulnerable web application for security training. DVWA (Damn Vulnerable Web Application) is a deliberately vulnerable PHP/MariaDB application for security training.

Both reports were generated on December 6, 2026 with AppSec Analyzer v0.1.1.dev0 (Juice Shop from commit `bbcf26970`, DVWA from commit `502ac150c`). Each report's **Run Statistics** appendix lists its command, models, and timing.

## Reading the examples

Finding counts refer to the entries in each report's findings register. Summaries may group findings by weakness and show different totals.

Runtimes are rounded from the reports' wall-clock statistics. Costs are estimates at API list prices; subscription billing differs. The reports are based on automated static analysis of code and configuration.
