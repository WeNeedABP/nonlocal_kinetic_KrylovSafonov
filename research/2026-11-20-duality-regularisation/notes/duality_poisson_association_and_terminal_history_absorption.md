# Poisson association and a vanishing age weight absorb the whole terminal residual history

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **CWT34**.
Status: exact relative clock estimate, weighted finite rectangle, and
native diagonal payment of the terminal region q<=vartheta_alpha c0.
The complementary actual matrix history remains open.

Exact inputs: GHP34 v2 **a08e39ddbd247fde6bc0539712301b39d13721bf**;
RGT34 **5ef555784a4c9e931ff6b33cbfbfe58f4a7588c7**;
CTA34 **c227ee4f95191ee9ab0514d42d3965c90ec975fb**;
SDH34 **d2c569d5d0622621d0c4516cbcb1de83b7d81be5**, read completely.
The experiment is FCH's BOTH-clocks-revealed law with only the residual
clock in the observer. All height caps, current physical fields,
original receivers and original source parents are unchanged.

## 1. A relative inverse-clock estimate for the physical base risk

Fix the actual physical past at time t. Its conditional incoming
finite measure and its current height fields do not depend on the
STRICTLY future residual clock. Let

    Gamma_r=int_(0,r](-uI,I)^T(-uI,I)dS_(t+u),
    C_r=b Gamma_r,
    E(Gamma_r)=J_(C_r)(u),
    c0(Gamma_r)=S0-S1^2/S2>0,
    a=sigma/2 in (0,1).

Adding a future clock atom adds a positive semidefinite matrix to
Gamma_r. Gaussian data processing therefore makes E(Gamma_r)
increasing in every added atom. The Schur complement c0 is also
increasing: `c0=(e_v^T Gamma_r^(-1)e_v)^(-1)` in the scalar 2-by-2
block, and inverse-matrix order proves the assertion. Thus c0^(-a)
is decreasing in every added atom.

Independent Poisson counts are associated. In the present opposite-
monotonicity situation this gives

    E_future[c0^(-a) E(Gamma_r)]
       <=E_future[c0^(-a)] E_future[E(Gamma_r)]
       <=C_a r^(-1) E_future[E(Gamma_r)].           (CWT1)

Here the intensity of the residual clock, 1-c, is included in C_a.
The inequality is relative to the SAME physical risk, not to an
unweighted mass bound.

A self-contained approximation proof of the association step is as
follows. For one random variable X and an independent copy X',
`(F(X)-F(X'))(G(X)-G(X'))<=0` if F increases and G decreases.
Taking expectations proves nonpositive covariance. Induct on the
number of independent coordinates using conditional covariance;
conditional expectations preserve the same monotonicities. Apply
this to independent Poisson counts on finitely many time/mark cells,
with each cell represented by one deterministic positive rank-one
matrix. Truncate the mark range and refine the cells. The resulting
Gramians converge to Gamma_r. Add a small deterministic positive
matrix first so the inverse function is bounded and continuous.
Gaussian convolution is L1-continuous in positive covariance, hence
so is its Hellinger overlap. Pass the finite approximations, then
remove the floor using the inverse moment below. This proves CWT1
without an association assertion for arbitrary source functionals.

The inverse moment is elementary. Use two separated time intervals
of lengths comparable to r, for example [r/8,r/4] and [3r/4,r].
For their clock masses U,V, the restricted Gramian has
`c0>=c min(U,V)`; adding the rest only increases c0. Stable scaling
and the finite negative moment give
`E[U^(-a)+V^(-a)]<=C/r`. This proves the second inequality in CWT1.
Equivalently c0 has scale r^(1/a).

The same argument works for any bounded increasing physical overlap
and decreasing scalar function of c0, such as log(1+Q/c0). It does
NOT factor the finite Gaussian action A_G, an entrance Bregman, or an
arbitrary posterior source, since those need not be increasing in
the future Gramian.

## 2. The full terminal history has a small base coefficient

Choose b'=2b in GHP and take b small enough that its Gaussian mirror
is monotone for all 0<p<=1. Keep the comparison constants, branch-rate
ratio, and matrix-history coefficient in a fixed structural constant
C_*. They are UNIFORM for p in (0,1], because the only power loss in
GHP is c_H^(-p)<=c_H^(-1).

For the Gaussian reference at the SAME base observer C_r, monotonicity
of its filled profile and the exact finite action imply

    E_G(Q,s)<=E_G(Q,1)
          <=(p+1)E_base+A_G(Q),                    (CWT2)

where `A_G=B_G+C_G>=0` is FCH's complete finite physical action.
The second inequality follows directly from
`A_G=E_post-(p+1)E_base+p W_G`, with W_G>=0.

Restrict the residual history only as a NONNEGATIVE integral to

    q=Q(1-s)<=vartheta c0,      0<vartheta<=1.       (CWT3)

This restriction introduces no new graph face or derivative: the
underlying entropy and physical law are unchanged. GHP's exact change
`eta_G=(c_+/c_-)eta, q_G=q` preserves CWT3. At fixed reference Q,

    int_0^1 Q kappa_ref(q)1_(q<=vartheta c0)ds
      =d/(2b')log[1+(b'/b)min(Q,vartheta c0)/c0].    (CWT4)

Its maximum is at most C vartheta. Its integral against nu_a(dQ)
is at most C vartheta^(1-a)c0^(-a), since Tonelli gives

    int nu_a(dQ) int_0^(min(Q,vartheta c0))
                       d dq/[2(b'q+bc0)]
      =(d c_a/(2ab))c0^(-a)
                    int_0^vartheta z^(-a)/(1+(b'/b)z)dz. (CWT5)

All fixed b factors remain in C_*. Combining CWT2--5 with the genuine
GHP density/Palm comparison yields the pointwise conditional estimate

    H_res,term <=C_*[vartheta^(1-a)c0^(-a)E_base
                        +vartheta int A_G(Q)nu_a(dQ)]. (CWT6)

The original actual residual matrix-history coefficient may be included
in C_*. No source is rescaled or factored from c0. The A_G coefficient
is bounded uniformly before future-clock averaging.

Averaging CWT6 and applying CWT1 ONLY to its base-risk term gives, with
any common nonnegative physical-time/age weight,

    H_res,term <=C_* vartheta^(1-a)
                         int weight Ebar(t,r)dt dr/r
                    +C_* vartheta A_G^weight.       (CWT7)

Here Ebar is the actual physical base overlap averaged over its future
residual clock. This pays the ENTIRE terminal history, including the
entrance part, rather than only the positive Gaussian profile.

## 3. The exact age-weighted rectangle and all its faces

Let `w_delta(r)=(R/r)^delta`, 0<delta<1, and keep
`psi(t)=exp(-gamma t)`. On the completed original graph,
`D=partial_eta-b0 partial_r`, where dt=b0 d eta. Put

    A_w(t)=int_epsilon^R w_delta(r) Ebar(t,r)dr,
    Coarse=int_0^T psi(t)Ebar(t,R)dt,
    Fine_w=w_delta(epsilon)int_0^T psi(t)Ebar(t,epsilon)dt.

The exact integration identity is

    int psi w_delta D E
      =psi(T)A_w(T)-A_w(0)+gamma int psi A_w dt
         -Coarse+Fine_w+int psi w_delta'(r)Ebar dt dr. (CWT8)

Thus the decreasing age weight places the FAVORABLE bulk

    -int psi w_delta' Ebar
         =delta int psi w_delta(r)Ebar(t,r)dt dr/r   (CWT9)

on the same side as the coarse face and the positive sources. The
physical loss p tau A_j contributes only `(p tau A_j)int psi A_w`.
Current-target covariance monotonicity gives

    A_w(t)<=R/(1-delta) Ebar(t,R).                   (CWT10)

After CTA's exact incoming-heat absorption, the weighted rectangle is
therefore

    [1-(gamma+p tau A_j)R/(1-delta)]Coarse+A_w(0)
      +delta int psi w_delta Ebar dt dr/r
      +positive residual Fisher/source/entrance/physical reserves
      +(1-zeta)c A_G^weight
     <=Fine_w+psi(T)A_w(T)
                  +actual weighted matrix history+Exit_w.   (CWT11)

CTA's allocation zeta remains valid, since its inequality holds before
integration against every common nonnegative age/time weight. It is
not spent a second time. With gamma=1/(4R), delta small and the SDH
source factor tending to zero, the coarse coefficient is bounded away
from zero. The terminal bound is at most
`C_M R exp(-gamma T)/(1-delta)`; in the native common carrier its
feature-mass bound stays structural. The initial age face is favorable.
True source-box and honest clock exits retain their full receiving
marks and cost their finite-cap secant times `R/(1-delta)`. They vanish
in the prescribed classical-index limit at fixed alpha and positive
fine lag, just as before. No factor w(epsilon) is charged to a
physical-time removal integrated over ages.

## 4. A vanishing delta preserves the exponentially fine native face

Use SDH's diagonal

    L=log(1/alpha), p_alpha=L^(-beta), 1/2<beta<1,
    M_alpha=alpha^(-K), K>1,
    epsilon_fine,alpha=exp(-L_f/alpha),

with fixed tau>0 and the SDH choice of L_f. Its actual fine entropy is
bounded by a structural multiple of

    exp[-(p_alpha/2)(L+O(1))]

plus terms exponentially small in 1/alpha. Choose a fixed c_delta>0
with `c_delta L_f<1/4`, and put

    delta_alpha=c_delta alpha p_alpha L.             (CWT12)

Then delta_alpha tends to zero, while

    w_(delta_alpha)(epsilon_fine,alpha)
       <=exp[(c_delta L_f+o(1))p_alpha L].            (CWT13)

The weighted fine face still tends to zero, at least as fast as
`exp[-p_alpha L/4]`. The much smaller Gaussian-noise tail terms also
remain negligible. The coarse weight equals one, the factor
1/(1-delta_alpha) tends to one, and all positive source allocations
remain on their original carriers.

Finally choose the remaining-variance cutoff, BEFORE applying the
finite capped inequality, as

    vartheta_alpha=min(vartheta_0,
                     [delta_alpha/(4C_*)]^(1/(1-a))), (CWT14)

where C_* includes the association and actual matrix coefficient
constants in CWT7, and vartheta_0 is a fixed sufficiently small
structural number. Then CWT7 spends at most one quarter of the
favorable bulk CWT9. Since vartheta_alpha tends to zero, its action
coefficient C_*vartheta_alpha spends at most a prescribed small fixed
fraction, for example c/8, of the UNUSED Gaussian action for all
sufficiently small alpha. This allocation is in addition to, and
disjoint from, CTA's incoming-heat allocation.

Thus the WHOLE actual matrix-history contribution on
`q<=vartheta_alpha c0` is absorbed in the valid native weighted
rectangle. The choices depend only on the declared diagonal and
structural constants; no dependence on a future endpoint is introduced.

## 5. What remains

The surviving adverse history is restricted to

    q>vartheta_alpha c0.

This is not asserted small merely because its complement is now paid.
The threshold vartheta_alpha decreases with alpha, so the remaining
region grows along the diagonal. Its clock-shape multiplicity and
actual signed coefficient covariance must still be controlled using
the remaining Fisher, native source, intrinsic potentials, finite
Gaussian action or a new kinetic comparison.

CWT14 is therefore a real terminal-region absorption, not the full
strict gate. It removes an otherwise unbounded endpoint logarithm on
a quantitatively specified part of the SAME native experiment while
preserving every fine/coarse/initial/terminal face.
