# Independent audit of the saturated-power full-mark source score

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.

Source reviewed:
`../notes/challenge_saturated_power_full_mark_fractional_score.md`,
exact **69db461e7dbe7a5659e3cae037b4ae3ba782b5f1**.

Verdict: **NO_GAP_FOUND in the declared pointwise source-score scope**.

The full SCW35 source, exact
`7088fe67d26e4d509651a761cc66de3a164ddeca`, and FPC35's complete
current were also read. This review does not identify the source
backprojection score with the output covariance Fisher.

## 1. Gaussian and cap comparison

The Gaussian Hessian lower bound gives the two global inequalities
log(phi(z+-Lw)/phi(z))>=+-g.w-b_w/2. These are valid for every
mark, not only in a Taylor neighborhood. SCW's one-sided completed
scalar is increasing and M-Lipschitz in its logarithm, so applying
the two inequalities gives G4 with exactly M b_w.

SCW8 yields G5. Its negative correction is confined to the projected
slab |g.w|<=48h; no bound on posterior Hessian variation is needed.
The saturated lower scalar min(s^2,1)/12 is uniform for k>=4.

The elementary outer floor follows by discarding the nonnegative
s r^k and minimizing -1-k(r-1) on [0,M]. In the declared
h<=1/96 range, k(M-1)<=2h. Thus the paired outer floor -2-4h
is uniform in k. The argument correctly avoids integrating the
quadratic Gaussian leverage to infinity.

## 2. Exact stable integration and constants

Rotate g to the first coordinate. Integrating the d-1 transverse
variables produces c_(d,sigma)|w_1|^(-1-sigma), and the two
one-dimensional integrals give precisely A_(d,sigma) and
B_(d,sigma) in G8. In particular the small projected slab has no
missing transverse factor.

The source prefactor 1/2 and G5's positive 1/2, followed by S_k>=
min(s^2,1)/12, give a A/48. The correction -2(g.w)^2,
with that source factor, gives -b B (48h)^(2-sigma). Restricting
the positive full-space integral to |w|<=1/kappa loses only
a structural tail-rate term. The Gaussian and true outer-mark
errors are both C kappa^sigma.

The proposed h_* therefore leaves at least a A/96 times |g|^sigma.
The constants have the declared dependence and are uniform in
the fixed field stage, Gaussian prior and k>=4. When L=0 both
kappa and g vanish, so the degenerate case is harmless.

## 3. Calibration and exact scope

For G11, integration by parts gives
(1/sigma)int_0^infinity [exp(-s/n)-exp(-s)]s^(-sigma)ds.
Representing the difference as int_(1/n)^1 s exp(-ts)dt gives
Gamma(2-sigma)/sigma int_(1/n)^1 t^(sigma-2)dt.
The formula, logarithmic sigma=1 limit and all three large-n
regimes are correct.

The final source identity int u_i^k phi_i dmu=pE is valid for
the actual FPC Euler backprojection. Restricting that nonnegative
measure to near-saturated sources only lowers its mass.
No contribution from complementary sources is discarded in the
claimed theorem; those sources are explicitly left unresolved.

The proof supplies a genuine full stable |source score|^sigma
reserve. It supplies neither a quadratic score at all amplitudes
nor a lower transfer to the observed posterior Fisher. The two
remaining gates in the source are therefore necessary and are
correctly preserved.

