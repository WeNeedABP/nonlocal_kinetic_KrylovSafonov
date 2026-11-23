# Native stochastic envelope laws with a Brownian velocity center

Date: 2026-11-04. Author: /root/core_response.
Abbreviation: NSE. Status: auxiliary construction candidate; independent
audit requested. Its spatial-overlap obligation is explicitly open.

Inputs: NCI, NED, NET (including its corrected finite-radius Borel-tail
passage), and SCL. The construction is for one fixed horizon \([0,1]\).
It gives actual new laws selected from the SAME native potentials,
with an \(O(\alpha)\) contact-curvature budget and a common x-only
decoder of asymptotically vanishing risk. Their transport velocity is
a selected envelope maximizer, not the Brownian center. Thus neither
FDR nor the ordinary kinetic diffusion Krylov theorem applies directly.

## NSE1. Confined native potentials and envelopes

Use SCL with \(H=1\). For \(i=0,1\), set
\[
F_{n,i}=(2i-1)W_n-K\alpha\Psi,\qquad
M_{n,i}(t)=\sup_{x,v}F_{n,i}(t,x,v),
\]
where the same structural confinement is used for both labels.
On a slow native diagonal, SCL gives
\[
M_{n,i}(t)\ge i-C\alpha,\qquad
\sup_t[M_{n,i}(t)-M_{n,i}(0)]\le C\alpha,
\qquad
|(T+L_{k_n})F_{n,i}|\le C\alpha
\tag{NSE1}
\]
on valid sources. The upper range is globally confined; maxima and
each fixed contact compact lie inside the classical native region
after \(n\) is large.

Fix one number \(b>0\), independent of \(\alpha,n\), and put
\[
B=b\alpha,\qquad
G_{n,i}(t,x,c)=\sup_v
 \{F_{n,i}(t,x,v)-B|v-c|^2\},\qquad
D_{n,i}=M_{n,i}-G_{n,i}\ge0.
\tag{NSE2}
\]
At a maximizing velocity \(v\),
\[
B|v-c|^2\le D,\qquad
M-F(t,x,v)\le D,
\tag{NSE3}
\]
and
\[
\delta_w^2F(t,x,v)\le2\min(B|w|^2,D).
\tag{NSE4}
\]
Consequently, for \(q=1-\sigma/2\in(0,1)\),
\[
P(t,x,v):=\int(\delta_w^2F)_+\,\nu(dw)
\le C B^{\sigma/2}D^q.
\tag{NSE5}
\]
These bounds hold for every active winner.

For a fixed finite receiving radius, let
\[
N_R(t,x,v)=\int_{|w|\le R}(\delta_w^2F)_-\,\nu(dw).
\]
The original source and row bounds imply at each classical contact
\[
TF(t,x,v)\ge
\frac{\lambda}{2}N_R(t,x,v)
-CB^{\sigma/2}D^q-C\alpha.
\tag{NSE6}
\]
If the source is only essential, use NET's finite-radius Pucci passage.
On a localized contact compact, choose the continuous receiving radius
at least \(\max(R,\sqrt{D/B})\), and discard the Borel negative far tail.
The positive tail is bounded by
\(C D R_0^{-\sigma}\le C B^{\sigma/2}D^q\).
This does not evaluate an exceptional original-row value at a contact.

## NSE2. The exact Gaussian center step

The envelope is semiconvex in \(c\), with lower Hessian bound \(-2BI\).
No differentiability is needed for the following stronger finite-step
inequality. Using any active \(v\) as a competitor at \(c+\xi\),
\[
G(t,x,c+\xi)\ge
G(t,x,c)+2B(v-c)\cdot\xi-B|\xi|^2.
\tag{NSE7}
\]
If \(\xi\) is an independent centered Gaussian with covariance \(2hI\),
then
\[
E[G(t,x,c+\xi)\mid\text{past}]\ge G(t,x,c)-2dBh.
\tag{NSE8}
\]
This is the only second-order center estimate used. In particular no
unproved Itô formula for a nonsmooth joint envelope is inserted.

## NSE3. Adapted split-step construction

Work first with a fixed native field \(n\), a compact source
localization, and a mesh \(h\). Let \(C_0=0\) for BOTH labels and
\(X_0=x_i\), the corresponding original spatial anchor.

At mesh time \(t_j\), choose a measurable active winner \(v_j\) of
\(G(t_j,X_j,C_j)\). Move spatially along the constant velocity \(v_j\)
for time \(h\), retaining \(C_j\). The exact competitor
\(F(t_j+h,X_j+hv_j,v_j)-B|v_j-C_j|^2\), Taylor's formula on the fixed
classical compact, and NSE6 give
\[
G(t_j+h,X_j+hv_j,C_j)-G(t_j,X_j,C_j)
\ge h\{\lambda N_R(t_j,X_j,v_j)/2
-CB^{\sigma/2}D_j^q-C\alpha\}+o(h).
\tag{NSE9}
\]
For fixed field and localization the remainder is uniform, and its
sum tends to zero as the mesh tends to zero.

Now add an independent Gaussian increment
\(\xi_j=\sqrt2(\mathcal B_{t_{j+1}}-\mathcal B_{t_j})\)
to the center. The active winner used for NSE7 at this second step
may differ from the first winner. Conditional expectation NSE8 is
all that is required. The spatial motion uses the first winner;
no equality of these two selections is assumed.

The center can be interpolated as the actual continuous Brownian path
\(C_t=\sqrt2\mathcal B_t\); only its grid values enter the discrete
spatial selection. The discrepancy between the frozen center and
this interpolation vanishes uniformly on compact time intervals as
the mesh tends to zero.

At the initial anchor velocity \(v_i\), a competitor in NSE2 gives
\[
D_0\le M_i(0)-F_i(0,x_i,v_i)+B|v_i|^2\le C_b\alpha.
\tag{NSE10}
\]
Thus the same initial center \(C_0=0\) works for the two labels.
No individual-velocity purity outside the original anchors is needed
for this construction.

## NSE4. Uniform height and curvature budgets

Stop at a compact source exit and freeze the height variable there.
The global maximum increments at any such stopping index are bounded
above by \(\sup_t(M_i(t)-M_i(0))\le C\alpha\).
Summing NSE8--9 and taking expectations gives
\[
E D_{t\wedge\tau}
+\frac{\lambda}{2}E\!\sum_{t_j<t\wedge\tau}hN_R(t_j,X_j,v_j)
\le C_b\alpha
+C B^{\sigma/2}\int_0^t(E D_{s\wedge\tau})^q\,ds+o(1).
\tag{NSE11}
\]
Concavity gives \(E D^q\le(ED)^q\); nonnegativity permits the stopped
height to dominate the alive contribution. The Gaussian loss
\(2dBt\) is included in \(C_b\alpha\).

Divide by \(\alpha\). Since \(B^{\sigma/2}\alpha^q=b^{\sigma/2}\alpha\),
the resulting sublinear integral inequality has structural bounded
solutions on \([0,1]\). The discrete Bihari argument, or the elementary
bound \(y^q\le1+y\), yields
\[
\sup_{t\le1}E D_{t\wedge\tau}\le C_b\alpha,\qquad
E\!\sum_{t_j<\tau}h N_R(t_j,X_j,v_j)\le C_b\alpha.
\tag{NSE12}
\]
The constant is independent of the mesh, receiving radius, native index,
and localization. NSE5 also gives
\[
E\!\sum_{t_j<\tau}h P(t_j,X_j,v_j)\le C_b\alpha.
\tag{NSE13}
\]
All these are estimates on the actual constructed split-step law.

## NSE5. Removal of localization and the actual limiting law

The phase localization can be based on \(X,C\), not on a pointwise
bound for every selected velocity. At fixed \(\alpha\), a compact
\((t,x,c)\) set has all envelope winners in one finite velocity compact:
the global upper confinement and the quadratic penalty exclude far
velocities, while one local competitor supplies a lower value.
This compact is independent of large native \(n\). Thus sufficiently
large \(n\) places every relevant source and fixed receiver inside its
classical domain.

NSE3 and NSE12 imply, before stopping,
\[
E\int_0^1\int|v-C_t|^2\,\mu_t(dv)\,dt\le C_b,\qquad
E\int_0^1\int|v|^2\,\mu_t(dv)\,dt\le C_b,
\tag{NSE14}
\]
where at the mesh level \(\mu_t=\delta_{v_j}\).
The Brownian maximal second moment and
\(\sup_t|X_t-X_0|^2\le\int_0^1|v_t|^2dt\) give a uniform second-moment
bound for the spatial maximum. Hence exiting an \((X,C)\) ball of
radius \(R\) has probability at most \(C_b/R^2\), up to vanishing mesh
overshoots. The velocity winner need not have a uniform supremum
bound for this argument.

Pass first through mesh refinement on fixed localizations, then through
the native compact limit at fixed \(\alpha\), and finally through
increasing localizations. The \(L^2\) velocity bound makes the spatial
paths tight in the continuous topology. Retain the probability-valued
velocity occupation measure. Its first moments are uniformly
integrable, and its limit is supported on the closed active graph of
the limiting envelope on each compact.

The resulting actual law satisfies
\[
C_t=\sqrt2\mathcal B_t,\qquad
X_t=x_i+\int_0^t\!\int v\,\mu_s(dv)\,ds,
\qquad
\operatorname{supp}\mu_t
\subset\operatorname*{argmax}_v
 \{F_{\alpha,i}(t,X_t,v)-B|v-C_t|^2\}
\tag{NSE15}
\]
for almost every time. Brownian martingale identities pass against
retained past-cylinder tests, so \(C\) remains Brownian relative to the
joint retained filtration. This is not an independently fitted phase
law.

The envelopes and maxima converge locally uniformly at fixed alpha,
by the common compactness of their active sets. For curvature, pass
first through finite annuli, where local uniform convergence suffices,
then use nonnegativity and monotone convergence at the inner and outer
radii. This gives on the law NSE15
\[
\sup_{t\le1}E D_{\alpha,i}(t,X_t,C_t)\le C_b\alpha,
\]
\[
E\int_0^1\!\int\!\int
|\delta_w^2F_{\alpha,i}(t,X_t,v)|
       \,\nu(dw)\,\mu_t(dv)\,dt\le C_b\alpha.
\tag{NSE16}
\]
For the positive part the direct contact bound NSE5 also applies.
No singular derivative of the limiting profile is passed separately.

The construction selects a viable Euler/Young-measure limit.
It does NOT assert existence of a particular unique feedback
\(v=\beta(t,x,c)\), nor that every solution of the corresponding
convexified differential inclusion enjoys the height inequality.

## NSE6. Actual-law fidelity for one common spatial decoder

Let \(K_0\) be one fixed positive-volume velocity ball, and define
\[
m_\alpha(t,x)=\fint_{K_0}\operatorname{clip}_{[0,1]}
                              U_\alpha(t,x,u)\,du.
\tag{NSE17}
\]
For the label-\(i\) law, define
\[
d_i(t,x)=\fint_{K_0}[M_i(t)-F_i(t,x,u)]\,du\ge0.
\]
The lower bound \(M_i(t)\ge i-C\alpha\) and the positive confinement
imply directly
\[
|m_\alpha(t,x)-i|\le d_i(t,x)+C\alpha.
\tag{NSE18}
\]

At a winning velocity with \(|v|\le R\), enlarge a symmetric receiving
ball around \(v\) to contain \(K_0\). The gap \(M_i-F_i\) is globally
nonnegative. Even pairing, the lower stable weight on this finite
ball, and NSE3 therefore give
\[
d_i(t,X_t)\le C_R\{D_i(t,X_t,C_t)+N_{i,R'}(t,X_t,v)\},
\tag{NSE19}
\]
where \(R'\) and \(C_R\) depend only on \(R,K_0\) and structural
parameters. This holds for every active winner in the bounded set.

Average over \(\mu_t\), use the clipped error bound by one on
\(\{|v|>R\}\), and integrate. NSE14 and NSE16 yield
\[
E_i\int_0^1|m_\alpha(t,X_t)-i|\,dt
\le C_R\alpha+C_b/R^2.
\tag{NSE20}
\]
First send \(\alpha\downarrow0\) with \(R\) fixed, then \(R\uparrow\infty\).
Both labels therefore have vanishing error against the SAME
time-position decoder on their actual NSE laws.

This transfers native purity to the newly constructed law by a proved
contact-curvature budget. It is not an appeal to path closeness or an
old-law stopping estimate.

## NSE7. Exact geometric obligation left open

At a differentiability point in the center,
\[
\nabla_cG=2B(v-c).
\]
More generally \(c\mapsto G(t,x,c)+B|c|^2\) is convex and the retained
velocity mean satisfies
\[
2B\int v\,\mu_t(dv)\in
\partial_c[G(t,X_t,c)+B|c|^2]_{c=C_t}.
\tag{NSE21}
\]
Thus the transport is generated by the actual common native potential.
It is monotone as a graph in the center when \(x,t\) are fixed.

Neither this monotonicity nor NSE14 alone supplies spatial overlap.
The carrier-coding diagnostics under current investigation show why
a generic rough monotone transport with bounded center displacement
can retain singular separated occupations. The original native source,
the complementary profile relation, and the selected approximation
in NSE15--16 remain load-bearing.

A theorem giving a common positive spatial occupation component for
these SPECIFIC two native envelope laws would contradict NSE20.
No such theorem is proved here. The center is Brownian, but the exact
physical equation is \(X'=\int v\,\mu_t(dv)\), not \(X'=C\); applying
ordinary kinetic diffusion occupation estimates directly would be
invalid. The unrestricted original target remains unresolved.
