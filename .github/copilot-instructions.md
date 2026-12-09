# Repo context
This repo holds Microsoft Fabric practice code: PySpark notebooks exported as .py files,
organized by medallion layer (bronze / silver / gold).

# Rules
- Use PySpark DataFrame API, not pandas, unless data is tiny.
- Never hard-code workspace IDs, lakehouse names or paths; use parameters.
- Table names: snake_case, prefixed by layer (bronze_, silver_, gold_).