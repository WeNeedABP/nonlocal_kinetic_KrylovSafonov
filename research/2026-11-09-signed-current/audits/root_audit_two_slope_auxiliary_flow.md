# Root audit of the two-slope stable auxiliary flow

Date: 2026-11-09 UTC. Auditor: `/root`.

Frozen source: TSA v2, `notes/two_slope_stable_auxiliary_flow_and_energy_interface.md`,
blob `8fb435cafe4fab800edaa3892540d08d269b0fa7`.

Verdict: **CHECKED as a positive auxiliary and physical-common-generator
construction.** The coefficient energy and infinite-mark alignment
remain separate open obligations.

The characteristic exponent is an integral of symmetric stable
exponents, hence gives a probability convolution. Frequency rescaling
and the two distinct slopes give full phase coercivity and the claimed
positive-age density bound. Differentiation of the transported Fourier
multiplier gives `xi dot partial_eta F_h`; integrating the derivative
along each slope gives the two endpoint symbols in TSA7. The identity
extends through the zero of a frequency line for every `sigma>0` by
absolute continuity of the restricted power function.

Subtracting `sum a_i/zeta_i` from the original constant vertical lower
part and adding the corresponding endpoint oblique generators gives
TSA10. Every coefficient is nonnegative under TSA9. Its oblique rates
are `1/zeta_i` times those in the auxiliary generator, proving actual
Lévy-measure domination, not merely a quadratic Fourier comparison.
The remaining physical row stays at its original source in TSA11.

The two-solution Pearson identity in TSA15 has the correct full
source-weighted squared difference. The second segment in TSA16
changes the source weight to `P(z'-D_1 c_1 w)` after translation.
Thus Fourier coercivity does not remove the receiving-prior problem.
No full-tail kernel moderation is supplied or needed for the checked
claims.

Root identified a sign typo in the comparison construction in v1;
the author preserved that version and corrected v2 before this audit.
With TSA6's convention, the signed Lévy density of the commutator is
`+w dot grad_y nu_F`. This follows by integrating the Fourier sine
term by parts. For a line-supported kinetic measure it yields exactly
`(delta_(y+zeta h w)-delta_y)/zeta`, agreeing with TSA8. For the
full-dimensional elliptic stable mixture the same directional
derivative changes sign away from the vertical plane, where the
original vertical generator supplies no compensating measure. The
non-Markov conclusion is valid with the repaired sign.

The local Gaussian motivation was checked directly in Section 7 of
Loher--Mooney--Mouhot--Niebel--Silvestre--Zhu,
https://arxiv.org/html/2610.13921v1 . No nonlocal regularity theorem
is imported from that source. TSA's two-slope jump algebra is verified
above on its own definitions.
