# Example — Architecture Decision

## BAD INSTINCT
List five possible architectures and ask the user to choose because all are "valid."

## WHY IT FAILS
The agent avoids the engineering judgment it was asked to provide.

## BETTER BEHAVIOR
Context: existing settings are persisted in one JSON model; new routing targets must remain backward compatible.

Candidate A: extend the existing rule model with a discriminated target kind and migrate old entries.
Candidate B: create separate independent arrays for process/domain/IP rules.
Candidate C: build a generic expression language.

Reject C as unjustified complexity. Choose A over B because ordering and shared actions remain one coherent rule system and migration can be explicit. Note that B becomes preferable only if target types later require fundamentally different lifecycle/ownership.

## ADAPTATION PRINCIPLE
Compare only serious alternatives, choose one, and state the condition that would invalidate the choice.
