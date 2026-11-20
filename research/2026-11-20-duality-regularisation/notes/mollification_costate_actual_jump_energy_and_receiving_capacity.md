# Actual costate jump energy and receiving-fibre capacity

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **CJE34**.
Status: an exact source-dependent regularization estimate for the
attained finite GOC optimizers. It keeps the original optimized
physical law, all receiving jumps and the literal true exit value.
It does not identify an original-position marginal with Lebesgue
measure or remove the remaining common-time value level.

Complete inputs: GOC34
**b6a1c46483001788ec0759b01f75c2ca90599b78**, CAT34
**e5f2ec304ea9b05755a28c0a556ba523a565c88a** and its independent
audit **c5dbda23da20c2920e15c6a7832c6f2ba21b3bdf**, and the
finite-annulus jump-version argument of RPR34
**8b5104804d244ab94f9702aa14a9b06238b33dad**. No common-row
posterior-energy theorem is imported into this separate-cohort law.

## 1. The exact stopped costate semimartingale

Use CAT's notation. For one cohort, include its initial mass in
all expectations, and set

    Y_t=psi_i(t,Z_t)                    before the true exit,
    Y_t=-tau chi(tau_D)F_i(tau_D,Z_tau_D) after that exit.  (E1)

At the final horizon, a path that has not exited has Y_T=0.
The second line is the same frozen literal exit value that occurs
in GOC's backward value; it is not a cemetery value of zero.
Verification on the actual optimal row gives the class-D process

    M_t=Y_t+int_0^t 1_live g_i(s,Z_s)ds,
    M_t=E[M_T | actual past at t].                         (E2)

Indeed its terminal variable is integrable by CAT A2--3. The
optimal conditional value identifies the right side before exit,
and its stopped representation identifies it afterwards. Thus E2
does not require pointwise derivatives of the mild value psi.

Let E_* denote CAT's E_small, with finite-stage debts retained.
Summing over the two cohorts, CAT proves

    sum E|Y_T|+sum E int_live |g_i|dt <= C E_*,
    sum int_live |psi_i| dmu_i dt <= C E_*.                (E3)

For the fixed height allowance E_*=O(alpha). For a newly growing
allowance d_alpha, the available bound is O(alpha d_alpha), as
stated in CAT; it is not silently replaced by O(alpha).

## 2. A full original-jump Bregman estimate

Take the convex function

    eta(r)=sqrt(1+r^2)-1,       |eta'|<=1,
    D_eta(r,s)=eta(r)-eta(s)-eta'(s)(r-s)>=0.              (E4)

The semimartingale convex formula applied to E2, first stopped
where its martingale and variation are bounded, has nonnegative
continuous curvature and nonnegative jump Bregmans. Its drift
contribution is -eta'(Y_-)1_live g_i dt. Consequently E3 and
eta(r)<=|r| imply, after localization and Fatou,

    sum E sum_(physical jumps before or at exit)
          D_eta(Y_t,Y_(t-)) <= C E_*.                    (E5)

The initial eta(Y_0) appears with a favourable negative sign;
no square moment of Y_T or of the physical stable process is
needed. Additional martingale curvature, if present, is also
favourable and has not been identified with a physical jump.

Here is the jump-version justification without a smooth costate
assumption. On each finite mark annulus the actual law is the
constant stable baseline interlaced with finite-rate accepted
proposals. The deterministic-time Markov value representation and
the cadlag version of E2 agree at dt-times-actual-source almost
everywhere. Compensation transfers the predictable version to
the pre-jump annulus intensity. The strong Markov continuation
after an accepted jump gives the same value at its true receiver;
at an exit it gives precisely E1. This is the argument used in
RPR's finite-annulus Doob estimate, now for the integrable stopped
terminal reward plus its integrable running reward. One first
localizes those rewards, uses each finite annulus, and then uses
the nonnegative Bregman and conditional class-D convergence.
Rejected proposals have zero physical displacement. Finally
exhaust the mark annuli monotonically.

Writing q_i(t,z,w)nu(dw) for the COMPLETE actual selected row,
E5 therefore yields

    sum_i int dt mu_i(t,dz) int q_i(t,z,w)
       D_eta(psi_i(t,z+(0,w)),psi_i(t,z))nu(dw)
                                                     <= C E_*. (E6)

At receivers outside the live box, psi in E6 means the full
extension -tau chi(t)F_i(t,z+(0,w)). No receiving tail is deleted.
The rate is the actual q_i, including its baseline, rather than
the original reference k or a law chosen after the estimate.

## 3. Receiving-fibre regularization on the original position carrier

There is a numerical constant C such that, for all real r,s,

    min(r^2,1) <= C[D_eta(r,s)+min(s^2,1)].              (E7)

For completeness, if |s|>=1/2 the second term alone suffices.
If |s|<1/2, eta'' is bounded below on |x-s|<=1. Its Bregman
therefore controls min(|r-s|^2,1), by convexity also beyond that
interval. The truncated triangle inequality proves E7. This
argument is uniform at arbitrarily large receiving r.

Fix R>=1. The actual rows have the fixed lower bound ell, so
for |v|,|u|<=R and u!=v,

    q_i(t,x,v,u-v)|u-v|^(-d-sigma)
                       >= ell(2R)^(-d-sigma).

Apply E7 with r=psi_i(t,x,u), s=psi_i(t,x,v), integrate u in
B_R and then the ACTUAL live source law restricted to |v|<=R.
Since min(s^2,1)<=|s|, E3 and E6 give

    sum_i int dt int_(|v|<=R) mu_i(t,dx,dv)
                  int_(|u|<=R) min(|psi_i(t,x,u)|^2,1)du
                                                 <= C_R E_*. (E8)

This is a full bounded receiving-velocity fibre estimate at the
original source positions. The density du is real: it comes
from the lower ORIGINAL jump intensity at those sources. There
is no spatial convolution, auxiliary receiving measure or assumed
phase density. For a finite box it uses the literal extension in
E6; when the velocity box contains B_R all displayed receivers
at a live position are ordinary live velocity arguments.

In particular, if

    V_(i,R)(t,x)=int_(B_R) min(|psi_i(t,x,u)|^2,1)du,

then the actual source mass of {V_(i,R)>epsilon}, with |v|<=R,
is at most C_R E_*/epsilon in spacetime. CAT's original coercive
occupation bound can remove large source velocities at fixed
allowance. That removal must be repriced for growing allowances.

## 4. A path-capacity form of the same source estimate

Equation E2 and E3 also give a weak maximal estimate. For r>0,
the L1 martingale maximal inequality, applied to the conditional
expectation of |M_T|, and Markov's inequality for the total
running variation yield

    sum_i P_i(sup_(0<=t<=T) |Y_t|>r) <= C E_*/r.        (E9)

Here the initial masses are again included in P_i. One can prove
the martingale part directly by stopping at its first crossing:
r P(sup |M|>r)<=E|M_T|. The running integral is bounded by its
full absolute variation. Thus E9 deletes exceptional ACTUAL
histories, not arbitrary deterministic ballistic paths.

## 5. Exact trace scope and remaining kinetic obligation

E8 is stronger than CAT's bare actual-value collapse: it forbids
a costate spike on a positive volume of receiving velocities at
most actual source positions. E9 is the corresponding path
capacity statement. Both are paid by the same native dual reward
and original full-height resource.

They do not alone make the actual position measures interchangeable
with Lebesgue measure. In particular a spatially concentrated
upward spike could remain small at almost every original-position
source and still escape a weak Lebesgue costate limit. The baseline
flight inequality in CAT/UVC continues to give a LOWER value
trace; E8 does not reverse that inequality.

Nor does a proved phase-flat trace automatically erase a nonzero
common time level: THP34's exact two-state calibration retains
that level. It is not a native counterexample, but it rules out
that purely dual algebraic inference. A successful anchor argument
must use the kinetic original-source equation to exclude or pay
the level, in addition to proving a trace at actual positions.

For UCO's epsilon-optimal UNION program, E2 would acquire the
actual nonnegative value slack. If its full continuation value
and an integrable verification are established, that slack can
be retained and priced by its same-test value gap. This note
asserts E1--9 only for the attained finite GOC optimizer, where
CAT's exact conditional verification has already been proved;
it does not silently transfer this energy to a different union
law or to a phase-flat limiting control.
