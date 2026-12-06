# appsec-analyzer examples

Example security assessments produced by [appsec-analyzer](https://github.com/appsec-foundry/appsec-analyzer). Each assessment is a self-contained HTML report with architecture, findings, evidence, and proposed mitigations. The report links open the rendered pages on GitHub Pages; the HTML files in this repository are their sources.

| Project | Assessment depth | Runtime | Estimated cost (USD) | Findings | Report |
|---|---|---|---|---|---|
| [OWASP Juice Shop](https://github.com/juice-shop/juice-shop) | standard | 37 min | 18.15 | 118 | [HTML](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.html) |
| [DVWA](https://github.com/digininja/DVWA) | standard | 15 min | 5.97 | 60 | [HTML](https://appsec-foundry.github.io/appsec-analyzer-examples/dvwa/appsec-assessment-dvwa-standard.html) |

OWASP Juice Shop is a deliberately vulnerable web application for security training. DVWA (Damn Vulnerable Web Application) is a deliberately vulnerable PHP/MariaDB application for security training.

## Verified examples

The same two assessments were also run through [appsec-verifier](https://github.com/appsec-foundry/appsec-verifier), which tests selected findings dynamically against a running instance of the application. The annotated reports are the Analyzer reports above with a **Dynamic verification** summary and a verdict, evidence, and proof of concept added to each tested finding. The linked HAR files in `evidence/` hold the recorded requests; credentials and session values are redacted.

| Project | Runtime | Estimated cost (USD) | Verified | Undecided | Not verified | Not tested | Unsupported or incomplete | Report |
|---|---|---|---|---|---|---|---|---|
| OWASP Juice Shop (v20.5.0) | 30 min | 13.93 | 3 | 7 | 1 | 52 | 63 | [HTML](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html) |
| DVWA | 18 min | 8.58 | 2 | 9 | 0 | 16 | 34 | [HTML](https://appsec-foundry.github.io/appsec-analyzer-examples/dvwa/appsec-assessment-dvwa-standard.annotated.html) |

Verified findings: Juice Shop T-007 and T-008 (SQL injection in login and product search) and T-038 (NoSQL operator injection in review update); DVWA T-001 (SQL injection) and T-037 (open redirect). Both runs used AppSec Verifier 0.1.0a1 (`3c9d039b`) in container mode with `--allow-intrusive`. Costs are estimates at API list prices.

## Report generation

Both reports were generated on December 6, 2026 with AppSec Analyzer v0.1.1.dev0 (Juice Shop from commit `bbcf26970`, DVWA from commit `502ac150c`). Each report's **Run Statistics** appendix lists its command, models, and timing.

## Reading the examples

Finding counts refer to the entries in each report's findings register. Summaries may group findings by weakness and show different totals.

Runtimes are rounded from the reports' wall-clock statistics. Costs are estimates at API list prices; subscription billing differs. The reports are based on automated static analysis of code and configuration.
