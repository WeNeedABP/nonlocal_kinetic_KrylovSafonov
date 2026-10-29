# Energy rigidity needs projected L1 occupation, not phase density or a collision clock

Date: 2026-10-29. Author: `/root/coupling`.
Status: complete strengthening of ECR; independent review requested.

ECR is `coupling_recurrent_clock_energy_rigidity.md`, source blob
`96209ddf247914ec5a1e87c4bf8e4f3d44154d0a`. Its two-transpose-test
PDE compactness argument remains unchanged. This note replaces its
phase Lebesgue lower bound and phase uniform integrability by strictly
projected assumptions. The conditional velocity law may be singular
or monokinetic. The unrestricted target remains unresolved.

## PER1. Exact replacement hypotheses

Keep ECR's connected bounded spacetime rectangle D, actual laws P_n,
classical fields u_n, equations, full energy E_n->0, two compact
probability tests psi_j with distinct means, and exact transpose
conditions ECR1.4--1.5. Let

    nu_n^R(dt dx)=int_(|v|<=R) mu_n(dt dx dv),
    nu_n(dt dx)=int_R mu_n(dt dx dv).

Replace ECR1.2 and its phase uniform integrability by:

1. There are nonnegative measurable r_R(t,x), increasing with integer
   R, such that nu_n^R>=r_R dt dx on D for every n, and

       lim_(R->infinity) r_R(t,x)>0
                               for Lebesgue-a.e. (t,x) in D. (PER1.1)

   No positive uniform lower constant is required.

2. On each compact subrectangle of D the FULL spatial occupations
   nu_n have uniformly integrable Lebesgue densities.

3. For some fixed 0<=a<sigma/2,

       |u_n(t,x,v)|<=C_D (1+|v|)^a on D times R,     (PER1.2)

   uniformly in n. More generally it suffices to assume the common
   local bounds of ECR and a uniform vanishing weighted L2 tail with
   weight omega(v)=(1+|v|)^(-1-sigma).

Then ECR's conclusion holds: along a subsequence u_n converges to a
constant in ordinary local phase L2 and in L1 of the ACTUAL occupation
on every compact phase box. In particular two fixed positive tagged
occupation masses and vanishing tag deficit on such a box are
incompatible with the other hypotheses.

For ONE fixed actual law, hypotheses 1--2 follow merely from the
existence of a spatial occupation density rho(t,x) which is positive
for Lebesgue-a.e. point of D. It need only be in L1. Neither an Lp
bound with p>1, a phase density, nor finiteness of a self-density or
Gaussian collision clock is assumed.

## PER2. Anchor the receiving average at an actual departure

Let m_n(t,x)=int psi_1(s)u_n(t,x,s)ds. Fix R. At any actual departure
velocity b with |b|<=R, the lower stable bound gives

    Gamma_n(u_n)(t,x,b)
       >=c_R int omega(v)|u_n(t,x,v)-u_n(t,x,b)|^2 dv. (PER2.1)

Since psi_1/omega is bounded, Jensen's inequality also gives

    |u_n(t,x,b)-m_n(t,x)|^2
                                      <=C_R Gamma_n(u_n)(t,x,b). (PER2.2)

The triangle inequality in squared form and int omega<infinity now
yield the pointwise estimate

    A_n(t,x):=int omega(v)|u_n(t,x,v)-m_n(t,x)|^2 dv
                                      <=C_R Gamma_n(u_n)(t,x,b), (PER2.3)

for EVERY bounded departure b for which the energy is finite. These
formulas use the entire receiving row. The averaging measure psi_1
is a test measure on receivers, not a presumed conditional law of
the actual source velocity.

Disintegrate the restriction of mu_n to |v|<=R over nu_n^R. From
nu_n^R>=r_R dt dx one obtains a submeasure

    r_R(t,x)dt dx eta_(n,R,t,x)(dv)<=mu_n|_(|v|<=R),

where eta is a probability kernel on |v|<=R at r_R dt dx-almost every
base. Explicitly take the Radon--Nikodym weight of r_R dt dx relative
to nu_n^R, bounded by one, in that disintegration. Average (PER2.3)
against this kernel and integrate:

    int_D r_R A_n dt dx <=C_R E_n ->0.               (PER2.4)

This argument neither changes the actual process law nor transfers
its compensator to a weighted law. It is just an inequality between
nonnegative occupation integrals.

## PER3. A positive-a.e. exhaustion is enough for ordinary compactness

For a bounded velocity interval B, put

    A_n^B(t,x)=int_B |u_n(t,x,v)-m_n(t,x)|^2 dv.

It is uniformly bounded on D by the local field bound. On {r_R>=delta},
(PER2.4) and the lower bound for omega on B imply

    int_(r_R>=delta) A_n^B dt dx<=C_(R,B) delta^(-1)E_n.

By monotone exhaustion and (PER1.1), first choose R so that
Leb{r_R=0} is as small as desired, and then delta>0 so that
Leb{r_R<delta} is equally small. The common bound for A_n^B pays
this exceptional set. Therefore

    int_D A_n^B dt dx ->0                            (PER3.1)

for every bounded B. This is a qualitative argument; no rate is
asserted if the lower envelopes can approach zero rapidly.

The transpose error on |v|>M is uniformly small in L2(D), by
Cauchy--Schwarz, ECR1.4, and the common field envelope:

    |int_(|v|>M) G_(n,j)(u_n-m_n)dv|^2
       <=C int_(|v|>M) omega(v)(1+|v|)^(2a)dv ->0.  (PER3.2)

On |v|<=M, (PER3.1) and the uniform weighted transpose bound give
convergence of that error in L2(D). The compactly supported zero-
and first-moment errors also tend to zero by (PER3.1). Thus ECR3.1
again implies both derivatives of m_n tend to zero in H^(-1)(D).
ECR3's explicit Fourier argument proves strong local L2 convergence
of m_n to a constant c and hence ordinary local phase L2 convergence
of u_n to c.

## PER4. Transfer back to the actual possibly singular velocity law

The actual source estimate (PER2.2), integrated against the original
occupation, shows for each fixed R and compact D_0 contained in D,

    int_(D_0 times [-R,R]) |u_n(t,x,v)-m_n(t,x)|^2 dmu_n
                                                   <=C_R E_n ->0. (PER4.1)

Thus no phase density is needed to evaluate the field at the actual
velocity. Its difference from the common receiving average is paid
directly by the same full jump energy.

On the other hand m_n->c strongly locally in ordinary L2(dt dx),
and the m_n are uniformly bounded. Uniform integrability of the
spatial occupation densities therefore gives

    int_(D_0) |m_n-c|dnu_n ->0.                     (PER4.2)

Combine (PER4.1), finite occupation mass, and (PER4.2) to obtain
int_K |u_n-c|dmu_n->0 on compact phase boxes K. ECR4's elementary
two-tag triangle inequality proves the stated contradiction.

## PER5. The fixed-law L1 specialization is exact

Suppose mu_n is one fixed occupation mu, whose full spatial projection
is rho(t,x)dt dx on D with rho>0 almost everywhere. Each restricted
projection nu^R is also absolutely continuous, since nu^R<=nu.
Choose its densities r_R monotonically in R. Monotone convergence
of these measures gives r_R increasing to rho almost everywhere.
This proves (PER1.1). The fixed spatial density is integrable and
therefore uniformly integrable on compact sets. It may have an
infinite square integral, and the conditional velocity laws need
not be absolutely continuous.

For the fixed NSA/PCK laws, the previously paid q lower marginal
and FRA occupation density give these projected hypotheses. Their
infinite clocks are consistent with PER because the conclusion
concerns classical field families with vanishing full energy and
deficit, which the clock construction never supplied.

## PER6. What this still does not infer

A weak limit with positive spatial density does not by itself give
the common lower envelopes (PER1.1) for a varying sequence. Likewise
full topological support does not imply a density positive almost
everywhere, and individual absolute continuity is not uniform
integrability for a family. These hypotheses cannot be removed by
renaming them as fresh-source consequences.

The two exact transpose tests remain a substantive separate input.
They are verified for the fixed recurrent NSA coefficient in ECR5,
but not for arbitrary bounded measurable rows. Finally, a continuous
limiting sharp profile is not automatically a classical solution
of the PDE needed in ECR3. The original-classical realization and
source passage must be preserved if this criterion is used in the
main proof. This note is an L1 projected-density energy criterion,
not an unconditional exclusion of arbitrary Borel spatial tags.
