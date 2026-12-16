# AppSec SAST and SCA Lab: OWASP Juice Shop

I scanned OWASP Juice Shop, an intentionally vulnerable web app, with two free tools: Semgrep for static code analysis (SAST) and Trivy for dependency scanning (SCA). Then I triaged the results: I picked 10 findings, checked whether each was real, explained the risk in plain English, and noted a fix.

## Why I built this

I wanted hands-on practice with the same workflow an application security analyst uses: run scanners, validate the results, and explain them clearly to people who are not security specialists. Juice Shop is built for this kind of practice, so I only scanned its source code on my own machine. I never ran the app or touched any live system.

## Tools and environment

| Item | Detail |
|---|---|
| Lab machine | Ubuntu 26.04 LTS VM in VirtualBox (4 GB RAM, 2 CPUs, 40 GB disk) |
| SAST | Semgrep 1.189.0 with the `p/owasp-top-ten` and `p/javascript` rule sets |
| SCA | Trivy 0.77.0 (`trivy fs`, vulnerability scanner, HIGH and CRITICAL only) |
| Target | OWASP Juice Shop source code (shallow clone from GitHub) |
| Reporting | Python script for CSV conversion, Excel for triage |

## What I did

1. Built a fresh Ubuntu VM
2. Ran Semgrep on the source code: 182 rules across 1,220 files produced 43 findings.
3. Ran Trivy on the dependencies: 65 HIGH and CRITICAL entries. This count includes duplicates, because some libraries appear in more than one version.
4. Converted both outputs to CSV with `convert_results.py` so they could be sorted and filtered.
5. Triaged 10 findings (5 per tool) in `juice-shop-triage.xlsx`. For each one I recorded the location, the tool's own severity label, a plain-English risk, whether it is a true positive, and a fix.

## Highlights from the triage

- **Two findings connect.** Trivy flagged an outdated JWT library (`jsonwebtoken 0.1.0`) whose token checks can be bypassed. Semgrep found the key that signs login tokens hardcoded in `lib/insecurity.ts`. Together, an attacker could forge a login token and act as another user.
- **Not every flag is a real risk.** Semgrep flagged shell injection in a GitHub Actions workflow. The code pattern is unsafe, but automatic runs only trigger on trusted branches and manual runs need write access, so I rated the practical risk low. I also noted that this one is not a planted challenge.
- **Some findings have no easy fix.** The `marsdb` library has a command injection flaw and no patched version, so the recommendation is to replace or remove it.

## Repository contents

| File | What it is |
|---|---|
| `convert_results.py` | Converts the Semgrep and Trivy JSON output into CSV files |
| `results/juice-shop-triage.xlsx` | My triage of 10 findings |
| `results/semgrep.json`, `semgrep.txt`, `semgrep_findings.csv` | Raw and converted SAST results |
| `results/trivy.json`, `trivy.txt`, `trivy_findings.csv` | Raw and converted SCA results |

## Limitations

- Juice Shop is deliberately vulnerable, so most findings are intentional. The "true positive" column reflects that, and I marked where I matched a finding to a known challenge and where I could not confirm it.
- This was static analysis only. I did not run the app or test whether each flaw can actually be exploited.
- Semgrep skipped 2 files over 1 MB and 163 files matched the project's `.semgrepignore`, so coverage is not complete.
- I used the free Semgrep rules only.

## What I would do next

- Run the app in an isolated container and confirm a few findings with a dynamic scan (DAST).
- Add a pipeline step that fails a build on new CRITICAL findings.
- Compare results against a second SAST tool to look at false positives.
