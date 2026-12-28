# AppSec Analyzer examples

Security assessments of deliberately vulnerable applications. Each example is one run: what [AppSec Analyzer](https://github.com/appsec-foundry/appsec-analyzer) found in the source code, and which of these findings [AppSec Verifier](https://github.com/appsec-foundry/appsec-verifier) reproduced against the running application.

<!-- Written by update-examples.py; changes between these two lines are lost. -->
<!-- examples:start -->

## OWASP Juice Shop

A deliberately vulnerable web shop for security training. TypeScript, Express, Angular.

**Standard assessment** of December 27, 2026, [source](https://github.com/juice-shop/juice-shop/tree/2ce4a9b3f6eabb27affe2cdb80cee71958142ac2) at `2ce4a9b3`

| | Result | Runtime, cost | Open |
|---|---|---|---|
| **Dynamic verification**<br>AppSec Verifier `445e7aa7` | **17 verified**<br>27 confirmed in code · 12 weakness only · 1 undecided · 8 not tested · 60 unsupported or incomplete | 2 h 00 min<br>$13.08 | **[Report with test results](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html)** |
| **Static assessment**<br>AppSec Analyzer `5917f920` | **125 findings**<br>🔴 7 Critical · 🟠 56 High · 🟡 62 Medium | 50 min<br>$23.99 | **[Report](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.html)**<br>[Diagrams (40)](juice-shop/diagrams/standard/README.md) · [YAML](juice-shop/appsec-assessment-juice-shop-standard.yaml) · [SARIF](juice-shop/appsec-assessment-juice-shop-standard.sarif.json) |
| **Dependencies**<br>OSV-Scanner | **1,679 package versions**<br>no reported malware · 27 packages with known vulnerabilities to update ([F-144](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.html#f-144)) | | [SBOM](juice-shop/sbom-juice-shop-standard.cdx.json) |

<details><summary><b>Verified findings (17)</b></summary>

| Finding | Severity | Weakness |
|---|---|---|
| [F-011](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-011) | 🔴 Critical | SQL injection in login credential query — routes/login.ts:34 |
| [F-002](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-002) | 🔴 Critical | SQL injection in product search query — routes/search.ts:23 |
| [F-034](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-034) | 🔴 Critical | SQL injection in product search query — routes/search.ts:23 |
| [F-012](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-012) | 🔴 Critical | Code execution — routes/userProfile.ts:65 |
| [F-048](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-048) | 🟠 High | Unauthenticated directory listing of keys and access logs — server.ts:300 |
| [F-072](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-072) | 🟠 High | Server log files are served without authentication or role check — server.ts:306 |
| [F-062](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-062) | 🟠 High | Any authenticated user can read any user record by ID — server.ts:395 |
| [F-081](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-081) | 🟠 High | Authentication details exposed to any — routes/authenticatedUsers.ts:12 |
| [F-076](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-076) | 🟠 High | Any authenticated user can list all complaints — server.ts:411 |
| [F-075](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-075) | 🟠 High | Missing authorization on product update and basket item routes |
| [F-077](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-077) | 🟠 High | Product update route lacks authentication and role check — server.ts:538 |
| [F-045](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-045) | 🔴 High → Critical | Request-controlled layout and path enable local file read |
| [F-040](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-040) | 🔴 High → Critical | NoSQL JavaScript predicate injection — routes/showProductReviews.ts:36 |
| [F-041](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-041) | 🟠 High | NoSQL JavaScript injection in &#36;where predicates |
| [F-096](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-096) | 🟠 Medium → High | NoSQL operator injection in review update — routes/updateProductReviews.ts:18 |
| [F-043](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-043) | 🟠 High | DOM XSS from search query parameter — search-result.component.ts:146 |
| [F-107](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-standard.annotated.html#t-107) | 🟠 Medium → High | Stored XSS — administration.component.ts:74 |

</details>

<details><summary><b>Architecture and threats</b></summary>

<picture><source media="(prefers-color-scheme: dark)" srcset="juice-shop/appsec-assessment-juice-shop-standard.figure1-dark.svg"><img src="juice-shop/appsec-assessment-juice-shop-standard.figure1.svg" alt="OWASP Juice Shop: architecture and threats"></picture>

</details>

**Thorough assessment** of December 24, 2026, [source](https://github.com/juice-shop/juice-shop/tree/2ce4a9b3f6eabb27affe2cdb80cee71958142ac2) at `2ce4a9b3`

| | Result | Runtime, cost | Open |
|---|---|---|---|
| **Dynamic verification**<br>AppSec Verifier `83fc175a` | **16 verified**<br>1 verified without exploit · 33 confirmed in code · 2 not verified: blocked by a control · 11 undecided · 7 not tested · 92 unsupported or incomplete | 3 h 24 min<br>$21.00 | **[Report with test results](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html)** |
| **Static assessment**<br>AppSec Analyzer `66dc4f13` | **162 findings**<br>🔴 6 Critical · 🟠 60 High · 🟡 96 Medium | 1 h 29 min<br>$48.38 | **[Report](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.html)**<br>[Diagrams (34)](juice-shop/diagrams/thorough/README.md) · [YAML](juice-shop/appsec-assessment-juice-shop-thorough.yaml) · [SARIF](juice-shop/appsec-assessment-juice-shop-thorough.sarif.json) |

<details><summary><b>Verified findings (16)</b></summary>

| Finding | Severity | Weakness |
|---|---|---|
| [F-007](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-007) | 🔴 Critical | SQL injection in product search query — routes/search.ts:23 |
| [F-006](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-006) | 🔴 Critical | SQL injection in login query enables authentication bypass — routes/login.ts:34 |
| [F-038](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-038) | 🟠 High | NoSQL &#36;where JavaScript injection in product — routes/showProductReviews.ts:36 |
| [F-040](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-040) | 🟠 High | NoSQL operator injection enables mass review — routes/updateProductReviews.ts:18 |
| [F-109](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-109) | 🟠 Medium → High | Request-controlled predicate in multi-update — routes/updateProductReviews.ts:17 |
| [F-061](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-061) | 🔴 Critical | Stored username evaluated with eval on profile page — routes/userProfile.ts:65 |
| [F-062](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-062) | 🔴 High → Critical | Server-side eval of stored username on profile page — routes/userProfile.ts:65 |
| [F-052](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-052) | 🟠 High | Unauthenticated access to server access logs — server.ts:306 |
| [F-071](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-071) | 🟠 High | Access logs served to unauthenticated callers — server.ts:306 |
| [F-141](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-141) | 🟡 Medium | Encryption key and log directories listed and served — server.ts:306 |
| [F-163](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-163) | 🟠 Medium → High | Any authenticated user can read any user record by id — server.ts:395 |
| [F-167](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-167) | 🟡 Medium | Encryption key directory browsable without authentication — server.ts:301 |
| [F-048](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-048) | 🟠 High | Request-controlled template layout option allows local file read in data erasure |
| [F-041](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-041) | 🟠 High | Input compiled as template source — routes/userProfile.ts:90 |
| [F-174](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-174) | 🟠 Medium → High | Username interpolated into Pug template source before — routes/userProfile.ts:90 |
| [F-094](https://appsec-foundry.github.io/appsec-analyzer-examples/juice-shop/appsec-assessment-juice-shop-thorough.annotated.html#t-094) | 🟡 Medium | Open redirect — routes/redirect.ts:18 |

</details>

<details><summary><b>Architecture and threats</b></summary>

<picture><source media="(prefers-color-scheme: dark)" srcset="juice-shop/appsec-assessment-juice-shop-thorough.figure1-dark.svg"><img src="juice-shop/appsec-assessment-juice-shop-thorough.figure1.svg" alt="OWASP Juice Shop: architecture and threats"></picture>

</details>

## DVWA

Damn Vulnerable Web Application, a deliberately vulnerable application for security training. PHP, MariaDB.

**Standard assessment** of December 26, 2026, [source](https://github.com/digininja/DVWA/tree/5c41a21910ff71d9aabfa356193c2fb9af035661) at `5c41a219`

| | Result | Runtime, cost | Open |
|---|---|---|---|
| **Dynamic verification**<br>AppSec Verifier `a79af520` | **5 verified**<br>20 confirmed in code · 7 weakness only · 2 not tested · 26 unsupported or incomplete | 1 h 11 min<br>$7.51 | **[Report with test results](https://appsec-foundry.github.io/appsec-analyzer-examples/dvwa/appsec-assessment-dvwa-standard.annotated.html)** |
| **Static assessment**<br>AppSec Analyzer `2a8cc029` | **60 findings**<br>🔴 5 Critical · 🟠 33 High · 🟡 22 Medium | 24 min<br>$9.27 | **[Report](https://appsec-foundry.github.io/appsec-analyzer-examples/dvwa/appsec-assessment-dvwa-standard.html)**<br>[Diagrams (34)](dvwa/diagrams/standard/README.md) · [YAML](dvwa/appsec-assessment-dvwa-standard.yaml) · [SARIF](dvwa/appsec-assessment-dvwa-standard.sarif.json) |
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

## AspGoat

A deliberately vulnerable ASP.NET Core application with labs for common web weaknesses. C#, ASP.NET Core MVC.

**Standard assessment** of December 26, 2026, [source](https://github.com/Soham7-dev/AspGoat/tree/db3153f5dae036a9d67e12be22548299855c6b40) at `db3153f5`

| | Result | Runtime, cost | Open |
|---|---|---|---|
| **Dynamic verification**<br>AppSec Verifier `2c58e649` | **2 verified**<br>5 confirmed in code · 9 weakness only · 1 not tested · 14 unsupported or incomplete | 17 min<br>$1.85 | **[Report with test results](https://appsec-foundry.github.io/appsec-analyzer-examples/aspgoat/appsec-assessment-aspgoat-standard.annotated.html)** |
| **Static assessment**<br>AppSec Analyzer `64dabacc` | **31 findings**<br>🔴 2 Critical · 🟠 11 High · 🟡 18 Medium | 15 min<br>$4.07 | **[Report](https://appsec-foundry.github.io/appsec-analyzer-examples/aspgoat/appsec-assessment-aspgoat-standard.html)**<br>[Diagrams (19)](aspgoat/diagrams/standard/README.md) · [YAML](aspgoat/appsec-assessment-aspgoat-standard.yaml) · [SARIF](aspgoat/appsec-assessment-aspgoat-standard.sarif.json) |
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
| verified without exploit | The running application showed the weakness, but not that it can be exploited. |
| confirmed in code | The static analysis confirmed that it can be exploited; the runtime test gave no result. |
| weakness only | The static analysis showed the weakness, but not that it can be exploited on its own; the runtime test gave no result. |
| undecided | The runtime test could not settle it. |
| not verified | The test did not reproduce it, for example because a control blocked the attack. |
| not tested | It cannot be tested against a running application, a prerequisite was missing, or a limit ended the run first. |
| unsupported or incomplete | The Verifier has no proof method for this kind of weakness, or information for a test is missing. |

Severities with an arrow, such as High → Critical, were changed by the test result. Costs are estimates at API list prices. The findings come from automated analysis, so not every one of them has to be right.

## Where the examples come from

The runs come from the [test suite](https://github.com/matthiasrohr/appsec-analyzer-test). `./update-examples.py --results <test suite>/results` takes the newest runs with a full verification over, separately for the depths standard and thorough, and the result is reviewed in a pull request. `examples.toml` lists the applications.
