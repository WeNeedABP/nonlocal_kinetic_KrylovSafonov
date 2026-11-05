# Logarithmic contact drift and its signed coarea entropy

Version NLC1, 2026-10-25. **Auxiliary calculations, author checked.**
Dependency: `normalized_lower_envelope_20261025.md`, frozen
`d2aae9d0385d3de47c0d55fdeabe2cf20611ce43` (NLE1–6). The exact Holder
target is unresolved. The differential entropy identity below is stated
on a smooth contact region; its extension across contact jumps is not
assumed.

## NLC1 — The common gradient determines the actual contact drift

Use NLE's U=u+epsilon, F, radius r, and set

    q=log(F/epsilon)>=0,
    h(z)=-log(1-|z|^2/r^2),   |z|<r.

Then

\[
 q(t,x,c)=\inf_{|v-c|<r}
       \{\log(U(t,x,v)/\epsilon)+h(v-c)\}.         \tag{NLC1.1}
\]

At a point where q is differentiable in c, the minimizing velocity is
unique. Indeed every minimizer gives a smooth upper test in c, and hence
the same gradient

\[
 \nabla_cq=-{2(v_*-c)\over r^2\phi_*},
 \qquad \phi_*=1-|v_*-c|^2/r^2.                  \tag{NLC1.2}
\]

The map z -> 2z/(r^2-|z|^2) is injective, proving uniqueness. Inverting
it gives the exact formula

\[
 v_*=c-a_r(\nabla_cq),\qquad
 a_r(p)={r^2p\over1+\sqrt{1+r^2|p|^2}},\qquad
 \phi_*={2\over1+\sqrt{1+r^2|p|^2}}.              \tag{NLC1.3}
\]

Thus the actual transport field is a nonlinear gradient of the same
envelope. It has not been replaced by an unrelated measurable field in
the cone |v-c|<r.

Where q is differentiable in(t,x,c), NLE4.1 gives

\[
 q_t+\big(c-a_r(\nabla_cq)\big)\cdot\nabla_xq
 \ge {b_r\over F\phi_*}\int_{B_r(c)}U(t,x,y)\,dy
       -C\Lambda r^{-\sigma}\phi_*^{-\sigma}
       -{H\over F\phi_*}.                        \tag{NLC1.4}
\]

Since F phi_*=U(v_*)>=epsilon, a weaker useful form is

\[
 q_t+\big(c-a_r(\nabla_cq)\big)\cdot\nabla_xq
 \ge {b_r\over F}\int_{B_r(c)}U(t,x,y)\,dy
       -C\Lambda r^{-\sigma}e^{\sigma q}
       -H/\epsilon.                              \tag{NLC1.5}
\]

In the region 0<=q<=log L, L>=1 fixed, both losses on the right are
uniform in epsilon provided H/epsilon is controlled. The physical
receiver term remains b_r times integral U divided by F.

One can replace U(y) by F(t,x,y) when all receiving center envelopes
are defined. The resulting receiver ratio has the elementary lower
bound

\[
 {1\over F(c)}\int_{B_r(c)}F(d')\,dd'
   =\int_{B_r(c)}e^{q(d')-q(c)}\,dd'
   \ge |B_r|+\int_{B_r(c)}(q(d')-q(c))\,dd'.       \tag{NLC1.6}
\]

This is a comparison, not an entropy cancellation for the nonlinear
transport field.

## NLC2 — Local semiconcavity at small values

At a minimizing contact where F<=L epsilon, NLE2.1 gives phi_*>=1/L.
Holding that minimizer fixed supplies an upper supporting function for
q as a function of c. The Hessian of the barrier is

\[
 D^2h(z)={2I\over r^2\phi}
                  +{4z\otimes z\over r^4\phi^2}.
\]

Consequently at that contact

\[
 |\nabla_cq|\le2L/r,\qquad
 D^2_cq\le C L^2r^{-2}I                            \tag{NLC2.1}
\]

in the upper-support/semiconcavity sense. More explicitly, on a
neighborhood on which F< L epsilon, one may increase L slightly and
choose a common center-neighborhood radius smaller than c r/L. Every
contact there remains inside its window, its supporting h has Hessian
bounded by C L^2/r^2 on that neighborhood, and the infimum of these
functions has that semiconcavity bound. This does not imply a lower
Hessian bound or a bound on spatial derivatives.

In one dimension the minimizing-contact graph is nondecreasing in c.
For c1<c2, if two minimizing velocities had v1>v2, swapping the
competitors preserves admissibility and strict convexity of h gives

    h(v1-c1)+h(v2-c2)>h(v2-c1)+h(v1-c2),

contrary to the sum of their minimizing inequalities. Admissibility
of the swap follows because the two swapped differences lie between
the smallest and largest original differences. The strict inequality
follows also by integrating the strictly increasing h' between the
two centers. Thus every velocity at c1 is no larger than every
velocity at c2.

On a smooth unique-contact region put p=q_c, a=a_r(p), v=c-a. Then

\[
 J:=v_c=1-\partial_ca_r(q_c)\ge0.                 \tag{NLC2.2}
\]

No positive structural lower bound for J has been established. A
narrow velocity minimum can make the entire center interval select
almost the same velocity. In a nonsmooth limit the monotone v graph
can also jump; those jumps correspond to skipped physical velocities
and are not part of the smooth calculation below.

## NLC3 — An exact smooth scalar coarea identity

Now d=1. Let q be C2 on an open(t,x,c) region; write a=a_r(q_c) and
J=1-partial_c a. Define smooth scalar primitives

\[
 A'(p)=a_r(p),\quad B'(p)=a_r(p)^2,\quad A(0)=B(0)=0.
\]

For clarity, A is the convex dual of the barrier h:

\[
 A(p)=\sqrt{1+r^2p^2}-1
       -\log\!\left({1+\sqrt{1+r^2p^2}\over2}\right).
                                                        \tag{NLC3.1}
\]

The following is a pointwise identity:

\[
 \begin{split}
 &[q_t+(c-a)q_x]J\\
 &\quad=\partial_t[q+A(q_c)]
   +\partial_x\left[c(q+A(q_c))-{B(q_c)\over2}\right]\\
 &\qquad\quad-\partial_c\left[
       a q_t+\left(ca-{a^2\over2}\right)q_x\right].
 \end{split}                                          \tag{NLC3.2}
\]

To verify it, first

    q_t(1-a_c)=partial_t(q+A(q_c))-partial_c(a q_t).

For the spatial term, differentiation of the two fluxes gives

    partial_x[c(q+A)-B/2]
      -partial_c[(ca-a^2/2)q_x]
       =(c-a)q_x(1-a_c).

The mixed derivatives cancel exactly; no sign estimate for q_x q_c
is being substituted. The identity uses only calculus, whereas the
nonnegativity J>=0 uses the actual contact relation in NLC2.

Multiplying NLC1.5 by J therefore gives, on this smooth region,

\[
 \begin{split}
 &\partial_t[q+A(q_c)]
 +\partial_x\left[c(q+A(q_c))-{B(q_c)\over2}\right]
 -\partial_c\left[a q_t+(ca-a^2/2)q_x\right]\\
 &\quad\ge J\left[
       {b_r\over F}\int_{c-r}^{c+r}U(t,x,y)\,dy
       -C\Lambda r^{-\sigma}e^{\sigma q}-H/\epsilon
                   \right].                       \tag{NLC3.3}
 \end{split}
\]

On 0<=q<=log L, the time density and spatial flux are bounded using
|q_c|<=2L/r, 0<=A(p)<=r|p|, and |B(p)|<=r^2|p|. The center flux,
however, contains q_t and q_x. It must be retained at the endpoints
of a center interval; it is not bounded merely by the same amplitude
and semiconcavity bounds. If a particular calculation has actual
zero/controlled center flux, integration of NLC3.3 is available.
No such boundary condition is part of the target.

## NLC4 — Precise remaining defects

The logarithmic equation retains more structure than a freely chosen
transport perturbation: it uses the common gradient q_c, a monotone
contact map, and the physical receiver average. The coarea identity
removes the smooth mixed-gradient term after paying its explicit
center flux.

Three obligations are not discharged:

1. J can be arbitrarily small, so a coarea-weighted estimate need not
   detect a very low value of F or give a uniform unweighted family
   estimate.
2. Actual contact changes can create jumps in the monotone v(c) graph.
   Multiplying a merely viscosity inequality by its distributional
   coarea measure at such a jump is not justified by NLC3. Upper or
   lower tests can miss the corresponding corners. One must derive
   the jump/face balance from the original contacts.
3. Truncating q at log L introduces its own nonsmooth contact boundary;
   it does not automatically remove the center flux or preserve a
   favorable entropy inequality.

These are material mathematical gaps in any attempted near-zero
propagation theorem, not conditions already supplied by NLE. No
uniform weak Harnack, oscillation contraction, or Holder estimate is
claimed here.
