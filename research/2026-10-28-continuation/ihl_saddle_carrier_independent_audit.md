# Independent audit of the saddle carrier construction

Date: 2026-10-28. Author: /root/ihl_audit.
Verdict: NO GAP FOUND in ESC's deterministic construction. The strictly
convex version also has a provable failure of the original W2,1 Airy
condition, as shown below.

Audited source: `entropy_compatibility_saddle_carrier_countertest.md`,
Git blob `07542addc431f348e311d27f4d88a00627463b9b`.

## A. Cantor coding and derivative estimates

The symmetric fat Cantor construction with gap lengths
ell_n=c 2^{-alpha(n-1)}, alpha=3/2, is feasible when the stated total
removed length is less than one. Symmetry makes the surviving
Lebesgue mass in every level-n cylinder equal to |E|2^{-n}; normalized
Lebesgue measure on E therefore gives independent fair code bits.

For m=3, first differing fixed digit at block n changes the coupled
random variable by at most C2^{-4(n-1)}. The 1-Lipschitz hinge payoff
therefore gives the same bound for the integrated CDF P. The CDF
bound C2^{-3(n-1)} follows from the common prefix cylinder masses.
Two Cantor points first separated at level n are at distance at
least ell_n. These estimates give a derivative zero on E for P,
and also for C at its differentiability points.

Smooth interpolation across a gap produces exactly the three stated
exponents: 4-alpha=5/2 for P_h, 4-2alpha=1 for P_hh, and
3-alpha=3/2 for C_h. The endpoint condition theta'=0 and the first
decaying bound give continuous P_h across E. Summing the bounded
gap second derivatives reconstructs P_h without a singular Cantor
part: each complete gap has zero integrated second derivative and
P_h vanishes on its two endpoints and on E. Thus P_h is globally
Lipschitz in h. The analogous CDF estimates pay bounded C_h.

Continuity of P_y=C follows from the uniform CDF modulus and the
h continuity. Continuity of P_h in y on every gap is immediate from
the continuous potentials at its endpoints, and its uniform decay
near E completes joint C1 regularity of P. The mixed derivative is
the stated bounded function, not a hidden singular measure.

## B. Convex correction and the moving carrier

The explicit k(h) dominates |P_hh(h,y)| uniformly in y. Hence

    V=K+epsilon h^2/2-P,
    V_hh=k+epsilon-P_hh>=epsilon,
    V_hy=-C_h,             -V_yy=nu_h(dy)dh.

Every nu_h is a nonatomic singular measure, including the finite
mixtures in the complementary gaps. Its joint measure is singular
by disintegration/Fubini. Averaging h over E randomizes every fixed
bit independently, giving exactly |E| times Lebesgue measure in y.
There can therefore be no common null y carrier.

The only singular Hessian entry is yy. A singular rank-one theorem
for BV gradients is fully consistent with this example. Convexity
in h, concavity in y, bounded mixed derivative, and even uniformly
positive bounded V_hh do not imply the desired common-carrier
conclusion.

## C. In this explicit example the conjugate is not W2,1

Take epsilon>0 and write T=V_h, G(h,y)=(T(h,y),y). The bounds just
proved make G bi-Lipschitz locally onto its image, because T_h is
bounded above and below by positive constants and T_y is bounded.
The convex partial conjugate U satisfies U_y=C composed with G^{-1}.

Here the expression

    T_h(h,y)=k(h)+epsilon-P_hh(h,y)

has an explicit bounded representative, continuous in y for almost
every h, and bounded below by epsilon everywhere outside irrelevant
h-null endpoints. Thus T_h nu is a well-defined measure in this
particular construction. One has the exact measure identity

    D_yy U = G_#(T_h nu + C_h^2 dh dy).                 (A1)

A direct verification avoids any abstract multiplication of singular
measures. Mollify P only in y. Its h second derivative remains
bounded by k, so each corresponding T_delta still has derivative
at least epsilon in h. The conjugate U_delta is locally C1,1 and
ordinary change of variables gives (A1) with the mollified quantities.
The maps G_delta converge uniformly, while C_h,delta converges in
L2 on compact sets. For almost every h, continuity in y gives

    T_h,delta (nu_h convolved with eta_delta)
       -> T_h nu_h

weakly in y; the uniform bound and the unit masses allow integration
in h by dominated convergence. Convex Hessian measures of U_delta
converge to those of U. Passing to the limit proves (A1).

The measure T_h nu is nonzero and singular, and a bi-Lipschitz map
preserves singularity with respect to planar Lebesgue measure. Its
positive singular contribution in (A1) cannot cancel with the other
nonnegative term. Therefore U is not locally W2,1 on any region
containing positive nu mass. The missing original Airy condition is
an actual failed property of this example, not merely an unverified
property when epsilon>0.

This exact identity uses the explicit regular representative T_h of
ESC. It does not justify the same product in the general IHL/PLD
setting, where T_h is only an almost-everywhere density and nu is
singular. Nor does the example provide an actual stable kinetic law
or positive hinge production. It is a countertest to an abstract
saddle-carrier inference only.
