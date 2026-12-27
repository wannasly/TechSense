# Example — Product Reframe

## BAD INSTINCT
User: "Add a Refresh button to the running-process selector."

Agent immediately adds a button.

## WHY IT FAILS
The request names a mechanism, but the underlying need is freshness: newly started processes should appear when the selector is used. A permanent manual control adds interaction cost.

## BETTER BEHAVIOR
Inspect how/when the selector opens and how expensive enumeration is. If safe and cheap, refresh the process list automatically on open. Keep manual retry only for error recovery if useful.

Decision: automatic refresh on selector open solves the actual need with less UI friction.

## ADAPTATION PRINCIPLE
Reframe a literal feature request only when repository/product evidence supports a simpler or higher-value behavior. Do not invent alternative product goals without evidence.
