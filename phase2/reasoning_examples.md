# Reasoning Examples

The compact knowledge base contains 43 facts and 12 parameterized Horn rules.

## Java

Facts:

- `uses(Java,Bytecode)`
- `executes_on(Bytecode,JVM)`
- `language_type(Java,Object_Oriented)`

Rule:

`uses(Language,Bytecode) AND executes_on(Bytecode,JVM) -> runs_on_jvm(Language)`

For `Language = Java`, the rule can derive `runs_on_jvm(Java)`.

## Interview preparation

Facts include:

- `includes(Interview_Preparation,Technical_Interview)`
- `includes(Interview_Preparation,Aptitude)`
- `includes(Interview_Preparation,HR_Interview)`
- `requires(Technical_Interview,DSA)`
- `requires(Technical_Interview,DBMS)`

Rules:

- `includes(Interview_Preparation,Area) -> covers(Interview_Preparation,Area)`
- `requires(Technical_Interview,Skill) -> important_for(Skill,Technical_Interview)`

The chat response for a topic contains only its relevant facts and rules. Proof traces are available separately through the Logical Reasoning page.
