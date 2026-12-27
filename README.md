# AppSec Analyzer examples

Security assessments of deliberately vulnerable applications. Each example is one run: what [AppSec Analyzer](https://github.com/appsec-foundry/appsec-analyzer) found in the source code, and which of these findings [AppSec Verifier](https://github.com/appsec-foundry/appsec-verifier) reproduced against the running application.

<!-- Written by update-examples.py; changes between these two lines are lost. -->
<!-- examples:start -->

### OWASP Juice Shop

A deliberately vulnerable web shop for security training. TypeScript, Express, Angular. [Source](https://github.com/juice-shop/juice-shop/tree/2ce4a9b3f6eabb27affe2cdb80cee71958142ac2) at `2ce4a9b3`, assessed on December 27, 2026.

| | Result | Runtime, cost | Open |
|---|---|---|---|
| **Dynamic verification**<br>AppSec Verifier `2c58e649` | **16 verified**<br>30 confirmed in code · 14 weakness only · 2 undecided · 14 not tested · 64 unsupported or incomplete | 2 h 00 min<br>$13.53 | **[Report with test results](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html)** |
| **Static assessment**<br>AppSec Analyzer `ac576586` | **140 findings**<br>🔴 6 Critical · 🟠 62 High · 🟡 70 Medium · 🔵 2 Low | 49 min<br>$24.82 | **[Report](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.html)**<br>[Diagrams (42)](juice-shop/diagrams/README.md) · [YAML](juice-shop/appsec-assessment-juice-shop-standard.yaml) · [SARIF](juice-shop/appsec-assessment-juice-shop-standard.sarif.json) |
| **Dependencies**<br>OSV-Scanner | **1,679 package versions**<br>no reported malware · 27 packages with known vulnerabilities to update ([F-172](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.html#f-172)) | | [SBOM](juice-shop/sbom-juice-shop-standard.cdx.json) |

<details><summary><b>Verified findings (16)</b></summary>

| Finding | Severity | Weakness |
|---|---|---|
| [F-003](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-003) | 🔴 Critical | SQL injection in product search query — routes/search.ts:23 |
| [F-012](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-012) | 🔴 Critical | SQL injection in login query enables authentication bypass — routes/login.ts:34 |
| [F-035](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-035) | 🟠 High | NoSQL JavaScript injection in product — routes/showProductReviews.ts:36 |
| [F-036](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-036) | 🟠 High | NoSQL &#36;where injection in order tracking and product reviews |
| [F-037](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-037) | 🟠 High | NoSQL JavaScript injection in order tracking lookup — routes/trackOrder.ts:18 |
| [F-038](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-038) | 🟠 High | NoSQL operator injection and missing — routes/updateProductReviews.ts:18 |
| [F-106](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-106) | 🟡 Medium | NoSQL selector injection in review update — routes/updateProductReviews.ts:17 |
| [F-043](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-043) | 🟠 High | DOM XSS — search-result.component.ts:146 |
| [F-058](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-058) | 🔴 High → Critical | Stored username evaluated with eval on profile page — routes/userProfile.ts:65 |
| [F-046](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-046) | 🟠 High | Unauthenticated memories listing exposes user records — routes/memory.ts:24 |
| [F-074](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-074) | 🟠 High | Product update route PUT /api/Products/:id registered without authorization |
| [F-114](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-114) | 🟠 Medium → High | Application configuration exposed by admin route — routes/appConfiguration.ts:15 |
| [F-116](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-116) | 🟡 Medium | Unauthenticated access to server logs and key files — server.ts:306 |
| [F-029](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-029) | 🟠 High | Request body controls render layout path on data — routes/dataErasure.ts:104 |
| [F-039](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-039) | 🟠 High | Input compiled as template source — routes/userProfile.ts:90 |
| [F-078](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-078) | 🔴 High → Critical | Stored username injected into compiled pug template — routes/userProfile.ts:90 |

</details>

<details><summary><b>Architecture and threats</b></summary>

<picture><source media="(prefers-color-scheme: dark)" srcset="juice-shop/appsec-assessment-juice-shop-standard.figure1-dark.svg"><img src="juice-shop/appsec-assessment-juice-shop-standard.figure1.svg" alt="OWASP Juice Shop: architecture and threats"></picture>

</details>

### DVWA

Damn Vulnerable Web Application, a deliberately vulnerable application for security training. PHP, MariaDB. [Source](https://github.com/digininja/DVWA/tree/5c41a21910ff71d9aabfa356193c2fb9af035661) at `5c41a219`, assessed on December 26, 2026.

| | Result | Runtime, cost | Open |
|---|---|---|---|
| **Dynamic verification**<br>AppSec Verifier `a79af520` | **5 verified**<br>20 confirmed in code · 7 weakness only · 2 not tested · 26 unsupported or incomplete | 1 h 11 min<br>$7.51 | **[Report with test results](https://appsec-foundry.github.io/appsec-analyzer-examples/dvwa/appsec-assessment-dvwa-standard.annotated.html)** |
| **Static assessment**<br>AppSec Analyzer `2a8cc029` | **60 findings**<br>🔴 5 Critical · 🟠 33 High · 🟡 22 Medium | 24 min<br>$9.27 | **[Report](https://appsec-foundry.github.io/appsec-analyzer-examples/dvwa/appsec-assessment-dvwa-standard.html)**<br>[Diagrams (34)](dvwa/diagrams/README.md) · [YAML](dvwa/appsec-assessment-dvwa-standard.yaml) · [SARIF](dvwa/appsec-assessment-dvwa-standard.sarif.json) |
| **Dependencies**<br>OSV-Scanner | **6 package versions**<br>no reported malware · no important update open | | [SBOM](dvwa/sbom-dvwa-standard.cdx.json) |

<details><summary><b>Verified findings (5)</b></summary>

| Finding | Severity | Weakness |
|---|---|---|
| [F-036](https://appsec-foundry.github.io/appsec-analyzer-examples/dvwa/appsec-assessment-dvwa-standard.annotated.html#t-036) | 🔴 High → Critical | Config backup copied to web-readable path — MySQL.php:130 |
| [F-023](https://appsec-foundry.github.io/appsec-analyzer-examples/dvwa/appsec-assessment-dvwa-standard.annotated.html#t-023) | 🔴 Critical | SQL injection in brute force login — low.php:13 |
| [F-026](https://appsec-foundry.github.io/appsec-analyzer-examples/dvwa/appsec-assessment-dvwa-standard.annotated.html#t-026) | 🔴 Critical | SQL injection |
| [F-049](https://appsec-foundry.github.io/appsec-analyzer-examples/dvwa/appsec-assessment-dvwa-standard.annotated.html#t-049) | 🟠 Medium → High | Reflected XSS from session-input id — session-input.php:14 |
| [F-002](https://appsec-foundry.github.io/appsec-analyzer-examples/dvwa/appsec-assessment-dvwa-standard.annotated.html#t-002) | 🟡 Medium | Open Redirect |

</details>

<details><summary><b>Architecture and threats</b></summary>

<picture><source media="(prefers-color-scheme: dark)" srcset="dvwa/appsec-assessment-dvwa-standard.figure1-dark.svg"><img src="dvwa/appsec-assessment-dvwa-standard.figure1.svg" alt="DVWA: architecture and threats"></picture>

</details>

### AspGoat

A deliberately vulnerable ASP.NET Core application with labs for common web weaknesses. C#, ASP.NET Core MVC. [Source](https://github.com/Soham7-dev/AspGoat/tree/db3153f5dae036a9d67e12be22548299855c6b40) at `db3153f5`, assessed on December 26, 2026.

| | Result | Runtime, cost | Open |
|---|---|---|---|
| **Dynamic verification**<br>AppSec Verifier `2c58e649` | **2 verified**<br>5 confirmed in code · 9 weakness only · 1 not tested · 14 unsupported or incomplete | 17 min<br>$1.85 | **[Report with test results](https://appsec-foundry.github.io/appsec-analyzer-examples/aspgoat/appsec-assessment-aspgoat-standard.annotated.html)** |
| **Static assessment**<br>AppSec Analyzer `64dabacc` | **31 findings**<br>🔴 2 Critical · 🟠 11 High · 🟡 18 Medium | 15 min<br>$4.07 | **[Report](https://appsec-foundry.github.io/appsec-analyzer-examples/aspgoat/appsec-assessment-aspgoat-standard.html)**<br>[Diagrams (19)](aspgoat/diagrams/README.md) · [YAML](aspgoat/appsec-assessment-aspgoat-standard.yaml) · [SARIF](aspgoat/appsec-assessment-aspgoat-standard.sarif.json) |
| **Dependencies**<br>OSV-Scanner | not checked: no dependency versions were found in the selected source | |  |

<details><summary><b>Verified findings (2)</b></summary>

| Finding | Severity | Weakness |
|---|---|---|
| [F-001](https://appsec-foundry.github.io/appsec-analyzer-examples/aspgoat/appsec-assessment-aspgoat-standard.annotated.html#t-001) | 🔴 Critical | OS command injection — Controllers/HomeController.cs:298 |
| [F-004](https://appsec-foundry.github.io/appsec-analyzer-examples/aspgoat/appsec-assessment-aspgoat-standard.annotated.html#t-004) | 🟠 High | Path traversal in file download — Controllers/HomeController.cs:240 |

</details>

<details><summary><b>Architecture and threats</b></summary>

<picture><source media="(prefers-color-scheme: dark)" srcset="aspgoat/appsec-assessment-aspgoat-standard.figure1-dark.svg"><img src="aspgoat/appsec-assessment-aspgoat-standard.figure1.svg" alt="AspGoat: architecture and threats"></picture>

</details>

<!-- examples:end -->

## Reading the results

The **report with test results** is the report of the static assessment with a verdict, evidence and proof of concept added to each tested finding. Both reports are self-contained HTML pages with architecture, findings, evidence and mitigations.

| Result | Meaning |
|---|---|
| verified | Reproduced against the running application, with the proof in the report. |
| confirmed in code | The static analysis confirmed that it can be exploited; the runtime test gave no result. |
| weakness only | The static analysis showed the weakness, but not that it can be exploited on its own; the runtime test gave no result. |
| undecided | The runtime test could not settle it. |
| not tested | It cannot be tested against a running application, a prerequisite was missing, or a limit ended the run first. |
| unsupported or incomplete | The Verifier has no proof method for this kind of weakness, or information for a test is missing. |

Severities with an arrow, such as High → Critical, were changed by the test result. Costs are estimates at API list prices. The findings come from automated analysis, so not every one of them has to be right.

## Updating an example

The runs come from the [test suite](https://github.com/matthiasrohr/appsec-analyzer-test). Under Actions → [Update example](https://github.com/appsec-foundry/appsec-analyzer-examples/actions/workflows/update-example.yml), choose the application and, if it should not be the newest verified run, the run. The workflow starts no scan. It pushes a branch and links to the pull request to open for it. `examples.toml` lists the applications and says how to add one.
