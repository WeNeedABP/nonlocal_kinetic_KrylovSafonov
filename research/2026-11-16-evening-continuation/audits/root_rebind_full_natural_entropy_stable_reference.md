# Root rebind of NME26 after stable-reference clarification

Date: 2026-11-17 UTC. Reviewer: /root.
NME26 v2: 1d9511906b8095b536f55a7a3b620685c9b53f1a.
Original v1: 75b33d8e8b1f2a0f8e560e155166d711ee565f85.
Original separate audit: b87dfda666b2f75f91ed18795e77b0d61a6ad2ee.

Root retrieved the full v2 and compared its exact text with the v1
already read. Reversing only the version-header change and deleting
the added stable-reference paragraph gives byte-for-byte equality.

The paragraph explicitly defines nu_d(dw)=|w|^(-d-sigma)dw and states
that Q is its multiplier, so Q nu_d is the actual full jump measure.
This matches NML/NLA and the convention used in every generator and
moment calculation. It changes no hypothesis, formula or estimate.

The complete original written audit therefore binds the same
mathematics in v2. Its inverse-pressure production, drift sector,
ridge term and heat identity retain their exact stated scopes.
Subsequent HMP, RIP and LME pay further terms separately; this
notation-only update does not itself assert an integrated uniform
zero-noise budget or a solution of the target.

Verdict: NO_GAP_FOUND, notation-only rebind. The original note and
audit remain preserved. Internal written audit, not formal verification
or outside expert certification.
