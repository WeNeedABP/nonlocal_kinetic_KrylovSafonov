# Independent audit of selected-output inverse covariance

Date: 2026-11-03. Auditor: /root/communication.
Verdict: **NO_GAP_FOUND in the stated scope**.

The complete frozen note audited is
`pairing_selected_output_inverse_covariance.md` (NPE),
blob `9005fc548032506f1174921393f8c27a690c06a6`.
This audit uses the already independently reconstructed NPF and BGS, with
the SBG small-floor extension and its separate Hölder-range correction.
It does not infer any original EWR sign or exact-position communication.

## ANI1. The conditional covariance comparison is matrix-valued

For two observed outputs \(y,z\), the positive bounded-score likelihood
ratio of the conditional latent laws is between
\(e^{-2A|y-z|/\ell}\) and \(e^{2A|y-z|/\ell}\). Minimizing the conditional
quadratic deviation of every scalar projection over its scalar center
therefore gives both Loewner comparisons in NPE6. Neither invertibility
nor a lower density bound is needed.

The spectral-projector limit in NPE2 is a Borel function of a symmetric
nonnegative matrix. Selecting and normalizing its first nonzero column
does produce a measurable minimum eigenvector, including at repeated or
zero eigenvalues. Applied at the focal center \(C\), the direction is
known at the enlarged left history. The enlargement reveals only the
independent observation noise.

On \(|Q-C|\le\ell\), two separate Loewner comparisons give exactly
\[
 e_C^T\Sigma(Q)e_C
 \le e^{2A}\zeta(C)\le e^{4A}\zeta(Q).
\]
The second comparison cannot be omitted.

## ANI2. Correlation of the direction with the terminal residual is paid

Put \(R_Q=W-m(Q)\). The projection of \(R_Q\) onto
\(\ker\Sigma(Q)\) has conditional squared norm zero. Thus, on one
full-probability event,
\[
 R_Q\in\operatorname{Range}\Sigma(Q),\qquad
 |e\cdot R_Q|^2
 \le (e^T\Sigma(Q)e)\,R_Q^T\Sigma(Q)^+R_Q
\]
simultaneously for every vector \(e\), even a vector depending on the
same realized path. Also
\[
 E[R_Q^T\Sigma(Q)^+R_Q\mid Q]
   =\operatorname{rank}\Sigma(Q)\le d.
\]
Since \(1_E(Q)\zeta(Q)\) is output-measurable, this proves NPE9
with the factor \(d e^{4A}\). No unjustified conditional independence of
\(e_C\) is used. Positive definiteness is a later conclusion in the
unclipped finite-second-moment case, not an assumption in this step.

## ANI3. The selected-mass probability and scale ledger closes

For selected output mass \(\mathfrak m\), the choices
\[
 M=M_0\mathfrak m^{-1/\sigma},\quad
 c_0=c_{00}\mathfrak m^{1/(1+\sigma)},\quad
 \delta=c_0\ell^{\sigma/(1+\sigma)},\quad
 a=a_0\mathfrak m^{1/\beta},\quad
 \epsilon=a\delta^{1/\sigma}
\]
give velocity and focal-position losses at most
\(\mathfrak m/16\) each. The permitted clipping loss is
\(\mathfrak m/8\).

On the left-history small-eigenvalue event, the scalar posterior graph
has slope at most \(A e^{2A}\epsilon/\ell\). Projection onto the closed
ball gives a globally Lipschitz extension agreeing on the needed ball.
The transverse velocity is frozen at the left history. Its mixing error
in the BGS matrix is bounded because
\[
 M c_0^{1+1/\sigma}=M_0c_{00}^{1+1/\sigma}
\]
is independent of \(\mathfrak m\). The parallel error is
\(O(\delta L_*)\epsilon\), with
\(\delta L_*\le C a_0c_{00}^{1+1/\sigma}\).
Consequently the good event gives \(|e_C\cdot Z_T|\le3\epsilon\).

Conditional scalar PTC bounds its probability by
\(C(3a)^\beta\le\mathfrak m/4\). The complementary ledger is
\[
 P(\mathcal A_E)\ge
 \frac34\mathfrak m-(1+d e^{4A})\eta_E/\epsilon^2.
\]
The two bounds imply
\[
 \eta_E\ge c\mathfrak m\epsilon^2
 =c\mathfrak m^{\,1+2/\beta+2/[\sigma(1+\sigma)]}
       \ell^{2/(1+\sigma)}.
\]
Membership in \(E\) is used only in this final probability accounting.
It is never used to select or condition an actual future law.

## ANI4. The inverse and pointwise consequences retain their hypotheses

For \(W=V_T\) with a finite second moment, taking
\(E=\{\zeta\le u\ell^{2/(1+\sigma)}\}\) gives the distribution bound
\(P(E)\le C u^{1/p_*}\). Layer cake then yields the stated inverse
moments only for \(0<q<1/p_*\). There is no endpoint assertion.

With a fixed clipped readout, the argument applies only to sets of mass
at least eight times the actual clipping tail. NPE17 correctly retains
the resulting \(8\tau_R\) floor, which cannot be integrated to produce
an inverse moment. The bounded-jump conditional renewal application
has a finite second moment for the velocity increment and avoids this
floor.

For an output ball \(B(y,\ell)\), the score bound gives its mass
comparable to \(\ell^d\rho(y)\). Combining this with the local Loewner
upper bound for the integrated covariance gives NPE18, including its
essential density factor. This step does not claim an integrable
negative power of the density.

In the bounded-jump conditional statement, subtracting \(V_S\) is
equivalently a Galilean change of coordinates known at the starting
history. The time-\(h\) spatial observation is translated by the known
vector \(hV_S\). Thus applying the preceding argument to the increment
does not change either conditional covariance or the actual future.
SBG's finite-tail completion is performed only after straightening;
the original kinetic trajectory is untouched.

## ANI5. Scope relevant to continuation

The theorem gives a selected-output, minimum-eigenvalue strengthening of
NPF and a genuine conditional inverse-moment estimate for bounded jumps.
It is not an ordinary phase-density theorem. In the full stable-tail
setting, the clipped version and its tail restriction remain the
directly applicable statements; no unavailable second velocity moment
is silently supplied.

The lower scale still vanishes like \(\ell^{2/(1+\sigma)}\).
No estimate here controls the coefficient-color covariance, the
physical-minus-copy velocity in an EWR numerator, a nonlinear source-age
chart transition, or a favorable complete four-face current sign.
Those remain separate original-law obligations.

Supporting exact versions:

- NPF `2f3fe17c8d1cc49384ed7af5d26b5012b341344f`;
  its independent audit `3a54b62495cfc40b2fc0c6e32796b98190ec7544`.
- BGS `a935b84da29d86a1e3d7c55344cef92f1fe33aad`;
  its independent audit `1c654667c113c3419eb612ed82a242623f896319`.
- SBG `0bd2280dd819daf034483a513641f8f91fe6c024`, with correction
  `8ca8aa822c4a52996c8dd7b7f9edd231b0f4fec4` and combined audit
  `24ac6ea0a75ae8f2fcb5659db9c0fe6f941baaf3`.
