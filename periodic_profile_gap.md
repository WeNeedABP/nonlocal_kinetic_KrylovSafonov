# Periodic profiles: a quantitative gap using only a temporal derivative bound

Version PPG1, 2026-10-24. **Complete self-checked candidate; independent review pending.** This concerns globally bounded periodic profiles in spatial dimension one. It imposes no spatial or velocity derivative bound. Its remaining quantitative loss is an explicit power of a local temporal derivative norm. In particular it excludes all subpower-defect single-time-harmonic profiles whose frequencies remain in a fixed nonzero bounded band. It does not exclude arbitrary rapidly evolving periodic profiles.

Dependencies used with their exact scopes:

- stationary_ou_modulus.md, frozen ddeef3ed6c1fed91ff93bebe571678a75192d6f9: SOM1–SOM3 give an origin-centered modulus for the compact OU drift family. Its crossing and scaling calculation was reconstructed for this application. SOM uses ST2–ST4 of stationary_holder.md at frozen 6284deb73f74ef832b40ac7e9d3773ce692776c7.
- evolving_profile_probe.md, frozen b17369df0bf529857f873a6aa6822b0b2318f08a: audited EP1 gives polynomial short-time open-ball support. Below we explicitly retain the full lambda baseline rather than deleting the smallest jumps; its proof is unchanged.

Write sigma=2s, a=(1+sigma)/sigma, b=1/sigma,
\[
 B=(aX+V)\partial_X+bV\partial_V,\qquad
 C_r=\{|X|<r^{1+\sigma},\ |V|<r\}.
\]
All velocity extremals use arbitrary even measurable kernels between the fixed stable bounds lambda,Lambda.

## PPG1 — Statement and harmonic consequence

Fix a compact phase-space set K and a finite P_max. Let U be real, globally bounded by one, classical with locally continuous first derivatives in q,X and second derivatives in V, and periodic in q with period 0<P<=P_max. Suppose
\[
 \mathcal M^-U-e\le U_q+BU\le\mathcal M^+U+e
 \quad\hbox{a.e. on }(\mathbb R/P\mathbb Z)\times\mathbb R^2,
 \qquad e\ge0.                                      \tag{PPG1.1}
\]
Set
\[
 L=\|U_q\|_{L^\infty((\mathbb R/P\mathbb Z)\times(-1,1)^2)}.
\]
Let beta be the structural positive exponent from SOM, and put
\[
 m=2+\sigma(3+2\sigma),\quad
 M_*=2(1+\sigma)m,\quad
 \vartheta=\frac{\beta}{\beta+M_*}\in(0,1).
\]
Then
\[
 \operatorname{osc}_{(\mathbb R/P\mathbb Z)\times K}U
 \le C_{K,P_{\max}}(1+L)^{1-\vartheta}e^\vartheta.    \tag{PPG1.2}
\]
All constants otherwise depend only on sigma,lambda,Lambda. They do not depend on spatial or velocity derivative bounds, support size, or a kernel cutoff. The classical assumptions make L finite for each profile; its dependence is explicit rather than assumed uniform in a family.

For an arbitrary bounded complex classical F with supremum norm at most one, consider
\[
 U(q,X,V)=\operatorname{Re}\bigl(e^{i\omega q}F(X,V)\bigr),
 \qquad\omega>0.
\]
If it obeys (PPG1.1), then L<=omega and its period is 2pi/omega. Therefore for every fixed omega_min>0,
\[
 \sup_K|F|
 \le C_{K,\omega_{\min}}(1+\omega)^{1-\vartheta}e^\vartheta,
 \qquad\omega\ge\omega_{\min}.                      \tag{PPG1.3}
\]
The oscillation over a full period and K is exactly twice sup_K|F|. On any fixed frequency band [omega_min,omega_max], this is a uniform **power** gap. It covers arbitrary amplitude modulation in X,V, not merely the unit-modulus phases treated in PPH.

If a family has subpower oscillation as e tends to zero, (PPG1.2) forces
\[
 1+L\ge c\nu^{(\beta+M_*)/M_*}e^{-\beta/M_*},
 \qquad \nu=\operatorname{osc}_{q,K}U.              \tag{PPG1.4}
\]
Thus a fixed-amplitude periodic counterexample in this global profile formulation must develop at least a power-diverging temporal derivative. This is a necessary condition, not a construction or a removal of the temporal loss.

## PPG2 — Uniform modulus of each slice near the equilibrium

The extremals and transport of U are continuous. The usual small-increment, finite-annulus, and bounded-tail splitting extends (PPG1.1) from almost every point to every point. No pointwise representative of a physical source is substituted for its essential norm.

At each fixed q, on the unit box,
\[
 \mathcal M^-U(q,\cdot)-(e+L)
 \le BU(q,\cdot)
 \le\mathcal M^+U(q,\cdot)+(e+L).
\]
SOM1 supplies constants R_0,beta,C such that, for every q,
\[
 \operatorname{osc}_{C_r}U(q,\cdot)
 \le C(1+L+e)r^\beta,\qquad0<r\le R_0.              \tag{PPG2.1}
\]
Only this **origin-centered** conclusion is used. Stationarity is not transported to a nonzero velocity center. The exact scaling behind SOM is B_epsilon to B_(epsilon r^sigma); it keeps all rescaled drifts in a compact family and makes the constant independent of X,V derivative bounds.

## PPG3 — Global contacts and an actual comparison process

It suffices to consider 0<e<=1; e>=1 follows from boundedness, and e=0 follows by using arbitrary positive errors and passing to zero. Choose
\[
 0<p<\min(1,\sigma),\qquad
 \Phi(X,V)=(1+(X+V)^2+V^2)^{p/2}.
\]
Uniformly over the full kernel class,
\[
 \mathcal M^+\Phi\le C_0,\qquad
 B\Phi\ge c_0\Phi-C_0,\qquad
 (-B+L_k)\Phi\le C_1-c_0\Phi.                       \tag{PPG3.1}
\]
The functions W_+=U-e Phi and W_-=-U-e Phi attain their global maxima over the phase circle and phase space, at (q_+,z_+) and (q_-,z_-). At each contact the phase derivative vanishes. The gradient and second-difference comparisons imply that both z_+,z_- belong to a structural compact K_0. At the upper contact, for example,
\[
 eB\Phi\le\mathcal M^+U+e\le e\mathcal M^+\Phi+e.
\]
The lower contact is identical after changing U to -U.

Write u_+=U(q_+,z_+), u_-=U(q_-,z_-), and nu=osc_(q,K)U. Then
\[
 u_+-u_-\ge\nu-2e\sup_K\Phi.                       \tag{PPG3.2}
\]
Every later stopped loss of its corresponding globally maximizing function is nonnegative, including at a velocity overshoot.

At each phase/base point select the measurable even coefficient realizing the projection of U_q+BU onto [M^-U,M^+U], as in ER1. It gives
\[
 |L_kU-BU-U_q|\le e.
\]
The actual phase clock is q_t=q_0-t modulo P, with generator
\[
 \mathcal G=-\partial_q-B+L_k.
\]
Choose a comparison rectangle of radius R, to be fixed after the small steering radius below. Extend the coefficient by lambda outside it and replace it by lambda for |w|<=zeta. Compactness of the phase circle and the local velocity Hessian bound permit zeta to be chosen for this individual profile so that the collision change is at most e at every comparison base. The actual process then has a full additive lambda-stable OU component and a finite independent upper proposal process on |w|>zeta, accepted according to the selected coefficient. Before exit,
\[
 |\mathcal G_\zeta U|\le2e,\qquad
 \mathcal G_\zeta W_\pm\ge-Ce.                     \tag{PPG3.3}
\]
Only the upper Lyapunov bound is used here, so C does not grow with R.

For a path starting at its corresponding global contact, and a stopping time tau bounded by P_max+1 and by comparison-domain exit, Dynkin gives
\[
 0\le W_\pm(q_\pm,z_\pm)
       -\mathbb E W_\pm(q_\tau,Z_\tau)
 \le C(P_{\max}+1)e.                               \tag{PPG3.4}
\]
A higher moment with exponent between p and min(1,sigma), together with bounded U, justifies localization and the negative unbounded part of W at an overshoot. No derivative-dependent constant remains after zeta is chosen.

## PPG4 — Two contacts reach the same small set at the same phase

Choose representatives q_+,q_- in [0,P). Run the two processes independently until their phases first reach zero, taking waiting durations d_+=q_+ and d_-=q_-. Each is at most P_max. The upper jump bound and linear stable OU drift give a uniform maximal moment bound on that bounded interval. Hence a fixed rectangle K_1 can be chosen so that, from either contact, the **entire waiting path** stays in K_1 with probability at least 3/4. The joint waiting success probability is at least one half. This uses path confinement, not only an endpoint moment bound.

Fix a small 0<r<=R_0 and put
\[
 \eta=c_*r^{1+\sigma},\qquad T_\eta=c_0\eta^\sigma,  \tag{PPG4.1}
\]
where c_* is a sufficiently small structural constant. The Euclidean ball B_eta(0) is contained in C_r.

Apply the polynomial EP1 support construction, independently for each process after its waiting time, from K_1 into B_eta(0), for the **same duration** T_eta. In dimension one its exponent is m=2+sigma(3+2sigma). Conditional on both waiting successes, both short steering paths therefore succeed with probability at least c eta^(2m).

Here EP1 is used with the full lambda component still present below zeta. Split the independent upper proposals at the EP1 threshold c_1 eta. The two prescribed large proposals are accepted in the common lambda component. Conditional on their entire configuration, the smaller accepted increments have zero compensated drift and conditional maximal second moment at most C Lambda T_eta eta^(2-sigma), whether they are an infinite additive baseline or a finite accepted remainder. This is the identical estimate and power-counting proof from EP1. Choose zeta below that threshold. Thus the joint successful event E satisfies
\[
 \mathbb P(E)\ge c\eta^{2m}\ge c r^{M_*},
 \qquad M_*=2(1+\sigma)m.                          \tag{PPG4.2}
\]
Independence is used only for the two separately run marginal paths; no conditioning is imposed on a future accepted-small-noise path.

EP1's successful paths stay in a ball of radius C/T_eta. Choose the comparison radius R in PPG3 larger than this ball, K_1, and K_0, with a margin. It can grow as r decreases. Only then choose the test-dependent zeta. The loss constant in (PPG3.4) remains structural. On E neither path exits, both endpoints lie in C_r, and both endpoint phases are exactly -T_eta modulo P, even if T_eta spans more than one short period.

## PPG5 — Closing the power estimate

Let each process stop at its own waiting-plus-steering time, or earlier at comparison-domain exit. The sum of the two nonnegative penalized losses has expectation at most C e. On E, equality of terminal phases and (PPG2.1) give
\[
 \begin{aligned}
 &W_+(q_+,z_+)-W_+(q^f,Z^f_+)
  +W_-(q_-,z_-)-W_-(q^f,Z^f_-)\\
 &\qquad\ge \nu-C_K e-C(1+L)r^\beta .
 \end{aligned}                                    \tag{PPG5.1}
\]
The positive terminal Phi terms have been discarded. The initial Phi values are structural because the contacts lie in K_0; (PPG3.2) supplies the remaining K-dependent term.

If e>=c_K nu, then (PPG1.2) follows from boundedness after changing C. Otherwise choose
\[
 r=c\left(\frac{\nu}{1+L}\right)^{1/\beta},          \tag{PPG5.2}
\]
with fixed c small enough for every support-radius constraint and to make the last term in (PPG5.1) at most nu/4. Decreasing the preceding threshold c_K makes its other error at most nu/4. Consequently
\[
 Ce\ge c\nu r^{M_*}
 =c\nu^{1+M_*/\beta}(1+L)^{-M_*/\beta}.
\]
Solving gives (PPG1.2). The zero-error case follows by passage from arbitrary positive errors.

## What remains open

For arbitrary rapidly varying periodic profiles, the factor (1+L)^(1-vartheta) may grow fast enough to offset the small defect. For single harmonics, (PPG1.3) is uniform only on bounded frequency bands; its frequency loss cannot be discarded.

Taking phase maxima and minima does not supply the missing estimate. Those envelopes satisfy only opposite one-sided stationary extremal inequalities. They cannot be treated as two-sided stationary solutions in SOM or SCG, and they can lose all information about the phase at which a value is attained. No argument here removes that loss, constructs a genuinely coupled multi-phase counterexample, or resolves the full target.
