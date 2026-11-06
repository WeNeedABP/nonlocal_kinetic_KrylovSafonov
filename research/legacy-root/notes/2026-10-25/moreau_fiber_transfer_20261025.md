# Near-maximum velocity transfer for the spacetime envelope

**Scope and status.** Author-checked auxiliary lemmas, all dimensions and all
`0<sigma<2`. This does not prove the target estimate. It gives the concrete
same-spacetime-center transfer requested after the Moreau budgets. It uses the
matrix and envelope in `spacetime_moreau_budget_20261025.md`, frozen at
`1b39ea26e5d1f304a44197615226eef2483f4b09`. The full target and its hypotheses
remain those of `checkpoint.md`. No coefficient regularity is introduced.

## MFT1 — Precise setup

Write `sigma=2s` and normalize `0<=f<=1` on the original domain. A bounded
extension with the same range is used only to define a global supremum. All
contacts below, including the nearby center family, are assumed to lie in a
fixed interior classical region; the fixed upper scale `b` can be chosen to
ensure this on any fixed compact center region.

Use

\[
 \beta=1+\sigma/2,\qquad \gamma=1+\sigma,\qquad
 c=\frac{\beta^2+2\beta}{2\gamma},\qquad
 A_k=\begin{pmatrix}c k^\gamma I&k^\beta I\\
 k^\beta I&kI\end{pmatrix}.
\]

For a center `z=(t,x,v)` and contact `(S,Y,V)`, set

\[
 \tau=S-t,\quad \xi=Y-x-v\tau,\quad \omega=V-v,
 \quad \mathcal C_k(z;S,Y,V)
 =\frac{\tau^2}{2k^\sigma}
  +\frac12(\xi,\omega)^T A_k^{-1}(\xi,\omega),
\]

and

\[
 W_k(t,x,v)=\sup_{S,Y,V}\{f(S,Y,V)-\mathcal C_k(z;S,Y,V)\}.
 \tag{MFT1.1}
\]

In particular `0<=W_k<=1` on centers where the original point is available.
At a maximizing contact put

\[
 q=\tau/k^\sigma,\qquad p=(p_x,p_v)=A_k^{-1}(\xi,\omega).
\]

Stationarity in the original variables gives

\[
 T f(S,Y,V)=q+\omega\cdot p_x,
 \qquad
  \mathcal C_k=\tfrac12k^\sigma q^2+\tfrac12p^TA_kp.
 \tag{MFT1.2}
\]

Every maximizing contact obeys

\[
 \mathcal C_k\le 1-W_k(t,x,v).
 \tag{MFT1.3}
\]

The last inequality, which uses the upper bound on the original function,
will also give a useful intrinsic gradient estimate for the envelope.

## MFT2 — Transfer from a physical contact fiber to velocity centers

Fix a constant `R>0`. Assume

\[
 W_k(t,x,v)\ge1-\eta,\qquad 0\le\eta\le1,
 \tag{MFT2.1}
\]

and choose any maximizing physical contact `(S,Y,V)`. Define

\[
 N_{R\sqrt k}(S,Y,V)
  =\int_{|e|<R\sqrt k}
    \bigl(2f(S,Y,V)-f(S,Y,V+e)-f(S,Y,V-e)\bigr)_+
       |e|^{-d-\sigma}\,de,
 \quad E=k^{\sigma/2}N_{R\sqrt k}.
 \tag{MFT2.2}
\]

Then

\[
 \sup_{|v'-v|\le R\sqrt k/2}
   \bigl(1-W_k(t,x,v')\bigr)
 \le C_R(\eta+E)^{2/(d+2)}.
 \tag{MFT2.3}
\]

Constants depend only on `d,s,R` and the fixed compact localization; the
collision estimate in this lemma itself does not use the equation or the
kernel.

**Proof of the averaged estimate.** Since `f(S,Y,V)>=1-eta` and the mirror
receiver is at most one,

\[
 (1-f(S,Y,V+e)-2\eta)_+
 \le\bigl(2f(S,Y,V)-f(S,Y,V+e)-f(S,Y,V-e)\bigr)_+.
 \tag{MFT2.4}
\]

Use `(S,Y,V+e)` as a competitor for the center `(t,x,v+e)`. Its relative
variables are `(tau,xi-tau e,omega)`. The original contact cost is at most
`eta`, and the matrix scaling gives

\[
 |A_k^{-1/2}(-\tau e,0)|
 \le C\sqrt\eta\,|e|/\sqrt k.
\]

The quadratic cost difference is consequently at most
`C_R eta` whenever `|e|<=R sqrt k`. Therefore

\[
 1-W_k(t,x,v+e)\le1-f(S,Y,V+e)+C_R\eta.
\]

Integrating (MFT2.4), using
`|e|^{d+sigma}<=(R sqrt k)^{d+sigma}`, yields

\[
 \fint_{|e|<R\sqrt k}(1-W_k(t,x,v+e))\,de
 \le C_R(\eta+E).
 \tag{MFT2.5}
\]

**Intrinsic square-root Lipschitz bound.** Write
`D(v')=1-W_k(t,x,v')`. At almost every center where the envelope is
differentiable, any maximizing contact has

\[
 \nabla_{v'}W_k=\tau p_x+p_v.
\]

Its cost is at most `D(v')`, so matrix scaling gives

\[
 |p_v|\le C\sqrt{D(v')}/\sqrt k,
 \qquad |\tau p_x|\le C D(v')/\sqrt k.
\]

Since `0<=D<=1`,

\[
 |\nabla_{v'}D|\le C\sqrt D/\sqrt k.
 \tag{MFT2.6}
\]

Local Lipschitz continuity of the envelope follows directly from its
localized quadratic costs. Applying (MFT2.6) first to `sqrt(D+epsilon)`
on line segments and then sending `epsilon` to zero proves

\[
 |\sqrt{D(v_1)}-\sqrt{D(v_2)}|
 \le C|v_1-v_2|/\sqrt k.
 \tag{MFT2.7}
\]

If `D(v_0)=m` at a center in the inner half-ball, (MFT2.7) makes
`D>=m/4` on a ball of radius `c_R sqrt(mk)` contained in the outer ball.
Thus the normalized integral in (MFT2.5) is at least
`c_R m^{1+d/2}`. This proves (MFT2.3), including the case `eta+E=0` by
continuity.

## MFT3 — Equation-based bound and the improved far-tail repair

Assume the original full-class equation, or just the corresponding upper
extremal inequality, with essential source upper bound `H`. Fix an interior
velocity radius `r_0>0` so that the receivers with `|e|<r_0` remain in the
classical region. Take `R sqrt k<r_0`.

At the near-maximum contact in MFT2,

\[
 k^{\sigma/2}N_{R\sqrt k}
 \le C\{\eta^{1-\sigma/2}+\sqrt\eta+\eta
               +Hk^{\sigma/2}\}.
 \tag{MFT3.1}
\]

Here and below a harmless `eta k^{sigma/2} r_0^{-sigma}` is absorbed in
`C eta` for the fixed localization. In particular, the near-maximum estimate
does **not** require the additive `k^{sigma/2}` incurred by a rough
amplitude-only tail bound.

To verify this, the contact comparison and global bound give

\[
 (\delta_e^2 f)_+\le
  \min(C|e|^2/k,2\eta),
 \qquad
 k^{\sigma/2}P\le C\eta^{1-\sigma/2}.
 \tag{MFT3.2}
\]

Moreover (MFT1.2) and the contact cost bound imply

\[
 k^{\sigma/2}|Tf(S,Y,V)|\le C(\sqrt\eta+\eta).
 \tag{MFT3.3}
\]

For clarity about the essential norm and exterior values, at nearby ordinary
equation points split the jump integral at `r_0`. Its far part has the
continuous upper bound

\[
 L_{\ge r_0}f\le C\Lambda r_0^{-\sigma}(1-f).
 \tag{MFT3.4}
\]

Indeed each receiver is at most one. The local extremal operator of the
classical function is continuous, so the a.e. inequality

\[
 Tf\le \tfrac\Lambda2P_{r_0}-\tfrac\lambda2N_{r_0}
          +C\Lambda r_0^{-\sigma}(1-f)+H
 \tag{MFT3.5}
\]

extends to the contact point without evaluating an arbitrary representative
of `h` there and without assuming continuity of the exterior data. Combining
(MFT3.2)--(MFT3.5) proves (MFT3.1).

Consequently

\[
 \sup_{|v'-v|\le R\sqrt k/2}(1-W_k(t,x,v'))
 \le C_R\bigl(
    \eta^{1-\sigma/2}+\sqrt\eta+Hk^{\sigma/2}
            \bigr)^{2/(d+2)}.
 \tag{MFT3.6}
\]

All estimates have symmetric lower-envelope analogues upon replacing `f`
by `1-f`.

## MFT4 — What this transfers, and what remains missing

This is a genuine transfer from a negative collision gap at a physical
contact fiber to uniform velocity flatness of the **envelope at the original
spacetime center**. It uses no inverse contact Jacobian and no density of
forward occupation. At fixed `k`, the near-maximum square-root gradient
bound is the reason an averaged receiving deficit gives a pointwise bound.

The conclusion does not make the original function uniformly flat on a
spacetime neighborhood. Upper and lower spacetime envelopes can simultaneously
hide different rapidly alternating spatial phases at their respective
contacts. The function `sin(n x_1)` is a diagnostic for that geometric fact,
although it is not a target solution with uniformly bounded source. To use
MFT in an oscillation proof, one still needs an identity or propagation
principle retaining the equation through transitions between those contact
fibers. No such bridge is asserted here.
