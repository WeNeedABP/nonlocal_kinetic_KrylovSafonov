# A subcritical prior-diameter clock and its selected high-shadow consequence

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **SDH37**.
Status: proved full-stable passive-base estimate and actual selected
high-dual residual bound. This does not pay the low-dual branch, the
critical-separation regime, or the literal copy.

## 1. Exact same-prior setting

Read PHR37, exact `c3e6befa130e3be442f415fcbaa1b2b8af151597`,
and its audit `b945ff9e446801fdfb5e8201d00b2f02d374c004`; SPS37,
`c6d482634d11c24cb5a14405c3d8d46a8c757583`; and NLC37,
`75a9b5fc89f7c1515d6841243c96227649ddd756`. The selected
logarithmic calibration SPO37,
`ac48b1a7ccd6d087e9a1f0bef8f8117b79a595ab`, motivates allowing
an error weaker than Cp.

Let mu be the original finite prior of mass M, observed through one
positive Gaussian covariance Gamma. Assume the kinetic physical map
satisfies

    L^T Gamma^(-1)L=kappa^2 I_d.

Use the original unweighted power slots `P=K mu`, `a_i=K(u_i^k mu)`,
`x_i=a_i/P`, with `0<p<=1/2`, `k=c/p`, `c>=2`, and either the
unfloored objective or its declared intrinsic floor e>=0. The passive
base Euler test is

    T_*=sum_i g_e(x_i),
    g_e(x)=(x+e)^p-e^p-px(x+e)^(p-1),
    phi_*=K^*T_*, B(z,w)=delta_w^2 phi_*(z).             (D1)

No slot, prior, source law, or output decision is refitted below.

Define the physical-score projection of the ORIGINAL source by

    zeta(z)=kappa^(-1)L^T Gamma^(-1)z,
    D=diameter of the essential support of zeta_*mu.     (D2)

Only this projected diameter must be finite. The prior may be
unbounded in directions orthogonal to the physical score projection.
Translations of the original phase do not change D. The D=0 case is
interpreted by continuity and has zero passive-base current.

## 2. A log-Laplace identity keeps the actual prior

Whiten Gamma and write the whitened source coordinate as z. Up to
an irrelevant constant,

    log P(y)=-|y|^2/2+H(y),
    H(y)=log int exp(y.z-|z|^2/2)mu(dz).                (D3)

For a physical whitened shift h=Gamma^(-1/2)Lw, define

    D_P(y,h)=|h|^2+delta_h^2 log P(y)=delta_h^2 H(y).

Convexity of H gives D_P>=0. Its gradient is the actual unweighted
source posterior mean. Along the direction h, these means remain
between the extreme projections of the ORIGINAL source support.
Integrating the difference of the two directional first derivatives
therefore gives

    0<=D_P(y,h)<=D kappa |w|.                           (D4)

There is also the exact shift-relative-entropy identity

    int P D_P dy=M|h|^2
       -KL(P||P(.+h))-KL(P||P(.-h))<=M|h|^2.           (D5)

The measures in these relative entropies have the same mass M.
Gaussian data processing bounds each entropy by M|h|^2/2, so
the expression is finite. Equations D4 and D5 use different useful
information: the former is pointwise and the latter is integrated.

## 3. Complete passive-base negative part

As proved in PHR, the function t->g_e(exp t) is convex, increasing,
and has derivative at most p on 0<=x<=1. Each positive Gaussian
colored slot satisfies delta_h^2 log a_i>=-|h|^2. Hence

    (delta_h^2 T_*)_-<=2p D_P(y,h).                     (D6)

A zero slot is simply a zero contribution; positive approximation
justifies the same formula if the unfloored logarithm is absent.
Backprojection, convexity of the negative part, and the exact
source/output identity int mu K=P yield

    int mu(dz) B(z,w)_-
       <=2pM min(kappa^2|w|^2,D kappa|w|).              (D7)

Independently 0<=T_*<=2 gives int B_-dmu<=4M. Therefore

    int B_-dmu<=C M min(p r^2,pD r,1), r=kappa|w|.     (D8)

The same estimate controls any mark-dependent or source-dependent
subset by retaining the whole nonnegative integral. No restricted
prior is substituted in T_*, H, or D_P.

## 4. Full stable integration and the sharp subcritical scale

Let beta=sigma/2, 0<sigma<2, and assume pD^2<=1. Split the radial
integral in D8 at r=D and r=1/(pD). The result is

    int nu_sigma(dw)/2 int B_-dmu
        <=C_(d,sigma) M kappa^sigma W_sigma(p,D),        (D9)

where one may take

    W_sigma(p,D)=(pD)^sigma,                         0<sigma<1,
    W_1(p,D)=pD[1+log(1/(pD^2))],
    W_sigma(p,D)=pD^(2-sigma),                       1<sigma<2. (D10)

For example, the three pieces before constants are
`p int_0^D r^(1-sigma)dr`,
`pD int_D^(1/(pD)) r^(-sigma)dr`, and
`int_(1/(pD))^infinity r^(-1-sigma)dr`.
All small and large physical marks are included.

Equivalently, set t=D sqrt(p). For 0<t<=1,

    W_sigma(p,D)<=C p^beta Phi_sigma(t),
    Phi_sigma(t)=t^sigma,                            sigma<1,
    Phi_1(t)=t[1+|log t|],
    Phi_sigma(t)=t^(2-sigma),                        sigma>1. (D11)

Every Phi_sigma tends to zero at zero. For pD^2>1 the ordinary
PHR estimate gives W<=C p^beta; no small factor is asserted.
The constants in D7--D11 are independent of c, e, the old feature
mass, and any exponentially small intrinsic posterior floor.

In particular, for a fixed bounded projected prior diameter the
natural errors are p^sigma below order one, p log(1/p) at order
one, and p above order one. Each is o(p^(sigma/2)). The critical
diameter D comparable to p^(-1/2) has only the p^beta bound and
must be handled by additional information.

## 5. A genuine selected high-shadow residual

Use this objective's ACTUAL raw optimizer on a finite annulus E,
with full averaged raw coefficient A, material price pi>=0, and
raw dual lambda>=0. Its capacity obeys the original KHG bound

    c_z>=-Q_0 N_-+eta+2kappa_h J_full,
    N_-=int_(E,d<0)|d|dm.

SPS's exact shifted-dual algebra gives

    pi c_z+V(c_z)
       >=[lambda(Q-Q_0)-pi Q_0]N_-
         +(pi+lambda)(eta+2kappa_h J_full)
         -Q int_(E,d<0)(A)_-dm.                        (D12)

On the actual high-shadow source set

    S_high={lambda>=pi Q_0/(Q-Q_0)},                    (D13)

both displayed source terms in D12 are nonnegative. They may be
retained, or dropped for the lower bound below. PHR's all-mark
colored down-curvature raw estimate is Cp M kappa^sigma. The FULL
raw negative part is bounded by that colored part plus the actual
base negative part from D9. Consequently

    int_(S_high) [pi c_z+V(c_z)]dmu
       >=-C Q M kappa^sigma[p+W_sigma(p,D)].             (D14)

This is a selected residual estimate with the signed material price
already included. It is not an estimate of only the raw gain. The
source set is determined by the actual raw dual of the declared law;
it does not depend on a separately revealed observer. No constant
joint floor is restricted to S_high and then falsely declared
nonnegative. The global constant floor and the other source sets
retain their original complete-current identities.

When D sqrt(p)->0, the right side of D14 is
`o(p^beta) M kappa^sigma`. For fixed D and sigma=1 it has exactly
the logarithmic scale exhibited by the selected SPO calibration.
The low-shadow branch is not included in D14. In particular,
lambda small does not pay its remaining material capacity.

For a random observer the same argument may be averaged with its
actual projected D_N and inverse scale kappa_N. The honest right
side is `C Q M E[kappa_N^sigma(p+W_sigma(p,D_N))]`.
There is no factorization of those correlated quantities and no
observer-dependent selector. The deterministic statement above is
the cleanest immediate interface for DGI.

## 6. Fisher demand and the limit of localization

The colored posterior and the base posterior both take their physical
score means in the convex hull of the same projected prior support.
Thus

    |L^T grad log(a_i/P)|<=kappa D.

The exact unfloored or intrinsically floored Fisher consequently obeys

    V_L<=C p M kappa^2 D^2,
    p^beta kappa^(sigma-2)V_L
                           <=C p^beta M kappa^sigma t^2. (D15)

For the floor use its factor `(x_i/(x_i+e))^2<=1` and the bounded
effective slot powers. Hence the Fisher reserve demand on a wholly
subcritical prior also has a vanishing normalized mass scale. This
does not prove a complete current comparison, because the low-dual
receiving/material part remains.

The diameter in D2 belongs to the ENTIRE original prior in this
statement. Partitioning mu into small packets and recomputing their
posteriors would change the functional. A mixture or packet argument
must explicitly retain the original mixture-label and cross-posterior
terms before D9 or D14 can be summed. No such localization theorem,
critical-scale Fisher comparison, copy payment, or native regularity
result is claimed here.
