# Qualitative signed truncation and a nonstrict proper-cost obstruction

Date: 2026-10-27. Author: `/root/clock_hessian`.
Provenance: the author derived the qualitative middle-mark/tail truncation argument below. `/root/entropy_flux` supplied the finite large-jump hazard argument for nonstrict costs. The finite-cutoff barrier and measurable-selection interface were developed jointly as recorded in SCF. This note extends that interface beyond homogeneous positive-power costs; it does not construct a PDE counterexample.
Status: proof supplied, independent audit requested.

Inputs: SBP `8f5091c0cf6fe1454668449e820cfa21495e4311`; HAP `43d7b8a4083b16cb00093c28a5e14ba4e740a53d`; SCF `783f55d03b459b02dde3dcaebe1b2bd82d4bd86c`. The first two give the corrected singular barrier, and SCF proves its finite-cutoff inner-entry bound. All input scope restrictions are retained.

## QST1. A qualitative truncation lemma without homogeneity

Fix `0<sigma<2`, and let `G:R^2->R` be continuous, `C^1_Y C^2_W` away from the origin with the indicated derivatives jointly continuous there. Assume that for some `0<beta<sigma`,

    |G(Y,W)|<=C(1+rho(Y,W)^beta),
    rho(Y,W)=|Y|^(1/(1+sigma))+|W|.                         (QST1)

Let Pi be any joint Levy measure with even coordinate marginals bounded by `Lambda |w|^(-1-sigma)dw`; null coordinates are allowed. The marginals need not be identical, and no joint central symmetry is assumed. Use relative increment `h=u-w` and coordinate compensation. Let `Pi_eta` be the coordinate pushforward `u->u1_(|u|>eta)`, `w->w1_(|w|>eta)`, discarding null-null mass. For every compact kinetic annulus A,

    sup_(z in A) sup_Pi |J_Pi G(z)-J_(Pi_eta)G(z)| ->0
                                                as eta->0. (QST2)

To prove this, put `e=u1_(|u|<=eta)-w1_(|w|<=eta)` and `h_eta=h-e`. The exact difference integrand is

    G(Y,W+h_eta+e)-G(Y,W+h_eta)-G_W(Y,W)e.                  (QST3)

Choose `a_0>0` sufficiently small compared with the minimum radius on A. On `max(|u|,|w|)<=a_0`, all velocity arguments in the Taylor expansion stay in a fixed compact set disjoint from zero. The integrand is bounded by

    C_A (|e_u|+|e_w|)(|u|+|w|).

Marginal second moments and Cauchy--Schwarz bound its integral by `C_A eta^(1-sigma/2)`, uniformly in Pi and z.

Next fix a finite `L>a_0`. On `a_0<max(|u|,|w|)<=L`, the joint mass is bounded by a constant depending on `a_0`. The receiving arguments in QST3 range over a fixed compact set, including the joint origin if necessary. Uniform continuity of the G VALUES on that compact controls the raw difference by a modulus tending to zero with `2eta`. The source gradient term is at most `C_A eta`. No derivative at a receiving origin is used.

Finally take `L>=1` and `eta<=1`. On `max(|u|,|w|)>L`, QST1 bounds the absolute raw difference by

    C_A(1+|u|^beta+|w|^beta).

Its integral is at most `C_A L^(beta-sigma)`. For example,

    |u|^beta 1_(|w|>L)
       <=L^beta 1_(|w|>L)+|u|^beta 1_(|u|>L),

so each possible cross-coordinate term is controlled by a marginal tail or a marginal beta-moment tail. The prestate-gradient correction contributes at most `C_A eta L^(-sigma)`. First choose L large, then eta small for the first two regions. This proves QST2. The full actions themselves exist: small joint marks use the local Hessian, and large marks use QST1 with beta<sigma.

The same argument works for any fixed compact source set disjoint from the origin, and for any growth estimate uniform on its bounded spatial projection. The global bound QST1 is a convenient sufficient hypothesis. No explicit power rate in eta is asserted for the middle-mark region.

## QST2. Fixed constant marginals and the established barrier

Take constant marginals

    epsilon nu(du), nu(dw),
    nu(dw)=c_sigma |w|^(-1-sigma)dw,

with epsilon sufficiently small for HAP, and in addition `epsilon<3^(-sigma)`. Such a positive threshold exists at each fixed stable order.

HAP is written with unit Levy density. Its barrier `U_unit` is transferred to this normalization by

    U(Y,W)=U_unit(c_sigma Y,W).

Indeed the whole transport-plus-jump action is then `c_sigma` times the unit-density action at `(c_sigma Y,W)`. The two kinetic radii are comparable with fixed constants, and homogeneity, the cusp regularity, and cutoff consistency are preserved. SBP supplies HAP's positive core with `0<p<min(1,sigma)`. Thus SCF applies, giving for every `z_0!=0`, every fixed outer radius R and time T, all sufficiently small eta after ell is fixed, and every finite Borel controlled coupling with those truncated marginals,

    P(inner entry rho<=ell before outer exit rho>=R or time T)
        <=C(ell/rho(z_0))^p.                               (QST4)

No limiting coupled process is used in QST4.

## QST3. A large relative jump forces an outer exit

For any such joint plan with `eta<R`, the elementary inclusion

    {|w|>3R, |u|<=R} subset {|u-w|>2R}

gives

    Pi_eta(|u-w|>2R)
       >=nu(|w|>3R)-epsilon nu(|u|>R)
       =kappa R^(-sigma),
    kappa=(2c_sigma/sigma)(3^(-sigma)-epsilon)>0.            (QST5)

Before the outer stop `rho<R`, one has `|W|<R`, so each such relative mark makes the post-jump velocity exceed R in absolute value and forces an outer exit.

For the actual finite-rate process, kill it on either inner entry or outer exit. Its survival probability S(t) satisfies

    S(t)<=exp(-kappa R^(-sigma)t).                           (QST6)

One direct proof uses the compensated count of these forced-exit marks: conditional on every surviving history their intensity is at least the right side of QST5. Over a bounded horizon the constant proposal clock is finite, so the ordinary killed-survival integral inequality, or its integrating-factor supermartingale, gives QST6. Other jumps and continuous inner/outer exits can only decrease survival. Neither mark independence nor an uncontrolled relative Levy law is assumed. Taking the left limit as t increases to T gives the same bound for `P(tau_g>=T)`, where `tau_g` is the first geometric stop. This explicitly includes possible continuous exits exactly at T among the time failures.

## QST4. No globally proper nonnegative nonstrict cost

There is NO G satisfying QST1 and the regularity in QST1, additionally

    G>=0,
    a(R):=inf_(rho(z)>=R) G(z) ->infinity as R->infinity,    (QST7)

for which at every nonzero state the infimum over full joint couplings of the two constant marginals obeys

    inf_Pi [W G_Y+J_Pi G]<=0.                              (QST8)

Neither homogeneity nor a specified value at the origin is required. The statement assumes neither attainment of the infimum nor a measurable full-coupling choice.

Fix a start z_0!=0. Choose R>rho(z_0) with `a(R)>0` and

    G(z_0)/a(R)<=1/8.

Choose a finite T so large that the right side of QST6 is at most `1/4`. These two choices are independent of the subsequent inner radius ell.

For each `0<ell<rho(z_0)`, QST2 gives a uniform action error tending to zero on `ell<=rho<=R`. For every `d>0`, choose a full coupling with action at most `d/2` at each source and then eta so small that the uniform truncation error is at most `d/2`. This gives a finite coupling with action at most d at every source. The countable-dense-coupling selection proof in SCF4 applies unchanged: the padded marginal coupling space is compact metrizable, objective continuity follows from continuity of G and the fixed marginal beta-moment tails, and the first candidate with action at most `2d` defines a Borel policy. Thus it supplies an actual finite process with

    A_eta G<=2d

on the annulus. Choose eta after ell and d, also small enough for QST4 and eta<R.

Cap G above a level `B_G` exceeding both its pre-stop supremum and a(R). This cap agrees with G before stopping, lowers all receiving values, and pays at least a(R) at every outer landing, including overshoots. The finite-flight chain rule up to the common geometric/time stop gives

    E min(G(Z_tau),B_G)<=G(z_0)+2dT,
    P(outer exit before the common stop)
         <=[G(z_0)+2dT]/a(R).                              (QST9)

Choose d so small that `2dT/a(R)<=1/8`. The outer failure probability is at most `1/4`; the left-limit version of QST6 bounds the time failure probability by `1/4`. Consequently the probability of inner entry strictly before T and before an outer exit is at least `1/2`. But QST4 makes it at most `C(ell/rho(z_0))^p`, which tends to zero as ell tends to zero. This contradiction proves the stated nonexistence claim QST7--QST8.

In particular all globally coercive nonnegative homogeneous costs comparable to rho^beta, `0<beta<sigma`, are excluded, even with a NONPOSITIVE rather than strictly negative optimized action. This conclusion holds at every FIXED stable order for a sufficiently unequal constant pair of marginal intensities. The contrast threshold is existential, depending on the finite constants in the proved potential/corrector estimates; no explicit numerical threshold is claimed.

## QST5. Exact implication for the research route

An all-kernel global cost certificate whose hypotheses include the constant marginal pair above cannot exist in this class. This rules out that proposed universal proof route at large contrast; it is not a counterexample to the kinetic Holder target. A bounded or time-dependent cost, a nonproper cost, a method with additional state variables, or a different analytic regularity argument is outside the theorem. No solution of the original PDE is constructed or shown irregular.
