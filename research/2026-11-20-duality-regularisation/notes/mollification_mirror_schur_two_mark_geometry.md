# The full-phase mirror Schur tail: two future marks or one future plus current

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **MSG34**, version 1.
Status: complete scalar-clock geometric estimate and bounded-core
Hellinger application. Independent audit requested. The genuine native
velocity/core and one-rank source obligations remain explicit.

## 1. Original future clock and its exact Schur complement

Let a=sigma/2 in (0,1). On one physical lag interval (0,r], let S be
the ORIGINAL exogenous positive a-stable clock, with Levy measure
nu_a(dQ)=c_a Q^(-1-a)dQ. Set

    S_j=int_0^r u^j dS_u,       j=0,1,2,
    K=S2-S1^2/S0,
    c0=S0-S1^2/S2,
    D_q=S2-S1^2/(S0+q)
         =S2(q+c0)/(q+S0),       q>=0.                  (G1)

All are finite; S0,S2,K,c0 are strictly positive almost surely. Strict
positivity follows from positive clock mass in two separated time
intervals. The scalar covariance of the unsheared future observation,
with an extra current remaining variance q at time zero, is

    Sigma_q=[[S2,-S1],[-S1,S0+q]] tensor I_d.           (G2)

Its ACTUAL Gaussian covariance is 2b Sigma_q. Conditioning its spatial
noise on its velocity noise leaves spatial covariance 2b D_q I_d.
The current velocity score leverage is exactly

    kappa_q=1/[2b(q+c0)].                               (G3)

No covariance of a single large future mark is treated as full rank.

## 2. Original complete-current Palm carrier

At an original Q mark let eta in [0,Q] be variance amount and put
q=Q-eta. Tonelli gives, for every nonnegative f depending on q and the
STRICT future clock,

    int nu_a(dQ)int_0^Q f(Q-eta)deta
      =(c_a/a)int_0^infinity q^(-a)f(q)dq.              (G4)

Multiplying G3 yields the literal source-score carrier

    (c_a/(2ab)) q^(-a)/(q+c0)dq.                        (G5)

An actual current population may depend on Q, eta and its original
source history. G4 is used below only AFTER a uniform conditional
mass/geometric bound removes that dependence; no posterior source
budget is factored through a future-clock expectation.

## 3. A two-large-mark tail without a clock first moment

Let J_* be the largest future clock atom and R_*=S0-J_*. For all z>0,

    P(S0>z)<=C_a min(1,r z^(-a)),
    P(R_*>z)<=C_a min(1,r^2 z^(-2a)).                  (G6)

The first follows directly from the Laplace transform using
`P(S0>z)<=E(1-exp(-S0/z))/(1-exp(-1))`.

For the second, split the Poisson clock at z/2. Let N count larger
atoms and Y be the sum of the smaller atoms; these are independent.
Write theta=r z^(-a), and first suppose theta is small. If N>=2, the
probability is O(theta^2). If N=1, R_*=Y, and Markov's inequality for
the TRUNCATED first moment gives P(N=1,Y>z)<=C theta^2.
If N=0, R_*<=Y. For t=(2/z)log(1/theta), convexity on [0,z/2] gives

    r int_0^(z/2)(exp(tQ)-1)nu_a(dQ)
       <= [2(exp(tz/2)-1)/z] r int_0^(z/2)Q nu_a(dQ)
       <=C_a.

Chernoff therefore gives P(Y>z)<=C_a theta^2. For non-small theta,
the trivial probability bound completes G6. The full first moment of
the stable clock is infinite and is never used.

The variance minimization formula

    K=min_c int_0^r (u-c)^2 dS_u

allows c to be the time of J_*, hence

    K<=r^2 R_*.

Consequently

    P(K>h)<=C_a min(1,r^2(r^2/h)^(2a)).                (G7)

This is the precise two-future-mark Schur tail. It controls the whole
trimmed sum, not just the second largest atom.

## 4. The mirror-weighted Schur tail

The desired estimate, valid for EVERY h,r>0, is

    E_future int_0^infinity q^(-a)/(q+c0)
                                      1_(D_q>h)dq
          <=C_a r(r^2/h)^(2a).                         (G8)

Here is a direct proof retaining the two geometric mechanisms. From G1,

    D_q=K+(S1^2/S0)q/(q+S0)
          <=K+r^2 min(q,S0).                           (G9)

Put z=h/(2r^2). Then

    {D_q>h} subset {K>h/2} union {q>z,S0>z}.           (G10)

The second branch costs

    E[1_(S0>z)int_z^infinity q^(-a)/(q+c0)dq]
       <=z^(-a)P(S0>z)/a <=C_a r z^(-2a).             (G11)

For the first branch, c0=S0 K/S2>=K/r^2, and the beta integral gives

    int_0^infinity q^(-a)/(q+c0)dq
       =B(1-a,a)c0^(-a).

Thus G7 yields the SEPARATE bound

    E[1_(K>h/2)int_0^infinity q^(-a)/(q+c0)dq]
       <=C_a z^(-a)P(K>h/2)<=C_a r^2 z^(-3a).          (G12)

When theta=r z^(-a)<=1, G12 is at most the G11 order. When theta>=1,
use instead the total mirror mass

    E int q^(-a)/(q+c0)dq=C_a E c0^(-a)=C_a/r.          (G13)

The last identity is scaling. Its finite constant follows from the
inverse Gramian bound using two separated clock intervals and their
finite negative stable moments. Since r z^(-2a)=theta^2/r>=1/r,
G13 proves G8 also in this case.

Equations G11--12 provide a useful finer decomposition:
the critical branch is one broad STRICT future clock plus broad CURRENT
remaining variance; the two-strict-future branch has the extra factor
r z^(-a). No unproved independence of source labels is used.

## 5. Gaussian tails on the same mirror carrier

Layer cake in D_q turns G8 into, for H>0,

    E int q^(-a)/(q+c0)exp(-H/D_q)dq
       <=C_a r(r^2/H)^(2a).                            (G14)

Indeed exp(-H/D)=int_0^D H u^(-2)exp(-H/u)du; Tonelli and G8 leave
the finite Gamma integral Gamma(1+2a). The separate G12 branch gives
`C_a r^2(r^2/H)^(3a)`, with the analogous Gamma constant. Bounds may
also be capped by the total C_a/r from G13.

With H=c delta_x^2/b and the exact factor in G5, the mirror Gaussian
spatial-noise certificate is therefore

    <=C_(a,d) b^(2a-1) r^(1+4a) delta_x^(-4a)
     =C_(sigma,d) b^(sigma-1)
                         r^(1+2sigma)delta_x^(-2sigma). (G15)

The two-strict-future part is separately at most

    C_(a,d)b^(3a-1)r^(2+6a)delta_x^(-6a).              (G16)

No total-noise moment is substituted for this full-phase Schur estimate.

## 6. Bounded-core phase geometry and conditional Hellinger overlap

At a fixed original incoming/current source and clock, suppose colour
i's finite latent measure is supported on x in a fixed set X_i and
|v|<=V_*. Assume

    dist(X_0,X_1)>=delta_x,        2rV_*<=delta_x/2.     (G17)

The observation is the original unsheared phase plus the independent
Gaussian of covariance 2b Sigma_q. Apply the output shear

    (y_x,y_v) -> (y_x+beta_q y_v,y_v),
    beta_q=S1/(S0+q),      0<=beta_q<=r.

Its spatial noise is independent of velocity and has covariance
2b D_q I_d. Each latent spatial mean is x+beta_q v. The two resulting
sets of means are separated by at least delta_x/2. A nearest-set binary
classifier can err only when the spatial Gaussian has length at least
delta_x/4. On this FIXED clock/source fibre,

    Hellinger(a0,a1)
       <=C_d sqrt(M0 M1) exp[-c_d delta_x^2/(b D_q)],   (G18)

where M_i are the actual latent colour masses. To prove it, each
colour's classifier error is <=M_i times the displayed Gaussian tail;
Cauchy--Schwarz on each decision region gives G18, changing the
exponential constant. This Cauchy step is done BEFORE clock averaging.
Taking a square root of an already clock-averaged stable tail would
incorrectly lose half the two-mark exponent.

If the conditional parent masses are uniformly <=M, G15 and G18 yield
the bounded-core mirror history bound

    E_future int nu_a(dQ)int_0^Q kappa_(Q-eta)
                                     Hellinger(a0,a1)deta
       <=C M b^(sigma-1)r^(1+2sigma)delta_x^(-2sigma).  (G19)

The source priors may depend arbitrarily on their original Q, eta,
history and clock. The support condition and mass bound must hold on
every fibre where G19 is used. The observation never changes the
original receiving law.

## 7. Every omitted tail remains an explicit term

If a full colour prior is split into a good spatial/velocity core and
its positive omitted tail, with actual masses M_i^good,M_i^tail, then
for any common probability observation

    H(full0,full1)<=H(good0,good1)
       +sqrt(M0^tail M1^full)+sqrt(M1^tail M0^full).     (G20)

This follows pointwise from subadditivity of square roots and then
Cauchy--Schwarz in the output. Consequently G19 for the full priors
must retain the additional NONNEGATIVE mirror-weighted integral of
the two square-root masses in G20. It is not a missing-mass estimate
under a newly conditioned source clock. In particular a constant
uniform tail fraction epsilon only gives a C M sqrt(epsilon)/(b r)
bound at lag r; fine-width integration then still needs decay of the
actual tail allowance. No such decay is asserted here.

The current native low/high phase sets need not be spatially separated:
they may be separated mainly in velocity. Actual current bridge
velocities also need not lie in a fixed core, even when physical
senders and receivers do. Those are real source/receiving obligations,
not consequences of G19. The critical one-future-plus-current branch
G11 likewise remains and may require the original receiving-height
reserve. The result here closes the bounded-core spatial geometry
and its complete mirror normalization, not that native transfer.
