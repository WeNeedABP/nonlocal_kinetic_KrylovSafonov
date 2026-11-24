# Independent audit of the stopped-carrier killing price and native fine age

Date: 24 November 2026 UTC. Auditor: `/root`.
Candidate: **SKM38**, `notes/reserve_stopped_carrier_killing_and_native_fine_scale.md`,
exact blob `044261889bbbe58b7f541ae43a11b56d286ec9c1`.
Outcome: **NO_GAP_FOUND in the explicitly stated identities and conditional implications**.
This is a written mathematical reconstruction, not formal verification.
No stopped selected-law construction or complete-current estimate is certified.

## Sources and scope

I read SKM38 completely and reconstructed its current from the full WCM38
definition, exact blob `907571e07a7901c9c772233e6f7481659d82c686`.
I fetched and read the complete FBO37 and JLD35 sources at exact blobs
`166b2fe9a732d3364fcf53deaa3ccc0375588b5e` and
`10ec603e4bd4e66118188500458521dd586da1cd`.
The source-feasible law, original native height construction, and revealed
observer hypotheses are declared inputs, with the scope inherited from the
sources identified in SKM. I do not infer a new selected law from them.

## Reconstruction

1. **Stopping and receiving location.** For the first original-height crossing,
   the actual overshoot has deficit at least `L/H`. Optional Dynkin for the
   nonnegative native deficit and the stated entrance-plus-forcing budget
   therefore gives killed mass at most `C M/L`. For any bounded smooth test,
   the stopped formula is the original full generator up to the stopping
   time, minus the test at the actual killed receiver. Consequently the
   weak equation is `d nu_i=A_q^*nu_i dt-K_i`, with the literal receiving
   death measure. It is not the censored generator. Additional exterior
   exits need a separate bound unless the native height plateau includes
   them, as the candidate says.

2. **The deletion price is uniformly bounded.** The WCM joint loss minus
   its unit baseline is nonnegative pointwise by weighted Young followed
   by `min_t[t^2+k(1-t)^2]=1/c`. Infimizing its positive linear integral
   proves monotonicity under adding tagged mass. Extending the smaller
   measure's optimal output decision and choosing the canonical source
   decision at every newly inserted phase gives insertion price
   `0<=Phi_i-1<=C_k-1`. Testing the larger measure with this decision yields
   the claimed finite deletion estimate, including an atom of simultaneous
   deaths. A positive approximation handles disappearance of a color.
   Thus both differential and finite killing costs are at most `C k M/L`.

3. **There is one covariance copy.** The target attached to a surviving
   immutable tag is the constant one-hot vector. Its complete measure
   current therefore consists of the insertion generator, the WCM
   covariance derivative once, and minus the receiving insertion price
   against `K_i`. There is no differentiated native-amplitude material
   term in this representation. This does not identify it with the WCM
   algebraic carrier `v_i^2 mu`, which has its own different current.

4. **The fine scale really is exponential in the height.** FBO14 gives
   `r_(2L)=exp[-(2L+C_*)/b_*]`; JLD6 independently gives Euclidean
   separation `d_L>=c exp[-C(L+1)]`. Actual surviving supports meet those
   low-height hypotheses. Their literal posterior marginals are
   submeasures of the Gaussian observations, so the same noise-moment
   argument applies. WCM's Brier-to-Moreau upper estimate retains the
   power `p`, producing the displayed `exp[-c p exp(-C_2 L) tau^(-1/sigma)]`
   bound. The candidate expressly requires uniform observer constants
   before varying parameters, which is essential.

5. **Integrating-factor arithmetic.** With `tau=T-t`,
   `d(tau^(-gamma)Z)=tau^(-gamma)dZ+gamma tau^(-gamma-1)Z dt`.
   Substitution of the conditional current gives SKM16 with the stated
   signs. The total death-mass bound alone yields the potentially large
   factor `tau_f^(-gamma)`. It supplies no temporal correlation of deaths.
   At fixed positive gamma and the certified fine age this upper bound
   grows exponentially in `L`; that is a failure of this proposed estimate,
   not a constructed native history that attains it.

6. **The conditional small-coefficient window is consistent.** If
   `k gamma->0` and `gamma |log p|->0`, then
   `L=sqrt(k/gamma)` satisfies `k/L->0` and `gamma L->0`.
   Taking `D=log(L/k)` in the exact fine-age formula makes the terminal
   exponential `exp(-D)=k/L`; the same integrating factor tends to one.
   The terminal gap and true killing price both tend to zero. The
   additional error measure still needs its own uniform bound on the
   same actual law. For gamma identically zero, one can directly take
   `L/k->infinity` without the displayed square-root parametrization.

## What remains open

The candidate does not prove a complete relative-current bound, a small
relative coefficient, or a source-feasible selected law for this stopped
functional. Neither bounded insertion price nor positivity of the joint
loss implies those statements. The nonlocal receiving generator remains
the full one, and a weighted death estimate stronger than the total mass
bound would also be a new mathematical input. These are substantive
unresolved obligations; the unrestricted target remains open.
