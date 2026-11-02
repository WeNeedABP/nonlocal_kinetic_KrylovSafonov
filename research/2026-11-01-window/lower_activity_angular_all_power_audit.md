# Independent audit of the all-order, all-small-power angular barrier

Date: 2026-11-02. Auditor: `/root/lower_activity`.
Audited source: `carrier_packing_angular_all_p_near_constant.md`, blob
`3009f6df27e7695eb38264ea6efc5d9a0401ddd6`, including AAP1--8.
Verdict: **NO_GAP_FOUND** in the stated near-constant-row crossing
theorem and its logarithmically weakened endpoint. This is a proper
class result and does not prove the repository's unrestricted target.

## AAA1. Strict logarithmic angular sign

I independently reconstructed the Dawson proof, including its only
numerical-looking input. The identity

    (r-D)'+z(r-D)=z(z-1)(z-2)/(z^2-z+1)^2,
    r=z/(z^2-z+1),

and the exact partial exponential sum 2/315 prove D(2)<2/3 and the
whole-line inequality A_2+H>=0, with only the zero at z=0. Decreasing
the H coefficient to kappa<1 closes that zero without creating a
new one; both tails have positive limit kappa.

The single-minimum argument also checks: at a positive zero of A_2',
A_2''=2/(z^2-1)>0. Thus there is a unique positive minimum z_m>2.
The identity H'=(z-2)A_2' and the comparison
D(z)>z/(1+z^2) give the uniform inequality

    A_2(tz)+kappa H(z)>=c_*>0,  0<=t<=1, z in R.

The beta-mixture formula is exact. Its cosine-series coefficients
are (sigma/2)_n/(1/2)_n, whereas those of A_2 are (1)_n/(1/2)_n;
the beta moments cancel precisely the extra (1)_n. It therefore
transfers the strict sign to EVERY 0<sigma<2, without assuming a
sign for A_sigma itself.

## AAA2. Uniformity as q decreases to zero

The cosine representation of |y|^q has coefficient

    c_q/q=[Gamma(1-q)cos(pi q/2)]^(-1)->1.

After Gaussian convolution it yields both the compact logarithmic
limit and the global absolute-curvature estimate O(q). The signed
tail estimate is uniform for small q. At sigma=1 a first integration
by parts remains uniform even though nu=sigma-q approaches 1:
the potentially singular integral of xi^(nu-2) is multiplied by
|nu-1|, which cancels its 1/(1-nu) denominator. Equivalently one
may use two integrations by parts uniformly on a compact subinterval
of 0<nu<2. No hidden factor 1/q is required in this tail bound.

The even transport expansion retains its factor q. On compact
angular sets the logarithmic strict margin applies; outside one
fixed compact set, its positive q|u|^q transport term dominates
the O(q|u|^(q-sigma)) generator. This proves a margin
cq(1+|u|)^q with c independent of small q.

The odd sine representation has bounded coefficient as q->0, and
its absolute curvature and transport cost are O(1), with the stated
(1+|u|)^q transport weight. Thus one fixed row perturbation size
epsilon_0 preserves the even margin for all small q; choosing
M_q between C_1/q and C_2/q then pays the odd part. It is essential
that the base amplitude a_0 is FIXED. The proof does not establish
this common window for an arbitrary broad scalar amplitude interval.

## AAA3. Actual-row regularization at all stable orders

The distributional interface of the reflected kinetic lift is
exactly 2delta_0(D)|Y|^(1+q). Its absolute jump integral has the
D-integrable bound C_q(b|D|)^((q-sigma)/(1+sigma)). The transport
remainder has D powers -sigma/(1+sigma) and
(q-sigma)/(1+sigma), both greater than -1.

The two-stage argument in AAP7 agrees with the independently saved
`lower_activity_centered_barrier_regularization.md`. D convolution
is performed on the whole test. Its D derivative is q-Holder in Y
with constant C_q/delta. Centered Y convolution produces only

    integral z rho_epsilon(z)
      [partial_D U_delta(D,Y-z)-partial_D U_delta(D,Y)] dz,

bounded by C_q epsilon^(1+q)/delta. Every deterministic test
inequality held for every admissible row before the convolution,
so holding the actual row fixed under both test averages is legal.
No coefficient or future law is averaged.

Smooth stopped Ito is used before either limit. Endpoint uniform
integrability follows from one fixed moment q'<sigma. Letting
epsilon->0 at fixed delta removes the only commutator; Fatou pays
the nonnegative source without requiring a (q+1)-moment. Only then
does delta->0 give outgoing visits. This proves the all-order
passage even when q+sigma<=1; a classical C2 limit in Y is unnecessary.

## AAA4. The C/q cost and the logarithmic weakening

All constants that survive this passage can be bounded by C/q:

* E_q and O_q have uniformly bounded q-Holder seminorms before
  multiplication by M_q=O(1/q).
* The endpoint growth is at most C/q times
  1+|Y|^q+|D|^(q/(1+sigma)); these powers are bounded by a constant
  plus one fixed q'<sigma endpoint moment.
* The local-floor tail error is bounded by the same Holder constant
  times integral_(r_*)^infinity w^(q-1-sigma)dw. Reducing q_0 below
  one fixed q'<sigma keeps sigma-q away from zero.
* The smoothing error vanishes before the trace estimate and hence
  contributes no inverse power of q to the final constant.
* The buffered first-hit probability and its PTC exponent beta do
  not depend on q. The conditional crossing potential supplies the
  only q-dependent factor, C/q.

Consequently integrating against q^eta dq, eta>0, is legitimate by
nonnegative Tonelli (also conditionally) and gives finite cost
C integral_0^q_0 q^(eta-1)dq. On bounded velocities its exact weight
is comparable to

    |Y|/[log(e+1/|Y|)]^(1+eta).

The corresponding visit weight and compact-graph self-trace decay
in AAP8 follow directly. The self-trace comparison uses that
y log(e+1/y)^(1+eta) is increasing for all sufficiently small y;
on the remaining bounded interval it can be absorbed into a constant.
Neither eta=0 nor the unweighted p=1 endpoint follows.

There is also a sharper count consequence than the integrated
log-weight alone gives. For sufficiently small r, choose
q=1/log(1/r)<=q_0. On visits with Y>=r, Y^q>=r^q=e^(-1), so

    E[number of right visits with r<=Y<=B | source]
         <=C log(1/r).

The same choice in the buffered first-hit bound gives
C log(1/r)|I|^beta. This is a scale-dependent choice of q, not a
uniform p=1 trace estimate or an integrable unweighted count.

## AAA5. Exact unresolved scope

The theorem controls actual-law crossings for a fixed neighborhood
of one stable row, all stable orders, and all bounded-velocity
exponents p>1. It also controls the BOTH-particles-on-one-compact-
graph restriction before taking the tube limit. It does not control
mixed graph/complement traces, commute graph restriction with a
weak trace limit, or prove source domination. None of those missing
conclusions follows from the C/q or logarithmic endpoint bounds.

## AAA6. Audit of the universal relative window in AAP9

The appended AAP9 in source blob
`8a9446e0814f1a459c3eabb903d7665f5d8da96a` also passes independent
audit. The logarithmic sign margin is a_0 C_sigma c_*, with numerical
c_* and kappa. The favorable transport coefficient is b/k=a_0 kappa
C_sigma. For each sigma, first choose its tail cutoff, then shrink
q_0(sigma) so the compact factor (1+R_sigma)^q_0 is at most two.
This leaves a numerical multiple of a_0 C_sigma q(1+|u|)^q as the
global even margin.

The absolute curvature has the matching factor c_q C_(sigma-q).
Besides the source's continuity argument, its relative size can be
checked directly from

    C_(sigma-q)/C_sigma
       =2^(-q/2) [sigma/(sigma-q)]
          Gamma(1+(sigma-q)/2)/Gamma(1+sigma/2).

This is bounded by a numerical constant when
q<=min(sigma/2,1/2); c_q/q is likewise numerically bounded there.
Thus a single sufficiently small epsilon_0/a_0 pays the perturbation
at every 0<sigma<2. The odd-profile multiplier is chosen afterward
and may depend on sigma, so it does not shrink this relative window.
No estimate constant uniform at sigma=0 or sigma=2 is asserted.
