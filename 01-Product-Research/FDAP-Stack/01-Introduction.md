## FDAP Stack 
The FDAP stack is an open-source, columnar data architecture made up of Flight, DataFusion, Arrow, and Parquet—all Apache Software Foundation projects—used to build fast analytical engines and databases without reinventing query optimizers or storage formats.

### The four layers

• Flight (wire): Apache Arrow Flight is a gRPC-based network protocol (including Flight SQL) that streams Arrow record batches across services without row-based serialization overhead.
• DataFusion (execution): A vectorized, extensible SQL/analytics query engine (commonly used in Rust) that handles planning and execution over columnar data.
• Arrow (memory): Apache Arrow defines the standardized in-memory columnar layout so operators and libraries can share data with minimal copying or conversion.
• Parquet (disk / interchange): Apache Parquet provides compressed, columnar storage on disk or object stores (and pairs well with table formats like Apache Iceberg) for interoperability with external tools.

### Use Cases 
• No format translation tax: Keeping one columnar mental model from storage to network to execution avoids repeated row/column conversions.
• Ecosystem interoperability: External engines—such as DuckDB, Spark, Snowflake, pandas, or BI clients—can read Parquet or speak Flight SQL without bespoke connectors.
• Lower build cost & shared governance: Teams spend engineering cycles on domain logic (like time-series compaction or indexing) rather than building a database core from scratch.

### Real World Use Case Scenario 
InfluxDB 3 is built in Rust and the FDAP stack—Flight, DataFusion, Arrow, and Parquet—leveraging Apache-backed technologies to efficiently ingest, store, and analyze time series data at any scale.

The stack’s central idea is to use a shared columnar model across components, reducing conversion overhead and letting engineers focus on workload-specific features rather than rebuilding query infrastructure.

**FDAP is presented as a reusable, open foundation for analytics—not only time series.**