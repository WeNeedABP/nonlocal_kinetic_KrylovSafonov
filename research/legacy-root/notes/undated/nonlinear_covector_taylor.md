# A second-order terminal bound for nonlinear velocity covectors

Version NCT1, 2026-10-24. **New auxiliary candidate, author reconstructed;
independent review requested.** This is a separate refinement of NPO1.
It preserves the frozen NPO proof and improves its nonlinear-phase
exponent when one additional spatial derivative is controlled. It is
uniform over the full kernel class for actual cutoff processes, but
does not establish arbitrary time-position occupation.

Use the actual process, bounded stopping rectangle D, velocity bound R,
and all structural assumptions of `nonlinear_phase_occupation.md`,
frozen `08972a5d854e4b7884cec3529deb61c41c15024b`. The only probabilistic
input is TAB1.1/TAB5.1 from `terminal_affine_barrier.md`, frozen
`6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9`, together with the exact
last-window displacement bound from TNG2. Its relevant consequence is

\[
 \mathbb P\{ |\xi\cdot X_t+\eta\cdot V_t-b|<r
                  \mid\mathcal F_s\}
 \le C\min\{1,(r^\sigma/[(t-s)|\eta|^\sigma])^\alpha\}
 \tag{NCT0.1}
\]

whenever eta is nonzero and xi,eta,b are fixed after conditioning at s.
The bound is uniform over xi,b and every starting phase point. The
exponent 0<alpha<1 is fixed structurally.

## NCT1 — Exact affine approximation of a nonlinear covector

Let a(t,x) in R^d and c(t,x) in R be deterministic Borel in (t,x),
C2 in x at each t, and satisfy, uniformly in t,x,

\[
 |a|\ge a_*>0,\qquad \|D_xa\|\le L_a,
\]

\[
 |a(t,x+y)-a(t,x)-D_xa(t,x)y|\le H_a|y|^2,
\]

\[
 |c(t,x+y)-c(t,x)-\nabla_xc(t,x)\cdot y|
                                      \le H_c|y|^2.
 \tag{NCT1.1}
\]

No bound on c, its first derivative, or the magnitude of a is needed
for this terminal estimate. The bound on D_xa is retained explicitly;
it pays a mixed displacement term below. No time derivative is used.

Fix a terminal t and 0<delta<=t, set s=t-delta, and condition on
the full past at s. On the event s<tau_D define

\[
 x_c=X_s+\delta V_s,\quad a_0=a(t,x_c),\quad c_0=c(t,x_c),
 \quad \xi=(D_xa(t,x_c))^TV_s+\nabla_xc(t,x_c).
\]

The frozen expression

\[
 F_{\rm aff}=a_0\cdot V_t+c_0+\xi\cdot(X_t-x_c)
 \tag{NCT1.2}
\]

is a deterministic affine functional of the terminal state under
this conditional law. Its velocity covector a_0 has length at least
a_*. The spatial covector may be large; NCT0.1 is uniform over it.

Put `Delta X=X_t-x_c`, `Delta V=V_t-V_s`, and
`S=sup_(s<=u<=t)|V_u-V_s|`. On terminal survival, |V_t|<=R and
|V_s|<=R. Taylor's formula gives the exact error bound

\[
 |a(t,X_t)\cdot V_t+c(t,X_t)-F_{\rm aff}|
 \le (R H_a+H_c)|\Delta X|^2
                  +L_a|\Delta X|\,|\Delta V|.
 \tag{NCT1.3}
\]

To check the mixed term, expand a and c at x_c. The linear spatial
term from a is `(D_xa Delta X) dot V_t`; NCT1.2 retains its part
with V_s, and their difference is
`(D_xa Delta X) dot (V_t-V_s)`. It must not be discarded.

Exact transport gives |Delta X|<=delta S and |Delta V|<=S.
Since delta<=1, NCT1.3 is bounded by

\[
 C_0\delta S^2,\qquad C_0=R H_a+H_c+L_a.
 \tag{NCT1.4}
\]

The coefficient derivatives are Borel by difference quotients, so all
frozen quantities are measurable. When the process is already killed
at s the desired survival event is empty and no approximation is used.

## NCT2 — Terminal and integrated nonlinear slab bounds

The centered velocity maximal tail satisfies

\[
 \mathbb P\{S>L\mid\mathcal F_s\}
          \le C\min\{1,\delta L^{-\sigma}\}.
\]

For C_0>0 take `L=(r/(C_0 delta))^(1/2)`. On the complement, the
nonlinear slab of radius r implies the affine slab of radius 2r.
Combining NCT0.1 with that maximal tail, and then averaging, gives

\[
 \mathbb P\{t<\tau_D,
       |a(t,X_t)\cdot V_t+c(t,X_t)|<r\}
 \le C r^{\sigma\alpha}\delta^{-\alpha}
       +C C_0^{\sigma/2}
                  \delta^{1+\sigma/2}r^{-\sigma/2}.
 \tag{NCT2.1}
\]

The survival event is used only to justify the deterministic remainder
bound. It does not change the future law in either probabilistic
estimate. In particular no tail estimate under conditioning on future
survival is asserted. If C_0=0, the remainder is zero and only the
affine estimate is needed.

Define

\[
 b_2=\frac{\sigma(2\alpha+1)}{2+\sigma+2\alpha},
 \qquad
 \kappa_2=\frac{\sigma\alpha(1+\sigma)}
                         {2+\sigma+2\alpha}>0.
 \tag{NCT2.2}
\]

With delta=`r^b2`, the two powers in NCT2.1 agree:

\[
 \sigma\alpha-\alpha b_2
      =(1+\sigma/2)b_2-\sigma/2=\kappa_2.
\]

Thus for t>=r^b2 the terminal survival probability is at most
C r^kappa2. For t>=tau_0>0 this extends to every 0<r<=1 with a
constant additionally depending on tau_0. Moreover

\[
 b_2-\kappa_2
    =\frac{\sigma[1+\alpha(1-\sigma)]}
                  {2+\sigma+2\alpha}>0,
\]

since alpha<1 and sigma<2. Removing the initial layer t<r^b2 and
integrating the terminal estimate proves, for T<=1,

\[
 \boxed{\quad
 \mathbb E\int_0^{T\wedge\tau_D}
 1_{\{|a(t,X_t)\cdot V_t+c(t,X_t)|<r\}}dt
       \le C r^{\kappa_2}.
 \quad}
 \tag{NCT2.3}
\]

All constants are uniform in the microscopic cutoff, coefficient
oscillations, starting state in D, and temporal oscillation of a,c.
They depend on a_*,R,L_a,H_a,H_c and the structural parameters.

## NCT3 — Consequence for C3 scalar phases and exact limitation

Suppose the phase psi in NPO2 is C3, all its first, second and third
derivatives on the relevant strip are bounded, and
`|grad_x psi|>=a_*>0`. Set `a=grad_x psi` and `c=psi_t`.
Then NCT1.1 holds with constants controlled by those derivative
bounds. In particular the resonance estimate NPO2.3 is valid with
kappa_2 in place of kappa.

The bounded-primitive proof NPO2 and its conditional square-function
argument NPO3 therefore give the same conclusions with

\[
 \eta_2=\frac{\kappa_2}{\kappa_2+\max\{2,1+\sigma\}}.
 \tag{NCT3.1}
\]

This improves the preceding exponent strictly: subtracting
`kappa=sigma^2 alpha/(1+sigma+alpha)` from kappa_2 has the positive
numerator `sigma alpha[1+alpha(1-sigma)]` after taking the common
positive denominator. The gain comes from a full affine terminal
approximation rather than only a frozen constant covector; it does
not come from differentiating the kernel or assuming a closed phase.

The receiving sets remain scalar phase-image sets. The bound does
not apply to arbitrary subsets of time-position space. The positive
mixed Taylor term in NCT1.3 is retained, the first spatial derivative
of a is controlled, and no higher-order or gradient-independent
nonlinear claim is made. Full projected occupation and the original
Hölder problem remain open.
