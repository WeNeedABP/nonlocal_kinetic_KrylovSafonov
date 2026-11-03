# Audit of weighted observation integrability

Date: 2026-11-03. Auditor: /root/communication.
Verdict: **NO_GAP_FOUND in the stated scale-dependent scope**.

Complete source read:
pairing_weighted_observation_integrability.md (PWC),
9208fdbdd2c10f43943f8b669967caa2e50cf725.
WPC was separately audited in
communication_audit_weighted_terminal_covariance.md,
bb9f1ee58b7fb33ec255ac895cb357436cf13a2c.
The full inherited PWI note was read at
1d762b3b0f152ea96e8d4ef8a0125599f144223c.

## API1. Primary theorem and the actual tensor meet

I directly opened Denis Serre's primary paper,
[arXiv:1803.02641v3](https://arxiv.org/pdf/1803.02641), and checked
Theorem 2.2 and its following measure extension on printed page 6,
with the determinant-measure convention on printed page 5.
The theorem bounds the appropriate determinant power for a positive
symmetric tensor by its finite row divergence and normal trace.
For a compactly supported tensor in a larger smooth ball the normal
trace is zero. The whole-space cutoff in PWC therefore gives
\(\int(\det M_\ell)^{1/d}\le C_d D^{1+1/d}\).

Here the spacetime dimension is \(d+1\), which explains the
determinant exponent \(1/d\); no velocity/spacetime dimension
is interchanged.

For the actual kinetic tensor,
\[
 M_{ij}=dt\,E[w(V_t)a_i(V_t)a_j(V_t)\delta_{X_t}],
 \quad a=(1,V),\quad w=e^{-|V|^2},
\]
all entries have finite variation because
\(w(1+|V|^2)\) is bounded. The original velocity tests
\(\phi_i=wa_i\) and their first two derivatives are bounded.
Their transport flux is exactly \(V_j\phi_i\), the corresponding
matrix entry. Evenness and the stable upper row give the bounded
generator estimate by the small/large increment split. No
unweighted velocity moment is used.

The zero extension has the true positive initial and negative
terminal faces displayed in PWC. Consequently the absolute row
divergence is finite with the stated bound. This is an absolute
source estimate; it is not a relative bound for \(L_Kw/w\).

## API2. Convolution and interpolation are exact

Positive convolution in space preserves positivity and contracts
both matrix mass and the variation of the row divergence. It
commutes with distributional time differentiation as well as
spatial differentiation, so the actual time faces remain present.
The spatially convolved matrix has an ordinary spacetime density.
The whole-space cutoff error is \(O(\|M_\ell\|/R)\), uniformly in
the observation scale, and disappears under Fatou.

The block determinant identity is
\[
 \det M_\ell=\rho_\ell^{d+1}\det\Sigma_\ell.
\]
Its posterior covariance is exactly WPC's selected covariance
with terminal weight \(w(V_t)\). Thus the determinant estimate
bounds \(\int\rho_\ell^{1+1/d}\zeta_\ell\), where
\(\zeta_\ell=\lambda_{\min}\Sigma_\ell\).

WPC gives \(\int\rho_\ell\zeta_\ell^{-q}
\le C\ell^{-a_*q}\) after the fixed positive-time buffer.
The identity
\[
 \rho_\ell^{1+\theta}
 =(\rho_\ell^{1+1/d}\zeta_\ell)^{q/(q+1)}
   (\rho_\ell\zeta_\ell^{-q})^{1/(q+1)},
 \qquad \theta=\frac{q}{d(q+1)},
\]
has precisely cancelling covariance powers. Hölder consequently
gives the loss \(\ell^{-a_*d\theta}\), as stated.
No nonlinear zero-observation limit is taken in this derivation.

## API3. The geometric consequence retains its scale loss

For a Borel set \(E\), every point of its time section contributes
at least \(\int_{B_1}k>0\) of its convolved mass to the section's
spatial \(\ell\)-thickening. Tonelli, then Hölder and PWC3, give
\[
 \mu_w(E)\le C
   \left(\frac{|E^{(\ell)}|}
                    {\ell^{2d/(1+\sigma)}}\right)^{\theta/(1+\theta)}.
\]
The section thickening is universally measurable (it is a
projection of a Borel set); the stated outer-measure convention
also suffices.

Strict positivity of \(w(V_t)\) makes \(\mu_w(E)=0\) imply zero
original occupation of \(E\), without requiring a uniform
positive lower bound for \(w\). The integrated Minkowski-volume
example has the exact threshold
\(D<d(\sigma-1)/(1+\sigma)\). It is not a general Hausdorff
dimension statement.

The norm bound diverges as the observation is removed. This
receipt verifies neither uniform integrability of the original
occupation nor overlap of two branches. Conditional velocity
covariance may still degenerate at exact position, consistently
with all the displayed inequalities.
