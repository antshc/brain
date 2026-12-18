# Application Orchestration

Application services, command handlers and process managers coordinate use cases across domain objects and external system interfaces. They manage operation ordering, transaction boundaries and workflow progress without absorbing domain rules or infrastructure mechanics.

Keep each use case cohesive. Use a process manager when coordination spans independent transactions or durable asynchronous steps; avoid extra orchestration layers for trivial operations.
