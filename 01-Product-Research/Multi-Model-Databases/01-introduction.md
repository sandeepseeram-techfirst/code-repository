### Multi-Model Databases & Abstractions
It groups databases that combine several data models in one engine, along with tools that put a unified or typed layer over an underlying database.

* Native multi-model engines: SurrealDB, ArangoDB and OrientDB support several models, such as document, graph and relational, in one engine.

* Postgres-based layers: Gel, Xata and CedarDB build on PostgreSQL or stay compatible with it. They add typing, branching, or combined transactional and analytical workloads.

* Compatibility and abstraction layers: FerretDB gives a MongoDB-style interface over another backend, and Prisma is an ORM over SQL databases.

* Versioned data: Dolt, hosted by DoltHub, applies Git-style workflows to data. 