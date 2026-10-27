# Independent audit of the projected singular-velocity constraint

Date: 2026-10-27. Reviewer: `/root/fresh_noise`.
Verdict: **NO_GAP_FOUND** in the frozen source's stated scope.

Frozen source:

- `projected_singular_velocity_hyperplane_20261027a.md`, blob
  `cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07` (PSH).

The whole source was read. The reviewer independently opened the primary
De Philippis--Rindler preprint, `https://arxiv.org/pdf/1601.06543`, identified
there as arXiv:1601.06543v2, and checked Theorem 1.1, Remark 1.3, Corollary
1.13 on printed page 5, and its proof on printed page 15. That external
structure theorem is an input, not a theorem reproved in this audit.

The reviewer and author had discussed the post-reset Palm-window limitation
before the positive weighted-matrix argument was supplied. The weighted
matrix derivation was independently reconstructed here.

## PHA1. Exact external theorem and convention

Corollary 1.13 applies to an m by m matrix-valued finite Radon measure whose
ROW divergence is a finite vector measure. Its singular polar has rank at
most m-1. The primary proof explicitly computes the divergence symbol as
M -> (2 pi i) M xi and identifies its wave cone with the rank-deficient
matrices. Remark 1.3 permits measure-valued right sides, by augmentation
with a zeroth-order term. Thus a finite divergence measure, rather than
zero divergence, is exactly sufficient.

Here the underlying space is physical time and position, of dimension
m=d+1. This dimension change and the row/column convention in PSH are
consistent with the cited theorem.

## PHA2. The weighted moment currents meet every hypothesis

Set w(v)=exp(-|v|^2), a(v)=(1,v), and f_j=w a_j. The matrix

    M=int w(v) a(v) tensor a(v) rho(dt,dx,dv)

is finite because w(1+|v|^2) is bounded. Both f_j and v f_j are bounded,
and f_j has bounded first and second derivatives. The increment-even
stable upper bound pays its generator by a second difference at small
increments and boundedness at large increments. No unweighted velocity
moment enters any of these estimates.

The stopped Itô formula for f_j(V_t)psi(t,X_t) has an integrable transport
term because v f_j is bounded. Its jump martingale is true after stopping:
the small-jump squared increments are bounded by C|w|^2, and the large-jump
squared increments are bounded. Both compensator integrals are uniformly
finite on the bounded horizon. Alternatively the stated localization
passes by those same bounds.

There is no jump product with psi(t,X_t), since position is continuous.
The signs in the distributional divergence are correct: initial endpoint
minus actual stopped endpoint plus the integrated generator measure. The
endpoint is boundedly weighted by f_j, so even an arbitrarily large velocity
overshoot is retained without requiring its first moment. Extending the
occupation by zero off the time strip produces exactly these boundary
measures and no missing boundary distribution.

A bounded-rate receiving reset contributes at most 2q||f_j|| to the
generator. Thus the extension to fixed finite Gaussian resets is valid,
although the total reset generator is not increment even.

## PHA3. Rank deficiency gives a genuine affine velocity hyperplane

With rho=mu pi, write M=A mu. The entry
A_00=int exp(-|v|^2)pi(dv) is strictly positive at mu-almost every point.
Consequently |M| and mu have the same null sets, including on their singular
parts. The rank conclusion for the singular polar therefore gives rank A<=d
at mu_s-almost every point.

For a nonzero null vector (s,xi), positivity yields

    int exp(-|v|^2) |s+xi.v|^2 pi(dv)=0.

The weight is everywhere positive, so pi is carried by s+xi.v=0. The spatial
part xi cannot vanish, because A_00>0 would then also force s=0. Thus this
is a proper affine hyperplane, rather than a vacuous affine equation.

A measurable null vector can be selected explicitly if desired: take the
Borel null-space projection lim_(epsilon->0) epsilon(A+epsilon Id)^(-1),
then its first nonzero coordinate column and normalize it. Normalizing
the nonzero spatial part gives the stated measurable unit normal and finite
offset. For d=1 the hyperplane consists of one point, with the weighted
mean formula in the source supplying a measurable velocity value.

## PHA4. Supported conclusions and limits

On the set where pi is not carried by any affine hyperplane, the singular
projected mass vanishes. Hence conditional nonflatness almost everywhere
is sufficient for absolute continuity of projected occupation. The theorem
requires only an actual law and the stable upper bound; a lower bound is
not used in the weighted-current proof.

The lower bound has not been shown to exclude a measurably moving affine
constraint on the conditional velocities. A fixed-center slab estimate
does not address a center and normal selected from the same observation
(t,x). Fresh Gaussian reset velocities occur at countably many path times;
their endpoint tangent information cannot automatically be promoted to
ordinary time occupation. The source correctly retains this unresolved
step and the separate need for positive overlap even if absolute continuity
were established. No full target regularity claim is licensed by PSH alone.
