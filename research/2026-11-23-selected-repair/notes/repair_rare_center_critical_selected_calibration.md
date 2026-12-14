# RCS37: a rare-center critical selected calibration

Date: 2026-11-23. Author: `/root/established_results`.

Status: **PROVED static old-source calibration for 0<sigma<1**.
It uses the original power-source constraint and its actual raw
optimizer. It is not a native history. In particular its rare own
cohort and its receiving features extending to a p-dependent radius
do not satisfy the fixed native entrance/compact-collar package.
It is also not a counterexample to a new selector which retains an
additional nonlinear source birth. Those exclusions are essential.

## 1. Sources, constants, and purpose

Use the exact selected-source bookkeeping of SPO37,
`repair_selected_power_logarithmic_source_calibration.md`,
blob `ac48b1a7ccd6d087e9a1f0bef8f8117b79a595ab`, independently
audited at `381245c05823022ee91b5fe600259beeb4573027`.
Use SPS37, blob `c6d482634d11c24cb5a14405c3d8d46a8c757583`,
and RME37, blob `0f10fc3869bead25adb3f1fdb021a61af8840da5`,
for the signed source price, single multiplier, and all-mark capacity.
BRH37, blob `3f6f2d6eb3dfa164570f1538d93228dfdcc96fff`, supplies
the now-proved global constant-floor comparison; this calibration
concerns the extra selected rough/material terms.

Fix 0<sigma<1, beta=sigma/2, 0<rho<1, d>0, 0<u<1,
c>=2, and L>d^2/2. Fix a>delta+2kappa_h>0. The reference
upper box Q_0 will be chosen sufficiently large, then Q>=Q_0+2kappa_h.
All these numbers are independent of p. Let

    k=c/p,       D=d/sqrt(p),       epsilon=exp(-L/p),
    mu_p=(1-epsilon)/2 delta_(-D,0)
                       +epsilon delta_(0,0)
                       +(1-epsilon)/2 delta_(D,0).       (R1)

The outer sheets have color zero, the center sheet color one; their
sending own feature is u. The Gaussian precision and physical map are

    Gamma^(-1)=[[1,rho],[rho,1]],       L_phys=(0,1)^T.

Thus kappa=1. The sufficient observation Y=y_x+rho*y_v has variance
one and mean x+rho*v under the Gaussian emitted by (x,v).
Write the stable measure as

    nu_sigma(dw)=c_sigma |w|^(-1-sigma)dw,
    dm=nu_sigma/2,
    c_sigma=Gamma(1+sigma)sin(pi*sigma/2)/pi.             (R2)

The notation pi in R2 denotes the mathematical constant; material
prices below are denoted Pi. All source and receiving constructions
are even in the physical mark w.

## 2. Exact posterior ratios and the critical outer profile

The original same-prior color posterior is

    r_1(Y)=1/[1+b_p cosh(DY)],
    r_0=1-r_1,
    b_p=((1-epsilon)/epsilon)exp(-D^2/2).                (R3)

Since L>d^2/2, b_p tends to infinity exponentially. In particular

    r_1<=b_p^(-1),       r_0>=1/(1+b_p^(-1))

EVERYWHERE in the observation space. This is the deliberate difference
from the invalid nonrare critical rescaling of SPO: the outer own
posterior really is uniformly near one, even at the center.

First use the unfloored old tests

    T_*=(1-p)u^c(r_0^p+r_1^p),
    T_i=p u^(c-k)r_i^(p-1),       phi_j=K^*T_j.          (R4)

At an outer source, let A_0(w) be the complete paired raw coefficient
with both own receiving features held at u. Its colored part is
uniformly exponentially small after taking the paired difference,
because T_0 lies between p u^(c-k) and
p u^(c-k)(1+b_p^(-1))^(1-p). Gaussian differentiation gives the
corresponding small-mark quadratic bound.

Put w=t/sqrt(p) and define

    F(t)=exp(-d|d+rho*t|)+exp(-d|d-rho*t|)-2exp(-d^2),
    P_sigma=int_0^infinity F(t)_+ t^(-1-sigma)dt,
    N_sigma=int_0^infinity F(t)_- t^(-1-sigma)dt.        (R5)

Both integrals are finite and strictly positive. Indeed near zero
F=2 exp(-d^2)[cosh(d*rho*t)-1]>0 and is O(t^2), while
F(t) tends to -2 exp(-d^2) at infinity.

The Gaussian representation R3 gives, pointwise in t,

    A_0(t/sqrt(p)) -> u^c exp(-L+d^2/2) F(t).          (R6)

This convergence also holds for the positive and negative full stable
integrals, after division by p^beta. For completeness, on
|t|<d/(2rho) the sending outer observation remains a fixed scaled
distance from the cusp. Differentiating its Gaussian convolution
gives a uniform O(t^2) paired bound; the crossing Gaussian tail is
exponentially small and its polynomial derivative factors are harmless.
Outside that interval the tests are uniformly bounded. These are
integrable majorants for t^(-1-sigma), including the full infinite tail.
Thus

    p^(-beta)int (A_0)_+ dm
       ->c_sigma u^c exp(-L+d^2/2) P_sigma,
    p^(-beta)int (A_0)_- dm
       ->c_sigma u^c exp(-L+d^2/2) N_sigma.             (R7)

The estimates in this paragraph actually allow sigma<2. The restriction
sigma<1 enters through the honest center receiving curvature below.

## 3. Outer receivers and one attained raw multiplier

Set Lambda=p^(-3). At each outer sheet choose the SAME own feature
at the two symmetric receiving points,

    u_+(w)=u_-(w)=u-Delta(w)/2,

where Delta is the unique solution of

    A(Delta,w)=Lambda Delta,
    A(Delta,w)=delta_w^2 phi_*
       +(u-Delta/2)^k[phi_0(z+Lw)+phi_0(z-Lw)]
       -2u^k phi_0(z).                                (R8)

A decreases strictly with Delta. Its root lies between 0 and
A_0(w)/Lambda, with the same sign as A_0. Since A_0 is uniformly
bounded, all receivers lie in (0,1) for small p. Moreover
|partial_Delta A| is uniformly bounded: k times the O(p) own
colored backprojection is bounded, and k|Delta|=O(p^2).
Consequently

    |A-A_0|<=C|A_0|/Lambda,
    J_Delta=int |Delta|dm=O(p^beta/Lambda).             (R9)

The implicit feature is smooth and even, with Delta=O(p w^2/Lambda)
near zero. Its signed height curvature, divided by H, is exactly Delta.

Control only E_p={p<|w|<p^(-2)}. Keep the full stable background
and all exterior curvature. Put

    N_-^E=int_(E_p) Delta_- dm,
    c_z=-Q_0 N_-^E+2kappa_h J_Delta.                   (R10)

The exterior part of J_Delta is o(p^beta/Lambda), by R6--R9 and
the explicit small/large mark cutoffs. Choose Q_0 so that
Q_0 N_sigma>2kappa_h(P_sigma+N_sigma). Then c_z<0 for small p.

The reference r_ref=Q_0 1_(Delta<0) on E_p has strict full-J slack
2kappa_h J_Delta. A binding actual row is obtained by using 2kappa_h
on Delta>0, and

    Q_0-2kappa_h-2kappa_h J_out/N_-^E

on Delta<0. Its coefficients lie in [0,Q] for small p. Since the
full raw coefficient is Lambda Delta on EVERY controlled mark,

    V(c_z)=max int_(E_p) r A dm=Lambda c_z.            (R11)

This is one common source multiplier, not a mark-dependent choice.
In particular the actual selector cannot discard the negative raw
marks while keeping the required negative capacity.

## 4. Center receivers keep the full colored raw value exactly level

On the center sheet put

    u_c(w)=u[phi_1(0)/phi_1(Lw)]^(1/k).                (R12)

The function phi_1 is even and nondecreasing in |w|: its unsmoothed
test is an even increasing function of |Y|, and convolution with a
centered one-dimensional Gaussian preserves that property. Hence
0<u_c<=u, and the height curvature

    Delta_c(w)=2[u-u_c(w)]>=0

has no negative part. R12 makes
u_c(w)^k phi_1(Lw)=u^k phi_1(0) exactly, so the entire colored
raw paired increment is zero.

For small p, r_1<1/2 everywhere. The function
r_0^p+r_1^p is increasing as r_1 increases in [0,1/2], and r_1
decreases with |Y|. Therefore phi_* is even and decreasing in |w|,
and the remaining center raw coefficient is nonpositive. Set

    c_center=2kappa_h J_center,
    J_center=int Delta_c dm.

The zero excess row is feasible and is the actual raw optimizer:

    V_center=0.                                      (R13)

## 5. The amplified center price and its FULL stable curvature

A direct Gaussian Laplace calculation, with the same original prior,
gives

    epsilon u^k phi_1(0)/p
       ->u^c exp(-L-d^2/2),
    epsilon k u^(k-1)phi_1(0)
       ->c u^(c-1)exp(-L-d^2/2).                      (R14)

Here is the exact origin of the amplification. From R3,

    phi_1(0)=p u^(c-k) E[1+b_p cosh(DG)]^(1-p),
    G~N(0,1).

Uniformly, the bracket may be replaced relatively by
`b_p^(1-p)cosh(DG)^(1-p)`. Its Gaussian integral is asymptotic to
`2^p exp((1-p)^2D^2/2)`. Multiplying by epsilon and inserting b_p
leaves `epsilon^p exp(-p(1-p)D^2/2)`, which is exactly R14.
An unweighted rare-mass bound would miss this contribution.

At w=t/sqrt(p), the same Gaussian formula yields

    u_c(t/sqrt(p))/u -> exp(-d*rho*|t|/c).             (R15)

The logarithmic Lipschitz bound on the old colored test also gives
the uniform inequality

    0<=1-u_c(t/sqrt(p))/u<=min(d*rho*|t|/c,1).

Since sigma<1, this is integrable against t^(-1-sigma) at both
zero and infinity. Thus the literal full stable curvature satisfies

    p^(-beta) J_center
       ->2u c_sigma [Gamma(1-sigma)/sigma]
                                      (d*rho/c)^sigma. (R16)

At sigma=1 the limiting cusp is not integrable; above one it is
also not integrable. No conclusion of this note is asserted for
those orders. Smoothing away that cusp at a fixed scaled width
would change the colored raw current exponentially and is not allowed.

## 6. Honest source jets and the complete selected current

At every occupied sheet, prescribe the original height material jet
by

    Yf/H=-a int Delta dm-delta J-c_z.                  (R17)

Use Delta_c and c_center at the center. The same reference row
then satisfies the exact original source inequality with strict
allowance delta+2kappa_h:

    Yf/H+a int Delta dm+int r_ref Delta dm
                          +(delta+2kappa_h)J=0.       (R18)

The inactive cap is constantly H on each occupied sheet. Smooth
spatial interpolation away from the three occupied sheets does not
change any displayed static datum. This specifies feasible occupied
source jets; it does not claim a global native PDE history.

Writing Pi=k u^(k-1)phi_i for the material price after division by
H, the exact source contribution is

    -Pi Yf/H+a int A dm+V(c_z).

The outer material terms are o(p^beta), by R9 and their bounded
own price. Combining R7 and R11, both outer sources together
contribute

    c_sigma u^c exp(-L+d^2/2)
      [(a+2kappa_h)P_sigma-(a+Q_0-2kappa_h)N_sigma]
                                                    *p^beta+o(p^beta).

At the center, its base raw term has the original exponentially
small source mass epsilon and is negligible. R13--R17 give its
complete positive contribution

    2 c_sigma (a+delta+2kappa_h)c^(1-sigma)u^c
       exp(-L-d^2/2)[Gamma(1-sigma)/sigma](d*rho)^sigma
                                                    *p^beta+o(p^beta).

Consequently the TOTAL selected physical/source current satisfies

    J_selected=C_crit p^beta+o(p^beta),                (R19)

where C_crit is the sum of those two explicitly displayed constants.
Because N_sigma>0, a sufficiently large FIXED Q_0 makes C_crit<0.
Every full-J, scalar material, actual raw-optimization, and stable-tail
term has been included in this conclusion.

## 7. Gap, Fisher, bounded Euler, and compactification

The original objective and baseline obey

    N_p ->u^c[1+exp(-L-d^2/2)],
    U_c=u^c,
    Z_p ->u^c exp(-L-d^2/2)>0.                         (R20)

Its actual directional Fisher satisfies

    V_L ->u^c exp(-L-d^2/2)rho^2 d^2>0.               (R21)

Indeed at outer own observations the rare posterior logarithmic
gradient tends to plus or minus rho D, while its p-power tends
to exp(-L-d^2/2); the other posterior gradient is exponentially
small. Gaussian own-noise domination proves the limit. Thus a
positive p^beta Fisher demand is of the same order as R19.
A universal prior-generic selected `o(p^beta)` remainder cannot be
deduced from the old scalar source constraint and raw optimality alone.

The same strict negative conclusion can be obtained with the bounded
intrinsic Euler floor e=exp(-L_0/p), chosen after the fixed constants.
Choose L_0>c|log u|+L+d^2/2 with a positive margin. The old center
Laplace saddle in R14 is then below the floor threshold by that margin,
so its weighted price has the same asymptotic value. The outer base
profile R6 is replaced by the positive-part truncation of
`u^c exp(-L+d^2/2-d|d+rho*t|)` at height exp(-L_0), with its
old value subtracted. As L_0 tends to infinity its positive/negative
stable integrals converge to R7, with the same O(t^2) local bound.

Use the SAME exact level constructions R8 and R12 with those floored
tests. At the center, the rare-slot base contribution is still decreasing;
the possible positive own-majority-slot contribution is exponentially
small, including its full stable integral. Hence its actual optimized
value is exponentially small after the original rare source weight.
The floored colored test has the same global logarithmic Lipschitz bound
as the unfloored one, and is bounded above by it. Its old center value
is asymptotic to the unfloored value. Dominated convergence/upper Fatou
with the R16 majorant therefore bounds its full center curvature by
the R16 constant. For sufficiently large fixed L_0 the strict negative
margin in R19 remains. This uses the floored objective's OWN raw tests
and optimizer, not an unfloored-law identification.

If compact receiving features are desired for this static family,
cut them smoothly to zero only beyond W_p tending to infinity so fast
that `Lambda W_p^(-sigma)=o(p^beta)`. The source/full-J cost of this
literal exterior tail is then o(p^beta), including its multiplication
by the outer multiplier. The colored raw products can only decrease
during this cutoff. The center product is not uniformly bounded before
source weighting: it is of order p/epsilon. After multiplication by
its ORIGINAL rare source mass epsilon it is O(p), as R14 shows;
the outer weighted products are also O(p). These are the weighted
bounds used to pay the complete physical tail.
The common full-J capacity R10 is updated before selecting the row.
This compactification is p-dependent and is NOT the fixed native collar.

## 8. The specific native clauses this calibration does not have

The native construction has two nonrare own cohorts and a compact
active cap box fixed before p. Here the center own cohort has mass
exp(-L/p). In addition, the outer raw-level construction keeps its
receiving feature near u out to a radius increasing with p^(-1).

If one instead imposes a fixed zero-feature velocity exterior, then
every occupied active source has a genuine positive curvature tail
`J_out>=c u R_cap^(-sigma)`. Its contribution to R10 is multiplied
by Lambda. That fixed tail prevents the tiny negative-capacity
large-shadow mechanism used above. It cannot be deleted or hidden
inside an annular test.

A new selector using v=u^alpha and retaining its exact nonlinear
source birth has a different feasible set. The center birth can be
large as alpha grows, even though the old objective is held fixed.
No old-source obstruction is transferred to that new law here.
Moreover Q_0 in R19 is chosen AFTER the fixed c. This calibration
does not assert a negative current if c is subsequently enlarged
at a fixed prescribed contrast.

Accordingly RCS37 is a boundary calibration for a prior-generic
instantaneous argument, not a negative result for the native target.
The unrestricted target remains open.
