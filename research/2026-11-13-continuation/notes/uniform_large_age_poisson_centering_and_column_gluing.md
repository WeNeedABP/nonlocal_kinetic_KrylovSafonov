# Uniform large-age Poisson centering and fixed-column gluing

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **MCS-A**, version 1, an addendum to MCS.
Status: auxiliary concentration, fine-face, and gluing estimates;
independent audit requested. The full physical current remains open.

This makes the large fixed rescaling h=M*tau uniform for M>=1.
It also proves a centered absolute-deviation envelope. The latter controls
a specified native classifier; it is not silently converted into a stronger
comparison of optimal Brier risks.

## 1. The same core, with M allowed to be large

Use the exact native cohort and common Poisson core of MCS v1,
97c7fe17997ca77370752b28ca7d6184cc2b39a2. Keep the observed original
birth S, both immutable tags, all true exits, and the unchanged physical
continuation. Write a=m/sigma>1 and use MCS's SAME thinning probabilities
p_z(w), so
\[
 p_z(w)\le P e^{-a|z-b(w)|},\qquad
 \int k_0(w)p_z(w)^{1-\epsilon}dw\le C_\epsilon e^z
 \tag{A1}
\]
whenever 0<epsilon<n/m. Fix ANY finite M>=1 and set
\[
 \tau_z=e^{-z},\quad \ell_z=e^{-z/\sigma},\quad
 h_z=M e^{-z},\quad \kappa_z=c_*e^z.
 \tag{A2}
\]
Thus \(\kappa_z h_z=c_*M\). At elapsed physical age c,
\[
 L_{M,z}(c)=e^{-c/h_z}
 +\frac1{c_*M}\int_{0<s\le c}
       e^{-(c-s)e^z/M}1_{\{u\le p_z(w)\}}N(ds,dw,du).
 \tag{A3}
\]
Conditionally on the genuine first-source data, N has intensity
\(ds\,k_0(w)dw\,du\), exactly as in MCS. These remain overlapping
markings of ONE actual core, not added physical channels.

For every z,c,
\[
 E L_{M,z}(c)=1,\qquad
 E|L_{M,z}(c)-1|^2
   =\frac{1-e^{-2c/h_z}}{2c_*M}\le\frac{C}{M}.
 \tag{A4}
\]
The seed is included. No stationary past or infinite physical horizon
is used. In particular these formulas remain valid when h_z>H.

## 2. Add-one influence and its uniform exponential square norm

Define the positive and centered-absolute cumulative weights
\[
 A_Z(c)=\int_0^Z L_{M,z}(c)dz,\qquad
 F_Z(c)=\int_0^Z|L_{M,z}(c)-1|dz .
\]
Adding one core point at age a=c-s, mark w, and uniform u changes F_Z
in absolute value by at most
\[
 W_Z(a,w,u)=\frac1{c_*M}\int_0^Z
               e^{-a e^z/M}1_{\{u\le p_z(w)\}}dz.
 \tag{A5}
\]
The localization in A1 gives
\[
 0\le W_Z\le \frac{C}{M}\log(1/u).
 \tag{A6}
\]
If u>P the influence is zero. Choose a small fixed epsilon>0 such
that 2epsilon<n/m. Whenever \(0\le\theta\le c_1M\), with c_1 small
enough depending only on epsilon and A6,
\[
 e^{\theta W_Z}\le u^{-\epsilon}.
\]
Using A6 once more,
\[
 W_Z^2e^{\theta W_Z}
   \le\frac{C}{M}W_Z\log(1/u)u^{-\epsilon}.
\]
Now integrate against the actual deterministic Poisson intensity
on 0<a<c. The age integral is at most \(M e^{-z}\), and
\[
 \int_0^p\log(1/u)u^{-\epsilon}du
 \le C_\epsilon p^{1-2\epsilon}.
\]
A1 at exponent 2epsilon therefore proves the uniform bound
\[
 \boxed{\quad
 \int_0^c\int k_0(w)dw\int_0^1
       W_Z(a,w,u)^2e^{\theta W_Z(a,w,u)}du\,da
 \le \frac{C Z}{M},
 \quad 0\le\theta\le c_1 M.
 \quad}
 \tag{A7}
\]
Every full tail is retained. The factor M from the physical age
integration cancels one factor 1/M from the normalized count.

## 3. Self-contained Poisson concentration for F_Z

Here is the concentration fact used, including its proof. If a real
Poisson functional F has deterministic add-one bound
\[
 |F(\Pi+\delta_x)-F(\Pi)|\le W(x),
\]
and the displayed integrals exist, then for theta>=0,
\[
 \log E e^{\theta(F-EF)}
 \le\int(e^{\theta W(x)}-1-\theta W(x))\,\Lambda(dx).
 \tag{A8}
\]
First take a finite intensity truncation. Attach an independent
auxiliary reveal coordinate r in [0,1] to each point and reveal points
with reveal coordinate at most r. The Doob martingale
\(M_r=E[F(\Pi_1)\mid\Pi_r]\) has compensated-Poisson integrand
\[
 H_r(x)=E[F(\Pi_r+\Pi_{(r,1]}+\delta_x)
              -F(\Pi_r+\Pi_{(r,1]})\mid\Pi_r].
\]
Hence |H_r(x)|<=W(x). The exponential compensated-jump martingale,
first stopped when needed, bounds its log moment-generating function
by \(\int_0^1\int(e^{\theta W}-1-\theta W)d\Lambda\,dr\);
for |h|<=W, the convex jump remainder
\(e^{\theta h}-1-\theta h\) is at most the same expression at W.
This proves A8 for bounded truncations. Increasing the finite mark/time
truncations gives F_Z in L1, because
\(F_Z\le A_Z+Z\) and \(E A_Z=Z\); alternatively the add-one influences
are integrable. Fatou and convergence of the means give A8 in the
present full-core setting. The reveal coordinate is only a proof of
concentration, not extra information exposed to the native decoder.

By A4, \(E F_Z\le C Z/\sqrt M\). The elementary inequality
\(e^r-1-r\le r^2e^r/2\), A7, and A8 yield
\[
 \log E e^{\theta(F_Z-EF_Z)}
       \le C\theta^2 Z/M,\qquad 0\le\theta\le c_1M.
 \tag{A9}
\]
All constants are independent of c, M, the classical index, and the
first-source data. Conditional versions obey the same constants.

Take theta=theta_0*sqrt(M), with fixed theta_0>0 sufficiently small.
For a fixed sufficiently large K, A9 gives at every positive integer n
\[
 P\!\left(F_n(c)>\frac{K n+r}{\sqrt M}\right)
       \le e^{-2n-\theta_0r}.
\]
Define
\[
 R_M(c)=\frac K{\sqrt M}
   +\frac1{\sqrt M}
      \max\!\left(0,\sup_{n\ge1}\{\sqrt M F_n(c)-K n\}\right).
\]
Monotonicity of F_Z and a countable union bound show
\[
 \boxed{\quad
 F_Z(c)\le\frac{K Z}{\sqrt M}+R_M(c)\quad\hbox{for ALL }Z\ge0,
 \qquad E R_M(c)\le\frac C{\sqrt M}.
 \quad}
 \tag{A10}
\]
Moreover \(E\exp[\theta_0\sqrt M R_M(c)/2]\le C\).
The countable definition supplies a jointly measurable version in c.
In particular,
\[
 A_Z(c)\le (1+K/\sqrt M)Z+R_M(c).
 \tag{A11}
\]
This proves a version of MCS13--14 uniform over M>=1.

## 4. Random thresholds and the specified native classifier

For any nonnegative random threshold T(c), with ANY dependence on
the counts, label, and physical path, the PATHWISE inequality A10 gives
\[
 E\int_0^{T(c)}|L_{M,z}(c)-1|dz
       \le\frac C{\sqrt M}(E T(c)+1).
 \tag{A12}
\]
No stopping-time or independence assertion is used.

Let \(D(c)=|\theta_\alpha(S+c,X_{S+c})-I|\) be MCS's one ordinary
native decoder error. The native bound is
\[
 E\int_{\mathcal C}D(c)dc\le C(\alpha+e_j)
\]
on the fixed physical strip \(\mathcal C\). Applying A12 with
\(T(c)=D(c)/(b_0\alpha)\) and integrating in c yields
\[
 E\int_{\mathcal C}\int_0^\infty
 |L_{M,z}(c)-1|1_{\{D(c)>b_0\alpha z\}}dz\,dc
 \le \frac C{\sqrt M}(1+e_j/\alpha).
 \tag{A13}
\]

The displacement term is also small. Choose beta_0>0 with
2beta_0 below an available natural velocity moment and beta_0<sigma.
A4 and Cauchy--Schwarz give
\[
 E|L_{M,z}-1|\,|\tau_zV+W_{\tau_z}|^{\beta_0}
       \le C M^{-1/2}\tau_z^{\beta_0},
\]
where the independent TBC copy is the SAME one as in MCS.
Markov's inequality therefore pays the displacement indicator of
MCS16 by \(C M^{-1/2}e^{-3\beta_0z/4}\).

Consequently, for the SPECIFIED separated-level nearest classifier
J_(L,z)(S,O) in MCS16,
\[
 \int_{z_0}^{c_f/\alpha}\int_{L_0}^{2L_0}
 E\!\left[|L_{M,z}(L-\tau_z)-1|
                   |I-J_{L,z}(S,O)|^2\right]dL\,dz
 \le\frac C{\sqrt M}(1+e_j/\alpha).
 \tag{A14}
\]
After the prescribed fixed-alpha classical passage this is C/sqrt(M).

Using A11 directly in MCS's original proof, or adding A14 to the
ordinary classifier loss, gives
\[
 \boxed{\quad
 \int_{z_0}^{c_f/\alpha}\int_{L_0}^{2L_0}B^I_{\nu_{M,z}}(L,z)
                             dL\,dz\le C
 \quad}
 \tag{A15}
\]
UNIFORMLY in M>=1. LCT applies with \(\kappa h=c_*M\ge c_*\),
so the SAME F/U true-variance transfer has error at most
\(C d_j Z_\alpha\), also uniform in M.

A14 alone does NOT imply that the optimal Brier risks under mu and nu
differ by C/sqrt(M) after logarithmic integration. Adding mass correctly
classified by J can still increase an optimal Brier risk because of
opposite-color mass already present at that output. Such a conclusion
requires its own argument; it is not used here.

## 5. Fixed logarithmic columns and their exact gluing cost

The same proof is valid if z in A2--A3 is replaced, in ell,h,kappa and
p only, by a left or right endpoint z_j of a logarithmic column
\([z_j,z_{j+1})\) whose widths are bounded by one fixed positive constant.
The observation still uses its actual \(\tau=e^{-z}\).

Indeed A6 becomes
\(W_Z\le C M^{-1}[1+\log(1/u)]\). The possible endpoint indices still
lie within a bounded enlargement of the localization interval in A1.
Age integration contributes \(M e^{-z_j}\), while A1 contributes
\(e^{z_j}\); these cancel exactly. Thus A7--A15 hold with structural
constants depending on the fixed upper column width, not the number
of columns. Moment and classifier displacement bounds use only the
bounded ratio between e^(-z) and e^(-z_j).

At a column boundary compare two recent weights at the SAME physical
age and SAME observation kernel. By A4,
\[
 E|L_{\mathrm{left}}-L_{\mathrm{right}}|
 \le E|L_{\mathrm{left}}-1|+E|L_{\mathrm{right}}-1|
 \le C/\sqrt M.
 \tag{A16}
\]
For a fixed field G in [0,1], its unrestricted homogeneous conditional
variance is the infimum of \(E L(G-p(O,S))^2\) over predictors p in [0,1].
Testing each optimal predictor under the other measure gives
\[
 |\operatorname{Var}_{\nu_{\mathrm{left}}}(G\mid S,O)
   -\operatorname{Var}_{\nu_{\mathrm{right}}}(G\mid S,O)|
       \le C/\sqrt M.
 \tag{A17}
\]
The same bound holds for binary Brier risk. K columns therefore cost
at most CK/sqrt(M), or C G_max K/sqrt(M) if deterministic boundary
weights have absolute value at most G_max.

A17 is NOT asserted for polynomially constrained least-squares
predictors, which can be unbounded. It concerns the true unrestricted
bounded-field variance used by HVR/SFS.

Inside each fixed column h and ell do not move. There are therefore
no suppressed h' or ell' derivatives there. The changes at boundaries
are paid explicitly by A17. At the original product birth c=0,
every seeded weight is exactly one, so that coarse population is
unchanged.

## 6. The positive source term is small; the physical current is not closed

For a fixed column with \(h_j=M e^{-z_j}\) and actual
\(\tau=e^{-z}\) comparable to e^(-z_j), SFS's unresolved positive
piece obeys
\[
 \int\frac{(V_\nu-V_\mu)_+}{h_j}d\tau
 \le\frac C M\int V_\nu\,\frac{d\tau}{\tau}.
\]
After integrating the ordinary horizon range, A15 and the SAME-field
transfer prove a bound C/M, uniformly in the number of columns.
With a nonnegative external weight bounded by G_max this is
C G_max/M. One can choose any finite M=M_alpha before the classical
passage, for instance M much larger than G_max^2 K^2, to make BOTH
this positive source cost and the boundary gluing cost small.

This does not close SFS or HVR. The entire physical covariance/current
and its full negative square remain and must be estimated under each
actual fixed-column recent law. The honest source convolution debit
also has the factor 1/h_j, so increasing M weakens that debit.
No favorable physical sign follows from L approaching one.

Exact dependencies:
- MCS v1 97c7fe17997ca77370752b28ca7d6184cc2b39a2, especially its
  exact common marking, localization, classifier, and TBC conventions.
- LCT v1 78fe9efaf48416da618348d26535321e1beffd5a for the uniform
  same-field estimate when kappa*h is bounded below.
- SFS v1 0ba6a62b797c85d86301aca4c83c732579cd61a1 for the exact
  source decomposition; no physical term from SFS is discarded.

Provenance: /root independently observed the uniform-M positive-source
bound; /root/smooth_baseline derived the corresponding signed Poisson
variance scaling. The author supplied the absolute-deviation Poisson
Doob argument, random-threshold refinement, and explicit column gluing.
