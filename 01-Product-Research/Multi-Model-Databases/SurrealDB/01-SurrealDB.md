## SurrealDB 

**SurrealDB** is a multi-model database that keeps documents, graphs, vectors, text, time series, geospatial values and relational tables in one engine. One query language reads and writes across all of them inside a single transaction, and the same database runs embedded in an application, on one server, or across a cluster. It is written in Rust and ships as a single binary.

**SurrealDB Agent Memory, a memory and knowledge layer for AI agents built on the database.**

## One query language
SurrealQL keeps the shape of SQL and adds the traversals, similarity functions and nested access the other models need. If you already write SELECT, CREATE, UPDATE and DELETE, you can start straight away, then pick up arrow syntax for graph paths and dot notation for nested fields.

Schema strictness is yours to set. A schemaless table accepts any record, which suits early development. A schemafull table stores only the fields you define, with types and assertions enforced on write. You can tighten a table later without rewriting the data.

Three other interfaces reach the same data. GraphQL schemas are generated from your tables, the REST API covers queries and key-value access over HTTP, and DEFINE API publishes your own HTTP endpoints written in SurrealQL.