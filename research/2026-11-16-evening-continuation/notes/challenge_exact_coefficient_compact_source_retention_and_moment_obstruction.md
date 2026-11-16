# Exact coefficient retention for compact sources and the moment obstruction

Date: 2026-11-16. Author: /root/challenge_geometry.
Version: ECP26 v1. Status: written auxiliary lemma and composition;
independent audit requested. No target Hölder resolution is claimed.

## ECP1. What is inherited and what is added

The compact-source and dense-focus mechanisms were already present in
the 29 October research. The present note must not be described as
discovering a generic product-source obstruction.

CPS constructs a compact phase density \(q_R\) for the exact NSA
coefficient \(a_*(x,v)\), with finite nonnegative source
\(C_Rq_R+L_{a_*}^*q_R\), zero total adjoint mass, and a persistent
spatial singularity if its lower density is realized by a law.
AGH uses the finite-source realization, product domination, Galilean
boosts, initial disintegration and a gliding-hump mixture to obtain
one spatial anchor, one common full-support receiver, one actual scalar
law and a Borel state realization with no spatial \(L^2\) occupation
patch. A full Student receiver is allowed. Its two-anchor version still
has no immutable spatially readable label. Those are stronger source
geometries than the noncompact product construction DPM26.

The first addition here is a short exact-coefficient padding lemma:
CPS's compact \(q_R\) can be realized while retaining the ORIGINAL
autonomous NSA coefficient, by two uses of EAR's off-axis argument.
The second is an explicit compact-product moving-line construction
whose conditional Gaussian moment matrix has no uniform lower bound
on ANY open positive-time region. It uses BMC's bounded arctan moment
identity directly; no new adjoint elliptic theorem is needed.

This second conclusion is a source-aware refinement/reconstruction
of the inherited CPS/AGH diagnostic, not a new main density theorem.
It still has no native nearbinary profile, vanishing original work,
or exact readable label.

## ECP2. Exact source packet

Paths are relative to the repository root. These sources were read
with the relevant supporting arguments and audits.

- NSA: research/2026-10-29-window/coupling_nonlocal_adjoint_non_l2_stationary_density.md,
  292227a25792001eea041490b653049cc5182ca5.
- NTP: research/2026-10-29-window/trace_nonlocal_tempering_bounded_potential.md,
  d1211bfccf13ce382aa6177521c0f0328aa5de91; independent audit
  coupling_audit_trace_nonlocal_tempering.md,
  dc9c5f6a7109bdecea3ec528bd24119934fe70f5.
- CPS: research/2026-10-29-window/trace_compact_phase_outgoing_subsolution.md,
  0409e1d33cb95f1b79f3bdeaf92e8a1bda2508cf.
- AGH: research/2026-10-29-window/trace_anchor_gliding_hump_density_countertest.md,
  5403dc81f2b143a88c47fa1137055f08958449ea.
- Full independent CPS/AGH audit:
  research/2026-10-29-window/root_compact_anchor_density_audit.md,
  5dfc6e0d67d4bc79224181a0ab344fb3ae28cf23.
- NSR: research/2026-10-29-window/root_nonlocal_subsolution_realization.md,
  e0d60aaaa37b3b0b3fa403748f12b392847bdce1; independent audit
  binary_nonlocal_subsolution_realization_audit.md,
  bdb10d869d380c1dd01df7823a84e4e4bb6e6570.
- EAR: research/2026-10-29-window/binary_exact_coefficient_axis_repair.md,
  193aa435ced23002ff839a5eb5f6b88a41834c1e.
- PTC: research/2026-10-28-continuation/source_power_terminal_projection_concentration.md,
  b2e48bd3e2adf15c23fc469d1f9b6860b004ccca; its two independent audits
  have hashes e186a2682c2534d91c2c9efce5d7206a1a6d5408 and
  42a7a25cae5f99aa48b277d21672b37f973daebf.
- BMC: research/2026-11-02-evening/trace_bounded_monotone_moment_chart.md,
  0374640cb5ac478f3fd0e12196447fd1d4e34107, BMC2--4.

The primary nonlocal superposition theorem used in NSR was reopened
for DPM26 in this window: Röckner--Xie--Zhang, author preprint
<https://bibos.math.uni-bielefeld.de/preprints/19-10-562.pdf>,
Definition 1.1, (1.18), Theorem 1.5 and Remark 1.6, printed pages 4--6.
The finite-horizon extension, degenerate vertical stable measure and
linear transport growth checks are exactly those in NSR's audit NSA7
and DPM26 §DPM5.

## ECP3. Exact-coefficient padding lemma

Fix the NSA order \(1<\sigma<2\), \(p=1+\sigma\), \(\gamma=11/4<p\).
Let \(a_*\) be its autonomous scalar coefficient, continuous on
\(\{x\ne0\}\), with fixed positive bounds. Absorb its fixed
\(2-\sigma\) normalization once into the physical constants.

Suppose \(q_0\) is a probability density with a finite positive
sub-\(\sigma\) moment, \(q_0\) and \(a_*q_0\) are continuous off the
axis, and

\[
 S_0=C_0q_0+L_{a_*}^*q_0\geq0,\qquad S_0(\mathbb R^2)=C_0          \tag{ECP1}
\]

is a finite measure. Suppose a strictly positive background \(q_b\)
has the same continuity and moment properties and

\[
 L_{a_*}^*q_b=B_bq_b,\qquad |B_b|\leq C_b,\qquad\int B_bq_b=0.      \tag{ECP2}
\]

Then, on each prescribed finite horizon, there is an actual
conservative law with coefficient EXACTLY \(a_*\), initial \(q_0\),
and

\[
 P_t^{q_0}\geq e^{-Ct}q_0\,dx\,dv,\qquad
 C=\max(C_0,C_b),\quad0\leq t\leq T.                              \tag{ECP3}
\]

Here \(q_0\) may vanish on an open set, including outside a compact
phase support.

### First limit: a positive padded density pins the exact coefficient

For \(0<\delta\leq1\), put

\[
 q_\delta=\frac{q_0+\delta q_b}{1+\delta}.
\]

It is strictly positive and has a finite sub-\(\sigma\) moment. Moreover

\[
 Cq_\delta+L_{a_*}^*q_\delta
 =\frac{S_0+(C-C_0)q_0+\delta(C+B_b)q_b}{1+\delta}                 \tag{ECP4}
\]

is a finite nonnegative measure of mass \(C\). Apply NSR4--5 with
its sheared Gaussian mollifier and scalar quotient

\[
 a_{\varepsilon,t}
 =\frac{(a_*q_\delta)*g_{\varepsilon,t}}
              {q_\delta*g_{\varepsilon,t}}.
\]

For fixed \(\delta>0\), on every compact off-axis set and finite time
interval this quotient tends UNIFORMLY to \(a_*\). The proof is EAR2:
the numerator and denominator are uniformly continuous there, the
denominator has a positive compact lower bound, and the Gaussian
tail is paid by their global \(L^1\) norms. The shear norms are
uniform over the finite time interval.

NSR first supplies an ACTUAL relaxed scalar limit law and its lower
marginals. PTC5 then gives \(P(X_t=0)=0\) for every deterministic
\(t>0\), hence zero time occupation of the axis. On the joint
Skorokhod/control representation, phase paths converge almost
everywhere in time. At those times off the axis, the uniform quotient
convergence and continuity of \(a_*\) identify the limiting multiplier
as \(a_*(X_{t-},V_{t-})\). Boundedness of the multiplier interval pays
the integrated passage. This is exactly EAR3's order: actual relaxed
law first, nonconcentration second, exact coefficient last.

Consequently there is an actual \(P^\delta\) with initial \(q_\delta\),
coefficient \(a_*\), and

\[
 P_t^\delta\geq e^{-Ct}q_\delta\,dx\,dv.                            \tag{ECP5}
\]

### Second limit: remove the background without changing the coefficient

The initial \(q_\delta\) have a uniform positive sub-\(\sigma\) moment.
The original uniform stable bounds therefore give compact containment,
Aldous tightness, and no fixed-time jumps, as in NSR5. Retain the
scalar control measures with the phase paths. Along a subsequence
\(\delta\downarrow0\), NSR5 again identifies an ACTUAL relaxed scalar
limit law with initial \(q_0\).

Apply PTC5 to this actual limit. Its axis occupation is zero. At
almost every convergent path time off the axis,

\[
 a_*(X_t^\delta,V_t^\delta)\longrightarrow a_*(X_t,V_t).
\]

Dominated convergence pins the relaxed limit back to the same
\(a_*\). There is no quotient approximation at this second stage,
only continuity off the zero-occupation axis. At every deterministic
time the marginals converge because the limit has no fixed jump.
The lower measures in (ECP5) converge to \(e^{-Ct}q_0\,dx\,dv\),
which proves (ECP3).

The statement is weak existence with a retained lower marginal,
not uniqueness, strong existence, a common transition family, or
a conditioning of the original law.

## ECP4. Apply the lemma to CPS and a compact Student product birth

Fix ANY \(R>0\). CPS supplies its probability density \(q_R\) on
\([-R,R]\times[-1,1]\) and (ECP1) for the full stable operator.
Both \(q_R=W_R\mu_\sigma/Z_R\) and \(a_*q_R\) are continuous off the
axis: \(W_R\) is smooth and the NSA angular profiles are continuous
there. Every initial moment is finite.

The NTP probability \(q_b\) supplies (ECP2). Its positive small
phase moment is explicitly checked in DMI2; one can choose
\(0<\beta<(\gamma-2)/p\). Its off-axis positivity and continuity
are immediate from the same profile and its positive smooth weight.
Thus ECP3 applies to CPS without a coefficient relaxation:

\[
 P_t^{R}\geq e^{-Ct}q_R\,dx\,dv
 \quad\hbox{under the original autonomous }a_*.                   \tag{ECP6}
\]

Let

\[
 \rho_R(x)=c_R|x|^{-\gamma/p}1_{\{|x|<R\}},\qquad
 r(v)=c_\sigma(1+v^2)^{-(1+\sigma)/2},\qquad
 \Pi_R(dx,dv)=\rho_R(x)r(v)\,dx\,dv.                              \tag{ECP7}
\]

The source is a literal product. It has compact spatial support,
the common full Student receiver, and a positive spatial Frostman
exponent \(1-\gamma/p\). CPS5 and the positive lower bound of \(r\)
on \([-1,1]\) give \(q_R\leq A_R\rho_Rr\).

Choose \(0<\theta_R<\min(1,A_R^{-1})\). The complementary probability
\((\Pi_R-\theta_Rq_R)/(1-\theta_R)\) has a finite positive sub-\(\sigma\)
moment. EAR4 supplies an actual law from it under the SAME \(a_*\).
Mixing these two laws therefore retains that deterministic original
coefficient and gives

\[
 P_0^{\rm prod}=\Pi_R,\qquad
 P_t^{\rm prod}\geq\theta_R e^{-Ct}q_R\,dx\,dv.                    \tag{ECP8}
\]

All tails are present after birth. Nothing has been killed or stopped
in the resulting conservative law. The source may be supported in
any prescribed bounded spatial interval by choosing \(R\); the
positive lower coefficient may become small but remains fixed on
every prescribed finite horizon.

## ECP5. Dense Galilean lines with ONE common compact product source

This subsection reconstructs the moving-focus part of AGH, retaining
a direct lower phase density instead of passing to a single anchor.

Choose a dense countable set of slopes \(c_n\in\mathbb R\), for example
the rationals, and positive weights \(\omega_n\) summing to one.
The Galilean transform

\[
 (X_t,V_t)\mapsto(X_t+c_nt,V_t+c_n)                               \tag{ECP9}
\]

of \(P^R\) has coefficient
\(a_n(t,x,v)=a_*(x-c_nt,v-c_n)\), unchanged physical ellipticity,
and lower density

\[
 e^{-Ct}q_R(x-c_nt,v-c_n).                                       \tag{ECP10}
\]

Its initial density is \(q_R(x,v-c_n)\). CPS5 and positivity of
the SAME Student \(r\) on \([c_n-1,c_n+1]\) give a finite \(A_n\) with

\[
 q_R(x,v-c_n)\leq A_n\rho_R(x)r(v).
\]

As in ECP4, embed it with a positive weight \(\theta_n\) into an
actual law \(P^n\) from EXACTLY \(\Pi_R\), retaining coefficient \(a_n\).
Existence of the complementary law follows by inverse Galilean
transformation and EAR4 for \(a_*\). Every component thus starts
with precisely the same product, not merely comparable products, and

\[
 P_t^n(dx,dv)\geq\theta_n e^{-Ct}
                  q_R(x-c_nt,v-c_n)dx\,dv.                      \tag{ECP11}
\]

No uniform positive lower bound on the \(\theta_n\) is needed.

Form the one-time mixture \(\nu_t=\sum_n\omega_nP_t^n\).
Its initial probability is still \(\Pi_R\). Condition the scalar
flux \(\sum_n\omega_na_nP_t^n dt\) on \(dt\,\nu_t\), obtaining a
single Borel \(\bar a(t,x,v)\in[\lambda,\Lambda]\).
As in NSR5/AGH6, bounded compact-test generators give the exact
forward equation. The narrowly continuous curve and the uniform
linear-drift/stable-jump growth bounds satisfy the checked RXZ
superposition theorem. Its resulting actual law \(\bar P\) has
every \(\nu_t\), initial \(\Pi_R\), and this ONE deterministic
time/state coefficient. In particular

\[
 \bar P_t(dx,dv)\geq\omega_n\theta_n e^{-Ct}
                 q_R(x-c_nt,v-c_n)dx\,dv
 \quad\hbox{for every }n.                                      \tag{ECP12}
\]

State averaging is only used after all component laws have been
constructed. It preserves the complete one-time phase measures,
not a selected conditional label or backward profile.

## ECP6. No open-region Gaussian moment floor, by the original moment identity

For the actual law in ECP5 write

\[
 A(t,x)=\mathbb E_{\bar P}\!\left[
 e^{-V_t^2}\begin{pmatrix}1&V_t\\V_t&V_t^2\end{pmatrix}
                  \middle|\,t,X_t=x\right],\qquad
 \rho(dt,dx)=dt\,\bar P_t(dx,\mathbb R).
\]

Suppose \(A\geq\kappa I_2\), relative to \(\rho\), on a nonempty
open \(O\subset(0,T)\times\mathbb R\). Density of the slopes gives
some \(c=c_n\) whose line \(x=ct\) meets \(O\) at a positive time.
The inverse Galilean coordinate map then gives a rectangle
\(J\times(-r,r)\), \(|J|>0\), such that
\((t,y+ct)\in O\) throughout that rectangle.

Apply BMC2--4 to the WHOLE actual law in the coordinates

\[
 Y_t=X_t-ct,\qquad U_t=V_t-c,\qquad Y'=U.
\]

Its full original jump bounds are unchanged. The bounded test
\(\arctan U\) and a bounded spatial primitive give

\[
 \int_J\int u\arctan u\,\bar P_t^{(c)}(dy,du)dt
                    \leq C_Jdy.                               \tag{ECP13}
\]

Here \(\bar P^{(c)}\) is the entire law in these coordinates, not
the \(n\)-th selected component. The proof uses only bounded test
drift/quadratic variation and the nonnegative transport integrand;
no first moment or conditional density is assumed.

The function

\[
 \frac{e^{-(u+c)^2}u^2}{u\arctan u}
\]

has a removable limit at zero, is continuous nonnegative elsewhere,
and tends to zero at infinity. Its supremum \(C_c\) is finite.
Hence the left side of (ECP13) bounds from above, up to \(C_c\),
the time-integrated measure with integrand
\(e^{-V_t^2}(V_t-c)^2\).

On the other hand, testing the supposed matrix floor against the
fixed vector \((-c,1)\) gives

\[
 \int e^{-v^2}(v-c)^2\,\bar P_t(dx,dv)dt
          \geq\kappa(1+c^2)\rho(dt,dx)
                  \quad\hbox{on }O.                            \tag{ECP14}
\]

Thus the time-integrated \(Y\)-marginal on \((-r,r)\) would be bounded
above by a finite multiple of \(dy\). Equation (ECP12), now using
its component with slope \(c\), gives instead

\[
 \int_J\bar P_t^{(c)}(dy,\mathbb R)dt
 \geq c_{J,n}\!\int q_R(y,u)du\,dy
 \geq c'_{J,n}|y|^{-(\gamma-1)/p}dy                              \tag{ECP15}
\]

near zero, an essentially unbounded density. This is a contradiction.

Consequently NO nonempty open positive-time region admits a uniform
lower conditional Gaussian matrix bound, even for this genuine
compact-spatial Student product birth, one fixed full-stable tuple,
and one Borel state row. Every deterministic positive-age rectangle
is included.

The same statement holds for the SAME grounded population \(g(V)\bar P\)
whenever \(g\) is bounded and has a positive lower bound on each compact
velocity interval, as the native Student-type grounds do. For the
upper bound multiply the moment integrand by \(\|g\|_\infty\); for
the lower bound use \(g(c+u)\geq c_n>0\) on a sufficiently small
velocity core in (ECP15). No change of prior is made.

## ECP7. Conclusions and limits

The exact-coefficient padding in ECP3--4 is the added realization
statement. The generic density obstruction and its anchor/product
architecture come from CPS/AGH; their prior proofs and audits are
preserved and explicitly credited.

These results eliminate compact spatial support, an independent full
Student receiver, a positive Frostman bound, and fixed positive age
as SUFFICIENT generic explanations for CAO's moment floor. They do
not eliminate any proof using the additional same-original-law
nearbinary profile, vanishing full-mark energy, source ancestry,
spatial fidelity and immutable-label constraints. In particular
state projection has not been shown to preserve those constraints.

No bounded classical solution violating any Hölder exponent is
constructed. The fixed-tuple/all-positive-exponents refutation
criterion of the target is untouched. A further source-only
minorization claim must either use a stronger quantitative source
hypothesis or identify an actual native structural premise beyond
the ones tested here.
