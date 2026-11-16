# Product births with no open conditional Gaussian moment floor

Date: 2026-11-16. Author: /root/challenge_geometry.
Version: DPM26 v1. Status: written auxiliary countercalibration; independent
audit requested. This composes inherited actual-law results; it is not a
classical counterexample to the target Hölder estimate.

## DPM1. Statement and exact scope

There are fixed parameters \(d=1\), \(1<\sigma<2\), and
\(0<\lambda\leq\Lambda<\infty\) with the following property. For every
prescribed finite horizon \(T>0\), there are ONE Borel time/state scalar
coefficient \(a_T(t,x,v)\in[\lambda,\Lambda]\), an actual conservative
kinetic martingale law with generator

\[
 L_t\varphi=v\partial_x\varphi+a_T(t,x,v)I_\sigma\varphi,\qquad
 I_\sigma\varphi(v)=\operatorname{PV}\int
 [\varphi(v+w)-\varphi(v)]|w|^{-1-\sigma}\,dw,                 \tag{DPM1}
\]

and a genuine product initial probability

\[
 P_0(dx,dv)=\bar\rho_0(x)\,dx\,r(v)\,dv,\qquad
 r(v)=c_\sigma(1+v^2)^{-(1+\sigma)/2},                        \tag{DPM2}
\]

with the following properties.

1. The spatial source has a positive uniform Frostman exponent:
   \(\int_{y-r}^{y+r}\bar\rho_0(x)dx\leq Cr^{\beta_0}\) for some
   \(\beta_0>0\), all \(y\in\mathbb R\), and \(0<r\leq1\).
   Both initial factors have a common finite positive sub-\(\sigma\) moment.
2. For every nondegenerate time interval \(J\subset[0,T]\), the actual
   spatial occupation \(\rho_J(dx)=\int_JP_t(dx,\mathbb R)dt\) is not
   bounded above by a finite multiple of Lebesgue measure on ANY
   nonempty open spatial interval.
3. Write \(\rho(dt,dx)=dt\,P_t(dx,\mathbb R)\), and define the bounded
   conditional Gaussian moment matrix relative to this actual measure:
   \[
    A(t,x)=\mathbb E\left[
     e^{-V_t^2}\begin{pmatrix}1&V_t\\V_t&V_t^2\end{pmatrix}
                         \middle|\,t,X_t=x\right].          \tag{DPM3}
   \]
   There is no nonempty open \(O\subset(0,T)\times\mathbb R\) and no
   \(\kappa>0\) for which \(A\geq\kappa I_2\) for \(\rho\)-almost every
   point of \(O\). In particular no fixed positive-age open rectangle
   admits this lower bound.
4. Conclusion 3 also holds after weighting the population by any fixed
   bounded positive \(g(v)\) that is bounded below near \(v=0\), with
   the conditional matrix taken relative to that SAME weighted spatial
   population.

The product factors and physical ellipticity tuple do not depend on
\(T\). The projected coefficient and chosen law may depend on \(T\).
The resulting coefficient is a single deterministic state row, not a
hidden samplewise choice of different rows. Every receiving tail is
retained. Only weak existence is asserted.

The spatial source is unbounded and NOT compactly supported. No literal
sharp-family first-cohort ancestry, immutable spatially readable bit,
nearbinary profile, vanishing original jump work, or classical solution
is supplied. The Frostman exponent is small; no claim above the
source-Duhamel threshold is made. These are essential scope limitations.

## DPM2. Exact inherited inputs and provenance

The following sources and indicated audits were read for this composition.
Paths are relative to the repository root.

- NSA: research/2026-10-29-window/coupling_nonlocal_adjoint_non_l2_stationary_density.md,
  blob 292227a25792001eea041490b653049cc5182ca5.
- FST: research/2026-10-29-window/trace_nonlocal_finite_source_tempering.md,
  blob 5467103a2bc346823b2f575a3c63c6cad3cccdfe.
- EAR: research/2026-10-29-window/binary_exact_coefficient_axis_repair.md,
  blob 193aa435ced23002ff839a5eb5f6b88a41834c1e.
- PCK: research/2026-10-29-window/root_product_stable_clock_countertest.md,
  blob d46f609cccc8f5a9d765dbf68a9d2db7ea0aa23b.
  Its audit in that window is coupling_audit_product_stable_clock_countertest.md,
  blob e18609e67772136d9051177a26eba9332d5ad76d.
- NSR: research/2026-10-29-window/root_nonlocal_subsolution_realization.md,
  blob e0d60aaaa37b3b0b3fa403748f12b392847bdce1.
  Its audit is binary_nonlocal_subsolution_realization_audit.md,
  blob bdb10d869d380c1dd01df7823a84e4e4bb6e6570.
- DMI: research/2026-10-29-window/coupling_dense_mixture_actual_law_integration.md,
  blob d347f6551581988b49c34fd1df49052d7886c251.
  The integration review is root_density_countertest_integration_audit.md,
  blob ce5609c2ac39be94abb2a096d8d390242b02e9f9.
- BMC: research/2026-11-02-evening/trace_bounded_monotone_moment_chart.md,
  blob 0374640cb5ac478f3fd0e12196447fd1d4e34107, especially BMC2--4.
  The same local moment bound is MC17 in
  research/2026-11-02-evening/root_measure_clock_bounded_moment_chart.md.

NSA/FST/EAR/PCK already supply persistent singularity under an actual
product-born scalar full row. DMI supplies the dense translation and
forward-flux construction for a NONPRODUCT initial density. NSR5 supplies
the state-projection/superposition interface. BMC supplies the bounded
arctan moment estimate.

The present contribution is their source-aware composition: retain one
COMMON Student receiver across translated product laws, then use the
dense spatial singularities and BMC to exclude an open-region moment
floor. No clock-explosion or hitting theorem is needed. No occupation
absolute-continuity theorem is needed: all inequalities below compare
measures, and conditional matrices are their Radon--Nikodym derivatives.

## DPM3. An actual product law with the exact Student receiver

Fix \(\gamma=11/4\) and one \(\sigma<2\) sufficiently close to two for
NSA, with \(p=1+\sigma>\gamma\). Use its scalar coefficient \(a_*(x,v)\),
absorbing the fixed factor \(2-\sigma\) into the physical ellipticity
constants once. FST and EAR provide the probability density

\[
 q(x,v)=Z^{-1}(1+x^2+|v|^{2p})^{-m}\mu_\sigma(x,v)             \tag{DPM4}
\]

and an actual law \(P^q\) with THIS coefficient satisfying

\[
 P_t^q(dz)\geq e^{-Ct}q(z)dz,\qquad0\leq t\leq T.             \tag{DPM5}
\]

Choose \(m\) sufficiently large for FST and \(pm\geq p\). EAR5 gives

\[
 q(x,v)\leq C|x|^{-\gamma/p}(1+x^2)^{-m/2}
                                (1+v^2)^{-pm/2}.
\]

Normalize \(\rho_0(x)=c_x|x|^{-\gamma/p}(1+x^2)^{-m/2}\) to mass one.
Because \(pm\geq p\), the velocity factor is at most a fixed multiple
of the Student \(r\) in (DPM2), so

\[
 q(x,v)\leq C_0\rho_0(x)r(v).                               \tag{DPM6}
\]

For \(0<c<\min(1,C_0^{-1})\), the complement
\(q_c=(\rho_0r-cq)/(1-c)\) is a probability with a positive sub-\(\sigma\)
moment. EAR4 supplies a law from \(q_c\) with the SAME \(a_*\).
Their mixture \(P^0=cP^q+(1-c)P^{q_c}\) therefore solves that one
martingale problem and has

\[
 P_0^0=\rho_0r\,dx\,dv,\qquad
 P_t^0\geq c e^{-Ct}q\,dx\,dv.                              \tag{DPM7}
\]

This changes only EAR/PCK's product domination, not its existence proof.
The Student receiver is smooth positive, has bounded relative first and
second derivatives, and obeys

\[
 \sup_{|v|\leq R,v'}r(v')|v'-v|^{1+\sigma}<\infty             \tag{DPM8}
\]

for each fixed departure radius \(R\). Thus it is a legitimate finite
receiving subkernel of the original stable lower row from bounded
departures.

Set \(\beta_0=1-\gamma/p>0\). The even spatial factor is nonincreasing
in \(|x|\), so its largest mass in an interval of radius \(r\) is at
the origin and is at most \(Cr^{\beta_0}\). Its positive tail moment
is paid by large \(m\). Near two, \(\beta_0\) is close to \(1/12\),
well below \(\sigma/(1+\sigma)\).

For \(b=(\gamma-1)/p\in(0,1)\), FST's retained local profile gives

\[
 \int q(x,v)dv\geq c_1|x|^{-b},\qquad0<|x|<\delta.           \tag{DPM9}
\]

The same estimate holds for \(\int g(v)q(x,v)dv\) when \(g\) is as in
DPM1: restrict to \(|v|\leq |x|^{1/p}\), where \(g\) and the tempering
factor have positive lower bounds and the NSA profile is at least
\(c|x|^{-\gamma/p}\).

## DPM4. Dense translations preserve the product source

Take a countable dense set \(\{\xi_n:n\geq1\}\subset\mathbb R\) and
strictly positive weights with

\[
 \sum_n\omega_n=1,\qquad
 \sum_n\omega_n|\xi_n|^\beta<\infty                           \tag{DPM10}
\]

for a fixed initial moment exponent \(0<\beta<\min(1,\sigma)\).
Normalized \(2^{-n}/(1+|\xi_n|^2)\) will do. Translate \(P^0\) only in
position, obtaining laws \(P^n\) with coefficient
\(a_n(x,v)=a_*(x-\xi_n,v)\) and

\[
 P_0^n=\rho_0(x-\xi_n)r(v)dx\,dv,\qquad
 P_t^n\geq c e^{-Ct}q(x-\xi_n,v)dx\,dv.                      \tag{DPM11}
\]

Constants and bounds are independent of \(n\). Define

\[
 \nu_t=\sum_n\omega_nP_t^n,\qquad
 \bar\rho_0(x)=\sum_n\omega_n\rho_0(x-\xi_n).                 \tag{DPM12}
\]

The receiver is the SAME in every term, hence
\(\nu_0=\bar\rho_0(x)r(v)dx\,dv\) is exactly product. The Frostman
constant is unchanged by this positive mixture. For the initial
moment use \(|x+\xi_n|^\beta\leq|x|^\beta+|\xi_n|^\beta\).

Each actual stable law has no fixed deterministic jump time, by its
absolutely continuous jump compensator, and has continuous transport.
Its marginal curve is narrowly continuous. Dominated convergence in
the summable series proves the same for \(\nu_t\). Equivalently the
countable hidden-index path mixture has these marginals. That mixture
alone is NOT claimed to solve a single state-row problem; the next
step is required.

## DPM5. Scalar flux projection and actual single-row realization

On the finite horizon form

\[
 m(dt,dz)=dt\,\nu_t(dz),\qquad
 \zeta(dt,dz)=\sum_n\omega_n a_n(z)P_t^n(dz)dt.
\]

We have \(\lambda m\leq\zeta\leq\Lambda m\). Take the Borel
Radon--Nikodym derivative \(\bar a=d\zeta/dm\in[\lambda,\Lambda]\),
with arbitrary admissible values on the null exceptional set.
For every compact smooth physical test \(\varphi\), both
\(v\partial_x\varphi\) and \(I_\sigma\varphi\) are globally bounded.
Summing the original martingale expectation identities is therefore
legitimate and gives

\[
 \nu_t(\varphi)=\nu_0(\varphi)+
 \int_0^t\int[v\partial_x\varphi+
                    \bar a(s,z)I_\sigma\varphi]\,d\nu_s\,ds. \tag{DPM13}
\]

The needed nonlocal superposition interface is NSR5. Its primary source
was reopened on 16 November 2026: Röckner--Xie--Zhang,
*Superposition principle for non-local Fokker--Planck--Kolmogorov
operators*, author-hosted preprint
<https://bibos.math.uni-bielefeld.de/preprints/19-10-562.pdf>,
Definition 1.1, (1.18)--(1.20), Theorem 1.5, Remark 1.6, printed pages
4--6. The theorem represents a narrowly continuous probability weak
solution by a càdlàg martingale law under its uniform growth bounds;
degenerate phase jump measures are allowed.

Here there is no diffusion, the drift \((v,0)\) has linear growth, and
the phase jump measure is
\(\bar a(t,x,v)\delta_0(dw_x)|w_v|^{-1-\sigma}dw_v\).
Its small-jump quadratic integral is bounded by
\(C\int_0^1r^{1-\sigma}dr\), and its normalized large-jump logarithmic
integral by \(C\int_1^\infty\log(1+r)r^{-1-\sigma}dr\).
Both are finite uniformly. Thus (1.18), and hence the weak-solution
integrability conditions, hold. For the source's literal global-time
formulation, continue the curve after \(T\) by the constant-coefficient
kinetic stable evolution from \(\nu_T\), with coefficient \(\lambda\).
This is the finite-horizon convention already checked in NSR's audit,
NSA7.

Apply superposition and restrict to \([0,T]\). The resulting actual
law \(\bar P\) has exactly the marginals \(\nu_t\) at every deterministic
time and the single Borel coefficient \(\bar a\). Coordinate and jump
tests give \(X_t=X_0+\int_0^tV_sds\), the full stable velocity compensator,
zero symmetric-truncation velocity drift, and no continuous velocity
martingale. No future conditioning, tail deletion, or coefficient
identification with one of the components has occurred.

## DPM6. Every interval contains a persistent singularity

For every \(n\), the unchanged marginals satisfy

\[
 \nu_t(dx,dv)\geq c\omega_n e^{-Ct}q(x-\xi_n,v)dx\,dv.         \tag{DPM14}
\]

Fix a nonempty open spatial interval \(U\) and nondegenerate time
interval \(J\subset[0,T]\). Choose \(\xi_n\in U\) and a smaller
neighborhood of it contained in \(U\). Equations (DPM9) and (DPM14) give

\[
 \rho_J(dx)\geq c\omega_n |J|e^{-CT}
                     |x-\xi_n|^{-b}dx                     \tag{DPM15}
\]

on that neighborhood. Its lower density is essentially unbounded,
contradicting every finite \(L^\infty\) upper measure bound on \(U\).
For these parameters \(b>1/2\), so it also excludes an \(L^2\) spatial
occupation density there, but that strengthening is unnecessary below.
The identical argument works with the grounded population by DPM3.
No differentiation or pointwise summation of the singularities is needed.

## DPM7. The inherited bounded-monotone moment bound

This reconstructs only BMC2--4's needed estimate. It applies to any
actual one-dimensional increment-even full upper-stable row.

Let \(\psi(v)=\arctan v\). Its value and first two derivatives are
bounded, so the small/large mark split gives

\[
 |L\psi|\leq C_{\sigma,\Lambda},\qquad
 \int[\psi(v+w)-\psi(v)]^2K(dw)\leq C_{\sigma,\Lambda}.        \tag{DPM16}
\]

For \(h\in C_c^\infty(\mathbb R)\), \(h\geq0\), take its bounded
primitive \(H(x)=\int_{-\infty}^xh(y)dy\). The actual product rule on
\(J=[s,t]\) is

\[
 \begin{split}
 \int_s^t h(X_r)V_r\psi(V_r)dr
 &=H(X_t)\psi(V_t)-H(X_s)\psi(V_s)\\
 &\quad-\int_s^tH(X_r)L\psi(V_r)dr-M_{s,t}.                 \tag{DPM17}
 \end{split}
\]

First stop on bounded phase ranges. The bounded integrand \(H\) and
(DPM16) pay the martingale quadratic variation. The endpoint product
is bounded by \((\pi/2)\|h\|_1\), and the drift has absolute expectation
at most \(C|J|\|h\|_1\). Remove the stops by Fatou/monotone convergence:
the transport integrand \(h(X)V\arctan V\) is nonnegative. Therefore

\[
 \int_J\mathbb E[h(X_r)V_r\arctan V_r]dr
                 \leq(\pi+C|J|)\|h\|_1.                   \tag{DPM18}
\]

Equivalently, as a spatial measure,

\[
 \int_J\int v\arctan v\,\bar P_r(dx,dv)dr\leq C_Jdx.         \tag{DPM19}
\]

This bound holds for every \(0<\sigma<2\). No global first moment,
spatial density, or mark truncation is required. The broader BMC chart
is not imported without its other premises.

The continuous nonnegative ratio
\(e^{-v^2}v^2/(v\arctan v)\), with its removable value at zero, is
bounded. Thus

\[
 \int_J\int e^{-v^2}v^2\,\bar P_r(dx,dv)dr\leq C'_Jdx.        \tag{DPM20}
\]

A bounded positive weight \(g\) changes only the constant.

## DPM8. Every open conditional moment floor is impossible

If \(A\geq\kappa I_2\) relative to the actual spatial occupation on
an open \(O\subset(0,T)\times\mathbb R\), choose a rectangle
\(J\times U\subset O\) with \(|J|>0\). The second diagonal entry says

\[
 \int e^{-v^2}v^2\,\bar P_t(dx,dv)dt
       \geq\kappa\rho(dt,dx)\quad\hbox{on }J\times U.
\]

After time integration, (DPM20) gives
\(\rho_J|_U\leq(C'_J/\kappa)dx\), contrary to (DPM15). This proves
DPM1.3. The same measure argument for \(g\bar P\), using the grounded
lower bound and the last sentence of DPM7, proves DPM1.4.

Consequently independent fresh velocity on a full interval, a genuine
common Student receiver, positive spatial Frostman exponent, fixed
positive age, finite sub-\(\sigma\) moment, and full original
ellipticity do not alone imply CAO's open-region moment matrix floor.

## DPM9. Native limitations and next executable test

The source is not compactly supported. Truncating it and asserting
(DPM14) is invalid without a proof: the retained singularity might be
distributed among infinitely many initial spatial pieces. Scalar flux
projection preserves the uncolored one-time measures; it does not
preserve a prescribed native profile, immutable tag, or law/profile and
source-trace identities. A two-color application must pay those
interfaces separately.

Two distinct questions remain:

- Does compact spatial support together with the exact old-cohort
  ancestry force a moment floor that this noncompact source evades?
- Can the actual same-source nearbinary/vanishing-work sequence force
  a weaker quantitative restriction on moment degeneracy, sufficient
  for CAO or another overlap argument?

Neither is settled here. The next concrete test is whether a retained
PCK singular lower law can be localized to a single bounded
initial-position component under the same original row and at fixed
positive ages. A truncation or future conditioning alone does not pay
that claim.
