## What does each component do?

### Apache Arrow
Arrow is a columnar in-memory format. Every system that speaks Arrow represents a batch of records the same way in ram, which means data can pass between a query engine, a client library, and an analysis tool without anyone paying a conversion cost.

Columnar layout also suits how analytic queries actually read data. A query that touches three columns out of two hundred reads three columns, and modern CPUs can process those values in vectorized batches rather than row by row.

### Apache Arrow Flight
Flight is an RPC framework for moving Arrow data across a network. Because both ends already hold data in Arrow, a Flight transfer skips the serialize-and-deserialize step that dominates the cost of most database wire protocols.

Flight SQL adds a standard interface for submitting SQL and retrieving results, so a client written for one Flight SQL database works against another with minimal change. InfluxDB 3 exposes Flight SQL alongside HTTP APIs, which is how the Python, Go, Java, C#, JavaScript, and Rust client libraries all reach the same query path.

### Apache DataFusion
DataFusion is a query engine written in Rust that uses Arrow as its memory model. It handles SQL parsing, logical planning, optimization, and vectorized execution, and it exposes extension points at every stage.

Those extension points matter more than raw execution speed. Time series work raises planning problems a general SQL engine never has to solve. Overlapping data has to be deduplicated as it arrives, and time filters have to push deep enough into the plan to eliminate entire files before they are read. DataFusion lets InfluxDB supply its own operators and optimizer rules for that work while inheriting everything else. Andrew Lamb of InfluxData describes DataFusion as LLVM for databases. LLVM is the reusable compiler backend that Clang, Rust, and Swift are all built on, so the people designing those languages could focus on language design instead of writing an optimizer and code generator from scratch. DataFusion serves the same purpose for analytic systems. You bring the domain knowledge, and the framework handles the machinery every query engine needs.

### Apache Parquet 
Parquet is a compressed columnar file format that almost every analytic tool can read. Within the FDAP stack it serves as the interchange layer, the format you reach for when data needs to leave one system and be understood by another without an ETL pipeline in between.

Data exported from InfluxDB 3 as Parquet can be queried by Spark, DuckDB, Snowflake, Presto, or a pandas script, with no proprietary reader and no license attached to the files.

