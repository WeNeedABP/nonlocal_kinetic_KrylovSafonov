# A stationary weighted-gauge obstruction at the sharp-contact scale

Date: 3 November 2026. Author: `/root/trace_geometry`.
Status: complete elementary route-specific lemma; independent audit
requested. It does not obstruct time-dependent costs, nonlinear coupled
processes, or the target estimate.

FPM/HPM pay a first spatial/hyperplane hit at a structural exponential
prefactor `exp(C alpha)`. Giving one initial spatial direction a large
weight M would yield a useful logarithmic gain only if sharp-contact
purity still cost `O(alpha)` with a constant independent of M. DSC's
polynomial gauge instead has an outgoing transport debit of size
`alpha M^(1+sigma)`. The following elementary argument shows that this
tradeoff is not specific to that polynomial formula when the whole
fixed-radius velocity-jet interface is retained.

## SGO1. Precise homogeneous-cost hypotheses

Put `k=1+sigma`, where `0<sigma<2`. Fix `B,J_v,r_0>0`, independently
of `M>=1`. Let `r_M(D,W)>0` off `(0,0)` be continuous and homogeneous:

    r_M(a^k D,a W)=a r_M(D,W),  a>0.                 (SGO1)

Only scalar relative coordinates are needed. Assume

    r_M(D,0)=M D^(1/k)  (D>0),
    r_M(0,W)<=B W       (W>0).                      (SGO2)

Let `D_M=M^(-k)`, so `r_M(D_M,0)=1`. For some `0<alpha<=1`, put
`P=r_M^alpha`. Assume the exact fixed-radius jet bounds used by NPC:

    |partial_W P(D_M,0)|<=J_v alpha,
    sup_(0<=W<=r_0)|partial_WW P(D_M,W)|<=J_v alpha. (SGO3)

It is enough that these ordinary derivatives exist on this interval.
Assume also that `r_M` is C1 in D on `D>0,W>0`, absolutely continuous
on each closed D interval with fixed W>0, and that the OUTGOING
transport bound holds at every unit-gauge point in that quadrant:

    W partial_D log r_M(D,W)<=J_T
                  whenever r_M(D,W)=1.             (SGO4)

Here `J_T>=0`. With forward stochastic transport `D'=W`, the reflected
PDE sharp-contact lower jet has the opposite sign. Thus SGO4 is exactly
the bound that prevents an unfavorable outgoing contribution larger
than `alpha J_T` on the unit shell.

## SGO2. The unavoidable polynomial debit

There is `c=c(sigma,B,J_v,r_0)>0` such that

                         J_T>=c M^(1+sigma).        (SGO5)

Choose a fixed `w_0` in `(0,r_0]`, small enough that

    J_v(w_0+w_0^2/2)<=1/4,     B w_0<=1/4.

Taylor's formula and SGO3 give `P(D_M,w_0)>=1-alpha/4`. Since
`log(1-z)>=-2z` for `0<=z<=1/2`,

    r_M(D_M,w_0)>=(1-alpha/4)^(1/alpha)>=exp(-1/2).

Homogeneity transfers SGO4 from the unit shell to every positive D,W:

    r_M(D,W)^sigma W partial_D log r_M(D,W)<=J_T.

Indeed normalize by `a=1/r_M(D,W)` in SGO1; the derivative in D gains
the factor `r_M^k` and W loses one factor `r_M`. Equivalently,

    partial_D[r_M(D,W)^sigma]<=sigma J_T/W.

Integrate this ordinary differential inequality from D=0 to D=D_M at
W=w_0. Continuity and SGO2 yield

    exp(-sigma/2)-(1/4)^sigma
       <=r_M(D_M,w_0)^sigma-r_M(0,w_0)^sigma
       <=sigma J_T M^(-k)/w_0.

The first constant is strictly positive. This proves SGO5 with
`c=(w_0/sigma)[exp(-sigma/2)-4^(-sigma)]`.

The same proof in higher dimension restricts any proposed homogeneous
gauge to the two-dimensional plane `D=d e`, `W=w e`, provided its
directional hypotheses hold there. It concerns one chosen weighted
spatial direction; no simultaneous weighting of the other directions
is needed.

## SGO3. Exact scope and remaining possibilities

The result assumes an outgoing transport bound on the entire positive
unit-shell branch, and the absolute fixed-radius velocity jets at the
common-velocity unit point. It does not show that a particular extracted
sharp contact lies on the bad branch. Nor does it exclude an argument
that exploits strongly negative velocity curvature and replaces NPC's
absolute-jet hypothesis with a different one-sided inequality.

A time-dependent cost can algebraically cancel transport: for forward
coordinates, `r(D-tW,W)^alpha` satisfies
`(partial_t+W partial_D)P=0`. Its velocity derivatives then differentiate
the sheared spatial argument. More fundamentally, STF supplies a sharp
stationary same-time modulus, not a global sharp bound for this varying
cost. A proof using that cancellation must construct the actual contact,
control its velocity jets and true time boundary, and preserve the
original realizing martingale. The algebraic cancellation alone does
not pay those obligations.

This lemma explains why selecting a smoother stationary anisometric
gauge does not automatically convert HPM's valid first-hit estimate into
the required sharp contradiction. It leaves the actual spatial-to-
velocity communication constant and any genuinely contracting
first-hit/coupling cycle unresolved.

Sources checked: DSC `05030514477db8193b9b0181d14d1831ad114ec6`;
STF `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`;
NPC `de5434dcea9a21f5884e8b07aa4c7bdfd4507dc3`;
FPM `8d8ed2e85857faf6f2289a7b5880daeb467aba7a`;
HPM `14b2059b1ad5e5da5ec044fb3288e264528079a4`.
