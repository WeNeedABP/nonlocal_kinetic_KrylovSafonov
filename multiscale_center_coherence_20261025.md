# Center coherence and a true-path variance interaction budget

Version MSC1, 2026-10-25. **Auxiliary results, author checked.** These
interfaces supplement MCT/AEK. They do not assert that low-variance tails
occupy most of the actual law, and do not prove projected uniform
integrability or the target Holder estimate.

Dependencies inspected: `mollified_center_tracking_20261025.md`, frozen
`4c10b689f038f73288ea71503d1bb380ad4a712b`, and
`annular_emission_killing_20261025.md`, frozen
`3e2254f152fd76fda190aa4555fab72b8859bea8`.

## MSC1 — Adjacent positive smoothing kernels give comparable posteriors

Let mu be a nonzero finite measure on(x,v) in R times R with finite second
velocity moment. Write m for its spatial marginal. Fix p>1/2 and the
normalized probability kernels

    phi_delta(z)=c_p delta^(-1)(1+z^2/delta^2)^(-p).

At any x, define the posterior probability

\[
 dP_{\delta,x}(y,v)
     ={\phi_\delta(x-y)\,d\mu(y,v)\over m_\delta(x)},
 \quad m_\delta=m*\phi_\delta,
 \quad u_\delta=E_{\delta,x}v,
 \quad S_\delta=E_{\delta,x}(v-u_\delta)^2.
\]

For B>=1,

\[
 B^{1-2p}\le{\phi_\delta(z)\over\phi_{B\delta}(z)}\le B
                       \quad(z\in\mathbb R).
\]

The same inequalities hold for m_delta/m_(Bdelta). Hence, with
R_B=B^(2p), the Radon–Nikodym ratio of the two posteriors lies in
[R_B^(-1),R_B]. Applying this comparison to(v-u_(Bdelta))^2 gives

\[
 S_\delta+|u_\delta-u_{B\delta}|^2
          \le R_B S_{B\delta}.                    \tag{MSC1.1}
\]

Reversing the roles of the two probability measures also yields
S_(Bdelta)<=R_B S_delta and
|u_delta-u_(Bdelta)|^2<=R_B S_delta. No spatial density, regularity of
the raw conditional mean, or positive lower mass bound is required.

## MSC2 — A low-variance geometric tail has a common center

Let r_j=r_0 q^(-j), q>1, and delta_j=L r_j^(1+sigma), with fixed L>0.
Then delta_j/delta_(j+1)=B=q^(1+sigma). At a fixed(t,x), suppose

\[
 S_{\delta_j}(t,x)\le\zeta^2r_j^2
                       \quad\hbox{for every }j\ge j_0.
                                                        \tag{MSC2.1}
\]

By MSC1,

    |u_(delta_(j+1))-u_(delta_j)|<=sqrt(R_B) zeta r_j.

The geometric series converges. Thus there is a common center u_*(t,x)
such that

\[
 |u_{\delta_j}(t,x)-u_*(t,x)|
       \le {\sqrt{R_B}\over1-q^{-1}}\zeta r_j.
                                                        \tag{MSC2.2}
\]

For a finite chain j_0<=j<=N the same bound holds with u_*=u_(delta_N),
provided MSC2.1 holds for j_0<=j<N. The assertion is pointwise in(t,x).
It neither assumes nor proves coherence at different times, and it does
not identify u_* with a raw conditional mean without a separate
differentiation argument.

Suppose at an observation point an emitted segment in shell j satisfies

    a r_j<=|V-u_(delta_j)(t,X)|<=b r_j,

with0<a<b<qa. Under MSC2.1 its distance from the SAME center u_* lies in
[(a-Czeta)r_j,(b+Czeta)r_j]. If zeta is small enough that

    a-Czeta>0,    b+Czeta<q(a-Czeta),

these annuli are disjoint over j. Thus the scale part of AEB's
last-anchor counting is recovered on such a low-variance tail, even
though the individual shell centers used different smoothing scales.
The complement of that tail is not discarded.

## MSC3 — Deterministic multiplicity costs normalized center variation

There is a useful version without an all-tail assumption. For arbitrary
real centers u_0,...,u_N, fixed V, and radii r_j=r_0q^(-j), let an index j
be active if

    a r_j<=|V-u_j|<=b r_j,

where0<a<b<qa. Put

\[
 E_N=\sum_{j=0}^{N-1}{|u_{j+1}-u_j|^2\over r_j^2}.
\]

Then the number of active indices is at most

\[
 1+{E_N\over(a-b/q)^2(1-q^{-2})}.                \tag{MSC3.1}
\]

To prove this, take consecutive active indices j<k. The triangle
inequality gives

    |u_k-u_j|>=a r_j-b r_k>=(a-b/q)r_j.

On the other hand, Cauchy–Schwarz gives

\[
 |u_k-u_j|^2
 \le\left(\sum_{l=j}^{k-1}{|u_{l+1}-u_l|^2\over r_l^2}\right)
                       {r_j^2\over1-q^{-2}}.
\]

Each gap between successive active indices therefore uses at least
(a-b/q)^2(1-q^(-2)) of the energy. These index intervals are disjoint,
which proves MSC3.1.

For the actual smoothing centers, MSC1 gives the weaker but explicit

\[
 E_N(t,x)\le R_B\sum_{j=0}^{N-1}
                      {S_{\delta_j}(t,x)\over r_j^2}.
                                                        \tag{MSC3.2}
\]

Keeping the actual center increments can be much sharper: a nonzero
conditional variance may coexist with exactly constant smoothing
centers. No bound on E_N uniform in N has been proved here.

## MSC4 — A two-copy interaction controls variance on the original path

Let(X,V) be an actual kinetic process with dX=Vdt, whose velocity before
killing is a zero-drift martingale with bounded jump size and the finite
moment bounds needed below. Kill at a rate0<=kappa(t,x,v)<=Q, and let
mu_t be its unnormalized surviving law. This includes the large-jump
killing family in AEK. Write

    M_1(t)=integral |v| dmu_t,   ||mu_t||<=1.

The first two moment equations and the finite fourth-moment localization
in AEK justify the linear-velocity tests used here. Equivalently, one may
first use bounded velocity stopping and then pass with those moment bounds.

Define

\[
 \Theta_\delta(z)=\int_{-\infty}^z\phi_\delta(s)\,ds-\tfrac12,
 \quad |\Theta_\delta|\le\tfrac12,
 \quad\Theta_\delta'=\phi_\delta.
\]

Take two independent copies and stop the pair at the first killing.
Its surviving law at time t is mu_t tensor mu_t. For

    H_delta(x,v,y,w)=Theta_delta(x-y)(v-w),

the martingale velocity generator vanishes: H_delta is linear in each
velocity and X has no jumps. Its transport derivative is

    (v partial_x+w partial_y)H_delta
                =phi_delta(x-y)(v-w)^2.

The pair killing rate is kappa(x,v)+kappa(y,w). Consequently, with
I_delta(t)=integral H_delta d(mu_t tensor mu_t),

\[
 \begin{split}
 I_\delta(T)-I_\delta(0)
 ={}&\int_0^T\iint\phi_\delta(x-y)(v-w)^2
                                  d\mu_t(x,v)d\mu_t(y,w)\,dt\\
 &-\int_0^T\iint(\kappa(x,v)+\kappa(y,w))H_\delta
                                  d\mu_t(x,v)d\mu_t(y,w)\,dt.
 \end{split}                                          \tag{MSC4.1}
\]

The killing term is signed and has not been discarded. Since
|I_delta(t)|<=M_1(t), its magnitude is bounded by2Q integral M_1(t)dt.
Thus

\[
 \int_0^T\iint\phi_\delta(x-y)(v-w)^2d\mu_td\mu_t\,dt
 \le M_1(T)+M_1(0)+2Q\int_0^TM_1(t)\,dt=:\mathcal B_T.
                                                        \tag{MSC4.2}
\]

This bound is uniform in delta and in the original small-jump cutoff.
The posterior variance identity at the original position x gives exactly

\[
 \begin{split}
 &\iint\phi_\delta(x-y)(v-w)^2d\mu_t(x,v)d\mu_t(y,w)\\
 &\qquad=\int m_\delta(t,x)
          [(v-u_\delta(t,x))^2+S_\delta(t,x)]\,d\mu_t(x,v).
 \end{split}                                          \tag{MSC4.3}
\]

Combining these identities yields the true-path budget

\[
 \boxed{\quad
 E\int_0^{T\wedge\tau_*}
    m_\delta(t,X_t)
    [(V_t-u_\delta(t,X_t))^2+S_\delta(t,X_t)]\,dt
             \le\mathcal B_T.
 \quad}                                               \tag{MSC4.4}
\]

There is no replacement of the actual path by a spatially shifted law.
The density weight m_delta is essential. The bound alone does not imply
an unweighted variance estimate at arbitrary changing smoothing scales.

## MSC5 — What the weighted budget can and cannot pay for

For fixed positive M,r,zeta, MSC4 gives the immediate estimate

\[
 E\int_0^{T\wedge\tau_*}
 1_{\{m_\delta(t,X_t)\ge M,\ S_\delta(t,X_t)\ge\zeta^2r^2\}}\,dt
                   \le {\mathcal B_T\over M\zeta^2r^2}.
                                                        \tag{MSC5.1}
\]

At adjacent scales, it also bounds the normalized center increment on
the high-density event:

\[
 E\int_0^{T\wedge\tau_*}
 1_{\{m_{\delta_j}\ge M_j\}}
 {|u_{\delta_{j+1}}-u_{\delta_j}|^2\over r_j^2}(t,X_t)dt
             \le {R_B\mathcal B_T\over M_jr_j^2}.
                                                        \tag{MSC5.2}
\]

The right sides are not summable over arbitrary scales without an actual
quantitative density/scale relation. Such a relation is not supplied by
the statement that a receiving spacetime set has small Lebesgue measure.
Likewise MSC2 does not assert that actual paths have low variance at every
kinetic smoothing scale. These remain the multiscale obligations.

The new interfaces are therefore precise but conditional in their use:
low-variance tails give a common center, arbitrary annular multiplicity
costs normalized center variation, and actual high-density variance has
a uniform two-copy budget. Closing expansion against later compression
or proving projected occupation requires an additional argument.
