# A constant lower-reference exponential source paid by true contact height

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.
Status: analytic source lemma and constant-reference passage; independent
audit requested. The lower-reference idea was suggested by
`/root/adjoint_duality`; the paired full-reserve inequality below was
derived here. A separate bounded Doob-transform argument may use this
lemma. No unrestricted theorem or new communication bound is claimed.

## 1. Exact contact and source premises

Use the constant full-phase metric and moving forecast chart of
`mollification_static_metric_one_sided_retention.md`, v2
`a58053936244ec28ab656f8e226518220c6d3d8b`. At a fixed classical stage,
let g>=0 be the complete original receiving field and let

    U(t,Y,V)=inf_(A,v)[g(t,A-cv,v)+xi^T H xi],
    xi=(Y-A,V-v),     c=T-t,     H>0 fixed.

The infimum may also be over two labels. A contact selection is specified
whenever a formula below depends on it. Every strict low contact in the
cap is inside the buffered original source region, as supplied by the
global bounded-height guard. Its full original inequality is

    (T+L_k)g<=S,        lambda<=k(w)=k(-w)<=Lambda,
    T=partial_t+v.grad_x,
    L_k g=(1/2)int delta_w^2 g k(w)nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,       0<sigma<2.           (E1)

All original tails are kept. The exact envelope material identity is
`partial_t U=Tg(contact)`; there is no metric derivative. Let

    W=min(U,M),        h=exp(-kappa W),
    kappa>0,           ell=lambda/2,
    K(t)=||J_c^T H J_c||,     J_cw=(cw,w).             (E2)

The cap M is strictly below the height guard, so its active contacts
have a uniform source buffer. Thus e^(-kappa M)<=h<=1. No future-source
floor is inserted and h=1 at an exact zero birth.

At a strict nonplateau sender, with original contact (x*,v*) and
penalty P_pre, define

    d(w)=g(x*,v*+w)+g(x*,v*-w)-2g(x*,v*),
    a(w)=W(z+J_cw)+W(z-J_cw)-2W(z),
    G_w=g(x*,v*+w)+P_pre-W(z+J_cw)>=0,
    G(w)=G_w+G_-w=d(w)-a(w)>=0.                     (E3)

The cap is part of G_w, not a discarded receiver. The original-contact
support estimate, proved in L10 of the complete note
`mollification_lower_tail_and_constant_row_sources.md`, blob
`7c7daba997c1f990183ee446e49e7ab7639f378b`, is

    d(w)_-<=2 min(K(t)|w|^2,g(x*,v*)).              (E4)

It follows by comparing the contact with v*+w and v*-w at the same
original x*, then using g>=0. This is not a lower-curvature estimate
for W itself.

## 2. The full paired inequality

Fix a mark pair and set

    m=kappa d(w)/2,       n=kappa G(w)/2>=0.

From E1, `h_t/h=-kappa Tg>=kappa L_k g-kappa S`.
The two exponential receiver ratios and arithmetic-geometric mean give

    [h(z+J_cw)+h(z-J_cw)]/[2h(z)]
                    >=exp(-kappa a(w)/2)=exp(n-m).

Consequently the paired contribution to
`h_t/h+L_(ell,Jc)h/h+kappa S` is bounded below by

    k m+ell[exp(n-m)-1].                            (E5)

Here E5 is integrated against the FULL nu(dw); the generator factor
one half has already been used to define m and n. Since k>=lambda=2ell,
the following scalar estimate holds for every m in R and n>=0:

    k m+ell[exp(n-m)-1]
      >=ell(n+|m|)-min(Lambda m_-,C_*),             (E6)

where

    C_*=(Lambda+ell)log((Lambda+ell)/ell)-Lambda>0.

Proof when m>=0: `exp(n-m)-1>=n-m`, so the left side is at least
`ell n+(k-ell)m>=ell(n+m)`.
When m=-b<0, use `exp(n+b)-1>=exp(b)-1+n`. After subtracting
`ell(n+b)`, the remainder is at least

    ell(exp(b)-1)-(k+ell)b.

Its tangent lower bound is -k b>=-Lambda b. Its global minimum on
b>=0 is
`-[(k+ell)log((k+ell)/ell)-k]`, which is no smaller than -C_*.
These two lower bounds prove E6.

After full mark integration, E6 proves

    (partial_t+L_(ell,Jc))h/h
      >=-kappa S
         +(kappa lambda/4)int(|d|+G)nu
         -int min(Lambda kappa d_-/2,C_*)nu.        (E7)

Since |a|<=|d|+G, one may retain instead the slightly smaller reserve

    R_exp=(kappa lambda/8)int(|a|+|d|+G)nu.         (E8)

In particular the original receiving gap has a strictly positive
coefficient. It is not replaced by an output-only surrogate.

## 3. The error vanishes with the true contact height at all orders

Write r=sigma/2 in (0,1), and s=g(t,x*,v*). By E4, the full error in E7
is bounded by

    int min(Lambda kappa K|w|^2,Lambda kappa s,C_*)nu(dw)
       <=C_(d,sigma,lambda,Lambda)
           (kappa K)^r min(kappa s,1)^(1-r).        (E9)

For clarity, for any A,B>0 the exact radial formula is

    int min(A|w|^2,B)nu(dw)
      =|S^(d-1)|[1/(2-sigma)+1/sigma] A^r B^(1-r).

Use A=Lambda kappa K and B=min(Lambda kappa s,C_*).
The zero-height case is immediate: s=0 implies d>=0 everywhere and
the error is exactly zero. Thus the comparison has no hidden singular
division at the birth.

Combining E7--E9 gives the contact-sensitive source lemma

    (partial_t+L_(ell,Jc))h
      >=h[-kappa S+R_exp
           -C(kappa K)^r min(kappa g(contact),1)^(1-r)].       (E10)

At a plateau sender W=M, h is at its global minimum. Then h_t=0
almost everywhere on the plateau and L_ell h>=0. Set the original
contact reserve and the error in E10 to zero there; the inequality
remains valid. A favorable output-curvature reserve could also be
retained, but is unnecessary for E10.

The upper-reference exponential estimate has a generic error of order
`(kappa K)^r` even at a zero contact. E10 retains the smaller factor
`min(kappa g(contact),1)^(1-r)`. This distinction can matter when
one wants to charge an observed contact cohort rather than its worst
possible center height. The bound `g(contact)<=U` is available, but
using it immediately loses that distinction.

## 4. The constant-reference weak passage is legitimate

At each fixed guarded classical stage, W is bounded, globally phase
Lipschitz and phase semiconcave, and locally time Lipschitz on the
buffered active source region. The cap and strict guard buffer give
the same regularity needed globally for h. The convex decreasing map
`u -> exp(-kappa u)` makes h semiconvex: if D^2W<=2H in distribution,
then its distributional lower Hessian is bounded below by a finite
constant depending on kappa,M,H. Its full stable generator is locally
L1, by the same BV-gradient second-difference estimate used for W.

The a.e. analytic inequality E10 therefore holds distributionally.
Convolve the ENTIRE inequality in the forecast phase coordinates.
The constant angular row ell commutes with this convolution, as does
the deterministic time-dependent direction J_c. No row is reselected
after mollification and no Pucci Jensen error is introduced. The
bounded potential term on the right converges in local L1; the
nonnegative term h R_exp is retained.

The reference process is the explicit additive ell-stable kinetic law:
`dV=dL^ell`, `dY=c(t)dL^ell`, `X=Y-cV`. At every positive age it has an
absolutely continuous phase density. First apply the smooth Dynkin
formula on a positive-age strip and on a finite spatial stop. Then
use the local L1 convergence under this density and nonnegative Fatou
for h R_exp. Equivalently one may retain nonnegative smooth lower
approximations to that reserve and pass monotonically. Boundedness of
h and the potential permits the initial-age limit and honest terminal
or exit evaluation. The stopping evaluation is the literal overshoot.

This is a constant-reference statement. It does not assert that a
different rough angular or sign-selected law inherits E10 without
its own source passage. It also does not suppress the change-of-law
cost of a later Doob transform.

## 5. Scope of the possible entropy use

A bounded submartingale/Doob construction may combine E10 with the
explicit constant lower reference and charge its likelihood exactly.
Such a construction is a separate step. E10 supplies the ORIGINAL
contact-height potential and the complete receiving reserve for it.

If one discards the contact factor in E9, one recovers the generic
cost `C T (kappa K_*)^(sigma/2)`. If instead one uses
`min(kappa g,1)^(1-r)<= (kappa U)^(1-r)`, the corresponding height
scale is the already familiar sublinear Bihari scale. Neither bound
alone settles the source-versus-communication comparison.

The original native parameter order remains fixed physical time and
fixed geometry first, original classical limit at each fixed alpha,
then any required outer alpha limit. Every quantity in E10 is on the
same contact/source history. The exact target remains open.
