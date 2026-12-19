# Contributing

Use fictional fixtures only. Do not attach real resumes, contact information, recruiter messages or application records to issues or tests.

Run `python -m unittest discover -s tests -v` and `python scripts/package.py` from the repository root. Runtime requires Python 3.10+. Add tests for state invariants and meaningful failure cases. Review behavioral scenarios in docs/behavioral-cases.md with the actual skills; a string match is not a model-quality test.

Keep verification semantics stable. A schema/checklist change needs migration logic and tests before changing schema_version. Maintain relative sibling skill references; users must install the full bundle. Never add runtime dependencies, telemetry, remote storage, lifecycle hooks or third-party code without a concrete need, license review and corresponding documentation.

Record platform versions and observed results in docs/verification.md. Do not call a platform supported just because its manifest validates. Review release ZIP contents and rerun installation smoke tests before release. Public publishing requires the maintainer's separate decision.
