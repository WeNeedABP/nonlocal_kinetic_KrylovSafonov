# Independent audit of HCO31: the full stable horizon convolution obstruction

Date: 2026-11-18 UTC. Auditor: `/root/native_current`.
Source: `../notes/root_stable_horizon_convolution_order_obstruction.md`,
HCO31 version 1, exact blob
`d065bb537ecbce9968c9ec7150cf27f473242eae`.

Verdict: **NO_GAP_FOUND for the stated independent-additive convolution order.**
No general density-comparison or native-occupation impossibility follows.

## 1. Primary-source scope

I independently opened the primary [Hao--Zhang v1 article, Section 2.1](https://arxiv.org/html/2609.15534v1)
and checked the derivation surrounding (2.19)--(2.22). It compares
the two Gaussian amplitude covariances with the longer-horizon
covariance, then uses the resulting monotonicity to telescope the
logarithmic age integral. HCO accurately identifies that particular
comparison; it does not import the local theorem as a stable theorem.

## 2. The characteristic quotient and positivity argument

The full stable characteristic function is strictly positive, so any
independent convolution factor must have the unique real quotient
`exp[-F]`, with F=Psi_R-kappa Psi_r. If F were negative anywhere,
the characteristic-function modulus bound would already fail.
Otherwise F>=0. Full stable frequency homogeneity gives
`F(t^(1/sigma) zeta)=t F(zeta)`, so every `exp[-t F]` is the
characteristic function of an actual scaled probability. This step
is valid without assuming a Levy representation for that factor.

For a smooth compact test f supported away from zero, f(0)=0.
Fourier inversion subtracts this value before division by t. The
bound `|(exp(-t F)-1)/t|<=F<=C|zeta|^sigma` and rapid Fourier decay
justify dominated convergence. Inserting the cosine representation
then gives the signed Levy-measure integral in HCO5. The sign is
correct: the Fourier limit is minus F, and the inverse cosine term
is `f(0)-[f(z)+f(-z)]/2`. Symmetry reduces the result to f itself.

Both signed constituent measures have finite integral of
`min(1,|z| squared)`. The standard second-order cosine/Taylor bound
therefore justifies this interchange, including the complete small
and large marks. No finite-activity truncation is left in the result.

## 3. The strictly negative receiving region

On every genuine jump vector `z=(-u w,w)` with w nonzero, the
ratio `-x dot v/|v| squared` equals u exactly. An ambient smooth
nonnegative test supported where v stays away from zero and this
ratio lies strictly between 0 and r consequently sees precisely
the same measure from nu_R and nu_r. It can be chosen positive
near one true vector with u in that interval, giving positive
nu_r mass even in dimensions where the kinetic jump set has lower
ambient dimension.

The signed limit is therefore `(1-kappa) int f nu_r<0`, whereas
each prelimit `t^-1 int f d eta_t` is nonnegative. This contradiction
proves the claim for every stated d, sigma, finite R and kappa>1.
An invertible common shear preserves both existence and nonexistence
of such an additive factor, as asserted.

The exact limitation is important: the argument excludes only this
independent additive factor between the two specified full stable
observer laws. It neither excludes another observation kernel nor
proves a negative conclusion for an actual source-sensitive current.
