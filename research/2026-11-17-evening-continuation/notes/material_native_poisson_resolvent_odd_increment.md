# A native Poisson resolvent controls time-integrated odd increments

Date: 2026-11-17 UTC. Author: `/root/material_time`.
Identifier: **POR28**, version 2.
Status: complete proposed auxiliary estimate; independent audit requested.
It improves a genuine integrated native first-difference bound. It does
not close the optimized hinge commutator or the unrestricted target.

## 1. A rare bounded error improves the count estimate

Let Q be a centered stochastic integral of a predictable marked
integrand of absolute value at most 1 against a finite selected lower
channel over a time interval with mean count at most c. Its mark mean
is zero at each source. The exponential counting martingale gives

    E exp(theta Q)<=exp(C c theta^2),       |theta|<=1.  (POR1)

This remains true for arbitrary retained history and for a bounded
deterministic age weight in the integrand. Indeed the compensator of
exp(theta Q) contains exp(theta a)-1-theta a<=C theta^2 a^2, and the
quadratic compensator is at most c. The same bound holds for -Q.

For 0<=E<=1 with EE=epsilon, the entropy variational inequality gives

    E[|Q| E]<=C epsilon
       [sqrt(c log(e/epsilon))+log(e/epsilon)].         (POR2)

For completeness normalize E/epsilon to a probability density. Its
relative entropy is at most log(1/epsilon), since E log E<=0. Apply
Jensen to its exponential tilt against exp(theta|Q|), whose expectation
is at most 2exp(Cc theta^2), then choose
theta=min(1,sqrt(log(e/epsilon)/(C c))). This proves POR2, including
the trivial zero-error case by continuity.

Thus NCT28's signed counted trace has the stronger bound

    |int a_source(w) F_end dPi|
      <=C epsilon_tot[ sqrt(L_e/c)+L_e/c ],
    L_e=log(eH/epsilon_tot),                           (POR3)

when 0<=F<=1, epsilon_tot=int_0^H E|F_t-I|dt, and the source score
is centered and bounded by 1. The cancellation is still E[Q_t I]=0.
Integrate POR2 in t and use concavity of x sqrt(log(e/x)) and
x log(e/x) to get POR3. This is uniform over bounded predictable
SOURCE tests. NCT28's nonzero endpoint-test calibration still applies.

## 2. Native raw semimartingale hypotheses

Fix 0<T<H and h=H-T>0. The following argument also allows h varying,
provided the displayed logarithms are retained. On [0,H] use the
actual CPB raw process stopped at its true box exit,

    Y_t=W_j(t wedge tau_j,Z_(t wedge tau_j))
       =Y_0+M_t+B_t,
    K=TV(B;[0,H]).                                    (POR4)

At the fixed-alpha classical limit, CPB and AHB give

    sup_t E|clip(Y_t)-I|<=C_H alpha,
    E sup_t|Y_t-clip(Y_t)|^2<=C_H alpha^2,
    E K<=C_H alpha,             E K^2<=C_H alpha.       (POR5)

The raw martingale is square integrable on the fixed strip. At finite
j the same statements have the explicit errors tending to zero from
CPB. All parameters below are fixed for each alpha before j tends to
infinity. The proof is uniform in bounded predictable scores depending
on j; it never uses a derivative bound for W_j.

An additional earlier stop is allowed only when its corresponding
native estimates POR5 are retained, including its true receiving value.
No endpoint label is reset in this theorem.

Select the genuine lower annular channel A_r={r<|w|<2r} with rate
a_r=ell nu(A_r), mark law pi_r and mean recent count c=a_r h.
Here ell=lambda/2 is the ACTUAL lower bound of the CPB folded row,
whose interval is [lambda/2,Lambda+lambda/2]. Selecting rate lambda
would not be valid for that folded row. All estimates use the fixed
structural ell and unchanged actual paths.
Let a_s(w) be any predictable score with |a_s(w)|<=1 and
int a_s(w)pi_r(dw)=0. Set it to zero outside 0<=s<=T and after the
actual stopping time. Its source-averaged true receiving response is

    S_r(a)=(1/a_r) E sum_(S<=T) a_S(w_S)Y_S.           (POR6)

The pre-jump contribution is zero by compensation, so Y_S can be
replaced by Y_S-Y_(S-). Equivalently POR6 integrates the actual
post-jump W_j value against ordinary pre-source occupation and pi_r.

## 3. Exact future-buffer identity

Define the two recent signed sums

    Q_t^box=sum_(S in ((t-h)_+,t]) a_S(w_S),
    Q_t^triangle=sum_(S in ((t-h)_+,t])
                   a_S(w_S)[1-(t-S)/h].

Only the already declared sources S<=T are included. Actual subsequent
jumps are unrestricted. Conditional martingality after each true source,
followed by event/age Fubini, gives the EXACT identity

    S_r(a)=(1/c)int_0^H E[Q_t^box Y_t]dt
                    -(h/c)E int_0^H Q_t^triangle dB_t. (POR7)

Indeed the first term equals (1/(a_r h))E sum_S a_S int_0^h Y_(S+u)du.
The martingale part of Y_(S+u)-Y_S has zero conditional expectation.
The remaining double integral has the weight h-(t-S), giving the
second term with exactly h/c=1/a_r. There is no time derivative of
the source score, no invented phase-only continuation, and no omitted
future-work boundary. The full future buffer [T,T+h] is used.

The first term is bounded using POR2 for clip(Y)-I and ordinary
Cauchy--Schwarz for the raw overshoot. The latter costs only
C_H alpha/sqrt(c), because its L2 norm is O(alpha), not O(sqrt(alpha)).

## 4. The count-weighted drift is controlled, not discarded

Put N_h=2+ceil(H/h). Let

    M_t^a=int_0^t int a_s(w) N^r(ds,dw).

It is a martingale because the score is centered. The triangular sum
is a convex average of increments M_t^a-M_u^a for u in [(t-h)_+,t].
Covering [0,H] by blocks of length h, the exponential maximal estimate
following from POR1 and a union bound give

    P(sup_t |Q_t^triangle|
          >C[sqrt(c(log N_h+x))+log N_h+x])<=C exp(-x). (POR8)

One way to see the maximal step is to stop the positive exponential
martingale at its first crossing in each block, apply both signs, and
use the deterministic bound c on that block's quadratic compensator.
A sliding window meets at most two adjacent blocks, changing constants
only. Source scores may depend on all pre-event history.

Let L_*=log(e/alpha)+log N_h. Truncate the maximum in POR8 at
C[sqrt(c L_*)+L_*], with x a sufficiently large multiple of log(e/alpha).
On the bounded part use E K=O(alpha). On the tail use E K^2=O(alpha)
and the integrated exponential tail from POR8. For example choosing
the tail probability O(alpha^2) makes its L2 maximum at most
C alpha[sqrt(c L_*)+L_*]. Consequently

    E[K sup_t |Q_t^triangle|]
                    <=C_H alpha[sqrt(c L_*)+L_*].       (POR9)

Combining POR7--9 proves

    |S_r(a)|<=C_H alpha(1+h)
                        [sqrt(L_*/c)+L_*/c].          (POR10)

This explicitly pays the count-weighted future native drift. Its
second-moment input is CPB10, not an assumed L2 bound on the pointwise
curvature A_W. It therefore does not make the invalid substitution
E[count A_W]<=c E A_W.

## 5. An actual time-integrated odd velocity increment

Take the predictable odd score

    a_s(w)=1_(s<=tau_j)
       sign[W_j(s,X_s,V_(s-)+w)-W_j(s,X_s,V_(s-)-w)].

Its mark mean is zero. Symmetry of pi_r gives

    S_r(a)=(1/2)int_0^T E[1_(s<tau_j)
           int |W_j(s,X_s,V_s+w)-W_j(s,X_s,V_s-w)|
                                                  pi_r(dw)]ds.

Thus for a fixed structural future buffer h>0, c comparable to r^(-sigma),
and L_alpha=log(e/alpha), POR10 proves

    int_0^T E 1_(s<tau_j) int |W(v+w)-W(v-w)|pi_r(dw)ds
       <=C_H alpha[sqrt(L_alpha)r^(sigma/2)
                                      +L_alpha r^sigma]+o_j(1). (POR11)

The receiving values are the true classical field values, including a
source jump that triggers the actual exit. The field and coefficients
may vary with j. This is a uniform integrated result that the isolated
pointwise A_W bound does not supply.
The pre-alive indicator 1_(s<=tau_j) is predictable and includes the
triggering jump. Its ordinary ds version equals 1_(s<tau_j) almost
everywhere, which explains the indicator in the compensated formula.

For 0<r<=1 there is also the simpler normalized bound C_H alpha.
To verify it, put Y_I=I+(1-2I)W at each source and receiver. Then

    |Delta Y_I|<=Delta Y_I+2(Y_I)_source^+
                                         +2(Y_I)_receiver^-.

Even mark averaging makes the first term a second difference, paid by
the native A_W budget. The second term is paid by raw near-bit fidelity.
The third is the actual raw overshoot at a mark of size at most 2,
paid by the AHB deterministic envelope and the ordinary beta moment.
At finite j the source is inside R_j and this receiver inside 2R_j for
large j, so its approximation and true-box errors have the stated order.
Combining this with POR11 and the elementary split of a first difference
into half an odd difference plus half a second difference gives

    int_0^T E 1_(s<tau_j) int_(A_r)|W(v+w)-W(v)|nu(dw)ds
       <=C_H alpha min(r^(-sigma),
                         sqrt(L_alpha)r^(-sigma/2))+o_j(1). (POR12)

At each fixed alpha, j can first be enlarged so all native moment errors
are bounded by the corresponding alpha or alpha^2 budgets in POR5.
Those bounds are uniform in r; the small-receiver range argument also
holds uniformly for r<=1 once R_j>2. Thus the displayed majorant holds
with a common enlarged constant for all sufficiently large j at fixed
alpha. Finite-annulus bounds and monotone convergence give the weighted
integrals whenever that dyadic majorant is summable, followed by the
declared fixed-alpha classical limit.

## 6. Exact current use and remaining loss

For a Gaussian phase kernel with sup ||Gamma^(-1/2)L_t||<=kappa,

    int |g(y-z-L_t w)-g(y-z)|dy<=C min(kappa|w|,1).

Every raw hinge l_a is 1-Lipschitz, uniformly in its decision. At fixed
output padding, beta<=p epsilon^(p-1). Therefore the ABSOLUTE live
commutator, integrated over the source strip, is bounded by

    C p epsilon^(p-1)(alpha/delta)
      [1+sum_(dyadic r<=1) min(kappa r,1)
             min(r^(-sigma),sqrt(L_alpha)r^(-sigma/2))]. (POR13)

The full |w|>1 tail in the first term is paid by the same one-sided raw
fidelity, native A_W and AHB range-envelope argument; its logarithmic
growth is integrable against the original stable tail. All marks remain.
For each fixed kappa the small-mark series converges because sigma<2.

For horizon averages with kappa(t,T) comparable to (T-t)^(-1/sigma),
first integrate the deterministic kernel
int_0^H tau^(-gamma)min(r tau^(-1/sigma),1)dtau. It is bounded by
C r^theta for any theta<min(1,sigma(1-gamma)). If gamma<1/2, theta can
be chosen greater than sigma/2. POR12 then makes the FULL weighted
commutator finite uniformly down to zero Gaussian floor. This is an
integrated current estimate, not a pointwise coefficient bound.

The estimate is still insufficient for RHI28's proposed schedule.
The native error alpha is divided by delta~alpha log L, and the crude
supremum beta contributes epsilon^(p-1). In particular finiteness and
the reduced small-mark order do not make that source tend to zero at
the required polynomial-log padding. A further estimate must use the
actual optimized risk or an explicit native correction, rather than
its global first-variation bound. POR13 is not a claimed closing gate.

## Sources and scope

* NCT28 v1, `material_native_colored_count_and_signed_mark_trace.md`,
  blob `39b6bfcc2f35c4bd30ec30441b9aa81e1a350a06`.
* CPB v2, `research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
* AHB, `research/2026-10-30-window/current_ancient_horizon_curvature_budget.md`,
  blob `1f03dfed40ed048469ae409ca9921d6bc36be82c`.
* RHI28 v1, `receiving_raw_expanded_hinge_native_drift_and_true_exits.md`,
  blob `7b8cb6108da54d0dbe763823c233e2c02f381f58`, for the distinct
  optimized-loss commutator and its source normalization.

All stochastic estimates are derived for the genuine selected marks
of the unchanged actual law. No generic normal-field trace, phase
density, or target solution is inferred.

Version provenance: exact version 1 is preserved at
`../versions/material_native_poisson_resolvent_odd_increment_v1.md`,
blob `1833489b2cf59dd3e0a4298a15e011d5f8448b11`. Version 2 corrects the
CPB selected-channel constant to its actual lower bound ell=lambda/2,
as requested by receiving_exit's independent audit. The identities,
exponents and stated remaining normalization loss are unchanged.
