# Incident Report — AIE-W01-D01-T03

## Root-Cause Statement (<= 150 Words)
CI test collection failed at `tests/test_transform.py:1` with `ModuleNotFoundError: No module named 'transform'` when executing `from transform import normalise_email`. Although local execution reported `14 passed in 0.41s`, local runs passed only because `src/` was implicitly present on the developer's `PYTHONPATH` or an editable install existed on that laptop. In a clean CI runner using a `src/` layout, `transform` is not a top-level module; it belongs inside the `ingest` package (`ingest.transform`), and `pytest` lacked `pythonpath = ["src"]` configuration.

## Reproduction Steps (Clean Environment)
1. Clone the repository into a fresh directory without custom `PYTHONPATH`.
2. Create an isolated virtual environment without installing the package (`python -m venv .venv && .venv/bin/pytest`).
3. Observe `ERROR collecting tests/test_transform.py` with `ModuleNotFoundError: No module named 'transform'`.

---

## Form F-14 — Production Incident Report

| Field | Details |
| :--- | :--- |
| **Engineer** | Aleesha Nadeem |
| **Ticket / Date** | `AIE-W01-D01-T03` / 2026-12-02 |
| **Incident ID / Severity / Status** | `INC-W01-D01` / Medium / Resolved |
| **Detected / Mitigated / Resolved (PKT)** | 2026-12-02 14:00 PKT / 14:20 PKT / 14:45 PKT |
| **Incident Commander / Participants** | Aleesha Nadeem |
| **Summary** | CI test collection failed due to a bare import (`from transform import normalise_email`) incompatible with the `src/` package layout. Local tests passed due to implicit machine state, hiding the packaging defect. The import was corrected to `ingest.transform` and `pythonpath = ["src"]` was configured in `pyproject.toml`. |
| **Business Impact** | CI pipeline blocked pull-request verification for the ingestion repository; zero production data impact during initial service bootstrap. |
| **Timeline** | `14:00 PKT` — CI failed collecting `tests/test_transform.py` (`ModuleNotFoundError`).<br>`14:15 PKT` — Reproduced failure in clean isolated environment.<br>`14:30 PKT` — Updated module path to `src/ingest/transform.py` and fixed import.<br>`14:45 PKT` — Regression test verified passing in clean environment. |
| **Detection** | Automated `pytest` test collection in CI runner. |
| **Mitigation Steps and Effect** | Enforced package-qualified imports (`ingest.transform`) and configured `pyproject.toml` so `pytest` and `mypy` resolve `src/` deterministically on any machine. |
| **Root Cause** | Bare top-level import (`transform`) instead of `ingest.transform` in a `src/` layout without `pythonpath` configuration. |
| **Went Well / Went Poorly / Lucky** | **Went well:** Traceback pinpointed exact file and line (`tests/test_transform.py:1`).<br>**Went poorly:** Local environment state masked missing package path.<br>**Lucky:** Caught on Day 1 before downstream services depended on it. |
| **Action Items** | 1. Mandate `uv sync --locked` in quick-start and CI — Aleesha — 2026-12-02.<br>2. Require green GitHub Actions CI before PR merge — Aleesha — 2026-12-02. |