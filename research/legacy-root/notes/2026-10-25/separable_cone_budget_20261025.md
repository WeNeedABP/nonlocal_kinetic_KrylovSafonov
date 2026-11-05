# A projected geometric bound for the separable velocity profile

Date: 2026-10-25. Author: `/root/uniform_switching`.

**Complete restricted auxiliary theorem, author checked.** The same cone
calculation was independently identified by `/root/compactness_rigidity`
during coordination. This file supplies its direct proof. The special
velocity profile below is an additional hypothesis, not a consequence of
the causal envelope or of the target equation. The general projected-J
benchmark is separately challenged by the rounded-tent contact probe.

## SCB1 — Statement

Let d>=1, T0>0, and let A>=0 be smooth on [0,T0] times R^d, with compact
spatial support and A(0,x)=0. Suppose

    Gamma(t,x,v)=A(t,x)(1-|v|^2),  |v|<=1,
    (partial_t+v dot grad_x)Gamma>=0.

Define the full projected smooth product

\[
 J(t,x)=\int_{B_1}(T\Gamma)\det(-D_v^2\Gamma)dv.
 \tag{SCB1.1}
\]

For every p>d+1, including p=infinity,

\[
 \sup\Gamma
 \le C_{d,p}T_0^{[1-(d+1)/p]/(d+1)}
                \|J\|_{L^p((0,T_0)\times\mathbb R^d)}^{1/(d+1)}.
 \tag{SCB1.2}
\]

There is no dependence on the diameter or regularity of the spatial
support. The critical Lebesgue exponent p=d+1 is false already within
this profile class, by CCT1 in `causal_envelope_critical_test_20261025.md`.

## SCB2 — Reduction to a positive spacetime cone integral

The causal inequality for all |v|<1 is equivalent to

    A_t>=|grad_x A|.

Indeed divide by 1-|v|^2 and let v approach the direction opposite to
the spatial gradient. Conversely this inequality bounds A_t+v dot grad A
from below for every allowed velocity. The odd velocity term in SCB1.1
then integrates to zero, yielding

\[
 J=c_d A^d A_t,
 \qquad c_d=2^d\int_{B_1}(1-|v|^2)dv>0.
 \tag{SCB2.1}
\]

Set Z=A^(d+1). Then

\[
 Z_t\ge|\nabla_xZ|,\qquad
 Z_t={(d+1)\over c_d}J,\qquad Z(0,x)=0.
 \tag{SCB2.2}
\]

Fix (t,x) and b in B_1. Along the backward straight segment
s -> (s,x-(t-s)b), the fundamental theorem gives

\[
 Z(t,x)=\int_0^t[Z_t+b\cdot\nabla_xZ]
                   (s,x-(t-s)b)ds
 \le2\int_0^t Z_t(s,x-(t-s)b)ds.
 \tag{SCB2.3}
\]

Average over b in B_1 and change variables y=x-(t-s)b. This gives the
positive fan estimate

\[
 Z(t,x)\le C_d\int_0^t(t-s)^{-d}
       \int_{B_{t-s}(x)}J(s,y)dy\,ds.                 \tag{SCB2.4}
\]

No state-dependent flow or uncontrolled compression Jacobian is used:
the map from b to y is affine with exact determinant (t-s)^d.

## SCB3 — Integrability and exact limitation

For 1<p<infinity, the p'-th power of the kernel in SCB2.4 has integral

\[
 |B_1|\int_0^t r^{d-dp'}dr
   ={ |B_1|\over d+1-dp'}t^{d+1-dp'}.
 \tag{SCB3.1}
\]

This is finite precisely when p>d+1. Holder's inequality therefore
bounds SCB2.4 by

    C_(d,p) t^(1-(d+1)/p) ||J||_Lp.

For p=infinity, directly integrate the spatial ball volume in SCB2.4
to get C_d t||J||_infinity. Taking the (d+1)-st root proves SCB1.2.

The special identity Z_t=cJ and the pointwise inequality
|grad_x Z|<=Z_t are essential. For a general velocity-concave envelope,
the Legendre/coarea energy retains a signed mixed spatial-velocity
term, and neither of these two properties has been established.
Thus SCB1 is a genuine positive geometric subclass, not a transfer
argument for arbitrary envelopes or arbitrary kinetic kernels.
