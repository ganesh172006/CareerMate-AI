# AI concepts implemented

## First-Order Logic
A predicate names a relation and its arguments name entities or variables. `parent(Ram,Sita)` is a ground atom; `parent(X,Y)` is a pattern with variables. A rule `p(X) AND q(X) -> r(X)` states that any substitution satisfying both premises supports the conclusion.

## Unification
Robinson unification finds substitutions that make two terms identical. The implementation checks predicate names and arity, recursively unifies arguments, follows existing substitutions, and uses an occurs check to reject cyclic terms such as X = f(X).

## Forward chaining
The engine repeatedly matches every rule premise against known facts, applies the resulting substitutions to the conclusion, and adds new ground facts until a fixed point or round limit. Each newly derived fact records its rule and substitution.

## Backward chaining
The engine starts with a goal, checks matching facts, then tries rules whose conclusion unifies with the goal. It recursively proves each premise. A depth limit and ancestor-goal guard prevent runaway recursion.

## Resolution
The resolution endpoint uses goal-directed SLD resolution for function-free/ordinary Horn-rule examples: it resolves a selected positive goal against a fact or rule head, replacing it with that rule's body. A successful derivation corresponds to refuting the negated goal and reaching the empty goal set. This is not a general arbitrary-clause resolution prover; disjunctions and arbitrary CNF input are outside this project's supported format.

## NOT PROVED versus FALSE
NOT PROVED means the implemented search did not find a derivation. In an incomplete knowledge base or bounded proof procedure, absence of proof does not prove the negation.

## Intent and dialogue
Intent recognition uses transparent phrase patterns and topic identification, not an external model. DialogueManager tracks current topic, previous question, last code example and example count to support follow-ups.
