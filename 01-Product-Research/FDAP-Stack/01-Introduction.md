## FDAP Stack 
The FDAP stack is an open-source, columnar data architecture made up of Flight, DataFusion, Arrow, and Parquet—all Apache Software Foundation projects—used to build fast analytical engines and databases without reinventing query optimizers or storage formats.

### The four layers

• Flight (wire): Apache Arrow Flight is a gRPC-based network protocol (including Flight SQL) that streams Arrow record batches across services without row-based serialization overhead.
• DataFusion (execution): A vectorized, extensible SQL/analytics query engine (commonly used in Rust) that handles planning and execution over columnar data.
• Arrow (memory): Apache Arrow defines the standardized in-memory columnar layout so operators and libraries can share data with minimal copying or conversion.
• Parquet (disk / interchange): Apache Parquet provides compressed, columnar storage on disk or object stores (and pairs well with table formats like Apache Iceberg) for interoperability with external tools.


