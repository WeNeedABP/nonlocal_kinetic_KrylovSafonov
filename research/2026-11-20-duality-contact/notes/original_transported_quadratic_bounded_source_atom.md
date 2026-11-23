# TQA35 — Transported-quadratic atom with no original velocity curvature

20 November 2026. Author: `/root/original_law`. **Exact auxiliary
diagnostic.** This elementary version keeps the native transported
quadratic and exhibits the bounded-source issue directly. RZA35,
`original_raw_zero_source_canonical_atom_construction.md`, subsequently
removes the original source exactly using a bounded velocity background.
Neither construction is a target counterexample.

In one spatial and one velocity dimension set, for fixed c>0,

    F_e(x)=sqrt(x^2+epsilon^2)-epsilon,
    q(t,x,v)=c(x-tv)^2/2+v^2/2,
    Gamma_e=q+F_e.

Here `F_e>=0`, `|F_e'|<=1`, `F_e''>=0`, and `Yq=0`. For every admissible
original even row, the full original velocity operator on F is zero.
Thus the original classical equation is

    (Y-L_k)F_e=v F_e'(x).

Its source is bounded by one on `|v|<=1`; all original velocity second
differences vanish exactly. On the target spatial ball the solution is
uniformly bounded and Lipschitz. The following Hessian is positive
definite, so every point is a genuine contact and the true convex
receiving gap is identically zero:

    D^2 Gamma_e=[[c+F_e'',-ct],[-ct,1+ct^2]],
    det(D^2 Gamma_e)=c+(1+ct^2)F_e''.

On a fixed compact choose C such that `R_e=C+vF_e'>0`. The normal image
and canonical positive matrix are

    mu_e=[c+(1+ct^2)F_e''] dx dv,
    M_e=R_e [[1+ct^2,ct],[ct,c+F_e'']] dx dv.             (T1)

Their exact identity is

    partial_t mu_e+v partial_x mu_e=div^2 M_e.            (T2)

Indeed the left side is
`2ct F_e''+v(1+ct^2)F_e'''`. On the right,
`partial_xx M_xx=v(1+ct^2)F_e'''`,
`2 partial_xv M_xv=2ct F_e''`, and
`partial_vv M_vv=0`. This verifies the time-dependent term that is absent
from the stationary CSD35 construction.

As epsilon tends to zero,

    mu_e -> [c dx+2(1+ct^2)delta_0(dx)] dv.              (T3)

Thus a structural nonzero bound on a native nonnegative-height source
does allow a canonical spatial atom, even with no original velocity
curvature and no receiving gap. One cannot replace that structural source
by zero merely by appealing to the raw source of a different signed
profile. Conversely, raw source zero by itself does not settle the
issue either: RZA35 constructs exact zero-source examples by adding a
velocity heat background. The quantitative complementary structure still
has to be retained in any proposed contradiction.
