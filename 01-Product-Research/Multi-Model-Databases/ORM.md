## ORM (Object-Relational Mapper)

An ORM (Object-Relational Mapper) lets you work with a SQL database using normal code, such as objects and functions, so you don't have to write SQL by hand.

### The translator analogy 
Imagine a database that only speaks "SQL", a strict language like SELECT * FROM users WHERE age > 15;. 

Your app is written in something like TypeScript or Python. **An ORM sits between them as a translator.**

You write something like db.user.findMany({ where: { age: { gt: 15 } } }). 
The ORM turns that into the SQL, sends it to the database, and hands the results back as ordinary objects in your language.

### Why people use one

* Less SQL typing: Common tasks such as create, read, update and delete become short function calls.

* Fewer mistakes: Your editor can autocomplete column names and flag typos before the app runs.

* Table changes are tracked: Many ORMs include migrations, which are scripted, versioned changes to your tables, such as adding a column.

* Easier to switch databases: The same code can often run on different SQL databases.

### The downsides
Complex queries can be awkward to express, or the ORM can generate slow SQL behind your back. You still need to understand SQL to debug problems.