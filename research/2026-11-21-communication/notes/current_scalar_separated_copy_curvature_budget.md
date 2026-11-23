# A finite normalized curvature budget for scalar spatially separated priors

Date: 2026-11-21 UTC. Author: `/root/contact_current`.
Identifier: **SCC36**, version 1.
Status: complete auxiliary candidate, independent review requested. This is a frozen-prior statement in dimension one. It is not a propagated good-source theorem and does not resolve the target.

## 1. Exact scope and statement

Fix `d=1`, `0<sigma<2`, and the SFC reflected additive kinetic stable copy of intensity `0<A_copy<lambda`. Its density is `K_h`, with scaling

    K_h(x,v)=h^(-1-2/sigma) K_1(x/h^(1+1/sigma),v/h^(1/sigma)).    (S1)

Let two finite positive tagged phase priors `mu_0,mu_1` have masses `m_0,m_1>0`, supports in `[-R_0,R_0]^2`, and SPATIALLY separated supports:

    dist(proj_x supp(mu_0),proj_x supp(mu_1))>=delta>0.             (S2)

The measures can be singular in both phase variables. At every source attach any latent, past-dependent, increment-even original coefficient in `[lambda,Lambda]`. The coefficient is never differentiated or replaced by an additive row. With `p_i=K_h*mu_i`, `p=p_0+p_1`, and `b=p_1/p`, put

    v_b=b(1-b),  D(h)=int p v_b,
    a(o,w)=E[k-A_copy | O=o],
    delta k(o,w)=E[k | O=o,I=1]-E[k | O=o,I=0],
    S=b(o+(0,w))+b(o-(0,w))-2b(o),
    Aodd=b(o+(0,w))-b(o-(0,w)).

For any fixed `0<c_*<=1/4` define the current with a retained fraction of the posterior dissipation by

    j_*(o,w)=v_b delta k S-c_* a(S^2+Aodd^2),
    Q_*(h)=int p(o) int [j_*(o,w)]_+ |w|^(-1-sigma)dw do.          (S3)

The literal CBR positive current is `c_*=1/4`; `c_*=1/8` leaves half its square available for HCA cross absorption. There are finite constants `C,h_*>0`, depending only on the displayed fixed parameters and the mass ratio `(m_0+m_1)/min(m_0,m_1)`, such that

    Q_*(h)/D(h)<=C h^sigma,                           0<sigma<1,
    Q_*(h)/D(h)<=C h(1+log(1/h)),                     sigma=1,
    Q_*(h)/D(h)<=C(h^sigma+h^(1/sigma)),               1<sigma<2, (S4)

for `0<h<=h_*`. Consequently `int_0^H Q_*(h)/D(h) dh<infinity` for each finite `H`.

Both the spatial gap and compact phase support are genuine premises. No uniform constant as `delta` tends to zero, as the mass ratio diverges, or for a collection with unbounded phase support is asserted. The result permits arbitrary bounded source rows, but not changing the prior during the copy-age integral without separately paying that change.

## 2. Three scalar copy estimates

Write `q` for the time-one copy formed from original marks `|w|<=1`. Its density and all derivatives decay faster than any power. The large-mark Levy measure has an ordinary scalar phase density

    n(x,v)=A_copy |v|^(-2-sigma) 1_{|v|>1} 1_{0<-x/v<1}.           (S5)

The full density is the actual compound-Poisson convolution

    K_1=exp(-ell) sum_{N>=0} q*n^{*N}/N!,
    ell=n(R^2)=2 A_copy/sigma.                                  (S6)

These are the same exact decomposition and small-jump input used in TVA36. In particular `K_1` and its first two vertical derivatives satisfy uniform relative bounds, inherited from the additive SFC kernel. Constants below may depend on `sigma,A_copy`.

For `R>=2` and each fixed integer `j>=1`,

    int_{|v|>R} K_1(x,v) dx dv <= C R^(-sigma),
    int_{|v|>R} |partial_v^j K_1(x,v)| dx dv <= C_j R^(-sigma-1). (S7)

Also, for any fixed `0<c<1`,

    int_{|x|>R, |v|<=cR} K_1(x,v) dx dv <= C_c R^(-2sigma).       (S8)

For definiteness only `c=1/4` is needed below.

### 2.1. Vertical tail derivatives

The one-jump measure satisfies

    n{|v|>B}<=C B^(-sigma),
    |partial_v n|{|v|>B}<=C B^(-sigma-1),              B>=2.      (S9)

The derivative in S9 is distributional at fixed `x`. Besides the derivative of `|v|^(-2-sigma)` in the cone interior, it contains the moving cone-boundary measure at `x=-v`. That boundary has total variation `C int_B^infinity r^(-2-sigma)dr`; it is included. The cutoff measures at `v=+/-1` do not enter S9.

Here is the precise adaptation of TVA36's spatial-tail partition. Split `q=q_near+q_far` by a smooth cutoff in its VELOCITY coordinate at radii `R/4,R/2`. The derivatives of `q_far` have arbitrary polynomial tail bounds; the derivatives of `q_near` have bounded global `L1` norms uniformly in `R`. For `1<=N<=R/8`, an output with `|v|>R` and `q_near` contribution must have some `|v_j|>R/(2N)`. Set `B=R/(4N)>=2`. A smooth partition `chi_j` supported where `|v_j|>B` and summing to one where `max |v_j|>2B` can be chosen with `|partial_{v_j}chi_j|<=C/B`. Move one output vertical derivative by integration by parts to the selected `n_j chi_j`, keeping the other `j-1` derivatives on `q_near`. S9 and the partition derivative cost give

    C_j N^(sigma+2) R^(-sigma-1) ell^(N-1).                     (S10)

Integrating first in the output position removes any restriction in that coordinate. Boundary measures remain part of S10. The sum of S10 divided by `N!` is finite. Terms `N>R/8` are bounded by the full derivative norm of `q` times the Poisson factorial tail, which is faster than any prescribed power of `R`. The same decomposition without a derivative gives the first estimate in S7. This proves S7.

### 2.2. Leaving the one-jump cone requires two large jumps

For S8 at `c=1/4`, discard the event where either coordinate of the small-jump variable exceeds `R/16`; it has arbitrary polynomial probability decay. For a remaining sample write `X=X_q-sum r_j v_j`, `V=V_q+sum v_j`, with `r_j in [0,1]`. If at most one large mark has `|v_j|>R/(16N)`, all other marks have total absolute size at most `R/16`. Since `|X|>R`, that exceptional mark must then have absolute size at least `7R/8`. It follows that `|V|>=3R/4`, contradicting `|V|<=R/4`. (The numerical margins can be weakened without changing the claim.) Thus there are at least two marks above `R/(16N)`.

For `N<=R/32`, this threshold is at least two, and the union bound over pairs bounds the corresponding `n^{otimes N}` mass by

    C N^(2+2sigma) R^(-2sigma) ell^(N-2).                        (S11)

For `N=0,1` this contribution is zero. Summation with the factorial weights, the small-jump tails, and the factorial tail `N>R/32` proves S8. For general fixed `c<1`, use smaller margins depending on `1-c`.

### 2.3. A common far cone gives an overlap floor

For priors supported in `[-R_0,R_0]^2` and `0<h<=1`, their scaled supports have both coordinates bounded by

    R_*=(1+R_0) h^(-1-1/sigma).                                  (S12)

Choose scaled outputs with velocity between `16R_*` and `32R_*` and position between `-3v/4` and `-v/4`, trimming a fixed margin if needed. A positive fraction of this region remains uniformly inside the one-jump cone for EVERY source in either scaled prior. The region has area at least `c R_*^2`. Choose a fixed ball containing positive `q` mass. For all sufficiently large `R_*`, convolution with this ball in the one-jump term of S6 gives

    K_1(o-z)>=c R_*^(-2-sigma)

there, uniformly for every source `z` in either prior. Since `p_0 p_1/(p_0+p_1)>=min(p_0,p_1)/2`, integration yields

    D(h)>=c min(m_0,m_1) R_*^(-sigma)
         >=c_{R_0} min(m_0,m_1) h^(1+sigma).                    (S13)

No source density or upper bound for an observed density is used. The finitely many remaining values of bounded `R_*` can be incorporated by positivity and compactness, or excluded by reducing `h_*`.

## 3. A posterior estimate charged to vertical density activity

Work in the scaled time-one variables, so original receiving increments are `w=h^(1/sigma) u` and the full stable mark measure contributes the exact factor `h^(-1)`. Write again `p_i,p,b` for the scaled observed densities.

Mixtures preserve the uniform relative first and second vertical score bounds of `K_1`. In particular `|partial_v b|<=C` and `|partial_vv b|<=C v_b`. Completing the square in S3 for large marks and using the second bound for small marks gives

    [j_*]_+<=C v_b^2 min(|u|^2,1).                              (S14)

We also need bounds which do not spend a natural-scale score on a remote tail. Put `Delta_+p=p(o+(0,u))-p(o)`, and similarly for the other quantities. The exact identity

    p Delta_+ b=Delta_+ p_1-b(o+(0,u)) Delta_+ p

implies

    p |Delta_+ b|<=C sum_i |Delta_+ p_i|.                         (S15)

The paired identity is

    p S=delta_u^2 p_1-b delta_u^2 p
             -Delta_+p Delta_+b-Delta_-p Delta_-b.                (S16)

Thus, for `|u|<=1`,

    p [j_*]_+ <= C sum_i |delta_u^2 p_i|
                        +C |u| sum_i(|Delta_+p_i|+|Delta_-p_i|). (S17)

Here we used `[j_*]_+<=C v_b |S|<=C|S|` and `|Delta_+/- b|<=C|u|`; no derivative of the attached coefficient occurs. For arbitrary `u`, S15 also gives

    p [j_*]_+<=C sum_i(|Delta_+p_i|+|Delta_-p_i|),
    p [j_*]_+<=C p.                                             (S18)

These are pointwise inequalities for the SAME posterior and full original conditional rows in S3.

## 4. Split the output velocity, retaining both kinds of tail

Set `e=h^(1+1/sigma)` and

    R=delta/(2e).                                                (S19)

Reduce `h_*` so that `R>=100`, `h R_0<=delta/100`, and the preceding tail estimates apply with fixed margins. Split physical output velocities at

    |v_out|=delta/(16h).

### 4.1. Small output velocities

For every output position, S2 implies that at least one colour has ALL its source positions at distance at least `delta/2` from that output. At the present velocity cutoff, every source of either colour has scaled velocity displacement of absolute size at most `R/4`, after reducing `h_*` as above. Therefore the smaller observed colour density is bounded by a sum of the two colour-specific outside-cone contributions. S8 gives

    int_small_velocity p v_b <= C(m_0+m_1) R^(-2sigma).          (S20)

Using S14 and integrating every scaled mark, including arbitrarily large marks, bounds this region's positive current by the right side of S20. This is the two-large-jump contribution. It is NOT replaced by the larger ordinary spatial-tail mass `R^(-sigma)`.

### 4.2. Large output velocities

All source velocities are small relative to the output cutoff. S7, after translating by any source and integrating the prior, gives for `j=1,2`

    int_large_velocity |partial_v^j p_i|<=C m_i R^(-sigma-1),
    int_large_velocity p_i<=C m_i R^(-sigma),                    (S21)

also on a fixed enlargement of this region. For `|u|<=1`, Taylor's integral formula, S17, and S21 yield integrated current at most `C(m_0+m_1)|u|^2 R^(-sigma-1)`. For `1<|u|<=cR` choose `c>0` sufficiently small relative to the cutoff; the segment of vertical translations remains in the enlarged large-velocity region. S18 and the first derivative in S21 then give `C(m_0+m_1)|u| R^(-sigma-1)`. For `|u|>cR`, use the mass bound in S21 and the last inequality in S18. Full mark integration gives

    int_large_velocity p int [j_*]_+ nu(du)
      <=C(m_0+m_1) R^(-sigma-kappa) L_sigma(R),
    kappa=min(sigma,1),
    L_sigma(R)=1 if sigma!=1,  1+log R if sigma=1.                (S22)

The middle-mark integral is exactly where the logarithm at `sigma=1` appears. The derivative gain in S7 is used before integration; a generic global score bound would lose it.

## 5. Normalize and restore physical scaling

Combining S20 and S22 and restoring the full stable factor `h^(-1)` gives

    Q_*(h)<=C(m_0+m_1) h^(-1)
       [R^(-2sigma)+R^(-sigma-kappa)L_sigma(R)].                 (S23)

Since `R_*/R=2(1+R_0)/delta`, S13 gives a lower bound for `D` by a fixed multiple of `min(m_0,m_1) R^(-sigma)`. Thus

    Q_*(h)/D(h)<=C h^(-1)[R^(-sigma)+R^(-kappa)L_sigma(R)].        (S24)

Substitution of S19 proves S4. On `h_*<=h<=H`, the general CBR estimate `Q_*/D<=C/h` suffices and has finite integral. This proves the asserted normalized budget.

## 6. What the result does and does not connect

SCC36 removes the global `1/h` positive-current estimate for one compact scalar prior with a fixed spatial colour gap. It permits the original coefficient to oscillate arbitrarily on that prior and retains half of the favourable posterior square if needed. The proof uses the actual full stable copy: its common far cone supplies the denominator, its remote derivative activity pays large observed velocities, and its two-large-jump region pays small observed velocities.

PGS36 can produce spatially separated receiver-mean sublevels at a fixed time, but those sublevels vary with physical time. Applying S4 at each such time does not give a current equation for the selected populations. Source selection, true births/exits, and any live height weight must still be included in that equation. Similarly, native own-height phase separation is not S2: opposite velocities can be separated while their positions coincide. No replacement of phase separation by spatial separation is made.

The rare separated clusters in FNC36 have gaps tending to zero, so they do not contradict S4. This theorem supplies no uniform integrable bound for that family. The target is for every dimension; the scalar one-jump phase density S5 is an essential input here and has no claimed counterpart in higher dimensions.

## Exact supporting versions

- TVA36 `current_scalar_copy_tail_vertical_activity.md`, blob `5c4dc1e16ef7637de015b1e1b27b95c7dd547bc1`; independent audit `d11deed3889cb4203e57a81c759ffe5cfe0ca617`.
- SFC `standard_unrevealed_future_copy_balance_20261027a.md`, blob `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`.
- CBR `../../2026-10-29-window/binary_curvature_budget_and_fresh_receiver.md`, blob `5dd3b3572b229db29b7b87e036d95964a0d24507`; audit `dfe0000fe98885c0797abdfbc2c80e3301c647e2`.
- HCA36 `current_exponential_hellinger_cross_absorption.md`, blob `884b35e112e123bba6aae47ea8edf5cbb479d22c`; audit `8737ab4152727601312a69dc9cdba5eaeb7fa4f1`.
- Primary additive-kernel small-jump and relative-score input: Hou--Zhang, arXiv `2410.18614v2`, <https://arxiv.org/html/2410.18614v2>, Lemma 2.2 and Theorem 1.1, checked in TVA36. This paper's additive mark-only setting is used solely for the observation copy.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
