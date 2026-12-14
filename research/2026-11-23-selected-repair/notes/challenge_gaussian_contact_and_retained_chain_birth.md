# A Gaussian contact family whose retained chain birth pays every bounded row

Date: 23 November 2026 UTC. Author: `/root/proof_frontier`.
Identifier: **GCB37**.
Status: proved auxiliary Gaussian calculation. It is not an actual native
history or a general large-power current theorem.

The root suggested this fixed full-support contact family as a test of
the remaining rough-row transport. The calculation below finds a genuine
local negative-repair geometry, but also proves that the retained VSL
chain birth defeats every bounded-row deficit in this family if its
power is sufficiently large. The last section explains the tail property
that prevents importing this conclusion to a native cap.

## 1. Exact fixed-prior Gaussian formulas

Work in one physical `d`-dimensional block with full stable mark measure
`nu_sigma(dw)=c_(d,sigma)|w|^(-d-sigma)dw`, `0<sigma<2`, and put
`beta=sigma/2`. There is no kinetic or native-law assertion in this
auxiliary calculation. Fix `S,A,b>0`, take

    mu=N(0,S I), Gamma=p A I, v(z)=exp(-b|z|^2/2),
    alpha>=2, u=v^(1/alpha), m=2/p, g=v^m,
    P=K_Gamma mu, R=K_Gamma(g mu)/P,
    B=K_Gamma(R^(p-1)), J=K_Gamma(R^p), C=gB,
    pi=2C/v, N=int C dmu=int P R^p.                     (G1)

Here `v` is the powered source variable of VSL37, exact
`2e9f66627ea66e4c359768e9340fdaa44491b746`, audited at
`a82520906316c53dc24b79808e63cf842ae925ea`. The physical completion is
the true-receiver identity RCD37, exact
`445f86586419687d3687c5f6a24e4fb1b6f72060`, audited at
`fbac3e00ba3dc07146bae90978323880661bb3d1`.

Set `ell=1+2Ab` and define

    d_p=2b S^2/[(S+pA)(ell S+pA)],
    r_p=[(S+pA)/(ell S+pA)]^(d/2),
    H_p=1-A(1-p)d_p,
    K_p=[2b-(1-p)d_p/H_p]/p.                            (G2)

Direct Gaussian integration gives the exact finite-p identities

    R(y)=r_p exp[-d_p|y|^2/(2p)],
    J(z)=r_p^p(1+pA d_p)^(-d/2)
                    exp[-gamma_p|z|^2/2],
    gamma_p=d_p/(1+pA d_p),
    C(z)=r_p^(p-1)H_p^(-d/2) exp[-K_p|z|^2/2].          (G3)

For sufficiently small p all displayed precisions are positive. The
source measure `C mu/N` is exactly `N(0,s_p I)`, where

    s_p=S/(1+S K_p),
    K_p -> 2b ell+2bA(ell+1)/S,
    s_p -> S/[ell^2+2b ell S],
    N -> [ell/(ell+2bS)]^(d/2).                         (G4)

In particular, after decreasing a threshold depending on the fixed
parameters, `bs_p<=3/4`, `gamma_p<=2b`, and `p K_p^beta<=b^beta`.
No uniform small-p threshold over varying `S,A,b` is claimed.

## 2. The limiting contact geometry really can require negative repair

The fixed source cost is `-2 log v=b|z|^2`; its quadratic infimum is
`I(y)=b|y|^2/ell`. Every source is a contact and its exposing output is
`y=ell z`. Thus the limiting passive backprojection is

    J_0(z)=exp(-b|z|^2/ell).                           (G5)

For example in dimension one, if `ell>2`, every source in

    1/sqrt(b)<|z|<sqrt(ell/(2b))                        (G6)

has `v''(z)>0` but `J_0''(z)<0`. Small paired marks then have downward
height curvature `-delta_w^2 v<0` and negative limiting raw base current
`delta_w^2 J_0<0`. Contact localization alone therefore does not make
every repair mark favorable. This observation asserts neither a negative
optimized total current nor source feasibility of an arbitrarily chosen
material derivative.

## 3. A uniform weighted Gaussian absolute-curvature bound

Let `lambda` be any finite centered isotropic Gaussian measure and
`f(z)=a exp(-gamma|z|^2/2)`, with `a,gamma>0`. If `I_f=int f d lambda`,
then

    int nu_sigma(dw) int |delta_w^2 f| d lambda
                          <=C_(d,sigma) gamma^beta I_f. (G7)

This constant does not depend on the mass or variance of lambda.
For `|w|<=gamma^(-1/2)`, apply the paired Taylor formula. Under the
tilted measure `f(z+t w)lambda(dz)`, its normalization is at most `I_f`,
its covariance is at most `gamma^(-1)I`, and its mean relative to the
shift is at most `|w|`. The Hessian formula
`D^2 f=f[gamma^2 zz^T-gamma I]` therefore bounds the integrated Taylor
remainder by `C_d gamma|w|^2 I_f`. For every w, the Gaussian convolution
is maximal at zero, giving the bound `4I_f`. Integrating the minimum of
these two bounds proves G7 over every stable mark.

Use the literal generator convention
`L_q f=(1/2)int q(z,w)delta_w^2 f nu_sigma(dw)` for an even row.
For any measurable even `0<=q(z,w)<=Q_row`, the exact completed
physical current of G1 is

    P_p(q)=(1/2) int mu(dz)nu_sigma(dw) q(z,w)
       [(1-p)delta_w^2 J+p delta_w^2 C-pi(z)delta_w^2 v]. (G8)

The true colored receiver is retained: the full raw source test is
`(1-p)J+pC`, rather than an independently refitted receiver.

Apply G7 to J and C against mu. For the last term, the measure
`(C/v)mu` is a finite centered Gaussian because `bs_p<1`, and its
integral against v is N. This gives the uniform lower bound

    P_p(q)>=-C_(d,sigma) Q_row N
                      [gamma_p^beta+p K_p^beta+b^beta]
            >=-C'_(d,sigma) Q_row N b^beta.            (G9)

This holds for arbitrary source dependence of q; it is not a frozen-row
or posterior-row computation. No optimizer or source-curvature budget
has been used in G9.

## 4. The full retained chain birth is explicit

For the true receiving ratio `theta=v(z+w)/v(z)`, write

    d_alpha(theta)=theta-1-alpha(theta^(1/alpha)-1),
    D_alpha(u(z+w),u(z))=v(z)d_alpha(theta).             (G10)

The coefficient of this birth in the VSL current is `rho pi`, with
`rho>0` fixed. Under the exact old weighted measure `C mu/N`,

    E theta=exp(-a_1|w|^2),
    E theta^(1/alpha)=exp(-a_alpha|w|^2),
    a_alpha=b/(2alpha) [1-bs_p/alpha].                 (G11)

Let `K_(d,sigma)=int(1-exp(-|w|^2))nu_sigma(dw)>0`.
All tails and the zero-mark region are integrable, and G11 gives exactly

    int pi(z)D_alpha(u(z+w),u(z))mu(dz)nu_sigma(dw)
       =2N K_(d,sigma)[alpha a_alpha^beta-a_1^beta].    (G12)

Since `bs_p<=3/4` and `alpha>=2`, the bracket is bounded below by

    (b/2)^beta[(5/8)^beta alpha^(1-beta)-1].            (G13)

Consequently, for every fixed row bound `Q_row` and retained coefficient
rho, there is a finite `alpha_*`, depending only on `d,sigma,Q_row/rho`,
such that for `alpha>=alpha_*` and sufficiently small p,

    P_p(q)+rho int pi D_alpha dmu dnu_sigma >=0         (G14)

for EVERY bounded even row in G9. The original `delta J_v` source
allowance remains entirely unused.

If the physical row also satisfies `q>=a_0>0`, first retain the constant
row `a_0/2` in G8 and apply G9 only to `q-a_0/2`. Increasing alpha_* if
necessary gives the stronger allocation

    P_p(q)+rho int pi D_alpha
                           >=(a_0/2)P_p(1).            (G15)

The right side retains the true constant-floor current and hence its
BRH relaxed reserve, with the usual generator factor. Thus this scoped
Gaussian calculation can preserve a positive copy-paying floor, rather
than spending it in the rough-row estimate. It still does not construct
a native law or prove an endpoint/history statement.

## 5. Why this does not settle the native critical mean

The amplification in G13 comes from the Gaussian spatial tail of the
fixed effective cap. Indeed `d_alpha(theta)` increases to
`theta-1-log theta`; for the Gaussian ratio, `-log theta` grows quadratically
in the mark. Its full-stable tail integral diverges for every `sigma<2`.
The finite-alpha cutoff of that divergence produces `alpha^(1-beta)`.

A native capped logarithmic height need not have this property. If the
effective cap has polynomial decay, `-log theta` grows only logarithmically
in distant marks, and the limiting full-stable logarithmic birth can be
finite. Moreover, native `v=u^alpha` changes with alpha and with H. The
native compact collar radius also depends on H and can grow with alpha;
it cannot be treated as a fixed Gaussian-tail cutoff while changing
those parameters. Choosing `H` proportional to alpha can keep a fixed
polynomial effective tail and remove the mechanism behind G13.

Therefore G14--G15 are a positive calibration for the displayed Gaussian
family, not a generic large-alpha proof or a reason to omit the actual
critical selected mean. No compact-cutoff or arbitrary-mixture extension
has been asserted. The local sign test G6 and the globally favorable
birth calculation coexist without contradiction.
