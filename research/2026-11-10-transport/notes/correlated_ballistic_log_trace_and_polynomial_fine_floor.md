# Correlated ballistic observations have a quantitative logarithmic fine face

Date: 2026-11-10 UTC. Author: `/root/transport_alternative`.
Abbreviation: **CBF**.
Status: auxiliary observation/interface refinement; independent audit requested.

The separated-level classifier is inherited from LSP and DLF. The present
refinement states its exact use on the current changed law, with observed
birth time and deterministic age characteristic, and with a displacement
that may be correlated with the latent velocity and tag. It supplies a
\(C/\log(1/\tau)\) fine face for the scalar ballistic observation and
a legal polynomial native cutoff. It does not pay the coefficient covariance
or the common rough transport current.

## 1. Exact same-law hypotheses

Put \(p=1+\sigma\), \(0<\sigma<2\). For each native parameter
\(0<\alpha<1\), let \(M_{\alpha,c}(ds,dx,dv,di)\), \(0\le c\le A\),
be one actual finite tagged cohort, of constant mass at most one. The
immutable bit is \(i\in\{0,1\}\), the original birth coordinate \(s\)
remains observed, and the current physical time is \(s+c\).
All true exits and classical approximation errors must be retained in
the following stated native bound before taking their prescribed limits.

Assume one common deterministic spatial field
\(\theta_\alpha(t,x)\in[0,1]\) satisfies
\[
 |\theta_\alpha(t,x)-\theta_\alpha(t,y)|
 \le e^{C_1\alpha}|x-y|^{\alpha/p},
 \qquad
 \int_0^A\int|\theta_\alpha(s+c,x)-i|\,dM_{\alpha,c}\,dc
       \le C_0\alpha.
 \tag{CBF1}
\]
These are the linear spatial fidelity and normalized modulus interfaces
of DLF12--13 on its specified law. The current direct clipped-curvature
variant may supply the same interface on the ordinary FGT law, once its
own exact proof and audit are available. CBF itself assumes CBF1; it does
not identify those different laws.

Fix \(0<L_0\) with \(2L_0\le A\), and observe
\[
 c=L-\tau,\qquad L\in[L_0,2L_0],\qquad
 0<\tau\le L_0/2.
 \tag{CBF2}
\]
At that age let the spatial output be
\[
 O_{L,\tau}=X_{L-\tau}+E_{L,\tau}.
\]
The displacement may depend on the entire latent state, including its
tag. The only extra hypothesis is one averaged moment bound, for fixed
\(\beta>0\), \(\gamma>0\):
\[
 \int_{L_0}^{2L_0}
       \mathbb E_{M_{\alpha,L-\tau}}|E_{L,\tau}|^\beta dL
       \le C_E\tau^{\beta\gamma}.
 \tag{CBF3}
\]
The expectation includes any additional observation randomness. No
independence of \(E\), \(X\), \(V\), or \(I\) is required.

Let \(R_{\alpha,L}(\tau)\) be the homogeneous binary Bayes risk for
the observation \((s,O_{L,\tau})\) at fixed \(L,\tau\). Integrating
over \(L\) is equivalent to revealing \(L\) as well. Define
\(\overline R_\alpha(\tau)=\int_{L_0}^{2L_0}R_{\alpha,L}(\tau)dL\).
No cohort mass or birth-time fiber is divided out.

## 2. The correlated-displacement estimate

For \(\tau=e^{-z}\), \(z\ge z_0\), and
\(\alpha\gamma z\le p\),
\[
 \boxed{\qquad
 \overline R_\alpha(e^{-z})\le\frac C z.
 \qquad}
 \tag{CBF4}
\]
The constants depend only on the fixed CBF1--3 parameters and intervals.

To prove this, set
\(\varepsilon=\alpha\gamma z/(16p)\le1/16\). At the actual physical
time \(t=s+L-\tau\), form the closed level sets
\[
 A_0(t)=\{\theta_\alpha(t,\cdot)\le\varepsilon\},\qquad
 A_1(t)=\{\theta_\alpha(t,\cdot)\ge1-\varepsilon\}.
\]
If both are nonempty their separation is at least
\[
 d_\varepsilon
 \ge e^{-pC_1-4p\varepsilon/\alpha}
       =e^{-pC_1-\gamma z/4}.
 \tag{CBF5}
\]
Use the nearer-set classifier at the observed \((s,L,O)\), with the
usual constant rule when a level set is empty. It knows the required
physical time from the revealed coordinates. It is correct whenever
the actual point belongs to its own level set and
\(|E_{L,\tau}|<d_\varepsilon/3\).

Changing variables \(c=L-\tau\), the averaged bad-level mass is at most
\[
 \varepsilon^{-1}
 \int_{L_0-\tau}^{2L_0-\tau}
       \int|\theta_\alpha(s+c,x)-i|dM_{\alpha,c}dc
 \le\frac{C_0\alpha}{\varepsilon}\le\frac C z.
 \tag{CBF6}
\]
The shifted age interval remains inside \([0,A]\). Markov's inequality
and CBF3 give the averaged displacement error
\[
 C d_\varepsilon^{-\beta}\tau^{\beta\gamma}
       \le C e^{-3\beta\gamma z/4}.
 \tag{CBF7}
\]
This inequality uses the actual joint distribution; conditioning or
independence is not invoked. The classifier's error bounds its Bayes
risk, proving CBF4. If a color's own level set is empty, all its mass
is already included in CBF6, so that case causes no exception.

Additional observed coordinates can be retained: an estimator that ignores
them is still legal. What must remain unchanged is the actual prior in
CBF1--3 and the revealed time coordinates.

## 3. The exact scalar ballistic copies satisfy the moment hypothesis

For the scalar current observation
\[
 O_{L,\tau}=X_{L-\tau}+\tau V_{L-\tau}+W_\tau,
 \tag{CBF8}
\]
the term \(\tau V\) is correlated with the physical position and tag.
That is allowed by CBF3. It suffices to have a uniform averaged velocity
\(\beta\)-moment and
\(\mathbb E|W_\tau|^\beta\le C\tau^{\beta}\), for \(0<\tau\le1\).
Then CBF3 holds with \(\gamma=1\), using
\(|a+b|^\beta\le C_\beta(|a|^\beta+|b|^\beta)\).

Two current kernels meet this condition in all stable orders:

1. **The untempered stable ballistic copy.** If
   \(W_\tau=\int_0^\tau u\,dS_u\) for an isotropic symmetric
   \(\sigma\)-stable process, choose
   \(0<\beta<\min\{1,\sigma\}\). Its integrated Lévy measure gives
   \(\mathbb E|W_\tau|^\beta\le C\tau^{\beta(1+1/\sigma)}\),
   which is at most \(C\tau^\beta\). One can obtain this directly by
   splitting large and small marks to bound the tail by
   \(C\min(1,\tau^{1+\sigma}R^{-\sigma})\) and integrating its
   \(\beta\)-moment. No first stable moment is assumed when
   \(\sigma\le1\).

2. **TBC's tempered ballistic copy.** Its velocity Lévy measure is
   \(A_0\langle w\rangle^{-m}\nu(dw)\), \(m=d+\sigma\).
   Marks \(|w|\le1\) give
   \(\mathbb E|W_\tau^{\rm small}|\le C\tau^{3/2}\), by their
   finite second moment and \(\int_0^\tau u^2du\). Marks \(|w|>1\)
   give \(\mathbb E|W_\tau^{\rm large}|\le C\tau^2\), because
   \(\int_{|w|>1}|w|\langle w\rangle^{-m}\nu(dw)<\infty\)
   exactly as \(d+2\sigma>1\). Hence
   \(\mathbb E|W_\tau|\le C\tau\) for \(\tau\le1\).
   FGT supplies the matching actual first velocity moment, so
   \(\beta=\gamma=1\) is legal. No full second moment of this
   tempered noise is assumed in the low-order one-dimensional case.

Likewise a transported fixed Student component of spatial size \(\tau\)
satisfies CBF3 with any available positive moment. These are statements
about observation displacement only. They do not move a signed-current
formula proved for one kernel or physical law onto another one.

## 4. A polynomial native fine floor is now explicit on this characteristic

For any fixed \(\kappa>0\), put
\[
 \tau_\alpha=\alpha^\kappa,
 \qquad z_\alpha=\kappa\log(1/\alpha).
\]
For sufficiently small \(\alpha\), CBF2 and the range of CBF4 hold,
and
\[
 \boxed{\qquad
 \overline R_\alpha(\tau_\alpha)
       \le\frac{C}{\kappa\log(1/\alpha)}\longrightarrow0.
 \qquad}
 \tag{CBF9}
\]
This is stronger than merely taking \(\tau\downarrow0\) separately
for each already fixed law: it specifies one common native-dependent
floor for this deterministic age characteristic.

Here is its precise error-payment use. If a separately justified term
in the **same** current satisfies, on a fixed upper strip,
\[
 |\mathcal E_\alpha(\tau)|
       \le C\alpha^\eta\tau^{-1-N},
       \qquad\eta>0,\quad N\ge0,
 \tag{CBF10}
\]
then its integral above the floor tends to zero whenever
\(\kappa N<\eta\). For \(N>0\) it is bounded by
\(C\alpha^{\eta-\kappa N}\); for \(N=0\) it is bounded by
\(C\alpha^\eta\log(1/\alpha)\). Fixed logarithmic factors in the
integrand are harmless when the power inequality is strict. The same
calculation covers an explicitly proved polynomial-loss boundary term.

This does **not** make an unpaid \(C\overline R/\tau\) contribution
integrable. A Gronwall factor that grows as a positive power of
\(1/\tau_\alpha\) can overwhelm CBF9's logarithmic fine rate.
Therefore every comparison amplification and the full coefficient
covariance/common transport term must remain in a proposed closing proof.
CBF10 only licenses native polynomial-error removal when the rest of
that proof has its own justified comparison bound.

## 5. Classical limit order and provenance

CBF1 is imposed at the prescribed native stage. A fixed classical
approximation index has bounded derivatives, but this is not a uniform
normalized Hölder estimate. In an application using DLF/CFL, first fix
\(\alpha\), the weight and positive observation floor, remove the
classical approximation/true-exit errors, and verify CBF1 for the common
limiting spatial estimator on that exact law. The above estimates are
then uniform in the native family. No derivative of that estimator is
taken. A quantitative version with residual fidelity error \(\delta\)
retains the additional term \(C\delta/(\alpha z)\) in CBF6 until it
has been removed in the allowed order.

Sources inspected:

- DLF, `double_even_source_removal_and_linear_spatial_fidelity.md`,
  `c3c92502eb29eb6fb70f8c9886b7c8cec1a6abf7`, and its audit
  `../audits/transport_audit_double_even_source_linear_fidelity.md`,
  `4a4d475cea85b95e45e68d9ea9ccd7b097f8a49c`.
- LSP, `research/legacy-root/notes/2026-10-27a/limiting_spatial_label_partition_20261027a.md`,
  `fc5d60fc9df3e06617f88ccbd0804a31ef7549d0`, read in full. Its
  separated-level mechanism and static \(z^{-\theta}\) trace precede
  this note; it already allowed polynomial observation floors on its
  own law. CBF does not claim that general idea as new.
- DCA, `research/2026-11-09-signed-current/notes/deterministic_first_source_ages_and_paid_copy_faces.md`,
  `e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646`, for the observed birth
  coordinate and \(c=L-\tau\) geometry.
- BPS, `unweighted_ballistic_projection_native_faces_and_scalar_current.md`,
  and TBC, `tempered_ballistic_copy_scores_and_conditional_native_ledger.md`,
  for the exact scalar observations; their current formulas are not
  re-audited or enlarged by this observation lemma.
- BBF, `research/2026-11-09-signed-current/notes/ballistic_binary_fisher_native_fine_face_and_full_ledger.md`,
  `bb782dd31ae58a21c4fd68c99c57ecc4234668ba`, read in full. Its
  full-phase Fisher observation and qualitative fine-face statement are
  different; CBF does not replace its remaining signed Hessian terms.
- SCF, `seeded_source_copied_refit_slow_age_and_remaining_transport.md`,
  was read as concurrent work. It extends DLF to a fixed spatial Student
  copy and pays its copied source/refit. A ballistic observation has a
  different observed source and is not inserted into SCF's spatial-only
  source equation here.

The precise new interface is CBF4/9 on the deterministic actual-cohort
characteristic with latent-correlated ballistic displacement, using the
linear weighted spatial fidelity without an incoming-velocity cutoff.
The next action is to apply it to an already exact same-law current and
identify which of that current's native polynomial errors it pays, while
retaining the remaining signed covariance and both boundary faces.
