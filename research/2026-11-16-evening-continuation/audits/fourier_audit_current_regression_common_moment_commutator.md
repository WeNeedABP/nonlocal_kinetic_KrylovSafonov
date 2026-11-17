# Independent audit of the current regression common-moment commutator

Date: 2026-11-17 UTC. Reviewer: /root/fourier_contrast.
Candidate: NRT26 v2,
`../notes/native_current_regression_and_common_moment_transport_gate.md`.
Frozen candidate blob: `d99aef6957edf3636b80bf65816502af35d1a196`.
Verdict: **NO_GAP_FOUND at the exact common-law reduction and explicitly
nonadmissible relative-balance calibration scopes.**

The complete v1 (`137abafa106d1faee46f7408ac2a88dfe709792f`) was
retrieved and read after the local environment disconnected. The reviewer
requested that the smooth classifier be identified with NLA5's positive
mollification when derivatives are used. The exact v2 was fetched and its
diff verified: it makes that clarification, includes the uniform error
in the native parameter, and records the preserved version. No estimate
changed. This audit is independent of the reviewer's subsequent LTA
unbounded-affine leading-transport calculation.

## 1. Ridge matrices and the current transport

For \(z=(a,b)\),
\[
 m^{-1}z^TMz=E_y(a+b\cdot\beta)^2+\theta|b|^2.
\]
The elementary bound
\(a^2\le2E_y(a+b\cdot\beta)^2+2B^2|b|^2\)
gives a lower eigenvalue depending only on the fixed ridge and feature
bound. The upper bound is immediate. Thus \(M\) is comparable to
\(mI\) even when the unregularized conditional Gram matrix degenerates.
The bound on \(z=M^{-1}c\) and its spatial derivative follows by
differentiating only the common Student kernel with bounded relative
score. There is no conditional covariance floor assumption.

The ridge terms vanish on the intercept vector:
\(Me_0=K*r\), \(J_le_0=K*s_l\). Expanding
\[
 (\partial_lz)^T(q_l-J_lz)
\]
gives the actual residual squared-loss current and exactly the negative
ridge-penalty transport term in RGR8. Hence NRT4 has the correct complete
sign and uses the same current optimizer.

Writing \(c=\vartheta(y)Me_0+C_0+d_0\) and the analogous identity
for \(q_l\), then substituting \(z=M^{-1}c\), gives NRT7 by direct
matrix algebra. No derivative of \(\vartheta\) is taken and no product
or refitted law is substituted. The leading
\(C_l-J_lM^{-1}C_0\) is a genuine common-moment commutator.

## 2. Conditional-product native error

All fields in the error satisfy
\(\eta_y=E_y|U-\vartheta(X)|\le1\).
Bounded features and the ridge floor give
\[
 |d_0|\le Cm\eta_y,\qquad
 |J_lM^{-1}d_0|\le CmE_y|V|\eta_y.
\]
The last term must not be replaced by
\(mE_y[|V||U-\vartheta|]\), and the candidate does not do so.

Hölder on the full measure \(dt\,m(y)dy\), followed by conditional
Jensen, yields
\[
 \int mE_y|V|\eta_y
 \le\left(\int E|V|^q\right)^{1/q}
       \left(\int m\eta_y^{q'}\right)^{1/q'}
 \le C\delta^{1-1/q}.
\]
The direct latent Hölder inequality gives the same bound for
\(\int|d_l|\). Multiplication by the actual
\(\|\nabla z\|_\infty\le C\epsilon^{-1}\) proves NRT11.
The finite physical-strip and birth-fiber masses are retained in the
structural constants; individual small fibers are not divided out.

## 3. Exact ordinary relative balance

For fixed \(\phi(v)\), the uncolored equation is
\(\partial_tr_\phi+\operatorname{div}s_\phi
=\int L_Q\phi\,d\mu\). The corresponding immutable-colored equation
has \(I\) in each integrand. Subtracting the smooth \(\vartheta\) times
the uncolored equation gives
\[
 r_\phi\partial_t\vartheta+s_\phi\cdot\nabla\vartheta
 =E_\phi-\partial_tR_\phi-\operatorname{div}Z_\phi,
\]
with exactly the signs and moments in NRT12. The native \(L^1\)
error pays \(R_\phi,E_\phi\), and the same velocity Hölder estimate
pays \(Z_\phi\). All feature products listed in the note are bounded
\(C_b^2\) tests with bounded full natural generators, so the tail
and canonical drift conventions are legitimate.

The v2 smooth-mollification clarification is necessary: a merely
a.e. derivative of the raw clipped spatial decoder cannot automatically
be evaluated on a singular parent. NLA's positive smooth approximation
has the displayed uniform error, so it supplies the required smooth
classifier without changing the leading commutator.

These relative equations give a signed distributional estimate against
controlled tests. They do not replace convolution of
\(\vartheta r\) by \(\vartheta\) times convolution of \(r\), and do not
estimate the remaining commutator against the current \(\partial_lz\).
The raw-component discussion correctly preserves the full derivative
and collision identity instead of treating smallness of a value as
smallness of its current.

## 4. The exact scope of the ballistic calibration

For the two free paths in NRT14, the classifier is constant on
neighborhoods of both trajectories. Hence every relative moment and
the transport derivative of that classifier vanish identically,
for every velocity test. Velocity moments are uniformly bounded.
The example has no stable lower-row collision and no genuine product
receiver; those missing hypotheses are stated prominently.

Conditionally on the noisy position, \(I\) is Bernoulli with parameter
\(p\), and \(\beta=b_0(2I-1)\). Thus
\[
 \operatorname{Cov}(I,\beta)=2b_0p(1-p),\qquad
 \operatorname{Var}(\beta)=4b_0^2p(1-p).
\]
The exact conditional ridge risk is therefore the function \(h(p)\)
in NRT15. Its derivative with respect to \(r=p(1-p)\) is positive,
its second derivative is negative, and
\(h''(p)=h_{rr}(1-2p)^2-2h_r<0\). Strict concavity is proved, not
assumed from the unpenalized Bayes risk.

The separation-two Cauchy experiment, scaled by one half and then
convolved with an independent Cauchy noise of scale one half, gives
the separation-one experiment exactly. The posterior of the former
is nonconstant, and the added-noise channel has a strictly positive
density everywhere. Thus its conditional posterior mixture is
nontrivial and strict Jensen gives \(F(2)<F(1)\).
The integral is differentiable on the compact separation interval
by the bounded relative Cauchy scores and integrable shifted-density
bounds. Therefore the exact transport current integrates to
\(F(1)-F(2)>0\), while its risk clock is \(O(\epsilon)\).

This valid calibration excludes an implication from the relative
balances and velocity moments alone. It is not an admissible target
counterfamily, and it does not challenge a future argument that uses
the full lower row, true source chronology, or fixed future reward gap.

The accepted reduction isolates the same actual-law
\(\mathcal K_l\) pairing with a paid positive-power native error.
That pairing remains the next mathematical obligation.
