# Exact Holder regularity under a finite relative-square forecast perturbation

Date: 19 November 2026 UTC. Author: `/root/native_law`; the vanishing
blowup-cost observation in Section 6 was also supplied by `/root`.
Identifier: **FHP32**, version 1. Status: proved proper-class corollary,
independent audit requested. The unrestricted target remains open.

## 1. Complete scope of the extra hypothesis

Keep every hypothesis, domain, exterior-value convention and requested
conclusion in `docs/research/TARGET.md`. Write sigma=2s and nu(dw)
=|w|^(-d-sigma)dw. Let k(t,x,v,w) be the ORIGINAL full multiplier.
Assume there is a reference multiplier a(t,x,v,w), with the SAME
increment symmetry and bounds lambda<=a<=Lambda, belonging to FSW32's
class with at most N temporal switches:

    a(t,x,v,w)=a_l(t,b_l x+(c_l-b_l t)v,w)
                                  on each time segment I_l.   (FHP1)

Here each (b_l,c_l) is a pair of real scalars, not both zero. Assume
jointly almost everywhere on the original equation base

    int |k(t,x,v,w)-a(t,x,v,w)|^2/a(t,x,v,w) nu(dw)
                           <= M < infinity.                    (FHP2)

This is the FULL unweighted stable relative-square integral, including
all small and all outer marks. Equivalently one may assume its small
mark part and add the structural bounded outer tail to M. It is
strictly stronger near zero than the critical logarithmic/square-Dini
norm int |k-a|^2 |w|^(-d)dw. No latter norm is substituted for FHP2.

Then the EXACT target Holder estimate holds for a positive Euclidean
exponent and finite constant depending only on

    d,s,lambda,Lambda,N,M.                                  (FHP3)

The original k may have arbitrary measurable dependence on x and v
within this explicitly bounded perturbation. It is never replaced by
a in the original source/martingale argument. No regularity of k or a
is assumed beyond the target's kernel hypotheses.

## 2. Supporting sources and what is new

AFC32, `native_affine_forecast_exact_holder_corollary.md`, frozen
`ee68b97e9921d109508a817ad60aea49af8d21ed`, supplies the exact affine
class, all source/marked-channel interfaces and the across-focus
chart. Its source/domain audit is
`e243b04851b800921dc5c5979ddaf5aa50c3210c`.
FSW32, `native_finite_forecast_switching_holder.md`, frozen
`76ec3f849eb91a536934fba015a04d6d635d4979`, supplies the finite
temporal complexity argument, with independent audit
`f74fc90892efae90a15f0de2c49d31a8236545a7`.
The complete XIH/NDF sources and matching independent audits were
read at the exact versions listed in AFC32. The uniform positive
common spatial mass deduction from NDF was written and independently
audited in FCF32 Section 3, frozen
`84cefccbfd835d4aa7301ec3c83b4af1eb631d1d`, full audit
`60685c8901593f349f8cfa246e83d253ce6d35e4`.

The new ingredient is a direct finite-stage likelihood comparison.
Its elementary proof is given below and never assumes uniqueness of
a generic rough infinite-activity martingale problem. The cutoff is
removed only AFTER comparing the two actual finite-interlacing laws.

## 3. Exact extension, scaling, cutoff and residual laws

First extend/repair the reference in its time/forecast/mark variables
as in AFC32, including at a focus. On the original equation base keep
k on a full-measure set where FHP2, evenness and the stable bounds
hold on almost every mark. Repair increment-null exceptions without
changing generators or FHP2. On bad base points and outside that
equation region extend the ORIGINAL k by the repaired reference a.
The difference is zero there, so FHP2 remains a pointwise base bound
after this repair. The original source equation is unchanged almost
everywhere. Fixed-stage phase occupation pays its exceptional sets.

Under a Galilean kinetic dilation of velocity radius r<=1 the
forecast reference remains in the same at-most-N-switch class, and
the EXACT relative-square rescaling is

    int |k(rw)-a(rw)|^2/a(rw) nu(dw)
       =r^sigma int |k(u)-a(u)|^2/a(u) nu(du)
       <=r^sigma M <=M.                                 (FHP4)

The time/base arguments in this identity are the transformed ones;
no base modulus is used. Time reflection and Galilean translations
only compose those arguments and do not change the bound.

At every classical stage replace BOTH multipliers on |w|<delta_j
by lambda. The original-to-cutoff generator error for the original
classical profile tends to zero by its individual velocity Hessian;
delta_j is chosen after that test, exactly as in ROR/XIH. The two
cutoff rows now coincide on the full additive small core. Above the
core both are constructed by actual finite measurable proposals.

Separate the same fixed marked finite channel J from BOTH rows before
either native limit. Since J(w)<=lambda nu(w)/2, both residual rows
q_j and q0_j lie between lambda/2 and Lambda. Their difference is
unchanged, and their full squared relative cost obeys

    int |q_j-q0_j|^2/q0_j nu <= C_(lambda,Lambda) M,
    int |q_j-q0_j|^2/q_j  nu <= C_(lambda,Lambda) M.     (FHP5)

Indeed q0_j>=a_j/2 and the corresponding reverse denominator is
uniformly comparable. Below delta_j the residual rows still coincide.
The actual original residual law is precisely the count-augmented
J-removed law required by LSP, as in AFC32 Section 5. Its reference
is used only for comparison, with no assertion that the original
profile solves a reference-row equation.

The original-law source identities, literal source exits, complete
receivers, small-power UI, and the two native limit orders are thus
unchanged. Neither a path is killed nor an exit value erased to
obtain FHP5.

## 4. Finite-stage likelihood moments, retaining every physical mark

Fix a finite elapsed interval of length L. Conditional on any common
entrance law, let P be the actual ORIGINAL residual law with row q_j,
and R the reference residual law with q0_j. They have the same drift
X'=-V and identical additive core. On |w|>=delta_j their full rates
are finite and mutually strictly positive, with ratios in one compact
subinterval of (0,infinity) depending only on lambda,Lambda.

The usual direct marked-Poisson likelihood is therefore valid for
these explicit interlacing recursions. Set Z=dR/dP. Evenness makes
the difference of all symmetric annular first moments zero, so no
unrecorded velocity drift is introduced by the change of rates.
For any p>1 the compensated finite-jump exponential gives

    E_P Z^p <= exp(C_p M L),
    E_R (dP/dR)^p <= exp(C_p M L),                     (FHP6)

uniformly in delta_j, the entrance state and its label. To see the
first inequality directly, let z=q0_j/q_j. In the p-th-power
likelihood the compensator correction is

    int q_j [z^p-1-p(z-1)] nu dt.

On the stated compact ratio interval its bracket is at most
C_p(z-1)^2. FHP5 bounds the integral by C_p M L. The remaining
nonnegative compensated exponential has expectation at most one;
at finite cutoff its bounded finite-rate construction also yields
the exact likelihood. The reverse calculation is identical. This
argument includes every |w|>=delta_j, not merely a bounded annulus;
the complete common |w|<delta_j activity is present under both laws.

In particular, for ANY measurable projection of the paths, if r=dR/dP
denotes the projected Radon--Nikodym derivative, Jensen gives

    int r^2 dP <= K_L:=exp(C M L).                     (FHP7)

The same statements hold for subprobability laws obtained by fixing
the original immutable tag and restricting the common entrance to
a fixed event measurable at the entrance time. Their total mass is
at most one, so K_L remains a valid bound. No tag is read by either
physical row.

## 5. Positive original spatial common mass transfers to the actual law

Here is the precise elementary comparison that will be used. Suppose
R_0,R_1 are two reference finite spatial measures and their common
part nu_c has mass at least m>0. Suppose R_i<<P_i and

    int (dR_i/dP_i)^2 dP_i <=K,                 i=0,1.

Put B_i={dR_i/dP_i>4K/m}. Then R_i(B_i)<=m/4, by the
displayed second-moment bound. Hence nu_c outside B_0 union B_1 has
mass at least m/2. On that remaining set, each P_i dominates
(m/(4K))nu_c. Therefore

    (P_0 wedge P_1)(whole space)>=m^2/(8K)>0.           (FHP8)

This proof needs no Lebesgue density for P_i and no uniform pointwise
lower density for the reference. It compares measures at the SAME
physical time and ORIGINAL position.

Apply the FSW pigeonhole/chart argument on [0,H_N], H_N=6(N+1),
to the reference at every classical stage. On one selected one-unit
block its reference kinetic chart has uniform full stable constants.
Choose the same block on the successive subsequences, from the fixed
finite list in FSW5. The actual original law has the usual upper-row
moment bound, so at this block's entrance each tag puts a fixed
positive mass in one compact phase set. Restrict both laws to those
ENTRANCE events, and start the reference continuation from the actual
original entrance sublaws. Its future common velocity family is fixed,
not recomputed from a conditional label.

On the latter half-block NDF and its tube lemma give uniform C1
reference position densities and positive lower mass in every fixed
open spatial ball, over all such entrance sublaws. The compactness
argument of FCF32 Section 3 gives a common reference mass m>0,
uniform over stages, native parameters, switch positions and forecast
pairs. It may depend on the structural data and N through the
entrance compact. FHP7--8 therefore give one uniform positive common
mass for the ACTUAL original tagged residual position laws at all
those physical times, with an additional allowed dependence on M.

This common mass survives the actual limiting procedure without
postulating any limiting likelihood or reference kernel. For each
stage form the time-retaining common spatial submeasure on the
half-block. Its mass has the just-proved positive lower bound.
It is dominated by either original tagged occupation measure, and
the same stable moment bound makes these submeasures uniformly
tight. Pass a subsequence at the inner classical limit and then the
outer native limit. The resulting nonzero measure is still dominated
by BOTH limiting tagged original-position occupations.

But LSP for this exact original J-removed law says those two
occupations are carried by disjoint sets {I=chi(t,x)} at ordinary
times. They are mutually singular and cannot have a nonzero common
submeasure. This contradiction proves FHP3 by the same original
sharp-failure return as AFC32/FSW. No phase-density or Markov claim
about either limiting law has been used.

## 6. Cleaner vanishing-cost route when the original blowup scale vanishes

The preceding bounded-cost proof does not need to identify which
index carries the original spatial zoom. In the usual sharp-failure
blowup where the physical velocity radii r_j tend to zero, FHP4 gives
the stronger cost r_j^sigma M at EACH classical stage. The direct
finite-stage relative entropy calculation gives

    KL(P_j||R_j) <= C L r_j^sigma M,
    ||P_j-R_j||_TV <= C sqrt(L r_j^sigma M).             (FHP9)

For the first inequality use
q_j log(q_j/q0_j)-q_j+q0_j <=C(q_j-q0_j)^2/q0_j;
the second is the elementary Pinsker bound with its convention
absorbed in C. The same common inner cutoff and J subtraction were
already made in FHP5. Thus the FULL original and reference path laws
become close before their classical limit. The reference's uniform
NDF spatial Fourier conclusions can then be passed directly to the
original limiting law. This is an alternative shorter closure when
that vanishing zoom is invoked explicitly, not an assumption needed
to conceal a missing bounded-cost comparison.

## 7. Limits of the statement

The bound FHP2 is an additional parameter of a proper coefficient
class. General bounded even elliptic rows need not satisfy it with
ANY finite M relative to an affine forecast row. Critical square-Dini
control alone is not enough for the full path likelihood calculation
above. A finite temporal mixture of different forecasts is not
silently identified with a single reference unless FHP1 and FHP2
are actually verified. No result about the own-history forecast
feedback defect FCF18 is deduced from this theorem.
