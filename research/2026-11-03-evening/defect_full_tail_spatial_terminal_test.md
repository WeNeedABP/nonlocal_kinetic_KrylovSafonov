# A spatial terminal test from the original full-tail receiving energy

Date: 2026-11-03. Author: `/root/defect`.
Status: complete auxiliary estimate; independent audit requested.
Abbreviation: FST. This uses the original full stable lower tail and does
not transfer the estimate to a suppressed or modified law.

## FST1. A common receiver average at one time

Let `(I,X,V)` have any probability law, with I in {0,1}. At its actual
source/history suppose

\[
 k(\omega,w)|w|^{-d-\sigma}\ge
                   \lambda |w|^{-d-\sigma}.
\]

Let `0<=c(x,v)<=1` be one common measurable field, and set

\[
 \epsilon=E|c(X,V)-I|^2,\qquad
 \mathcal E=E\int|c(X,V+w)-c(X,V)|^2k(\omega,w)\nu(dw).
\]

For R>=1 define the SOURCE-INDEPENDENT velocity average

\[
          F_R(x)={1\over |B_R|}\int_{B_R}c(x,y)\,dy.
                                                        \tag{FST1}
\]

For |v|<=R and y in B_R, |y-v|<=2R. Consequently

\[
 {1_{B_R}(y)\over|B_R|}
       \le C_{d,\sigma,\lambda}R^\sigma
                k(\omega,y-v)|y-v|^{-d-\sigma}.
                                                        \tag{FST2}
\]

The possible y=v point is immaterial. Jensen's inequality and
`|a+b|^2<=2|a|^2+2|b|^2` now give

\[
 \boxed{\quad
 E|F_R(X)-I|^2
   \le 2\epsilon+C R^\sigma\mathcal E+P(|V|>R).
 \quad}                                                 \tag{FST3}
\]

There is no source-row identification at a receiving point. FST2 uses
only the actual pre-jump row and the same receiving values already
present in its original energy. On |V|>R the squared error is at most
one. The Bayes risk `E Var(I|X)` is no larger than the left side of FST3.

If `E|V|^beta<=M_beta` for beta>0, this gives

\[
 E\operatorname{Var}(I\mid X)
       \le 2\epsilon+C R^\sigma\mathcal E+M_\beta R^{-\beta}.
                                                        \tag{FST4}
\]

In particular, when epsilon and mathcal E are O(alpha) and M_beta is
structural, the choice `R=alpha^(-1/(beta+sigma))` gives the power
`alpha^(beta/(beta+sigma))`.

## FST2. Turn squared fidelity into absolute terminal fidelity

Choose once a Lipschitz function `psi:[0,1]->[0,1]` that is zero on
`[0,1/4]` and one on `[3/4,1]`. For example take the linear interpolation
between these plateaus. It has Lipschitz constant two and satisfies

\[
        |\psi(z)-i|\le16|z-i|^2
            \qquad(0\le z\le1,\ i\in\{0,1\}).           \tag{FST5}
\]

Set `G_R=psi(F_R)`. Then

\[
 E|G_R(X)-I|
       \le32\epsilon+C R^\sigma\mathcal E
                                      +16P(|V|>R).       \tag{FST6}
\]

The clipping is useful here: taking a square root of FST3 would lose
half the exponent. G_R is a terminal test and is not asserted to retain
the actual color's semimartingale source or original energy.

Suppose the common color has the MRP spatial modulus

\[
 |c(t,x,v)-c(t,x',v)|\le |x-x'|^{\alpha/(1+\sigma)}.
\]

Averaging over y preserves it, independently of R. Hence

\[
 |G_R(t,x)-G_R(t,x')|
     \le2|x-x'|^{\alpha/(1+\sigma)}.             \tag{FST7}
\]

As a full phase function independent of v, G_R has kinetic alpha
seminorm at most two. No observation scale enters this bound.

## FST3. One deterministic buffered terminal time for the actual MRP law

Use the same conservative original law as MRP, on a fixed horizon
containing a deterministic buffered interval J=[t_0,t_1], t_0>0.
Let its clipped color c satisfy

\[
 \sup_t E|c(t,Z_t)-I|\le C\alpha,\quad
 E\int_J\Gamma_kc(t,Z_t)dt\le C\alpha,\quad
 \sup_t E|V_t|^\beta\le C_\beta,
                                                        \tag{FST8}
\]

where the original MRP permits a fixed `0<beta<min(1,sigma)`.
The full stable lower bound and global bounded color are retained.
Choose

\[
 R_\alpha=\alpha^{-1/(\beta+\sigma)},\qquad
 \theta={\beta\over\beta+\sigma}>0.
                                                        \tag{FST9}
\]

Integrating FST3/FST6 in the ACTUAL physical time gives

\[
 \int_J E|G_{R_\alpha}(t,X_t)-I|dt
       \le C_J\alpha^\theta.                  \tag{FST10}
\]

Therefore there is one deterministic tau in J such that the common
spatial terminal test

\[
                  F(x)=G_{R_\alpha}(\tau,x)
\]

satisfies

\[
 0\le F\le1,\qquad [F]_{C^{\alpha/(1+\sigma)}}\le2,
 \qquad E|F(X_\tau)-I|\le C_J\alpha^\theta.
                                                        \tag{FST11}
\]

This is one deterministic terminal time for both colors because E is
the actual balanced mixture. Its two branch errors are each at most
twice the mixture error. The interval length and buffers are fixed, so
rescaling the terminal horizon changes only structural constants.

The exact original source budget, jump energy, compact initial phases,
and immutable label remain those of MRP. No new actual process is
constructed, and no energy is asserted under a reference law.

## FST4. What this pays in the additive-reference route

BOR/ERC admit any bounded common terminal test with the stated global
alpha modulus; they do not require that the test itself solve the
original equation. Consequently FST11 supplies their spatial-only
terminal interface directly from the original full-tail energy.

For an additive row a its backward continuation has the exact form

\[
 u(t,x,v)=E F\left(x+(\tau-t)v+
                   \int_t^\tau(\tau-r)\,dL_r^a\right).
                                                        \tag{FST12}
\]

The original focal projection `Y_t=X_t+(tau-t)V_t` has this same
kinematic lever arm but retains its own actual source/history-dependent
row. The original projection is not thereby a common Markov process.

The direct immutable-label entropy ledger LER can use FST11. Choosing
`delta=alpha^theta` gives terminal log loss

\[
 T_\delta\le C_J\alpha^\theta\log(e/\alpha).
                                                        \tag{FST13}
\]

Thus a spatial-only entropy-selected reference has a paid polynomial
terminal error, with no copy-age/alpha threshold or conservative-death
conversion. This is a different terminal construction from CPT/PLT;
their actual copied posteriors and selected heat/covariance information
may contain further useful data not furnished by this average.

FST supplies no spatial smoothing of F itself, no spatial copied-label
trace, and no bound on the signed additive generator defect. It cannot
be applied unchanged after suppressing the tail |w|>R_0, because FST2
uses receivers throughout a ball of radius growing with alpha.

Sources: MRP `sharp_profile_relaxed_martingale_realization_20261027a.md`,
frozen `24bf43568433987c8b6f000bae1ca60d227d8b25`, clauses 1.1, 1.5
and its actual moment bounds; local receiving argument LRV,
`defect_local_receiving_velocity_posterior_trace.md`, frozen
`6ee2e0170d00320ef99a06aff6275c1652e5b674`; BOR/ERC and LER as cited
in the evening source index. The common receiver average, polynomial
moment interpolation, plateau conversion, and deterministic spatial
terminal selection are proved above.
