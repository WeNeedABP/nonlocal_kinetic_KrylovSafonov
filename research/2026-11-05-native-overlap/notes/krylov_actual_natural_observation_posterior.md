# Actual velocity uncertainty after a natural kinetic Gaussian observation

Date: 2026-11-06. Author: /root/kjn_audit.
Abbreviation: NVP.
Status: complete actual-law auxiliary theorem; independent audit requested.

This result retains physical time and the actual last-age jump dynamics.
It gives an averaged conditional small-ball bound at the natural kinetic
observation scale. It does not assert a bound conditional on exact position
and does not exclude an arbitrary Borel terminal velocity graph.

## 1. Actual law, scales, and concentration functional

Let \((X_t,V_t)\) be an existing conservative kinetic law on \([0,T]\)
in dimension \(d\), with \(X'=V\), cadlag pure-jump velocity, no
continuous velocity martingale, zero symmetric-truncation drift,
and actual predictable increment-even row satisfying
\[
 \lambda|w|^{-d-\sigma}\le K_t(w)\le
 \Lambda|w|^{-d-\sigma},\qquad 0<\sigma<2.
 \tag{NVP1}
\]
Dependence on the complete actual past is permitted. No initial
density or moment, Markov selection, or regularity of the row is
assumed. These are the inherited globally extended actual-law
hypotheses, not an automatic global specification of a local PDE row.

Fix deterministic \(0<h\le\min(t,1)\), put
\[
                   \rho=h^{1/\sigma},\qquad
                   \ell=h\rho=h^{1+1/\sigma},\qquad s=t-h.
 \tag{NVP2}
\]
All extra observation noises below are independent of the entire
actual path.

For a velocity probability \(\pi\), define its scalar-slab
concentration by
\[
 {\sf Q}_r(\pi)
   =\sup_{\substack{|e|=1\\a\in\mathbb R}}
       \pi\{v:|e\cdot v-a|<r\}.
 \tag{NVP3}
\]
Open slabs make this the supremum over a fixed countable dense set
of \((e,a)\): the integral is lower semicontinuous in those parameters.
Thus the functional is measurable for probability kernels.
A ball concentration estimate follows immediately, but the slab
version also controls every conditional covariance direction.

The load-bearing input is
[PTC](../../2026-10-28-continuation/source_power_terminal_projection_concentration.md),
blob b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, with
[its audit](../../2026-10-28-continuation/source_power_terminal_projection_concentration_audit.md),
blob e186a2682c2534d91c2c9efce5d7206a1a6d5408.
Its scalar projection argument supplies a structural
\(0<\beta<\min(1,\sigma)\) and \(C\) such that, almost surely,
\[
 \sup_{|e|=1,a}
 P\{|e\cdot(V_t-V_s)/\rho-a|<\epsilon\mid\mathcal F_s\}
                         \le C\epsilon^\beta,\quad0<\epsilon\le1.
 \tag{NVP4}
\]
Projection constants are uniform over the unit sphere. Apply PTC
first to countably many directions, centers, and radii; approximation
by slightly larger slabs gives one common almost-sure version.
PTC2.2 and its vector large/small-jump proof also give
\[
 P\left\{\sup_{s\le u\le t}|V_u-V_s|>R\rho
                                  \mid\mathcal F_s\right\}
                         \le C R^{-\sigma},\qquad R\ge1.
 \tag{NVP5}
\]
Both estimates use the actual future row after conditioning. They
do not condition away a future jump event.

## 2. A Gaussian posterior lemma with a polynomial likelihood cost

Here is the elementary conditional-observation estimate used below.
Let \(W\in\mathbb R^d\), \(U\in\mathbb R^m\) have any joint
probability law satisfying
\[
 {\sf Q}_\epsilon(\operatorname{Law}W)\le C_0\epsilon^\beta,
 \qquad P(|U|>R)\le C_0R^{-\sigma}\quad(R\ge1).
 \tag{NVP6}
\]
Let \(N\) be an independent centered Gaussian whose covariance
eigenvalues lie in a fixed compact subinterval of \((0,\infty)\).
Observe \(Y=U+N\).

More generally let \(\nu\) be any positive submeasure of the joint
law of \((U,W)\). Convolve its \(U\) coordinate with the same Gaussian,
write its observed mass density as \(n(y)\), and disintegrate the
result as \(n(y)dy\,\pi_y(dw)\). Its total mass can be less than one;
zero observed mass is assigned zero contribution. Then
\[
        \int n(y){\sf Q}_\epsilon(\pi_y)\,dy
               \le C\epsilon^{\gamma_m},\qquad
        \gamma_m=\frac{\beta\sigma}{m+\sigma}>0.
 \tag{NVP7}
\]

To prove it, restrict first to \(|U|\le R\). The Gaussian likelihood
there is bounded by
\[
 E_R(y):=\sup_{|u|\le R}\varphi(y-u),\qquad
             \int E_R(y)\,dy\le C(1+R)^m.
\]
The last assertion follows from
\(E_R(y)\le C\exp[-c(|y|-R)_+^2]\) and polar integration.
For every output-dependent slab,
\[
 \int_{|U|\le R}1_{\{|e\cdot W-a|<\epsilon\}}
                       \varphi(y-U)\,\nu(dU,dW)
                   \le C_0\epsilon^\beta E_R(y).
\]
This estimate is simultaneous in \(e,a\), so taking the supremum
before integrating \(y\) is legitimate. The complementary part
costs at most \(P(|U|>R)\), because a likelihood integrates to one.
Consequently the left side of NVP7 is bounded by
\[
                  C\{\epsilon^\beta(1+R)^m+R^{-\sigma}\}.
\]
Choose \(R=\epsilon^{-\beta/(m+\sigma)}\). This proves NVP7,
including for arbitrary submeasures. No conditional density of
\(W\) given \(U\) is assumed.

The lemma can be applied under any initial conditioning for which
NVP6 holds uniformly. It also survives forgetting that conditioning:
the map from an unnormalized joint measure to
\(n(y){\sf Q}_r(\pi_y)\) is a supremum of linear positive functionals,
so its value for a mixture is no larger than the mixture of its values.

## 3. Noised position and noised kinetic projection

Let \(N_x\) be a standard \(d\)-dimensional Gaussian. Consider either
\[
                 Y_x=X_t+\ell N_x
 \tag{NVP8}
\]
or
\[
                 Y_f=X_t+hV_t+\ell N_x.
 \tag{NVP9}
\]
A fixed positive-definite Gaussian covariance in a bounded covariance
range gives the same conclusion.

Conditional on \(\mathcal F_s\), center and scale NVP8 by
\(X_s+hV_s\) and \(\ell\). Its latent normalized increment is
\[
            U_x=\frac{\int_s^t(V_u-V_s)\,du}{h\rho}.
\]
It is bounded by the normalized maximum in NVP5.
For NVP9 use the known center \(X_s+2hV_s\); its normalized
increment is \(U_x+(V_t-V_s)/\rho\), bounded by twice that maximum.
Thus NVP4–5 verify NVP6 with \(m=d\).

Let \(\pi_{s,y}\) denote the conditional velocity law given
\(\mathcal F_s\) and the chosen observation. Then, almost surely,
\[
 E[{\sf Q}_{\epsilon\rho}(\pi_{s,Y})\mid\mathcal F_s]
                     \le C\epsilon^{\gamma_x},\qquad
                  \gamma_x=\frac{\beta\sigma}{d+\sigma}.
 \tag{NVP10}
\]
The same bound holds after forgetting \(\mathcal F_s\).
It also holds in the subprobability form
\[
       \int n(y){\sf Q}_{\epsilon\rho}(\pi_y)\,dy
                            \le C\epsilon^{\gamma_x}
 \tag{NVP11}
\]
for any terminal positive submeasure of the actual law. Such a
submeasure can be obtained by a path weight between zero and one,
independent of the observation noise. Stopped occupation and
multiplication by \(e^{-|v|^2}\) are examples. The bound is for its
true observed mass, not for that subpopulation divided by an
arbitrarily small total mass.

This controls every Borel predictor based on the noisy observation:
one may choose its slab center and direction after observing \(Y\),
and even after retaining the entire incoming history.
The scale of the predicted error is \(\epsilon h^{1/\sigma}\);
the position blur is exactly \(h^{1+1/\sigma}\).

## 4. The full fixed-coarse KCR observation

Fix \(R_0>0\) and \(0<\theta_0\le\theta\le\theta_1\).
Use
\[
 \Sigma_h=\int_0^h r^{2/\sigma-1}
        \binom{-rI}{I}(-rI,I)\,dr,
\]
and the observed phase
\[
       Y=(X_t,V_t)+(-hZ,Z)+G,\qquad
       Z\sim N(0,R_0^2I),\quad G\sim N(0,2\theta\Sigma_h),
 \tag{NVP12}
\]
with independent \(Z,G\). This is precisely the fixed-coarse
observation used by KCR.

Transform to \((Y_x+hY_v,Y_v)\), subtract the
\(\mathcal F_s\)-known center \((X_s+2hV_s,V_s)\), and scale by
\(\operatorname{diag}(\ell I,R_0I)\).
The normalized latent increment is
\[
       U=\left(U_x+\frac{V_t-V_s}{\rho},
                         \frac{V_t-V_s}{R_0}\right).
\]
Since \(\rho\le1\), it has the tail in NVP6, with a constant
depending additionally on \(R_0\).

For
\[
 c_A=\int_0^1r^{2/\sigma-1}(1-r)^2dr,\quad
 c_B=\int_0^1r^{2/\sigma-1}(1-r)dr,\quad c_C=\sigma/2,
\]
the normalized independent Gaussian covariance has scalar block form
\[
 \begin{pmatrix}
 2\theta c_A &2\theta c_B\rho/R_0\\
 2\theta c_B\rho/R_0&1+2\theta c_C(\rho/R_0)^2
 \end{pmatrix}\otimes I_d.
 \tag{NVP13}
\]
Its determinant in each two-dimensional block is
\[
 2\theta c_A+
       4\theta^2(c_Ac_C-c_B^2)(\rho/R_0)^2\ge2\theta_0c_A>0.
\]
Its trace is uniformly bounded for \(h\le1\). Therefore its
eigenvalues lie in a fixed compact positive range. NVP7 applies
with \(m=2d\), giving
\[
 E[{\sf Q}_{\epsilon\rho}
       (\operatorname{Law}(V_t\mid\mathcal F_s,Y))]
                       \le C\epsilon^{\gamma_{\rm ph}},
 \qquad \gamma_{\rm ph}=\frac{\beta\sigma}{2d+\sigma}.
 \tag{NVP14}
\]
It again holds conditionally on \(\mathcal F_s\), after that history
is forgotten, and for terminal submeasures in their actual observed-mass
form. Constants are uniform in \(t,h,\theta\) in the displayed
ranges and in the actual law.

## 5. Fractional pair energy and covariance tails

Write \(\gamma=\gamma_x\) or \(\gamma_{\rm ph}\), according to the
observation. The posterior estimate supplies a bounded conditional
fractional norm, rather than a phase \(L^p\) assertion. If
\(0<\alpha<\gamma\), then
\[
 \int n(y)\sup_{|e|=1}
   \iint\left(\min\left\{1,\frac{|e\cdot(v-v')|}{\rho}\right\}\right)^{-\alpha}
               \pi_y(dv)\pi_y(dv')\,dy
                       \le1+\frac{C\alpha}{\gamma-\alpha}.
 \tag{NVP15}
\]
Indeed the conditional pair probability of a projected separation
less than \(r\rho\) is at most \({\sf Q}_{r\rho}(\pi_y)\).
Layer-cake integration proves the formula, including its simultaneous
directional supremum. The subpopulation mass is at most one.

For a moment-free version define the bounded dispersion
\[
 {\sf D}_\rho(\pi)=
  \inf_{\substack{|e|=1\\a\in\mathbb R}}
       \int\min\left\{1,\frac{|e\cdot v-a|^2}{\rho^2}\right\}\pi(dv).
\]
For \(0<\kappa\le1/2\),
\[
       \int n(y)1_{\{{\sf D}_\rho(\pi_y)<\kappa\}}dy
                               \le C\kappa^{\gamma/2}.
 \tag{NVP16}
\]
If the truncated second moment is below \(\kappa\), Markov's
inequality with radius \(\sqrt{2\kappa}\rho\) puts at least half
the posterior mass in one slab. NVP11 or NVP14 then applies.
Approximate minimizing directions and centers suffice.

Whenever the posterior has a finite second moment, let
\(\Gamma(y)=\operatorname{Cov}_{\pi_y}V\). Then
\[
 \int n(y)1_{\{\lambda_{\min}\Gamma(y)<\kappa\rho^2\}}dy
                                  \le C\kappa^{\gamma/2},
\]
\[
 \int n(y)1_{\{\det\Gamma(y)<\kappa\rho^{2d}\}}dy
                                  \le C\kappa^{\gamma/(2d)}.
 \tag{NVP17}
\]
The first follows by using a covariance-minimizing direction and
its mean as the center; the second uses
\(\det\Gamma\ge(\lambda_{\min}\Gamma)^d\).
For \(\kappa\) outside a small fixed range, enlarge \(C\) and use
the total mass bound. Gaussian velocity weighting before observation
makes all required conditional moments finite and is allowed by the
submeasure statement.

These are tails at a covariance scale that vanishes like
\(h^{2/\sigma}\). They do not give a positive unscaled covariance
as \(h\) tends to zero.

## 6. Scope, historical comparison, and the next use

The conditional actual PTC and maximal estimates are indispensable.
The zero-jump kinetic curve in KPG/KCT does not satisfy them after
conditioning on its incoming history. The theorem therefore adds
actual dynamic information absent from those calibrations.

JFG's genuine stable terminal decoder remains compatible.
A position blur of radius \(\ell=\rho^{1+\sigma}\) may mix velocities
separated by order \(\rho\) on a sufficiently rough Borel graph.
No operation here replaces conditioning on \(X_t+\ell N\) by
conditioning on exact \(X_t\), and no arbitrary Borel graph gets a
spatial modulus from the estimate.

The inherited
[BGS](../../2026-11-03-window/pairing_burgers_straightening_graph_tubes.md),
blob a935b84da29d86a1e3d7c55344cef92f1fe33aad, and
[its audit](../../2026-11-03-window/communication_audit_burgers_graph_tubes.md),
blob 1c654667c113c3419eb612ed82a242623f896319, were read completely.
They already give terminal tube bounds for spatially regular graph
predictors, including the threshold \(1/(1+\sigma)\), and do not
need to be re-proved here. NVP instead treats arbitrary predictors
of an explicitly noisy observation, with a uniform posterior
concentration functional and covariance tail.

For a fixed auxiliary \(h\), the noised-position observation in
NVP8 is a spatial convolution of the physical-time-retaining moment
matrix in PWI. Its row divergence commutes with that fixed convolution.
NVP17 can therefore be inserted into PWI at covariance threshold
\(\kappa h^{2d/\sigma}\), with the resulting scale loss kept.
That calculation is a separate application. The remaining native
gate is to use such a matched-scale estimate in an actual signed
covariance/source balance, or to control its degeneration while
removing the spatial blur. Neither conclusion is included here.

