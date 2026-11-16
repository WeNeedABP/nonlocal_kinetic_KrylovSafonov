# The observed collision vector has bounded loss and gives spacetime BV

Date: 2026-11-16 UTC. Author: `/root/native_current`.
Identifier: **CBV**, version 1.
Status: auxiliary finite-rate theorem; independent audit requested.
Scope: the d=1 OAH/LBE live ensemble. The true exit trace is retained.

This strengthens LBV's weak time estimate. OAH's adjoint bound acts
pointwise on each immutable color, before any entropy test. Together
with conservation of collision mass, it bounds the complete observed
collision vector in L1. The observed densities are therefore locally
BV in all spacetime variables, uniformly in the physical cutoff and
native stage. No terminal-prior estimate follows automatically.

## 1. The literal observed collision density

Fix r<B, L=B-r, one original path with current physical state (x,v),
and xi>0. In the notation of OAH and LBV put

    G(e)=g_*(v+e),
    m_(r,xi)(e)=chi(e)W_r^e(Le-xi)_+,
    a(w)=q(r,x,v,w).

For a bounded observable test phi(Y), the collision contribution of
this path and offset slice is

    int m(e) L_(a,delta)^G [phi(x-xi,v+e)]de.

At positive cutoff, detailed balance in the parameter variable gives
the exact adjoint expression

    int phi(x-xi,v+e) F_(r,path,xi)(e)de,
    F_(r,path,xi)=G^2 L_(a,delta)^G(m/G^2).         (CBV1)

The frozen a is the actual original row at this path, so it is
independent of e and xi and retains mark evenness. Physical receiving
states have not been changed. The exact prefix weight W still comes
from the full actual e-ground law, as in OAH3.

Integrate CBV1 over xi and the original color-i path measure N_i^r.
The map (e,xi)->(Y_x,Y_v)=(x-xi,v+e) has determinant one. This
produces a signed density F_i(r,Y) satisfying

    Collision_i(phi)=int phi(Y)F_i(r,Y)dY.          (CBV2)

At fixed positive delta the density is integrable: bounded natural
total rates and finite weighted mass give absolute integrability
before and after the detailed-balance change of variables.

## 2. Pointwise bounded loss and exact conservation

OAH13 gives, for every path and parameter point,

    F_(r,path,xi)(e)>=-C m_(r,xi)(e).

All mixtures are nonnegative, so LBV3 and CBV2 yield the pointwise
observed inequality

    F_i(r,Y)>=-C g_i(r,Y).                         (CBV3)

The same C is structural and independent of delta, the native
coefficient derivatives and the immutable color.

Collision preserves each color's total mass. This can be checked
before the adjoint change by testing the actual generator on the
constant one, or afterward by detailed balance and L_a^G 1=0.
The finite-rate absolute integrability just established legitimizes
either calculation. Hence

    int F_i(r,Y)dY=0,
    ||F_i(r)||_1=2||(F_i(r))_-||_1
                       <=2C||g_i(r)||_1.          (CBV4)

Thus the full collision current, not only its entropy pairing,
has a uniform total-variation bound. Equivalently
F_i=P_i-Cg_i with P_i>=0 and int P_i=C int g_i. This notation is
only a gain-loss representation of the actual observed current;
it does not assert that P_i is one common Markov kernel acting on
the observed densities or that the hidden dynamics has been projected
to a new physical law.

## 3. Independent integrated check at the hinge

There is also a direct absolute-adjoint estimate, useful for checking
that no boundary distribution was discarded in CBV4. Write

    A(e)=chi(e)C_r(e)/g_*(v),
    m/G=A(e)(Le-xi)_+ =:B(e,xi).

Ground conjugation gives

    F=G L_(a,delta)B - B L_(a,delta)G.              (CBV5)

The second term integrates absolutely to at most C int m. In the
first term the distributional second parameter derivative is

    D_e^2 B
      =A''(e)(Le-xi)_+
         +2L A'(e)1_(0<xi<Le)
         +L^2 A(e)delta_(Le)(d xi),               (CBV6)

under the joint (e,xi) distribution. Its weighted total variation is
bounded by

    int G(e) |D_e^2B|(de,d xi)
      <=L^2 int_0^infinity G(e)
             [(e^2/2)|A''(e)|+2e|A'(e)|+A(e)]de
      <=C L^2.                                   (CBV7)

OAH's relative first two parameter derivative bounds and the same
Student convolutions as LBV4 justify the last inequality. For small
marks, the integral remainder formula for a distributional second
derivative and the local ground ratio bound give
int G|delta_w^2B|<=C|w|^2 L^2. For |w|>1, shift variables in the
receiving terms and use the uniform large-mark Student convolution
bound. Integrating all marks gives

    int_0^infinity int |F_(r,path,xi)(e)|de d xi <=C L^2.
                                                               (CBV8)

The hinge delta in CBV6 is positive and fully included. This check
does not use a pointwise bounded second derivative near the hinge.
CBV3--4 already provide the simpler proof of the required uniform
bound; CBV5--8 make its full-mark integrability transparent.

## 4. Local BV in all spacetime coordinates

The exact observed forward equation is

    partial_r g_i + z D_y g_i = F_i + b_i - l_i.  (CBV9)

Here b_i is the literal birth measure and l_i the true-anchor exit
measure. Both are nonnegative, with uniformly bounded integrated
mass. At every positive physical cutoff they have the densities
used in LBE; no uniform density bound is required. Their supports
and chronology are unchanged.

LBV8 already gives uniform integrable bounds for g_i, its velocity
derivative, and its spatial BV variation. CBV4 bounds F_i in global
spacetime L1. On a compact observed velocity set, multiplication of
the spatial derivative measure by z has bounded total variation.
Therefore CBV9 implies

    |D_r g_i|((0,B) x K) <= C_K

for every compact phase set K, uniformly in delta and the native
stage. Together with LBV8 this gives

    ||g_i||_(BV_loc((0,B) x R^2)) <= C_loc.         (CBV10)

The standard elementary BV translation bound now improves the local
time-translation modulus from LBV's h^(1/5) to order h on compact
subsets of spacetime. Its L1_loc compactness conclusion follows
directly. The earlier weaker proof remains valid and is preserved.

## 5. What BV does and does not identify at true exits

The exit vector l_i appears explicitly on the right side of CBV9.
The bound does not make that vector uniformly absolutely continuous
in spacetime. The upper-edge measure in LBV7 is an example of the
kind of singular boundary contribution that survives in a BV limit.

A BV function has well-defined one-sided traces on appropriate
hypersurfaces, but LBE's exit score is a pairing against the actual
possibly concentrating exit measures. Neither CBV10 nor bulk L1
convergence specifies which trace those measures select, or estimates
the difference between the live and exit posteriors. One cannot
replace that pairing by the entropy of the exit vector.

CBV3 also does not bound l_i by Cg_i. It bounds only the physical
collision loss, whose parameter-adjoint mechanism has been proved.
The unknown terminal-prior contribution remains exactly LBE11/LBE15.
The new result supplies stronger bulk regularity for any future
trace argument while keeping the source, terminal face, original
colors and actual law literal.

## Exact sources

OAH v1 `native_one_sided_anchor_hinge_and_actual_logarithmic_current.md`,
blob `eb2dc051f52601f84d0b8ad0976a5fc6f3d34f87`; LBE v1
`native_live_bayes_entropy_collision_bound_and_terminal_prior_defect.md`,
blob `be9aeab9a924aa015c31f7709c6ef603f539b709`; LBV v1
`native_live_density_bv_and_local_spacetime_compactness.md`, blob
`bfc593a359f1d2b177d291430c2758b09348b1dc`. Their independent
audits are recorded in the continuation audit directory; the joint
OPD/LBV audit has blob `84ffabf573a7d65c46b215a860270c8a1da2b247`.

This note is a new consequence and direct integrability check of
those frozen estimates. Independent audit is requested.
