# Finite-rate refreshment as an actual-law label comparison

Written by proof_route, 2026-10-24. **Status: author-checked new
comparison; the proposed spatial-spreading step is open.** The exact
target remains unresolved. The original three-hour window is not being
treated as renewed. This note records the current resumed execution
block and keeps all subsequent dynamics state dependent.

## FR1 — Adding a finite-rate jump mechanism

Assume an already specified nonexplosive strong Markov kinetic law
\(\mathbb P\), with original increment kernel \(K(t,z,w)\), and the
usual pure-jump velocity characteristics. Let \(g\ge0\) be predictable
through \((t,z)\), with
\[
 \int g(t,z,w)dw\le q,\qquad 0\le g(t,z,w)\le A K(t,z,w),
 \tag{FR1.1}
\]
where \(A,q<\infty\). For simplicity assume the added increments are
bounded, so their first moments are finite. Put \(a=g/K\), with value
zero when \(K=0\). Then
\[
 L_T=\exp\!\left(-\int_0^T\!\int g(t,Z_{t-},w)dw\,dt\right)
       \prod_{0<t\le T}(1+a(t,Z_{t-},\Delta V_t))
 \tag{FR1.2}
\]
is a mean-one likelihood and
\[
 \mathbb E_{\mathbb P}L_T^2\le \exp(AqT).
 \tag{FR1.3}
\]
The product is well defined: the expectation of the sum of its
nonnegative factors \(a\) is at most \(qT\), hence that sum is finite
almost surely. Equivalently, \(L\) is the stochastic exponential of
\(\int a(N-K\,dw\,dt)\). Its stopped square identity gives
\[
 \mathbb E L_{t\wedge\tau_n}^2
 \le 1+Aq\int_0^t\mathbb E L_{s\wedge\tau_n}^2ds.
\]
Localization, Gronwall, and uniform integrability therefore give the
mean-one property and FR1.3. This also justifies the infinite-activity
case without multiplying infinitely many uncontrolled likelihoods.

Under \(d\mathbb P^g=L_Td\mathbb P\), the jump compensator is
\((K+g)dw\,dt\). In uncompensated generator notation for the added
finite-rate mechanism, the change is exactly
\[
 L_K\phi\ \longmapsto\ L_K\phi+
       \int[\phi(x,v+w)-\phi(x,v)]g(t,x,v,w)dw.
 \tag{FR1.4}
\]
In a compensated small-jump convention the corresponding drift changes
by \(\int_{|w|\le1}wg\,dw\); omitting this change would give the
wrong generator. The added mechanism need not be even. It is a
comparison experiment, not another member of the target class.

## FR2 — Quantitative transfer of label mixing

For an original initial label \(0\le b_0\le1\), let
\(b_T=dQ_T/dP_T\) be its original terminal posterior. Write
\[
 D_T=\mathbb E_{\mathbb P}|b_0(Z_0)-b_T(Z_T)|^2.
\]
FR1.3 and Cauchy--Schwarz give
\[
 \mathbb E_{\mathbb P^g}|b_0(Z_0)-b_T(Z_T)|^2
 \le e^{AqT/2}\sqrt{D_T}.
 \tag{FR2.1}
\]
Here the same Borel version of the original posterior is valid under
the modified law because the path law is absolutely continuous.

In particular start with the equal mixture of two distinct point
starts, labelled zero and one. Let \(P_T^{g,0},P_T^{g,1}\) be the two
modified terminal laws, and put
\[
 O_T^g=1-\|P_T^{g,1}-P_T^{g,0}\|_{\rm TV},
\]
where total variation takes values in \([0,1]\). Their mixture
posterior \(b_T^g\) minimizes squared prediction error. Its minimum is
\(\int b_T^g(1-b_T^g)dP_T^g\), at least \(O_T^g/4\), since
\(r(1-r)\ge\min(r,1-r)/2\). Consequently
\[
 D_T\ge \frac{(O_T^g)^2}{16}\,e^{-AqT}.
 \tag{FR2.2}
\]
This is a new exact actual-law reduction: any uniform common part
obtained after adding a bounded finite-rate mechanism forces a uniform
posterior variance drop for the original law. It needs no
infinitesimal variance chain rule and no original Lebesgue density.
It does not prove that the modified common part exists.

## FR3 — A bounded-velocity refreshment fits this comparison

Let \(\rho_R\) be a bounded probability density supported on \(B_R\).
On \(|v|\le M\), add refreshment at rate \(q\), replacing velocity by
an independent draw from \(\rho_R\). Its increment density is
\[
 g(t,x,v,w)=q\,\mathbf1_{\{|v|\le M\}}\rho_R(v+w).
\]
For the full stable lower bound and \(w\ne0\),
\[
 \frac gK\le
 \frac{q\|\rho_R\|_\infty(M+R)^{d+\sigma}}{\lambda}
 =:A.
 \tag{FR3.1}
\]
The added increments are bounded by \(M+R\), so FR1 applies. An
unstopped reset with this same compact landing density has no such
uniform ratio as \(|v|\to\infty\); that issue cannot be suppressed.
For a local argument one must retain the cutoff and control exits.

The exploratory mechanism is to take a fixed landing radius within a
velocity cylinder and a large but structural rate \(q\). Free random
flights then spread position on scale \(q^{-1/2}\) over unit time,
whereas stable velocity increments between refreshes have a smaller
integrated effect. This scale comparison is only a motivation here:
neither a total-variation approximation nor an overlap theorem has
been proved for arbitrary measurable original coefficients. Weak or
Wasserstein convergence to a Brownian limit would not suffice for
FR2.2, because the terminal prediction label may oscillate on smaller
scales.

## FR4 — Exact limitations already visible

At any fixed finite refreshment rate, the event of no refreshment
retains a positive multiple of the original law. For a state-independent
rate \(q\), its path weight is exactly \(e^{-qT}\). Therefore the
previously audited fixed-terminal spatial concentration family cannot
be eliminated by merely asserting uniform terminal spatial
integrability after such a finite-rate addition. This does not rule
out a positive common component between two modified laws.

The remaining precise obligation is to prove a common component
\(O_T^g\ge c>0\), or an appropriate stopped/time-averaged counterpart,
uniformly over the original full radial kernel class, for one fixed
choice of the refreshment parameters. All arbitrary subsequent
state-dependent evolution must remain in that proof. FR2.2 identifies
exactly how such a theorem would transfer to the original label; it
does not supply that theorem.
