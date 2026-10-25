# A martingale completion and the exact current-renormalization interface

Written by `/root/fresh_projected_mechanism`, 2026-10-25.

Status: author-checked auxiliary identities. The current product rule isolated
below is unproved. No projected absolute continuity or Holder theorem is
claimed. The spacetime convex-potential and monokinetic ideas are already
present in `convex_tomography_potential.md`, `moment_interaction.md`, and
`convex_osl_geometry_obstruction.md`; they are not claimed as new here.
The new bookkeeping is an all-sigma probability-law completion of the
first-large-jump killed law, followed by an exact bounded-score formula for
the missing product-rule defect.

## CCR1. Completing killed histories by free flight

Work in one spatial and velocity dimension with an actual full-class law.
Let tau_* be its first jump with magnitude greater than R_*. Stop immediately
before that jump, omit the killing jump, and then continue ballistically:

\[
 \bar V_t=\begin{cases}V_t,&t<\tau_*,\\V_{\tau_*-},&t\ge\tau_*,\end{cases}
 \qquad
 \bar X_t=X_0+\int_0^t\bar V_s\,ds.
 \tag{CCR1.1}
\]

No jump at tau_* is included. The initial velocity is bounded and the
initial position has finite first moment (bounded initial states suffice).
Before tau_* the velocity contains only the bounded symmetric increments.
Thus the completed velocity is the square-integrable martingale

\[
 \bar V_t=V_0+
 \int_0^t\int_{|w|\le R_*}\mathbf1_{\{s\le\tau_*\}}
 w\,(N-\nu)(ds,dw).
 \tag{CCR1.2}
\]

The stopping indicator is predictable. Independent small and large mark
regions have no simultaneous jumps, so including s=tau_* in CCR1.2 makes
no difference. Symmetry eliminates the compensator drift of the retained
increments. This formula is valid for every 0<sigma<2; it does not require
a first moment of the omitted large jumps.

The retained quadratic and fourth jump moments are bounded by constants
depending only on sigma,Lambda,R_*. Standard stopped polynomial identities
therefore give uniform second and fourth moments for bar V on [0,T], just
as in AEK, now for the completed probability law rather than a sublaw.

Let bar mu_t be the law of (bar X_t,bar V_t), and let mu_t be the original
surviving sublaw before tau_*. Then

\[
 \bar\mu_t=\mu_t+\eta_t,\qquad
 \eta_t(\mathbb R^2)=\mathbb P(\tau_*\le t)\le Qt,
 \quad Q=C_\sigma\Lambda R_*^{-\sigma}.
 \tag{CCR1.3}
\]

The completed law has elliptic small-jump dynamics on its live histories
and zero collision dynamics on its completed histories. It is NOT claimed
to have a lower ellipticity bound on the whole mixture. Its advantage is
that all mass and momentum losses of the killed sublaw are supplied by an
explicit positive free-flight sublaw of controlled total mass.

For every bounded smooth velocity test phi with bounded retained generator,

\[
 \partial_t m_\phi+\partial_x j_\phi=g_\phi,
 \tag{CCR1.4}
\]

where m_phi(dt,dx)=dt integral phi(v) bar mu_t(dx,dv),
j_phi(dt,dx)=dt integral v phi(v) bar mu_t(dx,dv), and

\[
 g_\phi(dt,dx)=dt\int L_{\le R_*}\phi(v)\,\mu_t(dx,dv).
 \tag{CCR1.5}
\]

The operator in CCR1.5 uses the actual live-history coefficient, or its
conditional average when a Markov coefficient is not assumed. No boundary
source is present in CCR1.4. In particular, putting phi=1 and phi=v gives
the exact source-free mass and momentum equations for the completed law.

## CCR2. The exact all-sigma convex physical potential

Define U(t,x)=E|bar X_t-x|. It is finite and locally Lipschitz. With m,j,q
the first three spatial moment measures of bar mu, smooth approximation of
absolute value and the martingale property give

\[
 D^2_{(t,x)}U
 =2\begin{pmatrix}q&-j\\-j&m\end{pmatrix}\succeq0.
 \tag{CCR2.1}
\]

For example, after smoothing absolute value in x, its first physical-time
derivative is E[bar V sign_epsilon(bar X-x)]. The velocity generator
annihilates this expression's linear velocity factor. Its second derivative
is E[bar V^2 sign_epsilon'(bar X-x)], giving the tt entry. The tx and xx
entries follow directly. The uniform second moment justifies the limits in
distributions. Positivity is the pointwise moment-matrix inequality.

Thus U is jointly convex in physical spacetime for all sigma in (0,2).
This completion avoids adding a signed killing correction to U_tt. Its
gradient and Hessian masses on fixed compact spacetime boxes are bounded
by the completed first and second moments.

The finite-moment extension of MI needed here is immediate but is made
explicit. After common spatial smoothing, let M_delta be the spatial
primitive of m_delta and set I_delta(t)=integral M_delta j_delta dx.
Then |I_delta(t)|<=E|bar V_t|, while the mass/momentum identities give
I_delta'=integral(m_delta q_delta-j_delta^2)dx. Spatial cutoff removal is
paid by the finite total q moment. Thus the determinant integral over
[0,T] is at most 2 sup_t E|bar V_t|, uniformly in delta. The Cauchy--Schwarz
and weak-L2 argument of MI2 then applies unchanged; bounded velocities are
not needed. Consequently, on
the singular part of its projected spacetime measure nu=m, the conditional
velocity law is a point mass delta_(u(t,x)). This is the existing MI
conclusion. COG shows that neither this conclusion nor CCR2.1 supplies a
countable OSL graph cover, and none is asserted here.

## CCR3. A bounded velocity score and its exact mixed defect

Convolve every moment and source in CCR1.4 by the same positive spatial
kernel phi_delta. Use a bounded smooth score phi(v), and put

\[
 m=m_{1,\delta},\quad j=j_{1,\delta},\quad u_\delta=j/m,
 \quad a=m_{\phi,\delta}/m,
\]
\[
 K=j_{\phi,\delta}-u_\delta m_{\phi,\delta},
 \qquad D=m_{\phi^2,\delta}-ma^2\ge0.
\]

All quantities below refer to this fixed delta. Where m>0, the exact
renormalized scalar equation is

\[
 \partial_t(ma^2)+
 \partial_x(u_\delta ma^2+2aK)
 =2a g_{\phi,\delta}+2K\partial_xa.
 \tag{CCR3.1}
\]

Subtracting it from the phi^2 equation gives

\[
 \partial_tD+
 \partial_x\big(j_{\phi^2,\delta}
                   -u_\delta ma^2-2aK\big)
 =g_{\phi^2,\delta}-2a g_{\phi,\delta}
       -2K\partial_xa.
 \tag{CCR3.2}
\]

This follows from the source-free mass equation and
m(partial_t+u_delta partial_x)a=g_(phi,delta)-partial_x K.
No derivative of a nonsmoothed conditional mean has been used.

For the retained live generator, the algebraic carré du champ is

\[
 \Gamma_\phi(t,y,v)=
 \int_{|w|\le R_*}[\phi(v+w)-\phi(v)]^2
            k(t,y,v,w)|w|^{-1-\sigma}\,dw\ge0.
 \tag{CCR3.3}
\]

Hence the source difference in CCR3.2 is exactly

\[
 \int\phi_\delta(x-y)\Gamma_\phi(t,y,v)d\mu_t(y,v)
 +2\int\phi_\delta(x-y)[\phi(v)-a(t,x)]
                   L_{\le R_*}\phi(v)d\mu_t(y,v).
 \tag{CCR3.4}
\]

Only the second term is a covariance error. Its absolute value is bounded
by C_phi sqrt(m D), since the live sublaw is dominated by bar mu and
L_(<=R*)phi is bounded. In particular it vanishes locally in integrated
absolute value when the completed law is entirely monokinetic and delta
goes to zero, by the usual positive-kernel/Lusin approximation argument
for conditional variances.

If phi is nondecreasing, then K>=0: it is m times the conditional covariance
of v and phi(v). Thus the only sign of the mixed term capable of absorbing
positive production in CCR3.2 is positive partial_x a, a rarefaction of
the score mean. There is nevertheless no bound here on its total positive
variation. Taking absolute values would reintroduce the unresolved
inverse-spatial-scale cost.

## CCR4. The precise unproved current product rule

Suppose, only to state the rigidity interface, that the entire completed
projected measure nu is singular. MI then gives bar mu=nu delta_u. Define
J=(1,u)nu. The bounded-score equations become

\[
 \operatorname{div}J=0,\qquad
 \operatorname{div}(\phi(u)J)=g_\phi,
\]

with g_phi absolutely continuous with respect to nu. If the corresponding
currents obeyed the product rule

\[
 \operatorname{div}(\phi(u)^2J)
       =2\phi(u)\operatorname{div}(\phi(u)J),
 \tag{CCR4.1}
\]

then CCR3.3--4 would force the nonnegative live production Gamma_phi to
vanish. Choosing a bounded strictly increasing smooth phi makes Gamma_phi
strictly positive at every finite live velocity, by the lower kernel bound
on any retained nonempty annulus. This would exclude positive live mass in
an entirely singular completed projected law.

CCR4.1 is not proved and is not an automatic rule for measure-valued
currents. Spatially smoothed CCR3.2 identifies its exact possible defect:
the limit of 2K partial_x a can carry the positive production. The known
finite-annulus trace constructions show why one cannot simply discard
transport derivatives of a receiving absolutely continuous component.
COG also forbids inferring a regular graph decomposition from convexity.

The completion in CCR1 is useful only as a controlled reference-law device.
Small total dead-history mass does not by itself make its posterior mass
small at every base; a valid maximal-ratio estimate is required before
discarding that contamination. No uniform-integrability conclusion follows
from the present identities without a new bound or structural theorem for
the current defect in CCR3.2.
