# The complete physical Gaussian action pays a native receiving pair

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **PGR34**.
Status: exact same-observer, same-physical-source inequality. It strengthens
the use of the LHG receiving remainder; it does not transfer a physical
source to a residual operational carrier without a further argument.

Inputs: ULR34 **36798783f02a22e0aa7a5b01676a3ffd028d6bb5**, LHG34
**57504e3a27bd5c1baf718f14810979e324f1e0bf**, and the literal native
pair barrier GAP34 **1d0b18639888913d2b5d41dc89ba2df8a4af8664**.
The earlier full-base-frame entrance purification SP34,
**5e6f7b056acabb79857de0c6b72867fdec6d4d52**, uses the analogous linear
receiving-height identity for its entrance Bregman. Here the positive
quantity is the PHYSICAL Gaussian action N_Q+R_Q, at every original Q.

## 1. An unconditional receiving-height bound

At one physical time and one declared base Gaussian observer, let mu be
the common original parent, z=(x,v), and

    u_i(z)=1+tau rho_M(H_i(z))>=1,
    g_i(z)=u_i(z)^(-p),
    n_i(y)=int K_C(y,z)g_i(z)mu(dz),
    e(y)=sqrt(n_0(y)n_1(y)),
    T_i(y)=e(y)/(2n_i(y)),             p>0.

Let G_Q be the common original Gaussian velocity branch, with covariance
c_- Q I. In the inverse-sheared observer its physical increment direction
is D. Set

    W_Q(y)=sum_i int mu(dz)K_C(y,z)g_i(z)T_i(y)
                                int G_Q(dw)u_i(z+w)/u_i(z).

Write A_Q(y) for the nonnegative pre-output density of the EXACT
LHG action N_Q+R_Q. The scalar identity, before any output integration,
is

    A_Q(y)=sum_i int mu(dz)K_C(y,z)int G_Q(dw)
                   g_i(z+w)T_i(y+D w)
                         +p W_Q(y)-(p+1)e(y).          (PGR1)

The first term is nonnegative, so

    p W_Q(y)<=A_Q(y)+(p+1)e(y).                       (PGR2)

This bound is unconditional in the receiving ratio. In contrast to the
separate extreme-ratio tests LHG7--8, it does not require restricting to
an event on which u_i(receiver)/u_i(sender) exceeds its posterior
prediction. It retains the COMPLETE N_Q+R_Q action and therefore does
not duplicate the curvature source already spent in that action.

All quantities in PGR1 use the same physical parent, base observer,
actual receiving height and original Q. Multiplication by any
nonnegative output weight is permitted. The result is not an estimate
for an arbitrary current-bridge first variation.

## 2. Matched velocities and nearby positions force a paid receiver

Let pi_i(dz|y) be the actual colour posterior from n_i and define

    dPi=e(y)dy pi_0(dz_0|y)pi_1(dz_1|y).

Fix delta,L_v>0 and L>=1. Consider the pair event

    B={|x_0-x_1|<=delta,
       |v_0-v_1|<=L_v sqrt(Q),
       u_0(z_0)<=L, u_1(z_1)<=L}.                    (PGR3)

The two Gaussian receiving laws from v_0 and v_1 dominate a common
Gaussian centered at their midpoint, with a structural coefficient
c_v=c(d,c_-,L_v)>0 and covariance c_-Q I/2. This is an elementary
pointwise Gaussian comparison; the coefficient is at least
c exp(-C L_v^2).

For the literal finite-j native fields, GAP4--6 hold at EVERY pair of
receiving points, including the exterior corrected region. At a common
receiving velocity they imply

    u_0(x_0,v')+u_1(x_1,v')>=K_(alpha,M)(delta),
    K_(alpha,M)(delta)
      =2+tau rho_M(G_alpha(delta^(1/(1+sigma)))),
    G_alpha(r)=[2exp(-c0 alpha)-1-r^alpha]_+/alpha.    (PGR4)

On B it follows that

    E_G[u_0(z_0+w)/u_0(z_0)]
       +E_G[u_1(z_1+w)/u_1(z_1)]
                         >=c_v K_(alpha,M)(delta)/L. (PGR5)

Although the two separate expectations in PGR5 use their respective
increment centers, the common-Gaussian minorization permits integration
of the pointwise sum at the SAME receiving velocity. No independent
row has been silently substituted.

Integrate PGR5 against the restricted posterior pair. Dropping the
restriction in each nonnegative marginal gives, pointwise in y,

    e(y)Pi_y(B)<=2L W_Q(y)/[c_v K_(alpha,M)(delta)].

Therefore PGR2 yields the exact quantitative bound

    Pi(B)<=2L/[p c_v K_(alpha,M)(delta)]
                         [A_Q+(p+1)E],              (PGR6)

where A_Q=int A_Q(y)dy=N_Q+R_Q and E=int e. The same formula holds
with any common nonnegative output weight on all displayed terms.

## 3. The high-sender-height remainder has a simple explicit size

Let the raw common parent have mass at most M0. Since g_i<=u_i^(-p),
the population restricted to u_i>L is bounded by L^(-p) times its
raw observed population. Posterior Cauchy--Schwarz gives

    Pi(u_i>L)<=M0 L^(-p/2).

Consequently the UNRESTRICTED spatial-near, velocity-matched pair mass
obeys

    Pi(|x_0-x_1|<=delta, |v_0-v_1|<=L_v sqrt(Q))
      <=2M0 L^(-p/2)
        +2L/[p c_v K_(alpha,M)(delta)]
                                      [A_Q+(p+1)E]. (PGR7)

For two separate raw parents replace M0 by sqrt(M_0M_1), provided both
use the same actual height fields and the declared Gaussian branch.
The finite-stage physical source application in AGR retains one common
parent, which is the native situation.

PGR7 may be integrated against any nonnegative measure of Q, physical
time, age and retained clock labels, as long as it is the SAME carrier
on both sides. In particular it fits the all-scale physical Gaussian
branch of AGR. The constant c_v must remain if L_v is allowed to grow.
The cap floor remains until the prescribed M limit.

## 4. A useful coarse-time normalization of the power feature

The zero-birth native construction has own-height means of size O(A R)
on a physical time interval of length O(R), while its source clock for
this power feature is c_source=p tau A. Thus one may choose

    tau=c/(p A R),             0<c<1/4,              (PGR8)

with A replaced by a fixed structural positive upper bound. Then
c_source R<=c, while tau times the own coarse mean remains O(c/p).
The previously proved coarse core lower bound therefore does not pay
an exponentially small height factor as R decreases.

After j and M have been passed in their legitimate order, the native
gap for delta=r^kappa, kappa>0 fixed, is comparable to log(1/r) on the
allowed alpha-logarithmic window. A GOOD PMG pair to which GAP8 or
GAP10 applies therefore has Hellinger mass bounded by

    C [R/log(1/r)]^(p/2).                             (PGR9)

The scalar clock leverage has mean at most C/r. For p>2, its linear
history over ages (0,R) and a physical weight of mass O(R) is at most

    C R^(1+p/2)[log(1/R)]^(1-p/2).                   (PGR10)

For the risk-log version, at fixed R the additional logarithm is
`C+(p/2)log(1/R)+(p/2)log log(1/r)`. Its age integral is already finite
for p>2 and is bounded by
`C R^(1+p/2)[log(1/R)]^(2-p/2)` for sufficiently small R. In particular
p>4 makes the displayed logarithmic factor harmless. Its power of R
remains 1+p/2. Thus, for example, p>4+4sigma makes this GOOD near-pair
contribution smaller in lag power than the
coarse factor R^(3+2sigma), with all other structural parameters fixed.
A hybrid exponential factor is not needed for this particular gain.

PGR9--10 concern only the pair pieces for which a genuine GAP receiving
barrier is available. They do not remove the S0>>q unmatched-velocity
piece, the actual current-velocity tail, or the separate frozen-pre
history. Nor does PGR7 turn a physical A_Q into a residual operational
source. Those are the remaining carrier/geometric comparisons, not
consequences of choosing a larger power.
