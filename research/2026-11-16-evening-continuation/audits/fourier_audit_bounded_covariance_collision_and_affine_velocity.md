# Independent audit of bounded covariance risk and affine velocity regression

Date: 2026-11-17 UTC. Reviewer: /root/fourier_contrast.
Candidate: BCV26 v2,
`../notes/challenge_bounded_covariance_risk_and_full_collision_closure.md`.
Frozen candidate blob: `8be4e3e3899e49b9e9d41c6d86144feef922d328`.
Verdict: **NO_GAP_FOUND at the stated ordinary-law, fixed-observation
collision and exact-transport scopes.** Neither remaining transport
expression is paid by this result.

The complete exact blob was retrieved and read. The reviewer reconstructed
the conditional moment equations, constants, full natural-tail moments,
and the separately restricted unbounded-velocity specialization. The parent
co-developed parts of the transport/regression direction; this reviewer
did not participate in BCV's derivation. The audit is saved as a GitHub
blob after the local execution environment became unavailable.

## 1. Conditional covariance ledger

The actual harmonic product rule gives
\[
 \partial_tE[U\beta K]+\operatorname{div}E[VU\beta K]
   =E[K\{U L_Q\beta+\Gamma_Q(U,\beta)\}],
\]
whereas the \(U\)-weighted mass has only its transport flux. Subtracting
the product of the two observed conditional means yields BCV7--8 with
both correction terms
\(m(d\cdot\nabla)A\) and \(mS^T\nabla u\). This derivation uses the
same live field and the full receiving-value cross form; it does not
replace \(U\mu\) by a common-row immutable-label law.

For \(C=mc\) and \(H=\int|C|^2/m\), the quotient rule leaves the flux
\(F-j\otimes c=mT\). Thus the transport derivative is exactly
\[
 -2\int mc\cdot S^T\nabla u
 -2\int mc\cdot(d\cdot\nabla)A
 +2\int mT:\nabla c.
\]
The raw-position risk derivative is
\(W_U-2\int md\cdot\nabla u\). These identities give BCV17--18
with the displayed signs. The centered third moment cannot be
replaced by the uncentered flux or omitted.

Since \(|\beta|\le1\),
\(|c|^2\le\operatorname{Var}_y(U)\operatorname{tr}\operatorname{Cov}_y(\beta)
\le\operatorname{Var}_y(U)\). This proves the uniform risk coercivity
\((1-\kappa)r\le P_\kappa\le r\).

## 2. Full collision constants and true reset

The bounded feature generator and jump-square estimates use original
increment evenness on small marks, the \(O(|w|)\) ground difference,
and the full natural large outgoing rate. No derivative of the row
or global evenness of the transformed row is assumed.

The first term in \(R\) obeys
\[
 \left|\int c\cdot E[K(U-u)L_Q\beta]\right|\le M_\beta r,
\]
because each of its two conditional factors is bounded by a constant
times \(\sqrt{\operatorname{Var}_yU}\). For the full mixed jump square,
Cauchy--Schwarz first in the actual latent/mark measure and then in
the output gives
\[
 \left|\int c\cdot E[K\Gamma_Q(U,\beta)]\right|
 \le\sqrt{G_\beta H W_U}.
\]
Using
\(2\kappa\sqrt{G_\beta H W_U}\le W_U/2+2\kappa^2G_\beta H\)
proves BCV15 with its exact coefficient and favorable \(-W_U/2\).
The work is ordinary same-law work throughout.

For the true reset, \(L_R\beta=a_*(\beta_\eta-\beta)\) and
\(R_R=-a_*mc+E[K\Gamma_R(U,\beta)]\). Its trace square is at most
\(4a_*\). Hence the same Young inequality gives
\[
 C_\kappa^R
 \le-\tfrac12W_U^R-2\kappa a_*(1-4\kappa)H,
\]
which proves BCV16, including the stated \(\kappa\le1/8\) gain.
The residual calculation splits the complete live identity; it never
declares \(U\) separately harmonic for the residual row. The immutable
version correctly has no live work or cross-form term.

## 3. Width derivatives and faces

The Student spatial and scale scores are bounded by constants times
\(\epsilon^{-1}\). The posterior-risk envelope gives
\(|\partial_\epsilon r|\le C\epsilon^{-1}r\). For the covariance
numerator, centering removes derivatives of \(u,A\), so its scale
derivative is the same centered product tested against the kernel
score. Cauchy--Schwarz and \(|\beta-A|\le2\) then give
\(|\partial_\epsilon H|\le C\epsilon^{-1}r\).
Coercivity yields BCV19. This is the explicit critical scale cost,
not a uniform moving-width clock.

At a genuine constant-\(\eta\) product birth, \(V\) is independent of
the joint \((I,X,Y)\), so \(c_I=0\). For the live field,
\[
 |c_U-c_I|\le2E[|U-I|\mid Y].
\]
Its squared integral is at most \(4E|U-I|\). Inserting the two
\([0,1]\)-valued conditional-mean optimizers into each other's risk
problem gives \(|r_X(U)-r_X(I)|\le2E|U-I|\).
These prove the birth and later fine-risk bounds. They preserve an
actually established raw-position coarse face; they do not create one
at every shrinking width. The reset gain remains an ordinary
self-source statement and is not transferred to an old-parent recent
source.

## 4. Exact full-tail Lyapunov range

Let \(F(v)=\langle v\rangle^{p_0}\), with
\(0<p_0<d+2\sigma\). For \(|v|\ge2\), the region
\(|w|\le|v|/2\) is paired using the exact ground identity
\[
 L_QF=g^{-1}L_q(gF)-Fg^{-1}L_qg.
\]
The relative second derivatives of \(gF\) and \(g\) are
\(O(|v|^{-2})\) there. Its absolute contribution is at most
\(CF(v)|v|^{-\sigma}\).

On the remaining marks, the negative sender contribution may be
discarded for an upper bound. With \(u=v+w\), the part
\(|u|\le2|v|\) is bounded by
\[
 C\int_{|u|\le2|v|}\langle u\rangle^{p_0-d-\sigma}\,du.
\]
This has the stated constant, logarithmic, or
\(|v|^{p_0-\sigma}\) growth, all bounded by \(CF(v)\). For
\(|u|>2|v|\), the complete receiving integral is
\[
 C\langle v\rangle^{d+\sigma}
       \int_{|u|>2|v|}\langle u\rangle^{p_0-2(d+\sigma)}\,du.
\]
It is finite precisely in the strict displayed range and is at most
\(C|v|^{p_0-\sigma}\). Bounded senders use the same full receiving
integrability and ordinary small-mark pairing. Thus BCV23 is valid;
no endpoint moment is included.

Stopped Dynkin with the true overshoot, followed by Gronwall and
Fatou on the already nonexplosive actual law, yields BCV24 from the
full \(\eta\) seed. For \(p_0\ge1\), Jensen in \(X'=V\) gives the
claimed position moments. The weaker bounded-prefix exponent
\(p_0<d+\sigma\) is not a sharp ceiling.

## 5. The restricted affine-V calculation

For \(d=1\) and \(\sigma>1\), one may choose
\(3<p_0<1+2\sigma\); the third moments used in transport are therefore
available. Conditional regression with ridge \(\rho>0\) gives exactly
\(b=c_v/(s+\rho)\), \(a=u-b\bar v\), and the normal equations in
BCV25. The stated bound on \(b\) is safe. Centered score differentiation
gives
\[
 |\partial_yc_v|\le C\epsilon^{-1}\sqrt{s},
 \qquad |\partial_ys|\le C\epsilon^{-1}s,
\]
and hence \(|\partial_yb|\le C\epsilon^{-1}\rho^{-1/2}\).

The intercept may be unbounded in \(y\), but this causes no hidden
integrability failure at fixed positive parameters. One has
\(|\partial_y\bar v|\le C\epsilon^{-1}\sqrt{s}\).
All resulting error/predictor transport products are bounded by
conditional first, second, and third moments of \(V\), with constants
depending on \(\rho,\epsilon\). Their global integrals are finite by
BCV24. Spatial flux localization is therefore legitimate. The moment
equations needed for the time envelope similarly use
\(|L_QV|\), \(\Gamma_QV\), and
\(|\Gamma_Q(U,V)|\le\sqrt{\Gamma_QU\,\Gamma_QV}\), so no fresh work
trace is inserted.

For completeness, the upper bounds in BCV27 require an absolute
version of the same tail split, not merely the Lyapunov upper bound.
On \(|w|\le|v|/2\), the ground drift of \(V\) is at most
\(C|v|^{1-\sigma}\), and its jump square at most
\(C|v|^{2-\sigma}\). On the complement, the first/second receiving
moments from the preceding split, plus the uniformly bounded large
rate times \(|v|\) or \(|v|^2\), give
\[
 |L_QV|\le C\langle v\rangle,\qquad
 \Gamma_QV\le C\langle v\rangle^2.
\]
The exact reset contributes \(a_*(v^2+\operatorname{Var}_\eta V)\),
giving the matching structural lower bound. These full-tail estimates
prove BCV27.

The live square and Young inequality then give BCV28 with constants
independent of \(\rho,\epsilon\). For the reset, \(L_RV=-a_*V\) and
\(E_y(eV)=\rho b\); its exact contribution is
\[
 -2a_*\rho\int mb^2-\int E[K\Gamma_R(U-bV)]\,dy,
\]
which proves BCV29 without a conditional pressure floor.

Finally
\(E_y(eV^2)=E_y[e(V-\bar v)^2]+2\rho\bar v b\).
Substituting this and \(a=u-b\bar v\) in the complete envelope,
including the derivative of the ridge mass, yields BCV30 exactly.
The centered third-moment term survives. The formal zero-ridge
formula does not prove a limit: \(b\) and its derivatives can diverge,
and even the terms bearing \(\rho\) cannot all be discarded from a
limiting argument without additional estimates.

The minimized ridge value is a positive contraction quadratic form in
the target \(U\). Its square-root triangle inequality gives the stated
\(L^2\) label transfer even though the affine predictor is unbounded.
At the genuine product birth the immutable slope vanishes. None of
these facts supplies a uniform later scalar-risk lower comparison
as \(\rho\downarrow0\).

The accepted results are the uniform bounded-covariance collision
clock/reset gain, the full natural moment range, and the restricted
affine-V collision and exact transport identities. Their remaining
transport and face obligations are accurately stated.
