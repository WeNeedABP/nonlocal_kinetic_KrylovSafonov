# Moving the radial peak does not remove its dissipative lifetime

Date: 3 November 2026. Author: `/root/counterexample`.
Status: written auxiliary proof; independent audit pending. Abbreviation: MPL.

This is a genuinely time-dependent test of the escape route suggested by FSO:
move the position/velocity center, vary the radial phase, or shrink the scale
in time so that a time derivative could balance the unfavorable generator.
For a fixed sufficiently large central bump the maximum height still obeys
an exact dissipative inequality. The permitted motion does not appear in it.
A transport-active front with no such peaked velocity section is outside its
scope; no general kinetic Holder theorem is claimed.

## MPL1. A phase-uniform shape with a strict peak

Fix `0<sigma<2` and `q=1+sigma`. Choose an even smooth compact velocity
bump `phi`, with `phi(0)=1`, `0<=phi<=1`, support in `B_1`, and
\[
                  1-\phi(y)\ge c_\phi\min(|y|^2,1).
 \tag{MPL1}
\]
Such bumps exist: for example a smooth bump that equals `1-|y|^2`
near zero, is no larger than `1-c_phi` off a smaller ball, and vanishes
before radius one. Take
\[
                        C_b c_\phi\ge4,
\]
and define, for each phase `theta`,
\[
 g_\theta(y)=\sin(\theta-\tfrac12\log(1+|y|^2))+C_b\phi(y),
 \qquad a_\theta=g_\theta(0)=\sin\theta+C_b.
\]
Since
\[
 |\sin(\theta-\tau)-\sin\theta|
       \le\min(\tau,2)\le2\min(|y|^2,1),
 \qquad\tau=\tfrac12\log(1+|y|^2),
\]
we have the uniform pointwise deficit
\[
          g_\theta(y)-a_\theta
                     \le-2\min(|y|^2,1).
 \tag{MPL2}
\]
Let
\[
     D_* = 2\int_{\mathbb R^d}\min(|y|^2,1)|y|^{-d-\sigma}dy
          =2|S^{d-1}|\left({1\over2-\sigma}+{1\over\sigma}\right).
 \tag{MPL3}
\]
This strictly positive uniform deficit is stronger than requiring just a
peak at a selected sine phase.

## MPL2. Time-dependent complete profile

Let `X(t),V(t),r(t),m(t),theta(t)` be `C^1`, with `m,r>0`.
The centers remain in a fixed compact subset of the target's position
and velocity interior. On a fixed neighborhood of `X(t)` define
\[
 \rho(t,x,v)=\left(|x-X(t)|^2+
             (|v-V(t)|^2+r(t)^2)^q\right)^{1/(2q)}.
\]
Take a smooth position cutoff equal to one near `X(t)`, a velocity
cutoff `chi(v-V(t))` equal to one on `B_R`, and a fixed smooth compact
`psi` satisfying `psi(0)=1`, `grad psi(0)=0`.
For positive amplitudes `b_t(u)` that are `C^1` in time and smooth in the radial variable, normalized by `b_t(r(t))`, put
\[
\begin{split}
 f(t,x,v)=m(t)&{b_t(\rho(t,x,v))\over b_t(r(t))}
       \sin\left(\theta(t)-\log{\rho(t,x,v)\over r(t)}\right)
       \chi(v-V(t))\chi_x(x-X(t))\\
 &+C_b m(t)\phi((v-V(t))/r(t))
                       \psi((x-X(t))/r(t)^q).
\end{split}
 \tag{MPL4}
\]
Assume the amplitude ratios on the active receiver support satisfy
\[
  1\le {b_t(r(t)\sqrt{1+|y|^2})\over b_t(r(t))}
                     \le(1+|y|^2)^{p/2}
 \tag{MPL5}
\]
for one fixed `0<p<sigma`, uniformly in the times under consideration.
Choose that `p` small enough that
\[
                   \Lambda I_{d,\sigma}(p)\le\lambda D_*/4,
 \tag{MPL6}
\]
where `I` is FSO12. Choose `r(t)` small enough that
\[
 {\Lambda |S^{d-1}|\over\sigma}(r(t)/R)^\sigma
                                               \le\lambda D_*/4.
 \tag{MPL7}
\]
No bound is imposed on `X'`, `V'`, `theta'`, or `r'` other than the
regularity needed to make the displayed profile classical.

Suppose this complete profile solves the original kinetic equation with
an admissible row at every interior point. Write
\[
                 A(t)=f(t,X(t),V(t))=m(t)(C_b+\sin\theta(t)).
\]
Then
\[
 A'(t)\le-\kappa r(t)^{-\sigma}A(t)
                          +\|h\|_{L^\infty(Q)},
 \qquad \kappa={\lambda D_*\over2(C_b+1)}>0,
 \tag{MPL8}
\]
for almost every such time. In particular the peak's phase and center
motions do not provide an independent favorable term.

## MPL3. Exact PDE calculation and essential source scope

For fixed `t`, at `(x,v)=(X(t),V(t))`, the rescaled velocity increment
is the actual full profile increment
\[
 m(t)\left[B_t(y)\chi(r(t)y)
                 \sin(\theta(t)-\tau_y)-\sin\theta(t)
                         +C_b(\phi(y)-1)\right].
\]
The proof of FSO11 applies with the general sine phase: the positive
amplitude error is bounded by `R_y^p-1`; if the sine is negative, removing
a cutoff can add at most one and only outside `R/r(t)`. MPL2 and the
ellipticity bounds therefore give
\[
          L_k f(t,X(t),V(t))\le-\lambda D_* m(t)r(t)^{-\sigma}/2.
 \tag{MPL9}
\]
All receiver and departure values of the bump are present.
The selected center has `grad_x f=grad_v f=0`: the background radius
is stationary in both variables there, both cutoffs are locally one,
`grad phi(0)=0`, and `grad psi(0)=0`. The chain rule consequently gives
\[
        A'(t)=\partial_t f(t,X(t),V(t)),\qquad
                 V(t)\cdot\nabla_x f(t,X(t),V(t))=0.
\]
This equality includes all derivatives of the moving scale and phase;
they are already part of `A'`. Combining it with MPL9 and
`m(t)>=A(t)/(C_b+1)` yields MPL8 formally at the center.

The source is only assumed essentially bounded, so evaluation on the
moving center requires care. For each fixed classical profile, the
function
\[
                \partial_t f+v\cdot\nabla_x f-\mathcal M^+ f
\]
is continuous in `(t,x,v)` locally. It is bounded above by the actual
`h` pointwise because `L_k f<=M^+f`, and hence is bounded above by the
essential norm of `h` everywhere by continuity (otherwise it exceeds
that norm on an open set). Thus the valid inequality at the center is
`partial_t f+V.grad_x f<=M^+f+||h||_infty`, without choosing a
pointwise version of `h`. The same extremal estimate as MPL9 applies
there. This proves MPL8 with the original essential source convention.

## MPL4. Integrated consequence

For `t_0<t_1` inside the interval of validity, write
\[
                    Q(t_0,t_1)=\int_{t_0}^{t_1}r(u)^{-\sigma}du.
\]
The integrating-factor inequality gives exactly
\[
 A(t_1)\le A(t_0)e^{-\kappa Q(t_0,t_1)}
      +H\int_{t_0}^{t_1}
              e^{-\kappa Q(s,t_1)}ds,
 \quad H=\|h\|_\infty.
 \tag{MPL10}
\]
If `r(t)<=r_*` throughout that interval, then
\[
 A(t_1)\le A(t_0)e^{-\kappa(t_1-t_0)/r_*^\sigma}
                                      +H r_*^\sigma/\kappa.
 \tag{MPL11}
\]
The original spatial bump test, at time `t_1`, has amplitude at most
`C m(t_1)<=C A(t_1)` and separation `r(t_1)^q`. In the fixed-scale case
`r(t)=r_*`, a feature that persists for a structural positive time has
normalized amplitude at most `C r_*^sigma` plus an exponentially small
initial contribution. It therefore cannot defeat every positive spatial
Holder exponent merely through rapid phase rotation or center motion.

If the scale only becomes tiny immediately before observation, MPL10
alone does not rule it out. A proof for arbitrarily rapidly shrinking
scales would need an additional equation-derived relation between
`r'` and `r`, or a nondegenerate duration of small scale. No such
relation is being assumed or claimed here.

## MPL5. What a genuinely transport-active escape must change

For these profiles, the entire velocity section at `x=X(t)` has
`grad_x f=0`, so the moving slice
\[
                         G(t,v)=f(t,X(t),v)
\]
satisfies the ordinary velocity-only extremal parabolic inequalities with
source bound `H` wherever its velocities remain inside `B_1`. The time
derivative along `X(t)` adds no spatial term. The extremal continuity
argument in MPL3 avoids restricting an essential source norm to a null
curve. No external regularity theorem is needed for MPL8--11.

The relevant untested escape is therefore a profile whose sharp section
has a nonzero spatial gradient and a transport contribution comparable
to the full stable loss, not merely a translated/rotated radial peak.
Traveling fronts and sign-changing discrete logarithmic-time profiles
may have that property. They must still satisfy the target's bounded
initial/exterior data, fixed contrast, and forcing norm. MPL supplies
neither such a construction nor a uniform exclusion of that wider class.

## Dependencies and verification

FSO's full receiver/cutoff argument and exact beta integral are reused
from `counter_fixed_contrast_slow_envelope_obstruction.md`.
The author also read the inherited AHO homogeneous degree-floor theorem
and does not reassert it as a new result:
`../2026-11-02-evening/copy_ancient_homogeneous_ornstein_uhlenbeck_gap.md`,
blob `deac493c48f58a4eedffa7ce84dcab077b2ead56`.
MPL is an explicit time-dependent classical-template estimate, with its
remaining rapid-shrink obligation displayed in MPL4. Independent review
is pending.
