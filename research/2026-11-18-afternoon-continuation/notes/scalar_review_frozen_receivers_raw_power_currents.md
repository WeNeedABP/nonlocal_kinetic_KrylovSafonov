# Review of frozen true receivers and six raw-power auxiliary currents

**SC-FRP30-A1, 18 November 2026. Reviewer: /root/repository_identity.**

**Audited source:** FRP30 v2,
`90858e05e71aabf11913b07883b1a628c2ec0b0d`,
`notes/communication_frozen_true_receivers_raw_power_auxiliary_currents.md`.

**Outcome: NO_GAP_FOUND in the unweighted auxiliary upper-current theorem.**
The actual receivers are retained in their existing source/color components, and the proof uses only the upper physical row bound on the enlarged bookkeeping population. No lower ellipticity is assigned to its frozen records.

I checked the full v1/v2 delta: v2 adds the requested predictable sending-trace clarification and provenance. Its estimates are otherwise unchanged.

## 1. The sharper actual gate and receiver bounds

The clock has five nonnegative summands. K, gB_opt and gB_pred each have first moment O(alpha); J^- is controlled by O_*; J^+ has the actual hitting tail C alpha/u. A union bound therefore gives
P(C>u)<=C alpha/u for alpha less than u<=g/2. This removes the logarithm that would appear from applying Markov's inequality to the full clock's first moment.

Integrating that tail only up to 2kappa proves

\[
 E[C1_{\{C\le2\kappa\}}]
 \le C\alpha[1+\log(\kappa/\alpha)].
\]

The gate probability is O(alpha/kappa). Since kappa<=g/10, all live senders satisfy |H|<=2kappa<=g/5.

For any actual stopping event D, expansion of the fixed polynomial taper gives

\[
 E[\tau(H')1_D]\le P(D)+C\alpha/g.
\]

This is stronger than using Cauchy, and it needs only the already available raw moments.

At a stopping mark,

\[
 C'\le2\kappa+\Delta J^++\Delta J^-+gB_r(H_-,H').
\]

The actual stopped folded identity gives E H_S^+<=C alpha. A positive record increment can occur only at H'>0, where tau(H')<=1, so
Delta J^+ tau(H')<=H_S^+.
For the negative increment, the fixed raw moments give an O(alpha) weighted price. The optional work increment is paid by the exact higher Bregman inequality
tau(H')B_r<=C B_{r+m}
and the original mark compensation.

Thus the entire terminal receiving mass, including C'/kappa, is at most

\[
 C[\alpha/\kappa+p_{\rm bad}].
\]

No value of H' or C' has been clipped. Continuous gate crossings have C'=U<=2kappa and satisfy the same bound. Initial gate deaths use C_0=J_0^++J_0^- and the same raw moment argument; no positive-time mark formula is applied to the initial atom.

## 2. Correct predictable trace at the stopping mark

The v2 statement distinguishes the two meanings correctly:

* the actual marked integral uses the predictable sending indicator 1_{t<=S}, so its terminal original jump is included;
* the ordinary-time compensator can be written with 1_{t<S}, since the two indicators differ only on a dt-null graph.

This distinction is necessary. A literal post-jump indicator 1_{t<S} in the original marked sum would drop the terminal receiver. FRP v2 explicitly avoids that interpretation.

## 3. Frozen records and component bookkeeping

The actual receiving phase is continued by deterministic free flight, and H,C are frozen at their actual terminal values. In free coordinates X_t-tV_t is constant afterward.

Each A_i record remains A_i and each N_i record remains N_i. The immutable bit is unchanged. Therefore a death is not a source-label switch or a removal of its receiving mass. The true receiving clock increment remains an increase of the original N_i weight.

After freezing, the physical jump rate is zero and all native height/clock drift stops. Hence the enlarged row is in [0,Lambda], not [lambda,Lambda]. The source expressly forbids applying DFG lower coercivity to this enlarged population.

The total A mass stays bounded by the raw taper moments. The live N mass is paid by the truncated clock expectation, and the collected frozen N mass is paid once per path by the true receiving estimate. This proves the stated small added mass

\[
 e_\alpha\le C\left[
 \epsilon_s+{\alpha\over\kappa}
       (1+\log(\kappa/\alpha))+p_{\rm bad}\right]\to0.
\]

It is one bound for the entire collected population, not a sum of powers of individual death masses.

## 4. The noise-weight estimate for the six risks

For a positive monomial with weights (a,p,p), a=1-2p>=p, each first-variation pairing against an input-independent noise weight is bounded by weighted Hölder and conditional Jensen. Its moment exponent is 1/a or 1/p. Since a>=p, every required norm is bounded by the L^{1/p} noise norm.

Linear aggregates may overlap: each is still the observation of a finite weighted input measure independent of the auxiliary noise. Their masses are at most the total input mass, which is all the Hölder calculation requires.

For B_q terms,
B_q<=x^q+y^q and its partial derivatives are bounded above by those of x^q+y^q. The gradient of each F_2,F_5,F_6 is therefore dominated coordinatewise by a finite sum of gradients of the same three-factor monomials. This proves FRP (19).

The real moment condition M_seed>2d+1/p is sufficient. To justify it without requiring an integer moment above 1/p, split the normalized seed's total-variation sum into jumps of size at most one and greater than one. The large part is compound Poisson with rate O(zeta) and a finite 1/p-th jump moment; conditioning on the jump count gives its 1/p-th moment O(zeta). The bounded small jumps have all integer moments O(zeta), by the Poisson partition formula and their finite first absolute Lévy moment; interpolation gives the real 1/p moment O(zeta). Their sum has the same bound.

Thus the exact accumulated-seed transport is bounded by
C_p totalmass zeta^p/r
for every unsigned F_j, with the common amplitude cancellation of PST. No posterior density floor is assumed.

## 5. Positive native currents and the upper row bound

For one original live record, the held first-variation loss is exactly

\[
 \tau(H)[f_{A_i}+v(C)f_{N_i}],
\]

with a nonnegative coefficient. At fixed old C, the FNH power-hinge receiving remainder is therefore nonnegative for every original mark. The continuous C immigration and the true receiving Delta C birth are nonnegative as well.

A frozen record has none of these physical terms. It contributes only its actual observation-noise derivative. There is no fictitious stable jump current on that record.

The full inverse-kernel bound uses only nonnegativity, evenness and the upper bound Lambda of the live row. Its weighted live first-variation mass is at most the complete Euler mass F_j, so the claimed inverse error is bounded by
C L_0^{-sigma} E_j/r.
The source has the same Euler bound because
-tau'/tau<=C/g
on the live height range. These estimates do not require bounded individual raw-power first variations.

## 6. Exact unweighted upper budget and legal limits

At each fixed physical time, the complete four-component prior, including frozen records, is independent of the horizon. PSC/GMA/RPG therefore pay each nonnegative good dilation by its small endpoint risk O(e_alpha^p).

With the stated polynomial schedule, the integrated seed transport is
O(A^{1-B_0p}), the inverse term is O(A^{1-Psigma}), and the source is O(alpha/A). Every auxiliary endpoint is already O(e_alpha^p); this theorem does not require a fine one-color assertion.

At a fixed common positive mixing of the four input coordinates, the first variations are bounded and the native identity is ordinary after the existing localization. The mixing preserves positivity and the precise component algebra. Its Euler and mass estimates are uniform as mixing decreases to zero. Fatou then pays every nonnegative native clock, full receiving reserve and receiving immigration in the original unregularized limit.

This proves the stated sum of six unweighted upper budgets. The full terminal overshoots are included in those positive currents and were never separated into an unpriced exit derivative.

## 7. Exact remaining transfers

The result is useful precisely as an upper-current theorem with q=0 on the frozen records. It supplies no DFG lower estimate for the enlarged population.

Two further transfers remain:

1. a same-law comparison between the original LIVE lower-coercive current and the six auxiliary currents;
2. control at the MAIN small-Gaussian observation and with any singular age weight.

The displayed proof uses a growing common observation amplitude and unweighted age integration. It does not compare different observation kernels. Multiplying an unweighted o(1) estimate by the maximal fine-age weight can destroy smallness; the source identifies this explicitly.

The special choice kappa=c alpha log A gives a smaller true height range, but does not itself solve either transfer.
