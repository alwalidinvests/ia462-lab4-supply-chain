# IA 462 Lab 4 — Dependency Management & Software Supply-Chain Security

## 1. Project Overview

This repository contains a Python Flask application packaged into a Docker container and secured using software supply-chain security practices. The purpose of this lab is to demonstrate how dependency pinning, vulnerability scanning, automated security workflows, and GitHub repository protections can reduce the risk of introducing vulnerable or malicious software into an application.

The project uses GitHub Actions to automate Docker image builds, vulnerability assessments, Software Bill of Materials (SBOM) generation, and dependency auditing. GitHub Dependabot and Dependency Review provide additional protections against insecure dependency changes.

## 2. Supply-Chain Security Controls

### Dependency Pinning

The application uses exact Python dependency versions in requirements.txt. A requirements.lock file was generated with pip-compile --generate-hashes to record resolved dependencies and package hashes.

The Dockerfile also references the Python 3.11 slim base image using a SHA-256 digest instead of relying solely on a mutable image tag.

These controls improve build reproducibility and help prevent unexpected dependency changes. Hash verification also provides integrity protection for downloaded Python packages.

### GitHub Dependency Security

The following repository protections were configured:

- Dependency graph to identify software dependencies.
- Dependabot alerts to identify known vulnerable dependencies.
- Dependabot security updates to propose vulnerability fixes.
- Secret scanning and push protection to reduce accidental credential exposure.
- Dependabot configuration for weekly Python, Docker, and GitHub Actions dependency updates.

These features support continuous monitoring of the repository's software supply chain.

### GitHub Actions Security

GitHub Actions dependencies are referenced using full commit SHA values rather than floating version tags.

This practice reduces the risk of unexpected changes to third-party workflow actions. The repository also uses branch protection rules and security checks to control changes proposed through Pull Requests.

### Automated Vulnerability Scanning

The GitHub Actions security pipeline includes four jobs:

| Job | Purpose |

| Build Docker Image | Builds the containerized Flask application |
| Vulnerability Scan (Trivy) | Examines the image for known security vulnerabilities |
| Generate SBOM (Syft) | Creates an SPDX software inventory |
| Python Dependency Audit (pip-audit) | Examines Python dependencies for known vulnerabilities |

During testing, the original Flask and Werkzeug dependency versions produced vulnerability findings. After updating the dependencies and regenerating the lock file, the local pip-audit check reported no known vulnerabilities.

The Docker image scan continued to identify HIGH-severity vulnerabilities in underlying Debian packages and Python packaging components, including OpenSSL, libzstd, and bundled dependencies. The Trivy job therefore returned a failure status under the configured security policy.

This demonstrates an important distinction: an automated security check can execute correctly while failing because it detects an actual security risk. The remaining image vulnerabilities require remediation and verification.

Syft was used to generate software inventories in three formats:

- SPDX JSON — `sbom-local.spdx.json`
- CycloneDX JSON — `sbom-local.cdx.json`
- Human-readable table — `sbom-local.table.txt`

These files are stored in the `sboms/` directory.

An SBOM provides visibility into the software packages and components included in an application or container image. This information supports vulnerability identification, dependency tracking, incident response, and software supply-chain analysis.

A separate SBOM was also exported through GitHub's Dependency Graph.

## 3. Vulnerable Dependency Demonstration

To demonstrate automated dependency protection, a temporary Git branch was created with intentionally vulnerable versions of Flask and Werkzeug.

The versions used for this demonstration were:


flask==2.0.0
werkzeug==2.0.0


The changes were submitted through Pull Request #9, titled *test: introduce vulnerable Flask 2.0.0 to prove gate blocks it*.

GitHub Dependency Review identified two vulnerable packages and reported HIGH-severity security findings. The Python dependency audit also failed, demonstrating that the automated security checks identified the insecure changes.

The Pull Request was closed without merging, preserving the updated dependencies on the `main` branch.

This demonstration illustrates how automated dependency analysis and Pull Request checks help prevent vulnerable dependencies from entering an application.

## 4. Reproducing the Vulnerable Pull Request Demonstration

The following procedure describes how to reproduce the dependency security test in an isolated test branch.

1. Create a new branch from the protected `main` branch.
2. Modify `requirements.txt` to use `flask==2.0.0` and `werkzeug==2.0.0`.
3. Regenerate `requirements.lock` using `pip-compile --generate-hashes`.
4. Commit and push the changes to GitHub.
5. Open a Pull Request targeting `main`.
6. Examine the Dependency Review and Python Dependency Audit results.
7. Capture evidence of detected vulnerabilities and failed security checks.
8. Close the Pull Request without merging the vulnerable dependency changes.

Intentionally vulnerable versions should remain isolated to the demonstration branch and should not be introduced into the protected application.

## 5. Security Analysis and Lessons Learned

This lab demonstrates that software supply-chain security requires multiple complementary controls.

Dependency pinning and package hashes improve reproducibility and integrity, but they do not guarantee that packages are free from vulnerabilities. Automated vulnerability scanning is therefore necessary to identify known weaknesses.

The dependency demonstration showed that GitHub can detect vulnerable software changes before they are merged. The Trivy findings also demonstrated that securing application dependencies alone is insufficient when the underlying container image contains vulnerable system components.

Combining dependency management, automated security scanning, SBOM generation, GitHub Actions security, and Pull Request protections provides stronger visibility and control throughout the software development lifecycle.

## 6. Course References

IA 462 — Week 8: Dependency Management & Version Control for GitHub

Relevant lecture topics:

- Pinning vs. Floating Dependencies
- GitHub Dependency Security Tools
- Dependency Confusion & Supply Chain Attacks
- Securing Dependencies in GitHub Actions
- Software Bill of Materials (SBOM)
- Integrating Dependency Scanning into CI/CD
- GitHub's Dependency Review Action
