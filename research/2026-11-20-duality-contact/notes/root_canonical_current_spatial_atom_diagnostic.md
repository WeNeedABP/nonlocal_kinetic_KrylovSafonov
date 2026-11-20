# CSD35 — A canonical positive current can have a spatial atom

20 November 2026. Author: `/root`. **Exact auxiliary diagnostic; independent
review requested.** This is not a kernel or solution counterexample to the
target. It identifies a concrete limitation of the new canonical
normal-image matrix current, even after removing its normal cutoff drift.

Input motivating this check: NMC35,
`original_canonical_normal_positive_matrix_current.md`, exact blob
`a184897d6fc9dd7f61f0823978ad869e63374a71`. The construction below is explicit
and can be checked without invoking NMC's limiting argument.

## 1. Smooth convex potentials and exact positive currents

Take one spatial and one velocity coordinate. Fix c>0, and, for epsilon>0,
put

    gamma_e(x)=c x^2/2+sqrt(x^2+epsilon^2),
    Gamma_e(x,v)=gamma_e(x)+v^2/2,
    a_e(x)=gamma_e''(x)
          =c+epsilon^2/(x^2+epsilon^2)^(3/2)>0.

The Legendre dual is `Phi_e(p_x,p_v)=gamma_e^*(p_x)+p_v^2/2`.
Its genuine gradient map is

    Z_e=( (gamma_e')^(-1)(p_x), p_v ).

There is no ambiguity in these smooth contacts. The image of ordinary
normal Lebesgue measure under this map is

    nu_e=a_e(x) dx dv.                                    (C1)

The exact dual kinetic derivative is

    S_e=(partial_t-p_x partial_(p_v))Phi_e=-p_x p_v.

Fix a physical compact `|x|<L, |v|<V`. Since
`|gamma_e'(x)|<=cL+1`, choose `C>V(cL+1)+1`. On its complete normal
preimage, `R_e=C-S_e=C+p_x p_v` is uniformly positive. Pushing
`R_e D_p^2 Phi_e dp` gives the diagonal matrix measure

    (M_e)_xx=[C+gamma_e'(x)v] dx dv,
    (M_e)_vv=[C+gamma_e'(x)v] a_e(x) dx dv,
    (M_e)_xv=0.                                          (C2)

These formulas define a positive matrix locally on the stated compact.
All following equations are tested strictly inside it. No positivity or
finite total mass on the entire unbounded phase space is asserted.

Direct differentiation gives the EXACT stationary kinetic identity

    v partial_x nu_e
           =partial_xx (M_e)_xx+partial_vv (M_e)_vv.       (C3)

Indeed both sides are `v a_e'(x) dx dv`: the first term on the right
differentiates `gamma_e'` twice, and the second differentiates an affine
function of v twice. Thus there is no boundary drift or missing source.

The matrix is even absolutely continuous with respect to nu_e:

    M_e=A_e nu_e,
    A_e=diag( [C+gamma_e' v]/a_e, C+gamma_e' v ).           (C4)

On the declared compact its velocity entry is bounded below by one and
above by a fixed constant. The whole matrix has a uniform upper bound,
because `a_e>=c`. These bounds are independent of epsilon. The spatial
entry is nonnegative but has no positive uniform lower bound. In
particular, positivity, domination by the occupation, a bounded matrix,
and a velocity diffusion floor ALL hold in this example.

## 2. The spatial marginal nevertheless concentrates

As epsilon decreases to zero,

    a_e(x) dx converges weakly to c dx+2 delta_0,
    nu_e converges to (c dx+2 delta_0) dv.                 (C5)

This follows either by differentiating the convergent convex derivatives
`gamma_e'(x)->cx+sign(x)` distributionally, or by integrating the explicit
positive second-derivative density. The mass of its nonconstant part on
`[-epsilon,epsilon]` is exactly sqrt(2). Thus the spatial marginals are
not uniformly integrable, despite bounded mass on every fixed compact.
Their Lq norms diverge for every q>1: on `|x|<=epsilon`,
`a_e>=2^(-3/2)/epsilon`, giving an integral lower bound
`C_q epsilon^(1-q)`.

The limiting matrix is explicit. Set
`R(x,v)=C+(cx+sign(x))v` for x nonzero. Then

    M_xx=R(x,v) dx dv,
    M_vv=c R(x,v) dx dv+2C delta_0(dx) dv,
    M_xv=0.                                               (C6)

Its spatial second derivative has the term `2v delta_0'`, exactly matching
`v partial_x nu`; its velocity second derivative is zero. The singular
spatial occupation is therefore consistent with the full positive current,
not an artifact of forgetting a normal-boundary term.

## 3. Precise implication for the research route

The original target permits diffusion only through velocity jumps. The
additional spatial diffusion in C2/C4 is outside that class. This example
does NOT refute the target, the local kinetic Aleksandrov theorem, or any
result for an operator with no spatial diffusion.

It does refute a proposed generic inference of spatial nonconcentration
from the canonical matrix-current conclusion alone, even if one separately
establishes `M<<nu`, a locally bounded matrix, and a velocity ellipticity
floor. Extra rough spatial matrix flux can support a concentrated spatial
marginal. Consequently the NMC route must retain and use the special
original-source/receiver constraints, or prove control that removes the
additional spatial flux. Merely applying a local kinetic density theorem
to the enlarged positive-current class would be invalid.

There is also a transparent null-current check: the part obtained by
replacing R_e with the constant C is the pushforward of `C D^2 Phi_e dp`,
equal to `C cofactor(D^2 Gamma_e) dx dv`. Its double divergence is zero.
The additional positive cofactor matrix is not newly available original
diffusion. This calculation is consistent with, and makes explicit, the
cofactor warning in the local normal-image refinement of NMC.
