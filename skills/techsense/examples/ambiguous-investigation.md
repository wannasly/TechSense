# Example — Ambiguous Investigation

## BAD INSTINCT
Symptom: "The connection drops sometimes."

Agent reads networking code broadly, decides the proxy timeout is the cause, and changes timeout values without reproduction.

## WHY IT FAILS
Intermittent behavior has multiple plausible causes and source plausibility is not proof.

## BETTER BEHAVIOR
Observations: disconnect is intermittent; logs show three different failure paths.

Hypotheses:
1. upstream timeout;
2. local process restart;
3. DNS resolution failure.

Choose the cheapest discriminating evidence: correlate disconnect timestamp with process lifetime and error category before changing code. If process lifetime disproves H2 and logs reproduce DNS failures, narrow to H3 and then inspect the exact resolver path.

## ADAPTATION PRINCIPLE
Form a small set of hypotheses first; spend tool calls on evidence that changes which hypothesis survives.
