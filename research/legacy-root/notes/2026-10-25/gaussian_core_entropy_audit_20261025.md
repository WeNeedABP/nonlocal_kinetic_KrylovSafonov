# Whole review of the Gaussian core entropy identities

Reviewer: `/root/backward_coupling`. Date: 2026-10-25.

Frozen complete candidate:
`gaussian_core_entropy_20261025.md`, Git blob
`26c53c81431ba9b09a13c18b4e917b8da093953d`.

**Verdict: NO_GAP_FOUND for GCE1–GCE5 in their stated smooth/weak-AC,
finite-moment scope.** The physical tail covariance and the diagonal radius
reservoir remain unpaid. This is not a whole-target verdict, formal
verification, or external expert certification.

## Provenance and reconstruction

I read the complete candidate and the complete CEF dependency
`conservative_core_entry_flux_20261025.md`, frozen
`566b2c58decb6ed11a54b7565b21ce2545917aaa`, including its canonical high-core
branch proof. I had already reconstructed the compatible KCD collision and
score arguments. I did not author GCE, although I have collaborated with its
author on other mechanisms in this research window.

## A1 — Auxiliary heat identity and the global entropy budget

At the unique high-core maximizer, `F_b=0`,
`b_x=-F_xb/F_bb`, and `D=-F_bb>0`. Thus
`Z_xx=F_xx+F_xb^2/D`, whereas `Z_a=F_a=F_xx/2` because the envelope derivative
has no center term. The defect is exactly `-F_xb^2/(2D)=-D b_x^2/2`.
Combining it with `m_a=m_xx/2` by the perspective-entropy chain rule gives
GCE1.2 with both displayed negative terms and their factors one half.

The canonical branch exists wherever the fraction exceeds a fixed threshold:
near-total cores at two alleged maximizers force their centers close, and
strict negative curvature on the interval between them forces uniqueness.
Choosing eta flat below a threshold strictly within this unique-branch
region avoids any arbitrary branch-switch trace. The claimed support/limit
qualification is therefore sufficient.

The spatial entropy derivative is
`eta'(q)Z_x+[eta(q)-q eta'(q)]m_x`. Its absolute integral is bounded using
`||Z_x||_1+||m_x||_1<=C ||G_a'||_1 ||mu||`; no uncontrolled center derivative
enters. Cutoff integration therefore removes the spatial boundary term.
The nonnegative heat defect then yields `E_a=-H`, and the entropy range
bounds its integral at fixed r. The candidate correctly refuses to deduce
a diagonal `(a(r),r)` budget without the additional positive E_r reservoir.

## A2 — Radius derivative and curvature comparison

Differentiation at fixed velocity gives
`partial_r psi((v-b)/r)=-(v-b)psi'_r(v-b)/r`. The maximum condition removes
the r-derivative of b, proving `Z_r=K/r` and the stated entropy derivative.
The radial monotonicity makes K nonnegative. Near zero both
`-z psi'(z)` and `1-psi(z)` are quadratic; on the rest of the compact support
the latter is bounded below away from zero. This proves the uniform profile
comparison. Near-total core mass gives `D` comparable to `m/r^2`; the
outside-core bounded curvature is absorbed exactly as in CEF1.

Consequently `K^2/D<=C r^2(1-q)K`, with all powers retained. This is the
input that converts the center-gradient cross term to a radius derivative.

## A3 — Physical transport and the signed relative flux

Writing `M=int(v-b)psi_r G_a dmu`, full x differentiation gives

`M_x=int(v-b)psi_r (G_a)_x dmu - b_x(Z-K)`.

The envelope transport equation is therefore
`Z_t+(bZ)_x=C-M_x+K b_x`, with the displayed positive K term. The spatial
mass equation is `m_t+(bm)_x=-J_x-a_0`. Applying the same perspective chain
rule and moving `eta' M-A J` into the flux yields exactly

`eta' C+eta' K b_x+eta''(M-qJ)q_x+A a_0`.

Here `A'=q eta''`, which verifies the coefficient of the relative flux.
Also `M-qJ=m Cov(V,psi_r(V-b))` follows directly by expanding both means.
The finite first-moment and vanishing-boundary qualifications are material
and are retained; the calculation is not asserted for an unlocalized stable
law without that moment. For first-large-jump killing the nonnegative
profile comparison with the full generator has the correct upper sign.

## A4 — Young estimates and exact remaining source

Conditional Cauchy–Schwarz gives
`|Cov(V,psi)|^2<=S Var(psi)<=S q(1-q)`. The q_x term is therefore absorbed by
a chosen fraction of `m eta'' q_x^2/2`, with remainder
`C theta^(-1)m eta''(1-q)S`. The b_x term is absorbed by a chosen fraction of
`eta' D b_x^2/2`, with remainder
`C theta^(-1)eta' K^2/D`. Integrating the latter and using GCE2.1 gives
exactly `C r^3(1-q_core)theta^(-1)E_r`.

Since `E_a=-H`, moving the absorbed `theta H` to the left gives
`E_t+theta E_a`, with the sign stated in GCE4.3. The bounded-killing
normalization cost can indeed be absorbed for small r: more precisely,
convexity and eta(0)=0 give `0<=A(q)<=q eta'(q)<=eta'(q)`, so the cost is
at most `Q int eta'(q)m`, directly comparable to the collision damping.
The candidate's coarser description is valid with this observation.

The remaining variance term can be arbitrarily large under a near-total
core because rare distant velocities are not controlled by the core
fraction. Neither the bounded auxiliary entropy nor its radius monotonicity
removes that term. All such limitations are stated in the source; no
summability, projected occupation, or Holder conclusion is inferred.
