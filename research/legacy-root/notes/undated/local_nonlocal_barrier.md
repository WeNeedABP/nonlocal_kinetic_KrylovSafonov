# Local dual barriers: exact obstruction to direct nonlocal transfer

**Scoped audit ledger.** The root worker independently recomputed LB2–LB4 at frozen whole-file blob `02e52cf3ea7aaec906d78c98e7d0820068a5f4f1` and reported **NO_GAP_FOUND** on 2026-10-23. The check includes the packet scaling, Gaussian damping, Hessian and stable-operator sums, PDE sign, and the supporting-point examples. LB1 remains the author's primary-source inspection. This is a written mathematical review, not formal verification. A precision for the final convex-tail sentence in LB4: the relevant class is non-affine globally convex functions with nonzero Hessian at the contact point; affine functions have identically zero centered second differences and are not a counterexample to that qualified statement. This ledger is the only change after the frozen audit.

**Status: SELF-CHECKED auxiliary obstruction.** The exact target remains unresolved. This file inspects the local Aleksandrov construction requested by the root worker and gives explicit constant-coefficient tests. It does not rule out a different nonlocal barrier or an oscillation proof.

## LB1 — What the local proof actually constructs

Primary source: Loher–Mooney–Mouhot–Niebel–Silvestre–Zhu, *An Aleksandrov estimate for kinetic equations with rough coefficients*, [arXiv:2610.13921v1](https://arxiv.org/html/2610.13921v1), Sections 1, 7 and 8; in particular (30)–(42). The full relevant construction was inspected again on 2026-10-23.

The source proves higher integrability of the adjoint density by auxiliary Gaussian convolution, a two-solution entropy identity, and comparison of two positive matrices. The primal source estimate follows by duality. It does not construct a velocity-convex envelope, nor assert a velocity-semiconvexity estimate for the primal source solution. The positive matrices in (35)–(40) concern quadratic gradient energies, not the Hessian of a dual barrier. Thus there is no stated convex shape property to transfer. LB2 tests whether such a property might nevertheless hold for the actual source solutions.

## LB2 — Bounded projected sources give arbitrarily large Hessians of either sign

Work in dimension one, with spatial period `2 pi`, real velocity, and local generator

\[
 \mathcal T+L_2=\partial_t+v\partial_x+\partial_{vv}.
\]

Let `chi` be a nonzero nonnegative smooth function compactly supported in `(1,2)`, with `chi<=1`. Put

\[
 r_j=4^{-j},\qquad k_j=r_j^{-3/2}=8^j,
 \qquad
 h_N(t,x)=\sum_{j=1}^N\chi(t/r_j)[1+\cos(k_jx)].
 \tag{LB2.1}
\]

The time supports are disjoint and lie in `(0,1/2)`, so `0<=h_N<=2`. Every finite N gives a smooth projected source, independent of velocity. Its norms in every finite `L^p((0,1) x T)` are bounded independently of N.

Let `V_r=v+sqrt(2)B_r` and `X_r=x+rv+sqrt(2) int_0^r B_a da`. Define the bounded, nonnegative terminal-zero local source solution

\[
 U_N(t,x,v)=\mathbb E_{x,v}\int_t^1h_N(a,X_{a-t})\,da.
\]

It is smooth for each finite N, satisfies

\[
 -\mathcal T U_N-\partial_{vv}U_N=h_N,
 \qquad U_N(1,\cdot)=0,
 \qquad 0\le U_N\le2,
\]

and has the exact formula at t=0

\[
 U_N(0,x,v)=\sum_{j=1}^N\int\chi(r/r_j)
 \left[1+e^{-k_j^2r^3/3}\cos(k_j(x+rv))\right]dr.
 \tag{LB2.2}
\]

The exponential follows because the Gaussian displacement in X has variance `2r^3/3`. Consequently

\[
 \partial_{vv}U_N(0,0,0)
 =-\sum_{j=1}^N\int\chi(r/r_j)k_j^2r^2e^{-k_j^2r^3/3}\,dr
 =-N c_\chi,
 \tag{LB2.3}
\]

where

\[
 c_\chi=\int_1^2\chi(a)a^2e^{-a^3/3}\,da>0.
\]

Here `r=r_j a` and `k_j^2r_j^3=1` were used. Replacing every `1+cos` in the source by `1-cos` gives the same source and solution bounds and Hessian `+N c_chi`. Thus neither a fixed Hessian sign nor a semiconvexity/semiconcavity constant controlled by these source and solution norms is available.

Moreover, `(x,v)=(0,0)` is a global velocity maximum of the plus-sign solution on this time-space fiber; the constant plane there supports U_N from above. For the minus-sign version it is a global velocity minimum and a supporting plane from below. Thus merely restricting to supporting points does not remove the phenomenon. All evaluations may be translated to an interior physical time; t=0 here is just a convenient origin before the source packets. The solution is smooth in a neighborhood of that origin because the finite collection of sources starts a positive time later.

## LB3 — The actual local source barrier fails the stable supersolution test

Fix any `0<sigma<2`, and take the constant admissible stable operator

\[
 L_\sigma\phi(v)=\frac12\int_{\mathbb R}
 [\phi(v+w)+\phi(v-w)-2\phi(v)]|w|^{-1-\sigma}\,dw.
\]

Write

\[
 a_\sigma=\int_{\mathbb R}(1-\cos w)|w|^{-1-\sigma}\,dw\in(0,\infty).
\]

Since `L_sigma cos(xi v)=-a_sigma |xi|^sigma cos(xi v)`, the same finite sum gives

\[
 L_\sigma U_N(0,0,0)
 =-a_\sigma d_{\chi,\sigma}
 \sum_{j=1}^N r_j^{1-\sigma/2},
 \qquad
 d_{\chi,\sigma}=\int_1^2\chi(a)a^\sigma e^{-a^3/3}\,da>0.
 \tag{LB3.1}
\]

The series is bounded independently of N because `sigma<2`. In contrast, (LB2.3) diverges linearly. The source vanishes at t=0, and the local equation therefore gives `T U_N=N c_chi` at this point. Hence

\[
 [-\mathcal T U_N-L_\sigma U_N](0,0,0)
 =-N c_\chi+a_\sigma d_{\chi,\sigma}
 \sum_{j=1}^N4^{-j(1-\sigma/2)}\longrightarrow-\infty.
 \tag{LB3.2}
\]

A barrier for nonnegative projected forcing in the backward Dynkin convention needs `-T U-L_sigma U>=h`. The actual bounded nonnegative local source solution fails even the homogeneous inequality at a point where h=0, by an arbitrarily large amount. This is a direct transfer obstruction for the source solution itself, stronger than merely observing that convexity was not stated. It uses constant coefficients throughout and does not exploit rough kernels.

Starting the packets at `j=J+1` instead of `j=1` makes the stable term at this point bounded by `C 4^{-J(1-sigma/2)}` while each of N packets still contributes exactly `-c_chi` to the local Hessian. Their total time support and the supremum of U both tend to zero as J tends to infinity. Thus a support-scale factor cannot be silently omitted when comparing second-order and order-sigma diffusion.

## LB4 — Even uniform semiconvexity and a supporting plane do not give Hessian domination

For any dimension d let

\[
 \phi_\varepsilon(v)=\varepsilon^2
       (1-e^{-|v|^2/(2\varepsilon^2)}).
\]

This is a bounded smooth nonnegative function with global minimum zero at v=0, so the zero affine function supports it from below. Its Hessian at zero is I, and its entire Hessian is bounded above and below by fixed matrices independent of epsilon. Nevertheless stable scaling gives

\[
 L_\sigma\phi_\varepsilon(0)
 =c_{d,\sigma}\varepsilon^{2-\sigma}\longrightarrow0,
 \qquad D_v^2\phi_\varepsilon(0)=I.
 \tag{LB4.1}
\]

The same holds uniformly up to fixed ellipticity factors for every admissible kernel at that point, since all its second differences there are nonnegative. Therefore no scale-free positive lower bound by a local elliptic Hessian follows from a supporting plane plus uniform semiconvexity. The sign-reversed function gives the corresponding upper-contact obstruction. For sigma>1, the globally convex function `epsilon^2(sqrt(1+|v|^2/epsilon^2)-1)` also has Hessian I at zero and stable value proportional to `epsilon^(2-sigma)`; its linear tail is integrable against the stable measure in precisely that range. For sigma<=1, a nonconstant globally convex function has a nonintegrable stable tail along an open cone, so global convexity is not a usable bounded-tail substitute.

## Exact remaining scope

LB2–LB4 rule out these specific local-to-nonlocal shortcuts: a hidden source-norm-controlled semiconvexity of local dual solutions; direct reuse of that solution as a stable supersolution; and scale-free Hessian domination at supporting points. They do not rule out a new fractional envelope, a barrier built using the order-sigma equation itself, or a full radial-coefficient argument. No proof of PO or the target follows from the local Aleksandrov theorem here.
