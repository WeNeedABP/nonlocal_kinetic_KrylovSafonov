# A full-row receiver hazard forces genuine individual fidelity exits

Date: 3 November 2026. Author: `/root/trace_geometry`.
Status: complete auxiliary candidate; independent audit requested.

This is a source-sensitive consequence of the individually stopped
opposite-color family in FSG. It uses actual jumps of the original full
row. It does not infer communication from finite crossing currents, nor
claim that its quantitative constant closes the sharp-profile argument.

## HFE1. Scope, predictable convention, and receiving scale

Use exactly FSG1--2: two independent original paths with tags 0 and 1,
the same continuous sharp profile U_alpha, martingales

    M_i(t)=U_alpha(t,X_i(t),V_i(t)),
    E|M_i(T)-i|<=C_T alpha,

and the exact same-time modulus with `k=1+sigma`,

    |U_alpha(t,x,v)-U_alpha(t,y,w)|
       <=(|v-w|^8+|x-y|^(8/k))^(alpha/8).

Let K>=1, R>=1 exceed the initial velocity bound, and let kappa_i and
kappa=min(kappa_0,kappa_1) be FSG's genuine individual fidelity and
velocity stops, with fidelity threshold K alpha and velocity radius R.
In jump integrals, the before-stop flag is `1_(t<=kappa)`, a predictable
left-continuous process. It includes an exit-causing jump at kappa.
Ordinary dt integrals may equivalently be written over `0<t<kappa`.

Assume `alpha<=1/(8K)`, and set

    eta=(1/4) exp(-8K),      ell=eta^k.

At a pre-stop state with `|D|=|X_1-X_0|<=ell`, define the two genuine
receiving sets

    E_i(t)={w: |V_(i,t-)+w-V_(1-i,t-)|<=eta},  i=0,1.

These are predictable mark intervals of length 2 eta. FSG6 implies a
strict pre-stop velocity gap much larger than eta on this tube. Hence
the intervals stay away from w=0. Their rates are finite, and
`|w|<=2R+eta` on either interval. There is no alteration of the actual
kernel or continuation law.

## HFE2. Every indicated jump forces an actual fidelity stop

At such a jump of path i, the other path has no simultaneous velocity
jump, almost surely. The post-jump phase gap obeys

    (|Delta V_post|^8+|D|^(8/k))^(1/8)
                <=2^(1/8) eta < exp(-8K).

Thus the post-jump profile difference is at most `exp(-8K alpha)`.
For `0<=8K alpha<=1`, the elementary inequality
`exp(-x)<=1-x/2` gives

    |M_i(t)-i|
       >=1-|M_(1-i)(t-)-(1-i)|-exp(-8K alpha)
       >=3K alpha.                                      (HFE1)

The other individual's pre-stop error is at most K alpha. Therefore
the indicated jump is a strict fidelity exit of path i, regardless of
whether it simultaneously crosses the velocity radius. Its original
POST-jump value is precisely the one in HFE1.

Let N be the total number of these indicated jumps, summed over both
paths, with the before-stop flag and `|D|<=ell`. Pathwise `N<=1`: any
first indicated jump terminates the pair. If an unrelated exit occurs
earlier, no later indicated jump is counted. Equality-level conventions
at continuous fidelity exits do not affect this statement.

## HFE3. Exact source payment and a positive tube bound

Write K_i(t,w) for the actual predictable full jump density. Compensation
of the original marked jumps gives

    E N = E integral_0^kappa 1_(|D_t|<=ell)
                    sum_(i=0,1) integral_(E_i(t)) K_i(t,w)dw dt. (HFE2)

No future survival indicator is inserted into a compensator. The sole
survival factor is the predictable before-stop flag above.

At an indicated exit, HFE1 and optional sampling at the genuine pair
stop yield

    3K alpha E N
       <=E[|M_0(kappa)|+|M_1(kappa)-1|]
       <=2C_T alpha.

Consequently the full source payment is

    E integral_0^kappa 1_(|D_t|<=ell)
                    sum_i integral_(E_i(t)) K_i(t,w)dw dt
                         <=2C_T/(3K).                   (HFE3)

The original lower row gives the explicit lower rate

    q_(K,R)=4 lambda eta (2R+eta)^(-1-sigma).

In this convention each path contributes its interval of length 2 eta.
If a different centered-generator normalization is used, the matching
fixed factor is absorbed into lambda. Therefore

    q_(K,R) E integral_0^kappa 1_(|D_t|<=ell)dt
                         <=2C_T/(3K).                   (HFE4)

This bound is a positive actual-source statement. It would not follow
for the free singular streams or the planned finite-variation network,
which lack the stipulated full stable receiving row.

## HFE4. An actual meeting gives a short forward loss opportunity

Let S be any stopping time with `S<kappa`, `D_S=0`, and `S+h<=T`, where

    h=ell/(4R).

Before kappa, both velocities have magnitude at most R. Thus, throughout
`[S,(S+h) wedge kappa)`,

    |D_t|<=2R(t-S)<=ell/2.

The indicated source hazard is consequently at least q_(K,R) for as
long as the pair survives in this interval. The standard conditional
hazard comparison gives

    P(kappa>S+h | F_S)<=exp(-q_(K,R) h) on {S<kappa}. (HFE5)

For clarity, this comparison does not assume independent increments
of the original state-dependent marked row. Thin the indicated marks
predictably to rate q_(K,R) while the pair survives in the displayed
tube, using independent auxiliary uniforms. After death complete this
auxiliary counting process by a fresh clock of the same rate. Its
conditional compensator after S is the deterministic clock q_(K,R)dt,
so it is Poisson relative to the extended filtration, as in FPM's
deterministic-rate source lemma. Survival past S+h implies no mark of
this clock in `(S,S+h]`, proving HFE5. Thinning only diagnoses the
original jumps and changes neither marginal law.

Other deaths, including velocity exits, can only strengthen HFE5. The
source payment HFE3 continues to single out jumps that themselves
cause a genuine fidelity exit. Thus the two statements do not confuse
velocity deletion with a receiving-value error.

## HFE5. Exact quantitative limitation

The short opportunity furnished here has size

    q_(K,R) h
       =lambda eta^(k+1) / [R(2R+eta)^(1+sigma)].       (HFE6)

For fixed R this decays like `exp(-8(2+sigma)K)`. By contrast the
available original-profile deletion upper bound is of order `C_T/K`
(plus the velocity-exit tail). Increasing K to retain nearly all
individuals therefore does not turn HFE5 alone into a contradiction.
No comparison of these constants in the favorable direction has been
proved.

This identifies a concrete actual-row interface for a further argument:
use the positive receiver hazard together with a genuinely accumulated
or signed crossing gain that is stronger than a single clearance-scale
opportunity. Finite normal currents, unweighted count integrability,
and the ordinary binary graph alone do not provide that additional gain.

## Supporting arguments

* `trace_individual_fidelity_stops_cross_current.md`, blob
  `945d82144d96b02ee4b5684f609d5de56c9c48b5` (FSG), and its independent
  audit `entropy_audit_individual_fidelity_cross_current.md`, blob
  `3bfb653e5e1fa1712ead83331a09662370b0864f`.
* `trace_uniform_scalar_first_passage_moments.md`, blob
  `8d8ed2e85857faf6f2289a7b5880daeb467aba7a` (FPM), for the already
  checked deterministic-rate thinning fact used only in HFE5.

HFE1--4 are derived directly above from those inputs and the full row.
They retain the original continuous U, the actual event chronology,
and the true post-stop faces.
