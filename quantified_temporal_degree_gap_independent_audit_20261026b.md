# Independent reconstruction of the quantified temporal-degree gap

CANDIDATE_VERSION: `quantified_temporal_degree_gap_20261026b.md`, Git blob
`fa3aba1e79f42a17bce8397881e862af20f6e7fc` (final repaired source).
The initial reconstruction concerned `bef4cf1b7fa0c2868bfb19a0c51e304fd58772c9`;
three wording clarifications produced `bde7e63b2160f5bf42e2713437f004cad2987c61`.
A subsequent author-discovered path-comparison error required the substantive
repair described below. The earlier unqualified NO_GAP_FOUND verdict for the
pre-repair argument is withdrawn. The final repaired source was rechecked.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Complete written-proof reconstruction by
`/root/alternative_analysis/flatness_independent`, a separate child agent.
The reviewer did not author QTG. The reviewer authored a different
supergeometric flatness result in the same research window. This is LLM
scrutiny, not formal verification or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: QTG1--QTG6 for integer N>=1, scalar position
and velocity, positive frequency, full increment-even stable ellipticity,
the stated bounded global classical profiles, and the same phase omega q
for the approximation in QTG6. The complete local copy of
`finite_harmonic_gap.md` was also read. Its remote base blob is
`c87e9c45d3ef9e5573bce4729663128de0555998`; the local copy read hashes to
`04a9006ff69ed0409613637e6c8adfc640218853` because materialization adds a
final blank line. No unrestricted kinetic Hölder theorem is checked.

VERDICT: NO_GAP_FOUND for the final amended source in its stated scope.

## Author-discovered path-comparison gap and verified repair

After the first audit, the author found that the claim of uniform velocity
skeleton closeness under shifted jump times was false. An O(1) prescribed
jump shifted by arbitrarily small eta leaves an O(1) velocity discrepancy
for the interval between the old and new jump times. This reviewer had
also accepted that incorrect uniform claim in the first report. The prior
NO_GAP_FOUND verdict did not detect this gap and is expressly withdrawn
for the source version containing it. The theorem was not thereby refuted.

The final source compares positions globally, velocities only outside the
prescribed time windows, and uses guarded middle crossing intervals. Small
noise is compared with its own realized skeleton at the actual jump times.
The detailed reconstruction below verifies the repair; all probability
windows, rates and exponents remain unchanged. Final verdict NO_GAP_FOUND
refers only to the repaired frozen hash at the top of this report.

## Initial wording issues, now resolved in the final source

1. State explicitly that N is an integer at least one. The inherited FHG1
   has this restriction, but QTG1 does not repeat it. QTG3 uses ell_N=c/N,
   and the displayed estimate with Psi_sigma(0)=0 is not the claim proved.
2. In QTG4, interpolation alone does not have the constant contact gap on
   its left. Before integrating, insert the elementary inequality

       |c_+-c_-|^2 <= 2|g(q_--s(x),x)-c_+|^2
                        +2|g(q_--s(x),x)-c_-|^2.

   Then use interpolation on the first term and the minus energy on the
   second. The current prose mentions the minus analogue, and the full
   FHG5 source contains this exact step. The reconstruction below uses it;
   no new estimate is needed.
3. In QTG6 specify that P_N is a trigonometric polynomial in the same phase
   omega q. Otherwise the node interpolation denominator stated using
   omega would not be justified. This is the intended interpretation.

All three wording/explicit-step repairs are now present in the final
source and were rechecked. They introduce no additional hypothesis beyond
the intended FHG-based scope and leave no unresolved mathematical bridge
in the reconstructed auxiliary theorem.

## Most fragile step reconstructed: bounded-horizon control

Take n=2N+1 target reciprocal speeds uniformly separated in [1/2,1], with
gaps c/N. The corresponding speeds stay in [1,2]. A deterministic OU
crossing of a spatial interval of length O(ell_N), starting at
(-2ell_N,-u_j), has speed u_j+O_sigma(ell_N). With ell_N=c_0/N and c_0
sufficiently small, each entire speed interval has reciprocal width less
than one hundredth of the designated c/N gap. Positive-velocity returns
have duration O(1/N). Thus O(N) traversals/returns take bounded total time
in a bounded rectangle; all flip jumps remain in one fixed annulus.

The three-jump initial control is legitimate uniformly over compact K_0.
For three fixed distinct impulse times, the three terminal impulse vectors
have distinct directions. Fixing the first impulse, the last two solve a
nonsingular two-dimensional endpoint system. Both coefficients of the
first impulse in that solution are nonzero; choosing it sufficiently
large keeps all three impulse sizes away from zero uniformly over K_0 and
the bounded N-dependent target endpoints. Their upper bounds and the
preliminary time remain structural.

The corrected skeleton comparison follows directly from the impulse
response. A velocity impulse w at time theta contributes, with u=t-theta,

    V: w exp(-bu) 1_(u>=0),
    X: w [exp(-au)-exp(-bu)] 1_(u>=0),

because a-b=1. The X response extended by zero to negative u is globally
Lipschitz on the bounded horizon, since its value at u=0 is zero. Thus
shifting each of O(N) bounded jump times and marks by eta_N=c_5 N^-3
changes X uniformly by O(N eta_N)=O(N^-2). The V response is discontinuous
at u=0. Its comparison is O(N eta_N) only outside the union of prescribed
time windows, where both skeletons have completed exactly the same jumps.
Inside those disjoint windows, at most one unmatched jump contributes an
O(1) discrepancy; this preserves a fixed enlarged velocity rectangle.

Use, for example, the reference portions with X between -3ell_N/2 and
3ell_N/2 as guarded middle intervals around each desired crossing of
[-ell_N,ell_N]. Their time distances from the bounding prescribed jumps
are at least c/N, by the upper speed bound. Choose c_5 and c_6 small enough
that the total X error is less than ell_N/4. Every actual designated
crossing then lies in its guarded middle interval, outside all jump-time
windows. The corrected V comparison is valid throughout that interval,
and the small-noise path is uniformly c_6/N-close to its OWN realized
large-proposal skeleton. Therefore speeds and reciprocal-speed gaps retain
their signs and structural c/N margins. The selected crossing intervals
remain disjoint. The fixed preliminary stage adds only a fixed number of
bounded impulses and obeys the same comparison.

This repair changes neither the radii eta_N of the required proposal
windows nor the bound c_6/N required of the small noise. Enlarging the
fixed confinement rectangle changes only structural constants.

Split the independent upper proposal measure at
`r_N=c_7 N^(-2/(2-sigma))`. Its large-proposal rate is bounded by
`C r_N^-sigma=C N^(2sigma/(2-sigma))`. The event of exactly the specified
large proposals, each in a time-and-size rectangle of area comparable to
N^-6 and with its acceptance mark in the guaranteed lambda portion, has
probability at least

    exp[-C N^(2sigma/(2-sigma))] (c N^-6)^(C N).

No factorial is missing: the rectangles have ordered disjoint time
windows and the Poisson configuration probability is the product of their
intensities times the exclusion exponential. Jump sizes are in a fixed
annulus, so their Lévy densities have a structural positive lower bound.

Conditioning on the COMPLETE independent large-proposal configuration
leaves an independent small driver. Accepted small jumps still have zero
predictable compensator by increment evenness at every current state.
Their conditional L2 maximal bound is at most
`C T_* r_N^(2-sigma)=C c_7^(2-sigma) N^-2`. The fixed linear OU convolution
has the same bound up to a structural constant. Decreasing c_7 gives
conditional success probability at least one half for error c_6/N.
Consequently the complete actual event has probability at least
`exp[-C(N log(N+1)+N^(2sigma/(2-sigma)))]`, uniformly in the measurable
coefficient, frequency, and subsequent individual consistency cutoff.

This checks QTG3. It never freezes an unknown coefficient flow, conditions
on accepted future jumps, or replaces actual small noise by a skeleton.

## Contact energy and exceptional-set interface

The extremal sandwich admits a measurable even real kernel by pointwise
projection between the upper and lower bang-bang kernels. This applies to
the full real profile; it does not realize separate Fourier equations.
For Phi=(1+(X+V)^2+V^2)^(p/2), p<min(1,sigma), the full stable generator
bound and inward linear OU drift give A Phi<=C-c Phi.

At a maximum of U-ePhi, `A(U-ePhi)<=0` while its lower bound is
`e(cPhi-C-1)`. The two contacts therefore lie in a compact independent of
N and omega. Global maximality gives the one-sided bound
`Y=c_+-U>=-ePhi`; the bounded profile gives |Y|<=2. The stopped Dynkin
formula, Lyapunov moment and |A_zeta U|<=2e imply E|Y_t|^2<=Ce.
The exact square identity then pays the integrated Gamma energy, and
Doob pays the supremum. The common bounded horizon/rectangle makes these
constants independent of N. A moment exponent strictly larger than p
but smaller than min(1,sigma) controls the exit overshoot in localization.

The microscopic cutoff is chosen only after the individual profile, N and
the comparison rectangle. The full lambda baseline remains present, so
the receiving interval has no cutoff hole. The argument neither claims a
uniform Hessian bound nor relies on a limiting rough process.

## Sampling and interpolation reconstructed

For each pair of designated crossings, H=t_j-t_l is monotone, its absolute
derivative lies between c/N and C, and its image has length O(1/N).
The change-of-variables estimate for phase collisions is therefore

    |bad_jl| <= C delta(1+N/omega).

There are O(N^2) pairs. With delta=c N^-4 min(1,omega), their union has
measure at most half of |I_N|=O(1/N), for sufficiently small c. The
resulting sample nodes have chordal separation at least c delta.

Multiplying the degree-N trigonometric polynomial by z^N gives an ordinary
degree-2N polynomial. Each Lagrange numerator factor is at most two and
each denominator factor is at least c delta. Cauchy--Schwarz gives the
coefficient n(C/delta)^(4N), bounded by
`exp(C N log(N+1))/min(omega^(4N),1)`.

At each alive crossing source, full lower ellipticity and Jensen pay
`|U_source-g(q,X)|^2` by Gamma. Changing time to x costs only a bounded
speed factor. The crossing intervals are disjoint, and their total spatial
length n|I_N| is bounded. Thus the integrated sampling errors are O(e),
not O(Ne), uniformly in N.

Insert the triangle inequality stated above. Integrating on the pathwise
good spatial set and averaging independent plus/minus laws gives the
contact gap times at least `(|I_N|/2)P(E_+)P(E_-)`. On the right, enlarging
the spatial set and dropping the other event indicator preserves the
unconditional actual-law energy estimates. Dividing costs O(N) and the
two event-probability factors, all absorbed by exp(C Psi_sigma(N)). This
proves QTG1.2 for N>=1.

## Value-only approximation and the stated corollary

If |U-P_N|<=eta on the receiving rectangle for all phase values, their
receiving averages differ by at most eta. Apply polynomial interpolation
to the average of P_N minus c_+, then replace its n sample values and its
evaluation value by those of g. Squaring gives

    |g(q,x)-c_+|^2
      <= C n(C/delta)^(4N)
           [sum_j |g(q_j,x)-c_+|^2+n eta^2].

Every energy and contact estimate still applies to U. The extra factors
of n and all probability losses fit in exp(C Psi_sigma(N)), proving
QTG6.2. No derivative, generator or Fourier-mode equation for P_N enters.

For eta_N<=A exp(-a_0 N^r), `r>max(1,2sigma/(2-sigma))`, choose N of
order `(log(1/e)/a_0)^(1/r)` large enough to have eta_N<=Ae. Then
Psi_sigma(N)=o(log(1/e)). The frequency factor for omega>=omega_0 adds
only O(N) to the exponent. Hence QTG6.2 yields every fixed power
nu<=C_theta e^theta with theta<1/2. The constants depend on the stated
uniform approximation data. Mere smoothness supplies none of these
common rate constants.

## Conclusion and limits

The quantified event exponent, interpolation loss, finite-degree lower
complexity bound, and value-only approximation corollary survive the
independent reconstruction in their explicit scalar profile scope.
Unbounded temporal complexity and the unrestricted target remain open.
