# Projected Sobolev gain with a possibly singular velocity carrier

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **PFC**, version 2.
Status: proved conditional linear-map estimate and an actual nonlinear
x-translation-invariant application; independent audit requested.
Root supplied the all-dimensional Frostman--Schur observation used
below. The mixed carrier premise is NOT established for native
x-dependent rows or their singular initial spatial sources.

## 1. A finite-frequency estimate for a scalar Frostman projection

Let r be a probability measure on R^d, possibly singular. Suppose
for some 0<beta<=1 and C_F>=1,

    sup_(|e|=1,c in R) r{|e.v-c|<=h}<=C_F h^beta,
                                      0<h<=1.          (PFC1)

For every c in L2(r), every unit e, and R>0,

    int_(|eta|<=R)|int c(v)e^(-i eta e.v)r(dv)|^2deta
          <=C_beta C_F R^(1-beta)int|c|^2dr.           (PFC2)

Proof: dominate the interval integral by a fixed multiple of the
same integral with Gaussian multiplier exp(-eta^2/R^2). Its kernel
on L2(r) is a positive constant times

    R exp[-c R^2|e.(v-v')|^2].

For R>=1, split |e.(v-v')| into the central 1/R slab and successive
dyadic slabs. PFC1 and the Gaussian tail give a uniform Schur bound
C C_F R^(1-beta). For R<1 the probability mass bound gives Schur
norm at most C R<=C R^(1-beta). Applying the Schur test proves
PFC2. The coefficient c may be complex. No density of r or its
scalar projection is assumed.

The case beta=1 recovers the velocity-Plancherel estimate in PFG,
with bounded scalar projection density replaced by its equivalent
interval-mass upper bound.

## 2. A mixed carrier hypothesis on the actual forcing measure

Let mu_s be a nonnegative finite phase measure on [0,H], with
uniform mass at most M_0. Suppose one can write

    mu_s(dx,dv)=u_s(x,v) dx r_s(dv),                   (PFC3)

where each r_s is a probability measure satisfying PFC1 with the
same beta and a possibly time-dependent C_F(s)>=1. Set

    E_beta=int_0^H C_F(s)
                      int |u_s(x,v)|^2 dx r_s(dv) ds <infinity. (PFC4)

The carrier r_s is independent of x and of the spatial Fourier
variable. It may vary with physical time and may be singular in v.
That independence is essential in the subsequent spatial-frequency
sum. PFC4 is not inferred from a marginal Frostman estimate alone.

Let a(s,x,v,w) be any bounded original-increment-even multiplier,
|a|<=M. Consider the spatial projection D_a mu of the constant
kinetic stable Duhamel source L_a^*mu, with zero initial data and
reference generator v.grad_x+kappa L_0. Its exact Fourier formula is

    (D_a mu)^hat(t,xi)
      =int_0^t exp[-c_kappa |xi|^sigma h^(sigma+1)]
          int [cos(h xi.w)-1]
               int e^(-i xi.x-i h xi.v)a(s,x,v,w)mu_s(dx,dv)
                                                        nu(dw)ds,
    h=t-s.                                             (PFC5)

This formula is first available on finite mark annuli and then by
absolute full-mark domination at each positive age. It defines an
analytic linear map of the source measures; it does not presuppose
a derivative of an infinite-activity path law.

## 3. Exact age and frequency gain

Put b_w(s,x,v)=a(s,x,v,w)u_s(x,v). For each fixed w,

    int C_F(s)int |b_w|^2 dx r_s(dv)ds <= M^2 E_beta. (PFC6)

Fix the spatial block N<=|xi|<2N, N>=1, and an age interval
b<=h<=2b. For each s,xi,w apply PFC2 with e=xi/|xi| and R=4Nb,
then change eta=|xi|h. Integrating xi and applying x-Plancherel gives

    int ds int_b^(2b)dh int_(N<=|xi|<2N)
       |int e^(-i h xi.v)bhat_w(s,xi,v)r_s(dv)|^2dxi
              <=C M^2 E_beta N^(-beta)b^(1-beta).     (PFC7)

The direction is allowed to vary with xi because the scalar
Frostman bound is uniform over directions. After PFC2 its right
side has the SAME r_s and the same x-Fourier L2 norm for every
direction. There is consequently no N^d counting loss.

Use the full stable mark identity

    int min((Nb|w|)^2,1)nu(dw)=C(Nb)^sigma.

Minkowski in (s,h,xi), followed by Cauchy--Schwarz over the length-b
age interval, proves

    ||P_N(D_a mu)_[b,2b]||_(L2(t,x))
       <=C M E_beta^(1/2)
          N^(sigma-beta/2)b^(sigma+1-beta/2)
                         exp[-c N^sigma b^(sigma+1)].  (PFC8)

The physical change (t,h)->(s=t-h,h) has unit Jacobian. Its triangular
domain is only enlarged for a nonnegative square, exactly as in PFG.
At b_N=N^(-sigma/(sigma+1)), the power of N in PFC8 equals

    N^(-beta/[2(1+sigma)]).

The remaining dyadic factor is

    2^(k(sigma+1-beta/2)) exp[-c 2^(k(sigma+1))],

which is summable for k in Z because beta<=1 and sigma>0. Therefore

    ||P_N D_a mu||_(L2((0,H) times R^d))
       <=C M E_beta^(1/2) N^(-beta/[2(1+sigma)]).        (PFC9)

The mass bound pays low frequencies as in PFG. For every
0<=alpha<beta/[2(1+sigma)],

    ||D_a mu||_(L2_t H_x^alpha)
       <=C_(H,alpha) M [M_0+E_beta^(1/2)].             (PFC10)

All inner and outer physical marks have been retained. No derivative
or modulus of a appears, and no smallness assumption on M is used
in this linear-map estimate.

## 4. Nonlinear use for a translation-invariant velocity family

Consider an actual original-even kinetic law with structural stable
bounds, whose chosen velocity path family is independent of the
initial spatial translation. A smooth row q(t,v,w), independent of x,
with its unique classical continuation has this property. More
generally one may prescribe a common velocity-history family first
and set X_t=X_0+int_0^t V_s ds. We do NOT infer this property for
an arbitrary nonunique rough-law selection merely from a formal
x-independent generator.

Suppose its initial finite measure has the domination

    mu_0(dx,dv)<=B dx r_0(dv),       mu_0(1)=M_0,      (PFC11)

with r_0 a probability. Let r_s be the velocity law starting from
r_0 under that same family. Translation of Lebesgue measure in X_0
gives the exact actual-law domination

    mu_s<=B dx r_s,
    int |u_s|^2 dx r_s<=B M_0.                        (PFC12)

For a positive test, this follows by replacing the initial density
by B and then integrating X_0 before the velocity history. No
conditioning on a later position or velocity is used.

PTC1/5 applies to every scalar projection of this ORIGINAL velocity
law. Decrease its exponent if necessary so that
0<beta<min(1,sigma). It gives

    r_s{|e.v-c|<=h}<=C min(1,(h/s^(1/sigma))^beta).

Thus PFC1 holds with C_F(s)=C(1+s^(-beta/sigma)), and

    E_beta<=C B M_0
                  [H+H^(1-beta/sigma)/(1-beta/sigma)]. (PFC13)

The singular time factor is integrable; no instantaneous Frostman
bound at s=0 is assumed.

For this actual law take a=q-kappa in the projected martingale
identity. It gives, WITHOUT differentiating in a parameter,

    rho_x=rho_x^ref+D_a mu.                           (PFC14)

The formula is legitimate for actual measure solutions: the
bounded oscillatory test exp[i xi.(X_s+(t-s)V_s)] has exact
pathwise transport cancellation; its paired generator is bounded
by C|(t-s)xi|^sigma. Full tails and the time integral are finite.
Conditional expectation of any predictable row at the current phase
preserves its evenness and structural bounds, if that version is
needed to write a(s,x,v,w).

The reference term has the stronger block estimate

    ||P_N rho_x^ref||_L2(t,x)
       <=C (B M_0)^(1/2) N^(-sigma/[2(1+sigma)]).       (PFC15)

Indeed its Fourier formula is
exp[-c|xi|^sigma t^(sigma+1)] muhat_0(xi,t xi).
Cauchy--Schwarz in r_0 and x-Plancherel bound the remaining spatial
block by (B M_0)^(1/2), uniformly in t; integrating the exponential
in time gives PFC15. No velocity density of r_0 is required.

Equations PFC9 and PFC13--15 therefore prove an ACTUAL nonlinear
time-integrated H_x^alpha estimate, alpha<beta/[2(1+sigma)], for
this translation-invariant velocity-family regime. Its coefficient
contrast is arbitrary within the fixed structural bounds. Its
initial spatial density hypothesis PFC11 is explicit and is not
the singular native anchor/source hypothesis.

## 5. What is not supplied for the native x-dependent problem

For arbitrary native x-dependent rows, PTC still controls the
instantaneous GLOBAL velocity marginal. It does not give PFC3--4.
A general phase measure need not possess an L2 density relative
to dx times that marginal, and merely replacing r_s by the marginal
does not make the needed density bounded.

In fact PFC4 already controls the L2 spatial marginal, by
Cauchy--Schwarz against the probability r_s. The substantive gain
of PFC9 is additional positive spatial regularity; PFC4 cannot
itself be used as a proof of projected L2 occupation from no input.
For PFC11--13 the mixed norm is provided by a genuine translation
symmetry. The general native problem lacks that symmetry.

Likewise PFC does not assert the PTC hypotheses for the non-even
natural row. One may first use the original even law and NLA's
bounded whole-prefix density for specific Lp occupation consequences,
but that is a separate weighted conversion and does not preserve a
spatial Sobolev seminorm automatically.

The next possible nonlinear extension needs a SAME-law mixed carrier
bound or a substitute paid by the fixed-future native budgets. Global
scalar concentration alone is insufficient. This is a genuine
projected regularization result at a narrower scope, not a complete
capacity-renewal theorem or a resolution of the target.

There is already a STRONGER result for consistent position-independent
Markov velocity families: NDF, `0f184cb691962419934f90accfa723bed27e1a36`,
proves exponential twisted-Fourier contraction in terminal-velocity
total variation and point-source C-infinity spatial density. PFC does
not claim that its x-independent corollary is a new regularity theorem
for that class. Its new auxiliary interface is the Frostman-carrier
linear estimate PFC2--10, including its explicit mixed-norm premise.

Version note: v1 was `ba06a4035d101a41c7e505ab23560468d30d0d8a`.
Version 2 adds the preceding NDF provenance after re-reading that
earlier complete result. No statement, estimate, or proof is changed.

Exact dependencies and provenance:

- PFG v1, `d9c20641f954d9f09db3ab0d8a59f59c09aaf368`;
  independent audit `d6925a3477cc28b8ffe0d17aefaa4c9146e4fed1`.
- PTC, `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`;
  independent audit `e186a2682c2534d91c2c9efce5d7206a1a6d5408`.
- The Gaussian-cutoff Frostman--Schur extension was proposed by root
  during this run; Sections 1--4 reconstruct its constants and
  actual-law interface explicitly.

