# Security

Report vulnerabilities in the current release through [GitHub private reporting](https://github.com/wannasly/TechSense/security/advisories/new). Include a minimal synthetic example, affected version, operating system and impact. Keep real credentials, customer files and repository snapshots out of the report.

TechSense supplies instructions and optional local tools. Your agent controls shell access and approval settings. Review project scripts before running them.

- The snapshot helper reads local project metadata and can reveal file names.
- The scope helper reads Git-visible changed files and records paths, digests and symlink targets. Keep its temporary baseline private, outside the project. It cannot determine who changed a file or inspect ignored paths.
- The examples use disposable data. Run generated solutions in isolation.

Checksums verify the downloaded bytes against the published list. They do not authenticate the publisher independently.
