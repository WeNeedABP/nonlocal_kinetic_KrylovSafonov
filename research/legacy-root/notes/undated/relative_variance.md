# Relative posterior variance for the full kernel class

Version RV1, 2026-10-23. Written by `proof_route`. RV1–RV4 were independently
audited with no material gap found at frozen source hash
`eaa5e152066349c65b8db434003c1610d70553cd`; see
`relative_variance_audit.md`. RV6 was subsequently added by `partial_audit`
and independently checked by `proof_route` at source hash
`e53caf3fd28e0e56040ee93da80977e77f5dd6c5`. This status note does not change
either frozen calculation. These calculations concern a possible
relative-measure route to the full target. They prove exact information
identities and a density-independent velocity-fiber inequality. They do
not establish kinetic mixing, process existence for every target kernel,
or the target Hölder estimate.

Write \(z=(x,v)\), \(\sigma=2s\), and
\[
 (L_t\phi)(x,v)=\int[\phi(x,v')-\phi(x,v)]K_t(x,v,v')\,dv'.
\]
For infinite activity the symmetric principal-value interpretation is
understood. The forward equation used below is
\(\partial_tp+v\cdot\nabla_xp=L_t^*p\). It is a whole-space auxiliary
equation; a stopped/local version requires its own boundary treatment.

## RV1 — A finite-step identity requiring no Lebesgue densities

Assume an actual Markov family with transition kernels \(P_{s,t}\) is
given. Let \(P_s\) be a probability law and \(Q_s=a_sP_s\), where
\(0\leq a_s\leq1\). Propagate both measures by the same transition:
\(P_t=P_sP_{s,t}\), \(Q_t=Q_sP_{s,t}\). Then \(Q_t\leq P_t\), so
\(b_t=dQ_t/dP_t\) exists, with \(0\leq b_t\leq1\). Put
\[
 R_t=\int b_t^2\,dP_t.
\]
On the joint law of \((Z_s,Z_t)\),
\[
 b_t(Z_t)=\mathbb E[b_s(Z_s)\mid Z_t],
 \qquad
 R_s-R_t
 =\mathbb E|b_s(Z_s)-b_t(Z_t)|^2\geq0. \tag{RV1.1}
\]
To verify the conditional expectation, integrate each side against any
bounded test of \(Z_t\) and use the definition of the two propagated
measures. Expanding the square then proves the identity. It remains
valid for singular initial laws and singular later laws. No conditional
expectation relative to ambient Lebesgue measure is used.

For two probability laws \(\mu_t^0,\mu_t^1\), take
\[
 P_t=(\mu_t^0+\mu_t^1)/2,\qquad Q_t=\mu_t^1/2.
\]
Then \(\int b_t\,dP_t=1/2\), and, with total variation normalized to
lie in \([0,1]\),
\[
 \|\mu_t^1-\mu_t^0\|_{\rm TV}
 =\int|2b_t-1|\,dP_t
 \leq\sqrt{4R_t-1}. \tag{RV1.2}
\]
If the two initial laws are mutually singular, \(R_0=1/2\). A decrease
\(R_0-R_T\geq\delta>0\) would therefore give the uniform overlap
\[
 \|\mu_T^1-\mu_T^0\|_{\rm TV}\leq\sqrt{1-4\delta}<1. \tag{RV1.3}
\]
This is exactly a relative-measure conclusion; it does not assert any
Lebesgue density upper or lower bound.

## RV2 — Exact infinitesimal dissipation when the chain rule is valid

Suppose first that the kernel has finite activity with a uniformly
bounded total jump rate, and that the initial probability density
\(p_0\) is strictly positive almost everywhere. Let \(0\leq Q_0\leq p_0\)
be another integrable density. The forward equations along transport
characteristics are an \(L^1\) evolution with bounded positive jump
operators. The no-jump contribution gives \(p_t>0\) almost everywhere.
Both \(p_t\) and \(Q_t\) are absolutely continuous in \(L^1\) along
characteristics, and \(0\leq Q_t\leq p_t\). Thus the perspective function
\(Q^2/p\) has bounded partial derivatives \(2Q/p\) and \(-Q^2/p^2\)
on this cone. Its integrated chain rule is justified without a lower
bound on \(p_t\).

Put \(b_t=Q_t/p_t\). For almost every time,
\[
 -\frac{d}{dt}\int p_tb_t^2
 =\mathcal E_t(p_t,b_t), \tag{RV2.1}
\]
where
\[
 \mathcal E_t(p,b)=\int dx\int dv\,p(x,v)
       \int dv'\,K_t(x,v,v')|b(x,v')-b(x,v)|^2.
 \tag{RV2.2}
\]
No pair symmetry \(K(v,v')=K(v',v)\) is needed. In particular this
identity applies to finite-activity truncations of the target kernels.

Here is the full cancellation. Suppress \(t,x\), write \(b'=b(v')\),
and use the adjoint relation to put both derivatives onto bounded
tests. The derivative of the variance is
\[
 \int 2b\,L^*(pb)-b^2L^*p
 =\iint p(v)K(v,v')
     [2b(v)(b'-b(v))-(b'^2-b(v)^2)]\,dv'\,dv
 =-\iint p(v)K(v,v')(b'-b(v))^2\,dv'\,dv.
\]
Transport contributes zero because the characteristic map
\((x,v)\mapsto(x+tv,v)\) preserves Lebesgue measure. All jump
integrals in this argument are absolutely integrable in the finite-rate
case. Consequently
\[
 R_s-R_t=\int_s^t\mathcal E_r(p_r,b_r)\,dr. \tag{RV2.3}
\]

The same identity holds for a full infinite-activity equation whenever
the forward densities and the ratio admit the displayed chain rule and
adjoint pairings, with the resulting nonnegative dissipation integrable;
one may equivalently justify it by symmetric jump cutoffs and a valid
limit. For smooth ratios, the small-jump integrand is bounded locally by
\(C|v'-v|^2\), which is integrable against the stable upper bound.
This is a **conditional analytic extension**, not a proof that every
measurable target kernel has such density solutions.

In particular, it is not legitimate to pass from finite-activity
approximations to (RV2.3) solely by weak convergence of their laws. The
full-class forward laws need not be uniformly integrable, the
coefficients are measurable, and the ratios themselves vary. Nor may
one regularize the denominator by adding a constant density and claim
that it evolves by \(L^*\): for non-symmetric kernels generally
\(L^*1\ne0\).

## RV3 — Velocity-fiber Poincaré without a density bound

Let \(P\) be any probability measure on phase space, disintegrated as
\(P(dx,dv)=\eta(dx)\pi_x(dv)\). Let \(b\) be a bounded Borel function
defined on all of phase space, and suppose
\(K(x,v,v')\geq\lambda|v'-v|^{-d-\sigma}\) for the base points and
increments being used. Define
\[
 \beta_R(x)=\frac1{|B_R|}\int_{B_R}b(x,w)dw,
\]
and let \(\mathcal E(P,b)\) denote (RV2.2) with \(p\,dx\,dv\) replaced
by \(P\). Then
\[
 \int\eta(dx)\int_{B_R}|b(x,v)-\beta_R(x)|^2\pi_x(dv)
 \leq \frac{2^{d+\sigma}}{\lambda|B_1|}R^\sigma
       \mathcal E(P,b). \tag{RV3.1}
\]
Indeed Jensen gives the left side at most
\[
 \frac1{|B_R|}\int\eta(dx)\int_{B_R}\pi_x(dv)
                         \int_{B_R}|b(x,v)-b(x,w)|^2dw.
\]
For \(v,w\in B_R\), the lower kernel bound is at least
\(\lambda(2R)^{-d-\sigma}\). This proves (RV3.1), with exactly the
displayed constant. No upper bound, lower bound, or absolute continuity
assumption on \(\pi_x\) is used.

Let \(m_R(x)=\pi_x(B_R)\), and, on fibers with positive mass, put
\[
 \overline b_R(x)=m_R(x)^{-1}\int_{B_R}b(x,v)\pi_x(dv).
\]
The weighted mean minimizes the weighted squared error, so (RV3.1)
also bounds
\[
 \int\eta(dx)\int_{B_R}
       |b(x,v)-\overline b_R(x)|^2\pi_x(dv). \tag{RV3.2}
\]
When (RV2.3) is justified, its time integral controls these fiber
variances by \(CR^\sigma(R_s-R_t)/\lambda\).

For a posterior defined only \(P\)-almost everywhere, its extension to
states charged by \(P(dx,dv)K(x,v,v')dv'\) must still be specified before
using \(\mathcal E(P,b)\). RV3 holds for any specified Borel extension;
it does not resolve that version issue in the measure-valued
infinitesimal identity. For smooth positive densities there is no such
ambiguity. RV1 requires no extension at all.

## RV4 — What this proves when there is no spatial transport variable

This is a useful check that forward density concentration does not by
itself prevent mixing. Consider just the velocity process, assume the
variance identity is justified, and let \(0\leq b\leq1\) with constant
mean \(q=\int b\,dP\). If \(P_t(B_R^c)\leq\delta\) throughout a time
interval, conditional variance decomposition gives
\[
 R_t-q^2\leq
       \int_{B_R}|b-\overline b_R|^2\,dP_t+2\delta.
\]
To check the tail error, split the variance at \(B_R\). The between-piece
variance is at most \(\delta\), and the outside-piece variance is at
most \(\delta\), because the label range has length one. RV3 therefore
implies, with \(c_R=\lambda|B_1|2^{-d-\sigma}R^{-\sigma}\),
\[
 -R_t'\geq c_R(R_t-q^2-2\delta).
\]
Solving this scalar differential inequality yields
\[
 R_T-q^2\leq e^{-c_RT}(R_0-q^2)
                  +2\delta(1-e^{-c_RT}). \tag{RV4.1}
\]
For a mixture of two laws, \(q=1/2\). If \(\delta<1/8\), (RV1.2)
and (RV4.1) give a strict uniform total-variation contraction at every
fixed positive time. The stable upper bound supplies uniform tail
control from bounded initial velocities for existing pure-jump laws,
as in `velocity_slab.md`; the finite-activity/smooth setting alone is
already sufficient to validate this consistency check.

The argument does not transfer verbatim to kinetic phase space. RV3
then controls the conditional variance in velocity, whereas the total
variance also contains the variance of the conditional label mean in
position.

## RV5 — The remaining macroscopic label and the transport obstruction

There is no instantaneous estimate of total label variance by
\(\mathcal E(P,b)\), even for perfectly smooth strictly positive
densities. Take \(p(x,v)=\rho(x)\gamma(v)\), and any bounded smooth
nonconstant label \(b(x,v)=\beta(x)\). Then
\[
 \mathcal E(p,b)=0,
 \qquad \int pb^2-\left(\int pb\right)^2
        =\operatorname{Var}_{\rho}(\beta)>0. \tag{RV5.1}
\]
The spatial oscillation of \(\beta\) can be arbitrarily fine. Thus no
spatial compactness follows from RV3 alone.

Transport provides a qualitative rigidity statement in a regular
setting. If smooth positive forward densities \(p,Q\) have zero
dissipation on an open time-space region with positive velocity-fiber
mass, the full lower bound forces \(b=Q/p\) to be independent of velocity
there. Write \(b=\beta(t,x)\). Since multiplication by \(\beta\)
commutes with the velocity adjoint operator, subtracting \(\beta\)
times the equation for \(p\) from the equation for \(Q\) gives
\[
 p(t,x,v)[\partial_t\beta+v\cdot\nabla_x\beta]=0.
\]
If \(p>0\) for all velocities in an open ball, the affine function of
\(v\) in brackets vanishes there, hence
\(\partial_t\beta=0\) and \(\nabla_x\beta=0\). On a connected region
the label is constant. This does not provide a quantitative estimate
uniform over increasingly concentrated forward densities.

The unresolved quantitative step is an observability estimate: a
posterior label that is not already mixed must lose a fixed amount of
variance over a fixed kinetic time interval. In a version suited to
oscillation reduction, one would need a uniform positive variance
drop for mixtures of laws started at arbitrary points in a smaller
kinetic cylinder, with a suitable treatment of exiting paths. Together
with (RV1.3), such a statement would give a common part of the two
transition laws and thus contract the oscillation of bounded backward
solutions. Scaling and the tail argument in `nonlocal_bridge.md` would
then become relevant.

Neither RV3 nor qualitative zero-dissipation rigidity proves this
observability estimate. Passing to a compactness limit is also not
automatic: forward laws can concentrate, and a sequence of macroscopic
labels can oscillate in position. A limiting equality of unlabelled
laws does not imply total-variation mixing of the labelled laws.

## Initial singularities and exact current status

For two distinct point starts, RV1 is fully meaningful and has
\(R_0=1/2\), even if later laws have singular parts. This is the correct
normalization for a mixing argument. RV2 has been justified above for
finite-rate evolutions from positive densities and conditionally for
regular full-rate evolutions. Uniform estimates from positive-density
approximations do not automatically identify the generator-level
dissipation at a singular initial law.

Accordingly the full-class route currently has three separate missing
interfaces: construction/selection of an appropriate actual evolution
for every measurable target kernel; a justified infinitesimal variance
inequality at the needed level of generality; and, most substantially,
a quantitative kinetic observability or coupling argument controlling
the remaining spatial label. The algebraic variance identity and fiber
Poincaré estimate solve none of these interfaces by themselves.

## RV6 — Time-averaged spatial overlap would force full label mixing

**Status: CHECKED conditional reduction by `partial_audit`, added after the
RV1–RV4 version audited in `relative_variance_audit.md`.** Assume the actual
two-law evolution and the variance identity RV2.3 are justified. Suppose the
initial laws are mutually singular, so \(R_0=1/2\). Use their equal mixture
\(P_t\), and disintegrate it over position as \(\eta_t(dx)\pi_{t,x}(dv)\).
Define
\[
\begin{split}
D_t&=\tfrac12-R_t,\qquad
\beta_t(x)=\int b_t(x,v)\pi_{t,x}(dv),\\
V_t&=\int\eta_t(dx)\int|b_t(x,v)-\beta_t(x)|^2\pi_{t,x}(dv),\\
O_t&=1-\|\mu_t^{1,x}-\mu_t^{0,x}\|_{\rm TV},\qquad
\varepsilon_t=P_t(|v|\ge R),
\end{split}
\]
where \(\mu_t^{i,x}\) are the spatial projections. Fix a measurable time
set \(I\subset[0,T]\) of positive measure. If the lower kernel bound holds
on every velocity ball used in RV3, put
\[
C_R=\frac{2^{d+\sigma}}{\lambda|B_1|}R^\sigma.
\]
Then
\[
(|I|+C_R)D_T
\ge \frac14\int_I O_t\,dt-2\int_I\varepsilon_t\,dt.
\tag{RV6.1}
\]

To prove this, the two projected laws have densities \(2\beta_t\) and
\(2(1-\beta_t)\) relative to \(\eta_t\). Hence
\[
O_t=2\int\min(\beta_t,1-\beta_t)d\eta_t.
\]
Conditional variance decomposition and preservation of the mean label give
the exact identity
\[
D_t+V_t
=\int\beta_t(1-\beta_t)d\eta_t
\ge\tfrac14 O_t.
\tag{RV6.2}
\]
The inequality follows from
\(\beta(1-\beta)\ge\tfrac12\min(\beta,1-\beta)\) on \([0,1]\).
On each position fiber, decompose variance into the inside and outside
velocity pieces. The outside variance and between-piece variance together
are bounded by twice the outside mass. Thus RV3 yields
\[
V_t\le C_R\mathcal E_t(P_t,b_t)+2\varepsilon_t.
\tag{RV6.3}
\]
Fibers with no inside mass satisfy this bound trivially. Combining the last
two displays, integrating over \(I\), using \(D_t\le D_T\), and using
\(\int_I\mathcal E_tdt\le D_T\), proves RV6.1.

For example, if \(O_t\ge o>0\) and \(\varepsilon_t\le e<o/8\) for
almost every \(t\in I\), then
\[
D_T\ge\frac{|I|(o/4-2e)}{|I|+C_R}>0.
\]
RV1.3 then gives a strict common part for the full phase-space laws. More
generally a positive time-integrated spatial overlap suffices. This is a
different premise that requires overlap between the two actual projected
laws without a bound relative to Lebesgue measure. No implication from
uniform integrability alone is claimed: two uniformly bounded densities
can still have disjoint supports.

**Unproved premise and exact limitation.** No uniform spatial overlap
estimate for the full kinetic class is supplied here. The two laws must use
the same actual evolution; allowing unrelated or hidden-label-dependent
adapted coefficients does not establish that premise. The infinitesimal
identity and local exit issues remain those already stated in RV2 and RV5.
Thus RV6 is a quantitative reduction of the macroscopic-label problem, not
a solution of that problem or of the target estimate.

## RV7 — Exact smoothed-label equation and its unresolved endpoint

**Status: CANDIDATE auxiliary calculation, self-checked; added after the
RV1–RV6 reviews.** Assume an actual pair of weak forward measure solutions
\(P_t,Q_t\), with \(P_t\) a probability and \(0\leq Q_t\leq P_t\), uses the same full-class kernel
\(k_t(z,w)|w|^{-d-\sigma}\), where \(k_t(z,w)=k_t(z,-w)\) and
\(\lambda\leq k_t\leq\Lambda\). Here \(Q_t\) may have mass less than one.
Use the triangular smoothing \(S_h\), \(M_h\), \(B_h\) constructed in N7
of the source-checks file, here with reference measure
\(\nu(dw)=|w|^{-d-\sigma}dw\) and \(c=\lambda/2\). Thus the reference
symbol is \(\psi_r=c_{d,\sigma}|\eta-r\xi|^\sigma\), with the dimensional
constant corresponding to this unnormalized measure; all three operators
use this same convention throughout RV7. Fix \(h>0\), and set
\[
\begin{split}
p_h&=S_hP_t,\qquad q_h=S_hQ_t,\qquad b_h=q_h/p_h,\\
a_{w,h}&=\frac{S_h(k_t(\cdot,w)P_t)}{p_h},\\
c_{w,h}&=\frac{S_h(k_t(\cdot,w)Q_t)}{p_h}-a_{w,h}b_h.
\end{split}
\]
The original label \(b=dQ_t/dP_t\in[0,1]\) is only needed
\(P_t\)-almost everywhere. At each observation point \(z\), \(c_{w,h}(z)\)
is the covariance of that label with \(k_t(\cdot,w)\) under the posterior
probability proportional to \(g_h(z-y)P_t(dy)\). Define
\[
V_h=\frac{S_h(b^2P_t)}{p_h}-b_h^2,\qquad
\mathscr R(t)=\int b^2dP_t,\qquad
\mathscr R_h(t)=\int p_hb_h^2.
\]
Thus
\[
\int p_hV_h=\mathscr R(t)-\mathscr R_h(t),\qquad
|c_{w,h}|\leq\frac{\Lambda-\lambda}{2}\sqrt{V_h}.
\tag{RV7.1}
\]
The factor \(1/2\) follows from the variance bound for a random variable
in an interval of length \(\Lambda-\lambda\).

The commutator calculation in N7 gives
\[
\begin{split}
Tp_h&=L_{a_h-c}^*p_h+M_hp_h,\\
Tq_h&=L_{a_h-c}^*(p_hb_h)
 +\int\big[(p_hc_{w,h})(z-w)-(p_hc_{w,h})(z)\big]\nu(dw)
 +M_hq_h,
\end{split}
\tag{RV7.2}
\]
where \(T=\partial_t+v\cdot\nabla_x\),
\(\nu(dw)=|w|^{-d-\sigma}dw\), and \(L_{a_h-c}\) has the indicated
base-dependent increment coefficient. Consequently
\[
\begin{split}
\partial_t\mathscr R_h
={}&-\int p_h(z)\int(a_{w,h}(z)-c)
       |b_h(z+(0,w))-b_h(z)|^2\nu(dw)dz\\
 &-\mathcal F_{M_h}(p_h,b_h)
 +2\int p_h(z)\int c_{w,h}(z)
       [b_h(z+(0,w))-b_h(z)]\nu(dw)dz.
\end{split}
\tag{RV7.3}
\]
Here \(\mathcal F_J(p,b)=\int p(z)|b(z+\ell)-b(z)|^2\nu_J(d\ell)dz\),
as in the scalar entropy file. The last term is interpreted by symmetric
principal value; since \(c_{w,h}=c_{-w,h}\), it equals
\[
\int p_h(z)\int c_{w,h}(z)
 [b_h(z+(0,w))+b_h(z-(0,w))-2b_h(z)]\nu(dw)dz.
\tag{RV7.4}
\]
This evenness is essential for the small-jump estimate below.

For fixed positive \(h\), these identities do not require an original
Lebesgue density. Indeed, the second velocity derivatives of \(g_h\) are
in \(L^1\), so
\(\int\|\delta_w^2g_h\|_1\nu(dw)<\infty\).
The weak forward equations therefore give \(L^1\) right sides for the
smoothed equations, bounded on compact \(h\)-intervals away from zero.
The characteristic chain rule used in SE1 applies to the perspective
\(q_h^2/p_h\), whose first derivatives are bounded on \(0\leq q_h\leq p_h\).
All symmetric integrals above can first be truncated and then passed to
the limit using the bounds below. These statements remain conditional
on the stated actual weak evolution; no such evolution is constructed
for an arbitrary target kernel here.

There is a constant \(C_*=C_*(d,\sigma,\lambda,\Lambda)\) such that
\[
\partial_t\mathscr R_h-\partial_h\mathscr R_h
\leq\frac{C_*}{h}(\mathscr R-\mathscr R_h),
\qquad
C_*\leq C(d,\sigma,\lambda)
 \left((\Lambda-\lambda)+\frac{(\Lambda-\lambda)^2}{\lambda}\right).
\tag{RV7.5}
\]
In the auxiliary derivative, the physical laws \(P_t,Q_t\) are held fixed.
Here is a proof that keeps the contrast dependence visible. N13 gives
\(|\nabla_vg_h|\leq C h^{-1/\sigma}g_h\).
Apply that estimate to the two convolution factors with half the
smoothing intensity. Differentiating once in each factor yields
\[
|\partial_{v_i}\partial_{v_j}g_h|
 \leq C h^{-2/\sigma}g_h.
\tag{RV7.6}
\]
Posterior differentiation, subtraction of the mean label, and
Cauchy–Schwarz then give
\[
|\nabla_vb_h|\leq C h^{-1/\sigma}\sqrt{V_h},\qquad
|D_v^2b_h|\leq C h^{-2/\sigma}\sqrt{V_h}.
\tag{RV7.7}
\]
For \(|u|\leq h^{1/\sigma}\), N13's density ratios also bound the
Radon–Nikodym ratios of the two posterior probabilities by a fixed
constant. By the minimizing characterization of variance,
\(V_h(z+(0,u))\leq C V_h(z)\). Therefore
\[
|\delta_w^2b_h(z)|
\leq C |w|^2h^{-2/\sigma}\sqrt{V_h(z)}
\quad (|w|\leq h^{1/\sigma}).
\]
Together with RV7.1, this bounds the small-jump part of RV7.4 by
\(C(\Lambda-\lambda)h^{-1}\int p_hV_h\).
For large jumps, write the covariance term in the first-difference
form RV7.3 and use
\[
2|c_{w,h}\delta_wb_h|
\leq\frac{\lambda}{4}|\delta_wb_h|^2
 +\frac4\lambda|c_{w,h}|^2.
\]
The first term is absorbed by half the baseline coercivity
\(a_{w,h}-c\geq\lambda/2\); the second integrates to at most
\(C(\Lambda-\lambda)^2(\lambda h)^{-1}\int p_hV_h\).
Finally
\(-\partial_h\mathscr R_h=\mathcal F_{B_h}(p_h,b_h)\)
and \(\nu_{B_h}\leq\nu_{M_h}\), proving RV7.5. In particular,
\(C_*\to0\) as \(\Lambda-\lambda\to0\) with the other parameters fixed.

**Exact endpoint obstruction.** Suppose additionally the unsmoothed
identity RV2 is justified, so
\(\mathscr R'(t)=-\mathcal E_t\).
For a fixed terminal horizon \(H\), put
\(J(t)=\mathscr R(t)-\mathscr R_{H-t}(t)\), \(0\leq t<H\).
Then RV7.5 gives
\[
J'(t)+\frac{C_*}{H-t}J(t)\geq-\mathcal E_t,
\]
and hence
\[
\left(\frac H{H-t}\right)^{C_*}J(t)
\geq J(0)-\int_0^t
 \left(\frac H{H-u}\right)^{C_*}\mathcal E_u\,du.
\tag{RV7.8}
\]
Mere convergence \(\mathscr R_h(t)\to\mathscr R(t)\) as \(h\downarrow0\)
does not make the left side tend to zero. Even an endpoint rate
\(J(t)=O(H-t)\), when separately available, does so only if \(C_*<1\).
Thus this calculation does not prove full-contrast observability.
A possible small-contrast use would still need the endpoint rate,
a justified unsmoothed dissipation, and the usual local/process
interfaces; none is silently supplied by RV7.5.

## RV8 — Pure velocity smoothing is controlled by the actual outgoing dissipation

**Status: CHECKED elementary inequality by `partial_audit`, independently
reviewed by `proof_route`; not a control of RV7's spatially tilted smoothing.** Let \(P\) be any probability measure on
phase space and let \(Q=bP\), where \(0\le b\le1\) is a specified Borel
function on all phase space. Choose a smooth probability density \(\rho\)
supported in \(B_1\), bounded by \(A_\rho\), and set
\(\rho_\varepsilon(w)=\varepsilon^{-d}\rho(w/\varepsilon)\).
Convolve only in velocity, denoting the resulting measures by
\(P^v_\varepsilon=U_\varepsilon P\) and
\(Q^v_\varepsilon=U_\varepsilon Q\). Let
\(b^v_\varepsilon=dQ^v_\varepsilon/dP^v_\varepsilon\), and define
\[
R(P,b)=\int b^2dP,\qquad
R^v_\varepsilon=\int (b^v_\varepsilon)^2dP^v_\varepsilon.
\]
If the stable lower kernel bound holds at the base points charged by \(P\),
then
\[
0\le R(P,b)-R^v_\varepsilon
\le\frac{A_\rho}{\lambda}\varepsilon^\sigma
\mathcal E(P,b),
\tag{RV8.1}
\]
with a fixed normalization factor on the right if the stable measure is
normalized as in N7. No density assumption on the position marginal or
the original conditional velocity measures is needed.

To prove this, sample \(Z=(X,V)\) with law \(P\), independently sample
\(W\) with density \(\rho_\varepsilon\), and observe
\(Z^\varepsilon=(X,V+W)\). The new posterior is exactly
\(b^v_\varepsilon(Z^\varepsilon)=\mathbb E[b(Z)\mid Z^\varepsilon]\).
The conditional expectation minimizes squared prediction error, so
\[
\begin{split}
R(P,b)-R^v_\varepsilon
&=\mathbb E|b(Z)-b^v_\varepsilon(Z^\varepsilon)|^2\\
&\le\mathbb E|b(Z)-b(Z^\varepsilon)|^2\\
&=\int P(dz)\int\rho_\varepsilon(w)
 |b(z+(0,w))-b(z)|^2dw.
\end{split}
\]
Since \(\rho_\varepsilon(w)\le A_\rho\varepsilon^\sigma
|w|^{-d-\sigma}\) for \(w\ne0\), the stable lower bound proves RV8.1.
The same proof works for any velocity convolution probability kernel
dominated by a constant times \(\varepsilon^\sigma|w|^{-d-\sigma}dw\).

For an actual forward law, this applies separately at every time where
the specified outgoing dissipation is meaningful. It neither assumes nor
proves a temporal evolution identity. The Borel-extension issue is real:
the predictor \(b(Z^\varepsilon)\) and \(\mathcal E(P,b)\) both use values
outside the original \(P\)-almost-everywhere class, and the same extension
must be used in both. As in RV3, RV8 does not manufacture a canonical
extension for a singular-law infinitesimal identity.

Pure velocity smoothing keeps the position exactly fixed. Therefore RV8
does not bound \(\mathscr R-\mathscr R_h\) for the triangular smoother
in RV7, which also mixes spatial locations. For example a label depending
only on position has zero loss in RV8 but can have positive triangular
smoothing loss. Controlling that latter component through the actual
forward evolution remains unresolved.

RV8 REVIEW RECORD: `proof_route` independently reconstructed the
posterior minimum-error identity and the mollifier domination at
`relative_variance.md` Git blob
`2d64ceda8edab6a3a4bbd2f5031dc71798555eec`, before this status and
record addition. VERDICT: NO_GAP_FOUND for RV8.1, including its exact
constant, absence of a density assumption, specified Borel extension
and purely vertical scope. The reviewer did not author RV8; this is
an inherited-context written audit, not formal verification.
