# Pointwise scale budgets from a spacetime Moreau envelope

Version SMB1, 2026-10-25. **Complete auxiliary candidate; self-checked,
whole review requested.** This strengthens the center-averaged budget in
`moreau_contact_budget_20261025.md` (frozen
`4ce786bebe89eeb2e6cb79a6a9273a148d2ffe5c`) to a budget at every fixed
interior center by including time in the regularization. It is not a
Holder proof. Root independently suggested the same extension while
this derivation was being written; the shared provenance is recorded.

## SMB1 — Definition and contact identities

Use the matrix A_kappa, its increasing extension for kappa>=b, and
the constants beta,gamma,c of MCB1. Normalize |f|<=1. Extend f
boundedly outside the original time-position domain only for the
definition of envelopes. Fix a compact interior set of centers and
choose b sufficiently small that all contacts for kappa<=b stay in
a larger compact equation region.

At a fixed center z_0=(t,x,v), use Galilean displacement coordinates

\[
 \tau=s-t,\qquad \xi=y-x-v(s-t),\qquad \omega=w-v.
\]

For h>=b extend the positive time variance h^sigma monotonically in
any way; retaining h^sigma itself is sufficient. Define

\[
 W_\kappa(t,x,v)=\sup_{s,y,w}
 \left[f(s,y,w)-\frac{(s-t)^2}{2\kappa^\sigma}
 -\frac12(\xi,\omega)^T A_\kappa^{-1}(\xi,\omega)\right].
                                                               \tag{SMB1.1}
\]

For a contact (s,y,w), the cost is at most 2. Hence
|tau|<=2kappa^(sigma/2), |omega|<=2sqrt(kappa), and
|xi|<=2sqrt(c)kappa^((1+sigma)/2). These are the exact intrinsic
displacement bounds. In ordinary coordinates y-x=v tau+xi, which
also tends uniformly to zero on a compact center set. Thus all
contacts are interior when b is sufficiently small.

Write

\[
 q=\tau/\kappa^\sigma,\qquad
 p=(p_x,p_v)=A_\kappa^{-1}(\xi,\omega).
\]

Stationarity with respect to the original variables (s,y,w) gives,
at **every** contact,

\[
 f_s=q-v\cdot p_x,\quad\nabla_yf=p_x,\quad
 \nabla_wf=p_v,
\]

and therefore

\[
 Tf(s,y,w)=q+(w-v)\cdot p_x
          =q+p^TBA_\kappa p.                     \tag{SMB1.2}
\]

At fixed center, W_kappa is bounded, nondecreasing, and locally
Lipschitz for kappa>0. At almost every kappa its derivative exists.
Every maximizing branch then has the same derivative, so

\[
 \partial_\kappa W_\kappa
 =\frac\sigma2\kappa^{\sigma-1}q^2
       +\frac12p^TA'_\kappa p.                  \tag{SMB1.3}
\]

This follows by the one-dimensional envelope theorem, or directly:
the objective for a fixed maximizing (s,y,w) touches W from below
as a function of kappa; when W is differentiable, their derivatives
coincide. No differentiability of W in its center variables and no
inverse-Jacobian property are required.

Combining SMB1.3 with MCB1.2 yields, for 0<a<b,

\[
 \int_a^b[\kappa^\sigma q^2+p^TA_\kappa p]
                             \frac{d\kappa}{\kappa}\le C.
                                                               \tag{SMB1.4}
\]

All formulas permit any contact selection at the full-measure set
of differentiability scales. Quantities can equivalently be bounded
by the measurable envelope-derivative majorants below.

## SMB2 — Positive collision and absolute transport at every center

Let P_kappa be the integral of (delta_l^2 f(s,y,w))_+ against
|l|^(-d-sigma)dl at a contact. Changing only the receiving velocity
does not change tau or xi. Consequently its quadratic penalty block
is exactly (A_kappa^(-1))_vv. For h>=kappa, the entire spacetime
penalty decreases, including its time part. The two-competitor
argument of MCB2 therefore applies without change:

\[
 P_\kappa\le C\int_{4\kappa}^{\infty}
       [W_h-W_\kappa]^{1-\sigma/2}h^{-1-\sigma/2}\,dh.
                                                               \tag{SMB2.1}
\]

For L=log(b/a)>=1, the monotonicity/telescoping argument of MCB3
gives the pointwise center bound

\[
 \int_a^b\kappa^{\sigma/2}P_\kappa
                       \frac{d\kappa}{\kappa}\le C L^{\sigma/2}.
                                                               \tag{SMB2.2}
\]

At the same center, SMB1.2, the block scaling in MCB4.3, and
Cauchy--Schwarz imply

\[
 \begin{aligned}
 \int_a^b\kappa^{\sigma/2}|Tf(s_\kappa,y_\kappa,w_\kappa)|
                                  \frac{d\kappa}{\kappa}
 &\le\int_a^b\kappa^{\sigma/2}|q|\frac{d\kappa}{\kappa}
            +C\int_a^bp^TA_\kappa p\frac{d\kappa}{\kappa}\\
 &\le C\sqrt L+C.                                \tag{SMB2.3}
 \end{aligned}
\]

The transport estimate is an algebraic regularization bound for
bounded f at its selected contacts. It does not itself use the PDE.

## SMB3 — The full-kernel negative collision budget

Let N_kappa denote the negative centered-difference integral at the
same original contact. The pointwise repaired extremal inequality
MCB4.2 applies at every contact, including when h is controlled only
in essential norm and the exterior velocity values are only
measurable:

\[
 N_\kappa\le C P_\kappa+C(1+H)
                         -\frac2\lambda Tf(s_\kappa,y_\kappa,w_\kappa).
\]

Integrating and using SMB2 gives, at **every fixed center**,

\[
 \int_a^b\kappa^{\sigma/2}(P_\kappa+N_\kappa)
                           \frac{d\kappa}{\kappa}
 \le C\left[L^{\sigma/2}+\sqrt L+1
                       +(1+H)b^{\sigma/2}\right].\tag{SMB3.1}
\]

The same estimate holds for the lower-envelope contacts, by applying
the construction to -f. All constants depend only on structural
parameters and the fixed interior geometry, not on derivatives of f
or coefficient oscillation.

Thus the average normalized full collision over L logarithmic scales
tends to zero uniformly, at rate at least a constant times
L^(-min(1-sigma/2,1/2)), with the displayed lower-order terms. Both
the transport value and intrinsic displacement energy can be
included in the same good-scale selection. This is a pointwise
statement about the chosen center, not a uniform statement that
every scale is good.

## SMB4 — Near-maximum contacts and the exact geometric limitation

Suppose W_kappa(z_0)>=1-eta. Every contact has f>=1-eta and cost at
most eta. Hence its intrinsic displacement energy satisfies

\[
 \kappa^\sigma q^2+p^TA_\kappa p\le2\eta.
\]

Since W_h<=1, SMB2.1 directly gives

\[
 \kappa^{\sigma/2}P_\kappa\le C\eta^{1-\sigma/2},
 \qquad
 \kappa^{\sigma/2}|Tf|\le C(\sqrt\eta+\eta).
\]

The equation therefore bounds the normalized negative collision by

\[
 \kappa^{\sigma/2}N_\kappa
 \le C\left(\eta^{1-\sigma/2}+\sqrt\eta+\eta
                         +(1+H)\kappa^{\sigma/2}\right).
                                                               \tag{SMB4.1}
\]

This makes the original contact fiber nearly high in weighted
velocity average at the sqrt(kappa) scale. It does not give uniform
flatness of that entire fiber, nor closeness of arbitrary receiving
spacetime fibers.

A large envelope value does spread to nearby envelope centers:
retain its maximizing original point as a competitor and compare
the two explicit penalties. On a center neighborhood whose
intrinsic radius is O(sqrt(eta)), the same point still gives an
envelope value 1-O(eta). The normalized neighborhood size then
depends on eta, even though it is independent of kappa. No
unquantified passage from this center neighborhood to a comparable
set of original contact points is legitimate.

### Required stress test

The family f_n(t,x,v)=sin(n x_1), while it is not a bounded-source
target solution, demonstrates why the contact budgets alone cannot
be called regularity. At scales above its spatial period, upper
contacts can lie near maxima and lower contacts near minima, with
very small transport values and zero velocity collision at exact
peaks. The large equation defect sits in the transitions between
those contacts. A proof must use the full equation to retain that
transition information; simply juxtaposing the two good-contact
budgets is insufficient. The all-contact construction KABP5 gives
the related rigorous obstruction to a contact-only projected ABP
principle.

The next obligation is therefore an identity or comparison that
tracks contact-map motion, contact switching, or the equation in the
transition region. No such transfer has been proved in this note,
and the unrestricted Holder estimate remains unresolved.
