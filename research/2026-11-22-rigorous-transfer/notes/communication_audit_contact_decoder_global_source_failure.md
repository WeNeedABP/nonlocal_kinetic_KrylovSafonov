# Audit of the smooth contact decoder's global source failure

Date: 22 November 2026. Auditor: `/root/original_communication`.
Identifier: **SCF35 independent audit**.
Verdict: **NO_GAP_FOUND in the stated quantitative exclusion**.

This review is against SCF35,
`challenge_contact_decoder_global_source_failure.md`, exact
`bbe5bd4f97f0c4e43b43baf0432c2229b94b6dd1`. Its inputs are DSC35
`1680dbf9ef9f46b640be81326931a421b8f676c1`, SCE35
`97f0597103c6fe766f2757bd6a01f643a15a941e`, and SNC35
`a41c7a0512074cbad2e149b703d8aaf1fd68ce36`. The relevant exact cap,
time extension, complementary-field, and off-carrier characteristic
sections of all three inputs were read for this audit. This review
does not independently certify all other SCE/SNC law and contact claims.

## Checks

1. Both cap constructions have amplitude at most C q_f r^2 and
   velocity gradient at most C q_f r, uniformly in the tiny contact
   smoothing width eta. The SNC additional bump has derivative
   b r^2 O(1/r)=O(r). The time partition uses at most two cap terms
   and velocity multipliers of absolute value at most two, so it does
   not introduce an inverse time-window factor into this velocity
   estimate. The cap bounds hold on the complete velocity exterior.

2. Differentiating the exact logarithmic formula gives precisely F1's
   displayed three terms. The cap lower bounds and the fixed product
   c_prod keep all logarithms and reciprocal factors bounded. The
   decoder has global velocity gradient C/(r rho), including its
   fixed-width attachment to the exterior spatial code. Thus both
   modified G_i have the claimed global Lipschitz constant independently
   of eta.

3. For sigma<1, integrating min(D|w|,1) against the entire original
   upper row bound gives C D^sigma. The small and large mark integrals
   are finite. No cancellation, receiver symmetry, regularity of the
   row, or discarded tail is used.

4. At the same literal characteristic as DSC, the old and new cell
   coordinates are respectively (y,z)=(a_1,-a_1) and (a_1,0). The
   clean bump is absent, the indicated forecast plane has priority,
   and the time boundary window has ended at both endpoints. Hence
   chi is exactly one and zero there. Replacing a plateau value one
   by its cap changes either endpoint by at most C q_f r^2, so the
   fixed loss F3 is valid for both SCE and SNC. The cap interpolation
   in time cannot change that amplitude conclusion.

5. Dropping the nonnegative birth and using the global collision
   upper bound yields a constant lower bound on YG_0 almost
   everywhere. Its continuity extends the bound pointwise inside
   the original source domain before integrating the characteristic.
   Consequently the proof does not evaluate a chosen representative
   of the measurable original row on a null set.

6. The exact scales give omega=C_R^(-1) Delta^402,
   D<=C_R Delta^(-201), and q_f r^2=Delta^(33/16).
   Thus omega D^sigma tends to zero in the declared sigma range,
   whereas the endpoint loss stays bounded below. The necessary
   source error is at least c/omega and cannot be a structural
   constant times alpha=Delta^(1/4).

## Scope

The result quantitatively excludes a global native positive-birth source
inequality for these specific smooth contact codes. It remains compatible
with their small source action along their own particular laws. It is
neither a counterexample to the exact target nor a proof that arbitrary
finer velocity encodings must have the same defect. In particular, the
collision bound is tied to the stated global velocity Lipschitz control.

