# Martin Language Keywords and Command Vocabulary

This document outlines the foundational English-based keywords and command vocabulary for the Martin programming language. These keywords are designed to be human-readable, expressive, and align with Martin's intent-driven and declarative-first philosophy, minimizing boilerplate and reducing heavy symbol dependency.

The vocabulary is structured around the core structural concepts and common actions within system orchestration, application development, and AI system design.

## Core Structural Concept Keywords

These keywords define the fundamental building blocks of any Martin project.

*   `Project`: Declares a top-level project container.
*   `System`: Defines a collection of modules, agents, and flows.
*   `Module`: Declares a self-contained, reusable unit of functionality.
*   `Agent`: Defines an autonomous entity with goals and capabilities.
*   `Flow`: Specifies a sequence or orchestration of operations.
*   `Interface`: Declares a contract for interaction between components.
*   `Memory`: Defines storage and data management units.
*   `Process`: Declares an active execution unit or task.
*   `Output`: Specifies how results are presented or consumed.
*   `Deploy`: Manages deployment, provisioning, and scaling.
*   `Use`: Indicates a dependency or inclusion of another component (e.g., `uses Module "Logger"`).
*   `Contain`: Specifies a component that is part of a larger structure (e.g., `contains Agent "Scheduler"`).
*   `Expose`: Makes an interface function or event public (within an `Interface` or `Module`).
*   `Return`: Specifies the output value of a function.

## Action and Control Flow Keywords

These keywords are used to define behaviors, logic, and control the flow of execution.

*   `Create`: Initiates the creation of a new instance or resource.
*   `Define`: Used to declare or specify attributes for a component.
*   `Configure`: Sets specific parameters or settings for a component.
*   `Start`: Initiates a process or system.
*   `Stop`: Halts a running process or system.
*   `Pause`: Temporarily suspends a process.
*   `Resume`: Continues a paused process.
*   `Run`: Executes a command, process, or script.
*   `Execute`: Synonym for `Run`, for clarity in specific contexts.
*   `Call`: Invokes a function or procedure.
*   `Send`: Transmits data or messages.
*   `Receive`: Waits for and accepts incoming data or messages.
*   `On`: Defines an event handler (e.g., `on event "UserClick"`).
*   `If`: Conditional statement.
*   `Else`: Alternative path for conditional statement.
*   `For`: Iteration over a collection (declarative iteration where possible).
*   `Each`: Used with `For` for clarity (e.g., `for each item in list`).
*   `While`: Loop condition.
*   `Wait`: Pauses execution for a specified duration or until an event.
*   `Log`: Records information for debugging or monitoring.
*   `Monitor`: Observes the state or performance of a component.
*   `Notify`: Triggers an alert or message.
*   `Set`: Assigns a value to a variable or property.
*   `Get`: Retrieves a value from a variable or property.
*   `Require`: Specifies a mandatory dependency or condition.
*   `Ensure`: Guarantees a certain state or outcome.

## Descriptive and Property Keywords

These keywords provide context, attributes, and metadata for components.

*   `Description`: Provides a human-readable explanation of a component.
*   `Type`: Specifies the data type or category of a component/variable.
*   `Name`: Identifies a component.
*   `Alias`: Provides an alternative name.
*   `Version`: Specifies the version of a component.
*   `Author`: Identifies the creator.
*   `Goal`: Defines an objective for an Agent.
*   `Capability`: Describes what an Agent can do.
*   `Behavior`: Defines the actions an Agent takes in response to events.
*   `Argument`: Specifies a parameter for a function or command.
*   `Property`: Defines an attribute of a component.
*   `Value`: Assigns a specific value.
*   `Source`: Specifies the origin of data or a component.
*   `Target`: Defines the destination for deployment or action.
*   `Condition`: Specifies a prerequisite or state.
*   `Priority`: Ranks the importance of a goal or process.
*   `Schedule`: Defines timing for processes.
*   `Every`: Used with `Schedule` (e.g., `every 5 minutes`).
*   `At`: Specifies a particular time.
*   `From`: Specifies a starting point.
*   `To`: Specifies an ending point or destination.
*   `With`: Introduces additional parameters or attributes.
*   `As`: Renames or casts a type.
*   `Into`: Specifies the target for an operation.
*   `Except`: Excludes specific items.
*   `Only`: Includes only specific items.
*   `Optional`: Marks an argument or property as not mandatory.
*   `Secure`: Specifies security requirements (e.g., `secure memory handling`).
*   `Adaptive`: Indicates dynamic behavior (e.g., `adaptive UI`).
*   `Multi`: Denotes multiple instances or processes (e.g., `multi-process scheduling`).
*   `Assisted`: Implies AI involvement (e.g., `AI-assisted task management`).
*   `Public`: Specifies visibility.
*   `Private`: Specifies restricted visibility.

## Data Type and Literal Keywords

Basic data types and literal values.

*   `Text`: String data type.
*   `Integer`: Whole number data type.
*   `Float`: Floating-point number data type.
*   `Boolean`: True/False data type.
*   `Binary`: Raw binary data.
*   `List`: Ordered collection.
*   `Map`: Key-value collection.
*   `True`: Boolean literal.
*   `False`: Boolean literal.
*   `Null`: Absence of a value.

## Orchestration and System Management Keywords

Keywords specifically for managing complex systems, deployments, and resources.

*   `Resource`: Defines system resources (CPU, Memory, Network).
*   `CPU`: Central Processing Unit resource.
*   `Memory`: RAM resource.
*   `Network`: Network resource.
*   `Storage`: Disk storage resource.
*   `Cluster`: Defines a group of machines.
*   `Node`: A single machine in a cluster.
*   `Service`: A deployed application or component.
*   `Scale`: Adjusts the number of instances.
*   `Up`: Increases scale.
*   `Down`: Decreases scale.
*   `Health`: Checks the status of a component.
*   `Metric`: Defines performance or operational data points.
*   `Event`: Declares a system event.
*   `Alert`: Defines an alert condition.
*   `Policy`: Defines rules or guidelines for behavior.
*   `Strategy`: Defines an approach for deployment or scaling.
*   `Rollback`: Reverts to a previous state.
*   `Snapshot`: Captures the current state.
*   `Authenticate`: Verifies identity.
*   `Authorize`: Grants permissions.
*   `Encrypt`: Applies encryption.
*   `Decrypt`: Removes encryption.
*   `Hash`: Computes a hash value.

This list is a starting point, designed to be expandable. The exact count will evolve, but the principle of clear, English-based commands will remain central to Martin's design.