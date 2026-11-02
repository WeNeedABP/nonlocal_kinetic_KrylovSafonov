# The exact logarithmic geometry of the first-source comparison

Date: 2026-11-02. Author: /root/entropy_gate.
Status: auxiliary derivation, author checked; independent audit requested.
This sharpens the fidelity bookkeeping in FCM7. It isolates a strict
averaged logarithmic criterion, rather than claiming that the criterion
holds for every original row. The unrestricted target remains open.

Inputs are FCM1--7, BCM's actual-birth characteristic modulus, and STE,
`sharp_temporal_extension_of_same_time_profiles_20261027a.md`, especially
STE1 and STE6. The martingale is always the original, unclipped profile.

## FLG1. The stopped complementary faces, with their signs retained

Use the scalar original law and a pure two-anchor realization. The
initial color I is equiprobable in {0,1}; conditionally on I=i its initial
phase is z_i, and U(0,z_i)=i. The two anchors have same-time distance one.
Let tau be the first accepted mark in one fixed finite source channel,
and let S=tau wedge T. Write mu_i for the UNNORMALIZED law of
(S,X_S,V_S) with I=i. Thus

 |mu_i|=1/2,       int U dmu_0=0,       int U dmu_1=1/2.       (FLG1)

All equalities are optional sampling of the true, uniformly integrable
martingale M_t=U(t,Z_t). A color mixture with non-exact initial anchor
values adds its actual initial discrepancy; it is not silently included
in the pure-anchor formulas below.

Let beta_i^*<=mu_i be selected FIRST-source birth measures of a common
mass m, and let pi couple them as in FCM. The paired points lie on one
free characteristic. Put delta=|t_1-t_0| and

 omega_alpha(delta)=exp(C_ch alpha)delta^(alpha/sigma).

At delta=0 the modulus is zero. BCM proves this bound simultaneously
at all time gaps on the actual selected births. Define the complementary
stopped measures nu_i=mu_i-beta_i^*. They include both unselected first
births and the no-source face at T.

If d_0=U and d_1=1-U, then int d_i dmu_i=0. Therefore

 int [1-omega_alpha(delta)]dpi
 <=int d_0 dbeta_0^*+int d_1 dbeta_1^*
 =int (-U)dnu_0+int (U-1)dnu_1.                         (FLG2)

Unlike replacing these terms by absolute source fidelities, this
identity preserves the signs on every unused stopped face.

Let R_i(t,x,v) be the symmetric spacetime gauge distance from (t,x,v)
to the OPPOSITE initial anchor (0,z_(1-i)), in the physical convention
obtained from STE. A fixed reflection used to put X'=V is applied to
both points. In this convention the spatial entry is

 x-x_(1-i)-t(v+v_(1-i))/2.

STE and the exact anchor values give

 -U<=exp(C_st alpha) R_0^alpha-1,
 U-1<=exp(C_st alpha) R_1^alpha-1.                       (FLG3)

There is no positive-part operation in these bounds. In particular
distances below exp(-C_st) give a negative contribution. Combining
FLG2 and FLG3 yields the exact necessary inequality

 0 <= int [exp(alpha L_ch)-1]dpi
          +sum_i int [exp(alpha L_i)-1]dnu_i,            (FLG4)

where

 L_ch=C_ch+(1/sigma)log(delta),
 L_i=C_st+log R_i.

The convention exp(alpha*(-infinity))=0 includes zero distances.
This is the requested opposite-anchor logarithmic fidelity formula.
Its complementary measures cannot be discarded: their total mass is
1-2m, which is close to one for a rare annular source.

## FLG2. A stronger version matches the complete stopped marginals

The common birth coupling pi can be extended to a coupling Gamma of
the COMPLETE stopped measures mu_0 and mu_1. Since their masses are
equal, Gamma=pi+eta with eta coupling nu_0 and nu_1. Equation FLG1 gives

                    int (U_1-U_0)dGamma=1/2=|Gamma|.    (FLG5)

On pi use BCM. On any part of eta at a common time use the exact
same-time modulus rho_0^alpha, whose leading constant is ONE. On the
remaining different-time pairs use STE's exp(C_st alpha)rho^alpha.
If eta_= and eta_neq denote this partition, then

 0 <= int [exp(alpha L_ch)-1]dpi
       +int [rho_0^alpha-1]deta_=
       +int [exp(C_st alpha)rho^alpha-1]deta_neq.         (FLG6)

In particular the bulk no-source face at the common terminal time T
does not pay C_st alpha per unit mass. Its price is its actual
same-time logarithmic transportation cost. Formula FLG4 is useful
when only anchor distances are available; FLG6 retains more geometry.
Neither formula requires an evolved coupling of the two physical
paths or a martingale realization from unsupported receiving points.

## FLG3. The strict logarithmic criterion and its exact scope

For any of the three costs in FLG6 set L^K=max(L,-K). This replacement
only INCREASES its power cost and is therefore legal in a contradiction
argument. Suppose, along a sharp family alpha decreasing to zero, that
couplings as above obey, for some fixed K,kappa>0,

 int L_ch^K dpi +int (log rho_0)^K deta_=
                   +int (C_st+log rho)^K deta_neq <=-kappa,  (FLG7)

and that the positive logarithmic tails have a uniform exponential
moment at some fixed exponent beta>0. Then FLG6 is impossible for all
sufficiently small alpha. Indeed for alpha<=beta/2,

 (exp(alpha L^K)-1)/alpha
 <=L^K+C alpha[K^2+(L_+)^2 exp((beta/2)L_+)],

and the displayed remainder is uniformly integrable by the assumed
positive exponential moment. The total mass is 1/2, so the integrated
remainder tends to zero. The same argument applies to FLG4.

The required tail assumption is available for the stopped first-source
laws here: choose a fixed small beta below sigma and below the profile
moment exponent, use the actual stable maximal moment estimate, and
observe that a mark of a fixed annulus has bounded size. Arbitrarily
negative logarithms require no separate uniform integrability after
the legal truncation at -K.

This is the measure-level counterpart of the saved strict-log to
small-positive-power mechanism in
`research/2026-10-28-continuation/coupling_pair_strict_log_power_equivalence.md`.
It is not an equivalence with that note's PROJECTIVE GENERATOR
inequality: FLG uses complete stopped marginal measures and actual
source-birth matching, whereas that note constructs an infinitesimal
barrier with exact jump marginals. Both require a genuinely strict
negative logarithmic margin. Neither margin has been established here
for arbitrary ellipticity contrast.

## FLG4. Almost all high-annular first births can in fact be matched

The fixed rectangle used in FCM is sufficient for positive mass. For
logarithmic bookkeeping one can retain a larger velocity-dependent
rectangle and match asymptotically the entire first-source birth mass.

Assume |X_0|<=D and |V_0|<=R_0. For L>4R>8R_0 use the genuine even
constant-density source

 j_L(w)=c_L 1_(L<=|w|<=2L),
 c_L=lambda(2L)^(-1-sigma),
 q_L=int j_L=2L c_L=lambda 2^(-sigma)L^(-sigma).         (FLG8)

This is bounded by the original stable lower floor. Its source count
has deterministic rate q_L, and is Poisson relative to the original
enlarged filtration. In particular it is independent of the initial
color and each color's first-birth mass is

              b_L/2,       b_L=1-exp(-q_L T).           (FLG9)

Let G_i={I=i, sup_(s<=T)|V_s|<=R}, p_i=P(G_i), and M=D+RT.
After actual first-source compensation, restrict the nonnegative
integral to G_i exactly as in FCM. There are no source jumps on G_i,
since L>2R. For each positive receiving velocity

                 L+R<=v<=2L-R,

the free map X_s-sv sweeps the interval

                 J_v=[M-Tv,-M]

whenever T(L+R)>2M. Its inverse-speed Jacobian is at least 1/(v+R),
and j_L(v-V_s)=c_L. For negative v use
J_v=[M,T|v|-M]. Thus the two colors have a common joint birth/free-output
minorant of mass

 m_L=2 min(p_0,p_1)c_L
           int_(L+R)^(2L-R) (Tv-2M)/(v+R) dv.          (FLG10)

As before, this is realized on actual first births by bounded
Radon--Nikodym selection; the future event G_i is never an actual
compensator weight. Selected birth positions have |X_birth|<=M, so

                     delta<=2M/(L+R).                 (FLG11)

The integral in FLG10 is explicitly

 T(L-2R)-(TR+2M)log(2L/(L+2R)).                        (FLG12)

If eps_R=P(sup_(s<=T)|V_s|>R), then min(p_0,p_1)>=1/2-eps_R.
Consequently, with r_L=b_L/2-m_L>=0,

 r_L <= C q_L T[eps_R+R/L+M/(TL)].                     (FLG13)

This uses b_L<=q_L T; no unsupported normalization by a rare-event
probability occurs. The upper stable maximal estimate gives
eps_R<=C Lambda T R^(-sigma) after enlarging R above 2R_0.
For example R=L^theta with 0<theta<1 gives

                    m_L/(q_L T) -> 1/2.               (FLG14)

Thus poor overlap fraction is not the essential high-annulus loss.
The loss is that the total available birth mass q_L T tends to zero.

## FLG5. Where the unmatched logarithmic debit actually remains

By FLG9 the two colors have equal no-source masses (1-b_L)/2 and equal
unmatched-source masses r_L. We may therefore take eta in FLG6 to be
the sum of a no-source/no-source coupling eta_TT and an unmatched-
birth/unmatched-birth coupling eta_BB. There are no forced mixed faces.
The no-source coupling is entirely at time T, so it pays log rho_0
with coefficient one. The source coupling pi pays

 C_ch+(1/sigma)log[2(D+RT)/(L+R)].                      (FLG15)

Fix T>0 and let R grow slower than every positive power of L, but
R->infinity. For example R=(log L)^k with any fixed k>0. Then FLG13
gives r_L=o(q_L T), FLG14 holds, and the pi logarithmic contribution is
at most

                  -[1/(2sigma)+o(1)]q_L T log L.       (FLG16)

The unmatched-birth contribution has positive part o(q_L T log L).
Here is a direct tail payment, not a bounded-position assumption on
unselected births. Choose 0<beta<sigma. At every first birth the mark
has size at most 2L and the position is bounded by D+T sup|V_pre|.
Therefore the positive spacetime logarithmic cost of any pair of such
births is at most

 C_T+log L+C_T[(sup|V_pre,0|/L)^beta
                         +(sup|V_pre,1|/L)^beta].

Each marginal is dominated by the actual first-birth measure.
Compensation with its predictable survival flag bounds the integral
of the displayed beta-tail term by C q_L T L^(-beta), using the
uniform original maximal moment. Thus

 int (C_st+log rho)_+ deta_BB
                  <=r_L(C_T+log L)+C q_L T L^(-beta)
                   =o(q_L T log L).                   (FLG17)

It follows that this high-annulus construction WOULD give a strict
negative mean-log comparison if one could couple its no-source
terminal laws so that

 int log rho_0 deta_TT < [1/(2sigma)-o(1)]q_L T log L.  (FLG18)

That is a precise remaining condition, not an established estimate.
The available general endpoint estimates give a structural positive
logarithmic cost, or at best a multiple of T under suitable smooth
local cost bounds. They do not imply the vanishing scale
q_L T log L ~ lambda T L^(-sigma)log L. The original source minorant,
the first-source fidelity, all stopped faces, and the high-annulus
overlap fraction have now been paid. The residual terminal transport
cost still needs a favorable sign or a genuinely smaller bound.

In particular, sending L to infinity does not close the proof. It
improves the paired birth-time gap and the overlap fraction while the
entire logarithmic gain tends to zero. The stronger geometry removes
an artificial large constant on the no-source face but does not remove
that face itself or solve the saved arbitrary-contrast strict-log gate.
