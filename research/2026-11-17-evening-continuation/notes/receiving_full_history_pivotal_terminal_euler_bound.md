# Full-history pivotal clocks under the original terminal Euler experiment

Date: 2026-11-18 UTC. Author: /root/receiving_exit.
Identifier: **PTH28**, version 1.
Status: complete absolute weighted-compensator bound on the unchanged
conditional product law. It retains the outer-power loss, the actual
future-test clock, and the distinction between full and alive populations.
No complete SER/NTE or signed-current closure is claimed.

## 1. Fixed original conditional paths and their native clocks

Let I have fixed positive probabilities pi_0,pi_1. On one common
actual phase law let the two correct-color candidates u_i be bounded
submartingales, 0<=u_i<=1. Their stopped features and true receivers
are included in

    u_i(t)=u_i(0)+M_i(t)+K_i(t),

where K_i is continuous and increasing. For each original color set

    epsilon_i=E[1-u_i(0) | I=i].

There is no evolving color normalization. Conditional on I=i,
optional sampling gives, for every stopping time s<=H,

    E[K_i(H)-K_i(s) | F_s]<=1-u_i(s)<=1,
    E K_i(H)<=epsilon_i,
    sup_s E[1-u_i(s) | I=i]<=epsilon_i.                (PTH1)

Take k=2m+1 independent complete copies conditional on this ONE I.
Let F_i=M_k(u_i^1,...,u_i^k) be strict multilinear majority. Its exact
pivotal derivatives B_(i,j)>=0 give the continuous native clock

    K_i^G(H)=sum_j int_0^H B_(i,j)(s)dK_i^j(s).        (PTH2)

Block jumps and actual coordinate feature stops remain those of the
original law. Any additional predictable restriction of the positive
clock in PTH2, including a product near-cap stop, is bounded above
by the unrestricted clock and is covered below.

At H observe each actual terminal phase through the SAME independent
one-block positive probability channel. It may be a Gaussian or the
declared stable convolution. Let p_i(y) be the NORMALIZED original
conditional output density, of total mass one. Assume the densities
are positive, as these channels ensure. The full terminal experiment is

    P_i(Y)=pi_i product_j p_i(Y_j).                   (PTH3)

It contains every original path, including paths whose feature or
compensator has already been stopped. This is the original-bit
experiment, not the alive or live-feature experiment.

For 0<p<=1/2 set

    R_p(P0,P1)=(P0+P1)^(1-2p)(P0 P1)^p,
    E=int R_p, beta_i=partial_(Pi)R_p.                (PTH4)

## 2. Exact conditional pivotal factorization

Fix I=i, let L_j=p_(1-i)(Y_j)/p_i(Y_j), and let
rho_i=pi_(1-i)/pi_i. Each L_j has conditional mean one.
For 0<r<1 write

    D_(i,r)(s)=E_i[L^r(1-u_i(s))],
    U_(i,r)(s)=E_i[L^r u_i(s)].

Holder, PTH1 and E_i L=1 imply

    D_(i,r)(s)<=epsilon_i^(1-r),
    U_(i,r)(s)<=E_i L^r<=1.                          (PTH5)

The pivotal derivative in a chosen block is the probability of
exactly m successes among the other 2m Bernoulli parameters. The
other complete paths, including their terminal channel noises,
are conditionally independent. Hence for every deterministic s,

    E_i[(product_(l!=j)L_l^r) B_(i,j)(s)]
       =choose(2m,m) D_(i,r)(s)^m U_(i,r)(s)^m.       (PTH6)

This is an identity involving the current native features AND their
future terminal observation on the same paths. It is not a
factorization of unconditional copies or a refit of their labels.

Integrating the positive random measure dK_i^j(s) and using Tonelli
and independence gives

    E_i[(product_l L_l^r) K_i^G(H)]
       <=k choose(2m,m) epsilon_i^[m(1-r)]
                                  E_i[L^r K_i(H)].  (PTH7)

The restriction by a product-dependent stopping indicator is dropped
before this factorization; no independence is asserted after such
conditioning.

## 3. The one-copy future-weighted compensator

PTH1 and the continuous-compensator moment argument in NTE imply

    E_i K_i(H)^n<=n! epsilon_i, n=1,2,...

For every real a>=1, interpolation between the first and next integer
moment therefore gives

    ||K_i(H)||_(L^a)<=C a epsilon_i^(1/a).           (PTH8)

This also covers a in [1,2]; no singular constant at a=1 is needed.
Holder with a=1/(1-r) yields

    E_i[L^r K_i(H)]
                <=C (1-r)^(-1)epsilon_i^(1-r).       (PTH9)

The proof does not assume K_i is pathwise bounded. The finite
conditional remaining-budget premise and its actual continuous
clock are what permit PTH8.

Combining PTH7--9 and setting q=m+1 gives

    E_i[(product_l L_l^r)K_i^G(H)]
       <=C k choose(2m,m)(1-r)^(-1)
                                      epsilon_i^[q(1-r)]. (PTH10)

The small native pivotal mean survives over the full time history,
but the likelihood tilt changes its exponent from q to q(1-r).

## 4. Exact terminal Euler bound, including its small-p constant

For the ratio Q=P_(1-i)/P_i, direct differentiation gives

    beta_i=Q^p(1+Q)^(-2p)[(1-p)+pQ]
            <=Q^p+p Q^(1-p).                        (PTH11)

For Q<=1 the first expression is at most Q^p. For Q>=1 it is
at most (1-p)Q^(-p)+pQ^(1-p), proving the displayed safe bound.

Under I=i, Q=rho_i product L_j. Apply PTH10 with r=p and r=1-p.
The factor p in the second branch of PTH11 cancels its moment
constant 1/p. Thus

    E_i[beta_i(Y)K_i^G(H)]
       <=C k choose(2m,m)[
          rho_i^p epsilon_i^[q(1-p)]
          +rho_i^(1-p) epsilon_i^(qp)].             (PTH12)

The first branch used (1-p)^(-1)<=2. Multiplication by the ORIGINAL
pi_i and summation prove

    E[beta_I(Y)K_I^G(H)]
      <=C k choose(2m,m) sum_(i=0,1)[
          pi_i^(1-p) pi_(1-i)^p epsilon_i^[q(1-p)]
         +pi_i^p pi_(1-i)^(1-p) epsilon_i^(qp)].     (PTH13)

The constant C is absolute in p in (0,1/2]. The explicit combinatorial
factor and priors are retained. With epsilon_i<=epsilon this is
at most C k choose(2m,m)[epsilon^(qp)+epsilon^[q(1-p)]].
It is an ABSOLUTE source bound; it is not multiplied by E.

## 5. Genuine future tests and the actual clock

Project beta_I(Y) onto the actual terminal original-bit/phase
filtration and set

    X_H=E[beta_I(Y) | I, complete terminal phase history],
    X_s=E[X_H | F_s].

Then X is a genuine nonnegative future martingale, E X_H=E by Euler
homogeneity, and optional projection against the continuous clock gives

    E int_0^H X_s dK_I^G(s)
                   =E[X_H K_I^G(H)]
                   =E[beta_I(Y)K_I^G(H)].           (PTH14)

Consequently PTH13 bounds this whole-history source. It also bounds
any smaller genuine future submartingale with terminal value at most
X_H, and any predictable restriction of the clock.

If a positive kernel test G_s is known only through a PKC submartingale
exp(C_s)G_s with terminal value exp(C_H)X_H, the exact consequence is

    E int_0^H exp(C_s-C_H) G_s dK_I^G(s)
                                  <=right side of PTH13. (PTH15)

The deterministic discount cannot be omitted. Thus PTH13 does not
automatically repair the direct SER/NTE clock conflict. It improves
an absolute fixed-terminal source, while retaining both the outer-p
loss and the true future-test continuation.

No statement about an actual large marked receiving event follows
from PTH14. Its atom is not a continuous clock increment; WRD and
MNR keep that distinction.

## 6. Why the full-to-alive Euler replacement is not available

Let Q_i<=P_i be terminal alive or weighted color densities and let
E_alive=int R_p(Q0,Q1). Its Euler gradient beta^alive satisfies

    sum_i int P_i beta_i^alive
       =E_alive+sum_i int(P_i-Q_i)beta_i^alive.      (PTH16)

The second term is positive and has no generic small-mass bound
relative to E_alive. In particular it is not the Euler identity
used in PTH14 or the unit-mass likelihood identity used in PTH5.

A compact same-channel example makes the failure quantitative.
Take balanced original masses. The original color-one phase law is
the point mass at 0. The color-zero law has unnormalized mass epsilon
at 0 and mass 1/2-epsilon at 1. Observe with a Gaussian of variance
epsilon. Keep all color-one mass and the color-zero mass at 1,
but retain only an epsilon fraction of the small color-zero cohort
at 0. Then

    total removed mass=epsilon(1-epsilon),
    E_alive<=C_p epsilon^(2p),
    sum_i int P_i beta_i^alive>=c_p epsilon^(2p-1).  (PTH17)

For the upper bound on E_alive, split the two color-zero Gaussian
components using subadditivity of the powers and the exact Gaussian
affinity formula. The separated component contributes exponentially
little in 1/epsilon. On |y|<=sqrt(epsilon), the live ratio is a fixed
constant times epsilon^2, so beta_0^alive>=c_p epsilon^(2p-2);
multiplication by the genuine full small-cohort mass epsilon proves
the lower bound. All original priors are fixed and all phase points
stay in a fixed compact set.

This is a terminal-population calibration, not an assertion that
every such thinning is produced by SBR's native stop. It disproves
a replacement based solely on same-channel observation, fixed priors
and small missing mass. A native dynamic estimate for the additional
term in PTH16 would be a new theorem.

Even if a live population happens to factorize, normalizing its
terminal conditional masses changes the path measure. The original
submartingale and compensator bounds PTH1 do not automatically hold
under that terminal reweighting. For nonfactorized majority/alive
weights the exact product identity PTH6 also fails.

Thus an exponentially small fine face proved for an alive Gaussian
population cannot be combined with PTH13 for the full original Euler
gradient without paying this mixed-population term. The full original
experiment retains only whatever fine rate has actually been proved
for it, such as KPF's polynomial log-width estimate.

## 7. Remaining research gate

WMT's no-k-loss native ratios can be combined with PTH13 for a
genuine fixed-terminal continuous source, with its actual clock and
terminal population declared. The source does obtain a positive
epsilon power for fixed p,k. A relative estimate, a signed dynamic
current, the large marked receiver, and the full-to-alive Euler
conversion remain separate obligations. No such obligation is
removed by expected pivotal suppression alone.

Sources at use points:
WMT28 v1 d53fb1fad0f5fce5ca4c6171c3bc80e47e921df7;
BMA28 v2 f7212a3e3057e89d7ae34a8fdab0a908ca942835;
NTE28 v1 2e852ea208ba6e584b5c29e85033314994668c4b;
EGE28 v1 32b8f595131a6c3a2f670c681406d44cdedff045;
WRD28 v2 ae05db6c8808e79b242e127732bca2763afa2188;
MNR28 v1 material_majority_near_cap_true_gaussian_receiver_test.md.
The conditional full-history factorization and mixed-population
calibration are derived here.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
