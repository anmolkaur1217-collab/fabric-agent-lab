# Repo context
This repo holds Microsoft Fabric practice code: PySpark notebooks exported as .py files,
organized by medallion layer (bronze / silver / gold).

# Rules
- Use PySpark DataFrame API, not pandas, unless data is tiny.
- Never hard-code workspace IDs, lakehouse names or paths; use parameters.
- Table names: snake_case, prefixed by layer (bronze_, silver_, gold_).

# Fabric notebook conventions
- Parameters go in a parameters cell of plain variable assignments at the top.
  NEVER use notebookutils.widgets or dbutils (those are Databricks, not Fabric).
- `spark` and `notebookutils` are provided by the Fabric runtime; do not create or import them in notebooks.
- Put logic in functions that take `spark` as an argument so they can be tested locally.
- Notebooks live in /notebooks, never inside .github/.