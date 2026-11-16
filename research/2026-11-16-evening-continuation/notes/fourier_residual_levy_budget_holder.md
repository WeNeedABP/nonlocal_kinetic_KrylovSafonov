# Hölder regularity from a small residual Lévy budget

Date: 2026-11-16 UTC. Author: /root/fourier_contrast.
Identifier: RLC26, version 2.
Status: complete candidate proper-class theorem; independent audit requested.
The unrestricted target remains unresolved.

## 1. Exact statement and relation to the target

Let sigma=2s in (0,2), and use the raw target measure
nu(dw)=|w|^(-d-sigma)dw. Write

    K(t,x,v,v+w)=q(t,x,v,w)|w|^(-d-sigma),
    lambda<=q<=Lambda, q(t,x,v,-w)=q(t,x,v,w).

Retain every domain, classical-solution, full receiving-tail and essential
source/norm convention of the authoritative target. As in the inherited
SH/TR statements, the explicit sufficient classical domain is local
C1 in (t,x) and C2 in v, with continuous derivatives on compact interior
sets and bounded measurable exterior-velocity values.

The EXTRA premise is one Borel additive reference a(t,w), independent
of x,v, even in w, with lambda<=a<=Lambda, such that

    B(q,a):= esssup_(t,x,v in Q) sup_(R>0)
       R^sigma/lambda int min(1,|w|^2/R^2)
                         |q(t,x,v,w)-a(t,w)|nu(dw)
                <=delta.                                      (RLC1)

There is delta_*=delta_*(d,sigma)>0 such that if delta<=delta_*,
the exact target-shaped Euclidean interior Hölder estimate holds with

    alpha=gamma/(1+sigma), gamma=min(1,sigma)/2,

and C depending only on d,s,lambda,Lambda. There is no Fourier
representation, finite radial complexity, coefficient derivative,
or common support hypothesis. In particular the perturbation may have
full contrast on state-dependent mark sets. Its weighted Lévy budget,
not its pointwise amplitude, must be small.

The threshold is independent of Lambda/lambda. The final local estimate
may depend on that ratio, as the target permits. This is a sufficient
proper-class theorem, not a claim that ellipticity implies RLC1.

A local version requires RLC1 only with 0<R<=1 and with its integral
restricted to |w|<=1. The same conclusion holds, after a structural
source correction described in Section 7.

## 2. Normalization and measurable representatives

Use t'=lambda t, x'=lambda x, v'=v. The original equation divides by
lambda, the transformed reference has lower bound one, and RLC1
becomes the same displayed budget without the factor lambda. Its upper
bound is A=Lambda/lambda. The transformed interior margins depend only
on lambda. Work in these normalized variables until the final step.

For joint Lebesgue-measurable input, take Borel representatives, average
each with its w-reflection, and clip them into [1,A]. These operations
preserve the original data jointly almost everywhere. At almost every
base the reference/actual difference agrees for almost every w with its
original difference. The budget holds there. The integrals in RLC1 are
Borel in the base, and continuous in R on every compact R interval:
use a constant multiple of min(1,|w|^2)nu(dw) as a dominator.
It is therefore enough to test R in the positive rationals.

Consequently the set E of bases satisfying all rational-radius budget
bounds is Borel and has full measure. On its complement, and outside
the original equation region, replace q by a. This preserves the
equation almost everywhere by Fubini, and makes the budget and all
bounds hold at every base of the constructed processes. No original
exceptional base is used as a pointwise equation. Extend a in time by
the constant one if necessary.

The original full row is not claimed to possess a unique rough
infinite-activity law. Only the explicit finite perturbation cutoffs
below are used, and their generator error is removed for each fixed
classical test.

## 3. A common-proposal coupling with a signed discrepancy

For eta>0 put

    q_eta(t,z,w)=a(t,w)              if |w|<=eta,
                  q(t,z,w)         if |w|>eta.                 (RLC2)

Construct the actual process using the additive small-mark driver
a(t,w)1_(|w|<=eta)nu(dw)dt and an INDEPENDENT Poisson proposal process
on |w|>eta, of intensity A nu(dw)dt with independent uniform marks U.
At a proposal (t,w,U), accept into the actual velocity exactly when

    U<=q(t,Z_(t-),w)/A.

Interlace these finitely many proposals with the additive small-mark
process and X'=V. This is a literal Borel construction, and its marginal
generator is the original kinetic generator with row q_eta. All tails
are retained. Each finite symmetric annulus has zero compensating
drift by increment evenness.

Construct a REFERENCE path from the SAME initial phase, the SAME
small-mark driver and the SAME proposal configuration, accepting
a proposal into the reference velocity exactly when U<=a(t,w)/A.
This reference marginal is the full additive a process. Its proposals
are thinned by deterministic (t,w), so its accepted driving noise has
the prescribed independent increments. No independence of the actual
and reference paths is asserted.

Their velocity difference M_t=V_t-Vbar_t changes only at disagreements:

    Delta M_t = w [1_(U<=q/A)-1_(U<=a/A)].

Conditionally on the complete pre-jump state, its jump intensity is

    1_(|w|>eta) |q(t,Z_(t-),w)-a(t,w)|nu(dw)dt,

with mark sign sign(q-a). The discrepancy may have either sign and
may change its support at every base. Since q-a is even in w, the
resulting difference mark distribution is symmetric. In particular
every bounded-annulus compensator has zero drift.

This is why no state-independent positive residual envelope is needed.
Inserting the supremum over states INSIDE the w integral would be a
different, stronger premise and is not done here.

## 4. Full-tail residual maximal inequality

At every base and every R>0, the budget implies

    int_(|w|>R)|q-a|nu(dw) <=delta R^(-sigma),
    int_(|w|<=R)|w|^2 |q-a|nu(dw) <=delta R^(2-sigma).       (RLC3)

These bounds hold uniformly in eta when |q-a| is multiplied by
1_(|w|>eta). On a block of deterministic length tau, first exclude a
disagreement mark of size greater than R/2. Its probability is at most
2^sigma delta tau R^(-sigma), by the conditional intensity bound.
The remaining difference process is a square-integrable compensated
martingale with bracket trace at most
delta tau (R/2)^(2-sigma). The vector L2 maximal inequality, at
threshold R, gives the same order. On the event of no large disagreement
M equals this small-mark martingale, because the even compensating
drift of the omitted annulus is zero. Hence

    P(sup_(u<=tau)|M_u|>R)
          <=min(1,C_(d,sigma) delta tau R^(-sigma)).        (RLC4)

Integrating this tail proves, for every 0<p<sigma,

    E sup_(u<=tau)|M_u|^p <=C_(d,sigma,p)(delta tau)^(p/sigma).
                                                               (RLC5)

This proof does not assume a first moment or second moment for the full
large tail of either marginal process. It uses the discrepancy's
truncated second moment and its large-jump count separately.

For the kinetic distance and fractional cost

    d_*(z,z')=|v-v'|+|x-x'|^(1/(1+sigma)),
    c(z,z')=d_*(z,z')^gamma,
    0<gamma<min(1,sigma),

the position difference is int_0^tau M_u du. By subadditivity and RLC5,

    W_c(P_(q_eta)^tau(z),P_a^tau(z))
       <=C [delta^(gamma/sigma)
             +delta^(gamma/[sigma(1+sigma)])]tau^(gamma/sigma)
       <=C delta^b tau^(gamma/sigma),                     (RLC6)
    b=gamma/[sigma(1+sigma)], 0<=delta<=1.

The estimate is uniform in the starting time and phase, the cutoff,
and the full coefficient complexity.

## 5. Stable-core translation coupling and one-block contraction

Write a=1+(a-1). Its additive kinetic endpoint law on any deterministic
block is a convolution of the coefficient-one isotropic stable endpoint
law with an independent additive remainder endpoint law. For any
translation-invariant metric cost c,

    W_c(mu_1*rho,mu_2*rho)<=W_c(mu_1,mu_2).                 (RLC7)

Use a common independent remainder in any coupling of mu_1,mu_2.
Its translation cancels exactly from the cost, proving RLC7 without
a moment bound for that remainder.

The stable-core density derivative estimate and weighted maximal
translation coupling in SH2.3--SH2.4 give, if
r=d_*(z_1,z_2) and tau=L r^sigma, L>=1,

    W_c(P_a^tau(z_1),P_a^tau(z_2))
          <=C_(d,sigma,gamma)L^((gamma-1)/sigma)r^gamma.   (RLC8)

The additive reference upper bound A does not enter this constant.
The precise convolution improvement was also isolated in ABA26,
whose scope remains retained here.

Glue the actual/reference coupling for each start to this reference
endpoint coupling. For two actual rows each satisfying RLC1 about the
SAME a, the result is

    E d_*(Z_1',Z_2')^gamma
       <=[C L^((gamma-1)/sigma)
                   +C delta^b L^(gamma/sigma)]r^gamma.    (RLC9)

Choose L structurally so the first term is at most 1/4, and then
delta_*<=1 so the second is at most 1/4. Thus the one-block contraction
factor is at most 1/2, independently of A. Only the SAME actual row
is needed for the stated theorem.

The endpoint coupling can retain full actual marginal block paths:
disintegrate each actual/reference path law over its reference endpoint,
couple those endpoints, then sample the conditional paths. Standard
Borel path spaces and the explicit Borel construction give measurable
kernels in start time/state/duration. This is an endpoint/path gluing,
not a coadapted coupling claim. The later proof conditions only at
block starts and stops each marginal at its own exit.

## 6. Classical interface, localization and completion of the stated theorem

There are three interfaces to verify before importing the checked
SH3--SH6 shrinking-block proof.

**Qualitative full-phase densities at each fixed eta.**
Condition on the COMPLETE finite proposal configuration up to a
deterministic positive elapsed time tau. Its last PROPOSED time u
is strictly smaller than tau almost surely. After conditioning on the
post-u state, the remaining path is the independent additive SMALL-MARK
driver over (u,tau). This truncated additive kinetic driver has an
absolutely continuous endpoint law for every positive interval.

Indeed its exponent differs from that of the full additive a law by
the bounded removed-large-mark exponent, at most
C A (tau-u)eta^(-sigma). The full exponent is bounded below by
c_(d,sigma)(tau-u) times the appropriate kinetic frequency norm,
using a>=1. Thus the truncated characteristic function is integrable.
Fourier inversion supplies a bounded continuous density for this fixed
eta and fixed positive interval. No uniform density bound in eta or
tau-u is asserted. Mixture over the post-u state and proposal
configuration proves actual endpoint absolute continuity. The proposal
configuration is independent of the small-mark driver, as required.

Fubini/Tonelli then gives absolute continuity of full spacetime
occupation, from every deterministic start. Own-stopped occupation is
dominated by full occupation. This is the same legitimate last-PROPOSED
jump argument as TR3, with a truncated additive baseline; the Fourier
argument just paid that changed interface.

**Essential equation and cutoff error.**
Clip exterior-velocity f at its essential bound M, and multiply by the
usual smooth velocity cutoff equal to one around the comparison bases.
Call the resulting bounded compact-velocity test G. The separated tail
error is at most C Lambda M. The equation and its bounded source hold
almost everywhere after the representative repair of Section 2.
On the fixed comparison compact,

    |(L_(q_eta)-L_q)G|
        <=C_(d,sigma) A ||D_v^2G|| eta^(2-sigma)
        =e_eta ->0.                                      (RLC10)

No discrepancy smallness is needed for this vanishing bound. The actual
cutoff law has zero occupation of the equation's exceptional base set,
so its classical own-stopped Dynkin formula gives BOTH inequalities

    |G(t,z)-E G(t-zeta,Z_zeta)|
          <=(H+C Lambda M+e_eta) E zeta                  (RLC11)

for every start and own exit capped by a deterministic block duration.
The actual original q_eta row is used for both signs. In particular no
Pucci selector outside the residual-budget class is substituted.

**Localization and repeated contraction.**
The original upper bound A supplies the stable maximal estimates and
smooth phase Lyapunov estimate used in SH3. RLC9 supplies its contraction,
and RLC11 supplies the signed source comparison. Conditional marginal
laws are correct at every block start, so all three SH3 failure charges
(distance, accumulated time, and each marginal's own ambient exit) and
the expected total planned duration are bounded by C r_0^gamma. The
constants may depend on A through localization, as permitted.

SH5's finite-block telescope consequently bounds the initial function
difference by the remaining endpoint difference, 2M times failure
probability, and the total source charge. On every infinite nonfailed
chain the two synchronized endpoints converge to the same interior
phase and time, by SH3.5 and summability of r_n^gamma. The fixed
classical G is uniformly continuous on that compact, so the remaining
difference vanishes. Dominated convergence and then eta down to zero
for this fixed G give

    |f(t,z_1)-f(t,z_2)|<=C(M+H)d_*(z_1,z_2)^gamma.          (RLC12)

The one-path own-exit time comparison in SH6 uses RLC11, the upper-bound
stable maximal estimate and RLC12. It gives time exponent
gamma/(1+sigma), hence the stated Euclidean Hölder estimate. Undo the
lambda normalization. All constants have exactly the stated dependence.

The only imported multi-step deterministic argument is SH3--SH6, whose
full statements and complete separate reviews were read. Every changed
construction, discrepancy estimate and density/essential-equation
interface is supplied above. The theorem does not use a limiting
martingale law or a uniform endpoint density assertion.

## 7. Small-mark-only hypothesis and a symbol equivalent

Suppose RLC1 is known only for R<=1 with the integral restricted to
|w|<=1. Replace q by qhat=q on |w|<=1 and qhat=a on |w|>1.
For R>1,

    R^sigma int min(1,|w|^2/R^2)|qhat-a|nu
      =R^(sigma-2) int_(|w|<=1)|w|^2|q-a|nu
      <=delta lambda,

because sigma<2 and the hypothesis at R=1 bounds the last integral.
Thus qhat satisfies the full RLC1. The original equation becomes
the qhat equation with

    hhat=h+(L_q-L_qhat)f,
    ||hhat||_infinity<=H+C_(d,sigma)Lambda M.              (RLC13)

The complete receiving tail is paid in this explicit source term,
not dropped. Applying the theorem to qhat proves the local version.
It still gives a theorem for the original bounded classical f.

There is also an equivalent positive residual symbol formulation up
to constants depending only on d,sigma. At a fixed base set

    psi_res(eta)=int [1-cos(eta.w)] |q-a|nu(dw).

RLC1 implies psi_res(eta)<=C delta lambda |eta|^sigma because
1-cos u<=2 min(u^2,1). Conversely suppose this symbol inequality
holds for every eta. Average it over the Euclidean unit ball after
eta=theta/R. The function

    F(y)= |B_1|^(-1) int_(B_1)[1-cos(theta.y)]dtheta

satisfies F(y)>=c_d min(|y|^2,1). Near zero use its positive quadratic
Taylor form; on compact annuli strict positivity follows because a
nonzero linear phase cannot be in 2pi Z almost everywhere; at infinity
the averaged cosine tends to zero by the elementary Fourier decay of
an integrable indicator. Therefore

    int min(1,|w|^2/R^2)|q-a|nu(dw)
                   <=C_(d,sigma)delta lambda R^(-sigma). (RLC14)

This concerns the POSITIVE symbol of the ABSOLUTE discrepancy. A bound
on the signed generator-symbol difference cannot be substituted.

## 8. Full contrast on moving mark bands: an explicit criterion example

This section exhibits coefficients allowed by RLC1 without pointwise
closeness to any additive reference; it does not claim novelty relative
to every historical proper class.

Let 0<omega<1/4. In each unit log-radius cell [j,j+1), j in Z, allow
one interval of length at most omega, whose left endpoint may depend
arbitrarily and measurably on the base. The multiplier q may differ
from a on the corresponding even radial band by the full amount
Lambda-lambda, with arbitrary even angular dependence there.
No common band locations are assumed.

For every fixed base, the logarithmic measure of the active radii in
each unit cell is at most omega. Passing to u=log(|w|/R), the budget
integrand is bounded by

    (Lambda-lambda)|S^(d-1)|
      [ exp((2-sigma)u) 1_(u<=0)
            +exp(-sigma u)1_(u>0)] du.

The shifted unit-cell partition can cross u=0 in at most two cells.
On either side, summing the exponential weights over cells gives

    B(q,a)<= C_(d,sigma) (Lambda-lambda)omega/lambda.       (RLC15)

For example, bound the supremum weight on each unit cell and use
integral_active weight <=omega times that supremum. Its two geometric
series have ratios exp(-(2-sigma)) and exp(-sigma).
Choose omega structurally small compared with lambda/(Lambda-lambda).
RLC1 then holds at the full fixed contrast, even if there is an active
rough interval in EVERY logarithmic cell and the band locations move
with (t,x,v).

For the exhibited example, choose the SAME positive logarithmic width
omega and full angular sphere in EVERY negative log cell, with discrepancy
Lambda-lambda there. Its critical square-Dini remainder relative to
the displayed a then has infinite integral: each cell contributes
(Lambda-lambda)^2 |S^(d-1)| omega. Merely having infinitely many active
cells would not imply this if their widths or angular fractions were
summable. As bases vary, band positions
can sweep every radius, so there need not be any fixed sparse global
band support. Taking a=lambda and a phase parameter ranging over all
translations of the active interval makes q attain both lambda and
Lambda at every physical mark across base points; its uniform pointwise
distance from any additive reference is at least (Lambda-lambda)/2.
These facts distinguish the displayed hypotheses from pointwise
small contrast, the displayed square-Dini decomposition, and the
inherited fixed-global-band SAH hypothesis. They do not rule out every
alternative Hilbert representation of an individual example.

The unrestricted ellipticity class permits full discrepancy throughout
every cell, for which the RLC budget is a contrast-sized positive
constant. There is no inference of its required smallness.

## 9. Sources, scope and next obligation

Complete inspected source arguments:

- SH, research/legacy-root/notes/undated/small_contrast_holder.md,
  current status-bearing blob 7aef75dccbcd68275be69ba320bcf6bf25f04c4b;
  frozen proof 4962c5331f142199a498714e2e0ec9a2bd78e2bb.
- SH separate review,
  research/legacy-root/notes/undated/small_contrast_independent_audit.md,
  blob 4176efe66d8c2d2ed047a287c9c049930e76fc2f.
- TR, research/legacy-root/notes/undated/time_dependent_reference_holder.md,
  current blob 637abb483ddb16c1a524b6b7055de737e41ed35e;
  complete review time_reference_audit.md,
  blob 6f247f8b957a43fa22f8c14b8829443b492f9c09.
- ABA26, research/2026-11-16-continuation/notes/
  fourier_additive_baseline_absorption_and_uniform_contrast_threshold.md,
  inspected for its core-convolution refinement. RLC7 also proves
  the exact elementary fact needed here directly.
- EDH and SAH were read to retain the distinction between square-Dini,
  globally separated bands, and the present state-dependent budget.

Independent review should reconstruct the signed common-proposal
coupling, the uniform residual maximal bound, the small-mark density
argument after the last proposed jump, and the full classical interface.
The new all-contrast example is a sparse-discrepancy class, not a solution
for arbitrary contrast-size residual Lévy budgets.

The next mathematical action is to replace the smallness absorption in
RLC9 by a mechanism using repeated actual reset overlap or a sharper
signed coupling. RLC4 alone does not supply that replacement.
