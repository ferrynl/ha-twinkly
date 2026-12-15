# Security policy

Security fixes are delivered in the latest stable Christmas Control Center and the latest Home Assistant beta.

Report suspected vulnerabilities privately through [GitHub Security Advisories](https://github.com/ferrynl/ha-twinkly/security/advisories/new). Include the affected version, the affected component and enough detail to verify the issue. Remove tokens, device credentials and private Home Assistant data from attachments.

Please keep reports private while the issue is being investigated and a fix is prepared.

## Release evidence

The release workflow runs Gitleaks, Bandit (high severity), the repository's Semgrep rules, browser tests and the native test builds before publishing. The Semgrep rules check certificate verification, credential logging and direct returns of the private provider store. They cover a small set of code patterns. CodeQL and Scorecard run separately on a weekly schedule or by manual dispatch.

For each tested architecture, look for the Actions artifact named `container-review-<base version>-<commit>-<architecture>`. It contains CycloneDX inventories for both variants and Trivy vulnerability reports for the stable (18489) and beta (18491) test images. Check the actual job outcome and the matching commit. A report can exist for a failed build. The separate stable publishing job checks the exact image before pushing. Security Center's distribution reports come from the downstream app store repository.

Home Assistant backups can include sensitive configuration, bridge credentials and room photos. Use encrypted backups and restrict access to restored copies. Do not attach backups, credentials, photos or private mapping exports to issues. A wall export includes device identifiers and positions.

Before signing off on a release, record the hardware acceptance results and the owner's external audit separately. Local tests cannot establish either outcome.
