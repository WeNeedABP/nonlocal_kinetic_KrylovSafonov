# Independent audit of the combined angular/Hilbert/remainder entropy theorem

Date: 2026-10-28. Reviewer: `/root/audit_row`.

**CANDIDATE_VERSION:** `row_angular_hilbert_remainder_entropy.md`, blob
`bb5dd8a68045c68edd1230d1c2add19aca887eea`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate-agent written reconstruction
of AHE1--AHE4. The complete AE and ARE notes were read; SE's smoothing,
commutator, pair/path inequalities, regularized variance identity and entropy
rectangle were inspected directly. EAD3's posterior translation proof was
also reconstructed. The cited primary constant-kernel score theorem was
reopened. An additional separate agent, `/root/audit_row/vector_entropy_check`,
independently reconstructed AHE1 at the same hash and found no gap, conditional
on AE's smoothing-kernel properties. No formal verification was used.

**SCOPE_CHECKED_AND_NOT_CHECKED:** The dimension-independent vector posterior
estimate, its use with the angular and remainder terms on one triangular
smoother, the actual-law entropy conclusion and its global-row communication
interface. This audit does not certify the separate AWH approximation/Holder
theorem or establish existence or uniqueness of the given rough actual law.
The primary score theorem is used only for the extracted constant isotropic
kinetic process, not for the actual variable coefficient.

**VERDICT: NO_GAP_FOUND** in this scope.

## Sources and smoothing properties checked

| Source | Inspected version | Role |
| --- | --- | --- |
| `angular_entropy.md` | Local blob `6441660c3b506df4503f8509e0ca49e9f675e799` | AE2 and AE4--AE5; complete note read |
| `research/2026-10-28-window/entropy_approximation_angular_remainder_entropy.md` | Local blob `008e1f860b67a67289799bb8c5230a407e4d2893` | Exact full-kernel identity and common-smoother remainder interface |
| `research/2026-10-28-window/entropy_approximation_square_dini.md` | Local blob `01b85bee9cf659fa60f1be7253d29aa7fa47751e` | EAD3--EAD4 posterior translation and critical weight |
| `scalar_entropy.md` | GitHub blob `b38f928464bd6784d3904bd2f47507a0cd29cb7c` at commit `f0facf83758920f6cf2fb3cba366c25200ba59b2` | SE4--SE15, including signed-label-compatible variance algebra |

Primary source reopened: Hou--Zhang, *Heat kernel estimates for nonlocal
kinetic operators*, [arXiv:2410.18614v2](https://arxiv.org/html/2410.18614v2),
4 December 2024, assumption (1.4), Theorem 1.1 and Remark 1.3. A constant
positive isotropic multiplier satisfies its bounds and spherical cancellation.
The matched density/velocity-gradient profiles give the global vertical
logarithmic gradient bound of order `h^(-1/sigma)` for that constant kinetic
law. Only this time-homogeneous case is needed; the source's prospective
time-dependent extension is not used.

AE's triangular exponent contains a fixed positive multiple of this
constant kinetic exponent on the first half of its shear interval. The
remaining exponent is nonnegative and supplies a probability convolution.
Convolution preserves the pointwise derivative bound, and then convolution
with the arbitrary prior preserves it again. Thus the same triangular
density and posterior density have the vertical score and local ratio used
in both the short-directional and residual arguments.

For `ell>=4h`, subtraction of the triangular exponents is a nonnegative
Levy exponent. Its extracted shear interval `[ell/4,ell/2]` gives one fixed
positive continuous density after kinetic dilation. Compact positivity yields
a positive overlap for all vertical shifts of size at most a fixed multiple
of `ell^(1/sigma)`. Convolution with the remaining probability cannot reduce
that overlap. This checks the same-family cross-scale transition used below.

## Most fragile step reconstructed: the Hilbert estimate without dimension loss

Let `E0=integral ||b||_H^2 dmu`. Conditional Jensen gives

    0 <= R_h=integral p_h ||B_h||_H^2 <= E0.

Increasing the smoothing scale adds independent probability convolution, so
`R_h` is nonincreasing. The label is frozen while the auxiliary scale varies.

For finite-dimensional projections, write `Q_h=S_h(b mu)` and regularize
the variance by `integral ||Q_h||^2/(p_h+delta)`. The symmetric generator
calculation gives exactly

    partial_h integral ||Q_h||^2/(p_h+delta)
      = - integral integral (p_h(z)+delta)
          || Delta_[ell](Q_h/(p_h+delta))(z) ||^2
                                      nu_(aux,h)(dell) dz.

The algebra is quadratic and uses no positivity or ordering of the label
coordinates. Signed coordinates are therefore admissible. For fixed positive
delta and smoothing interval away from zero, derivative integrability is the
same as in SE12. Integrate, send delta to zero by endpoint dominated convergence
and dissipation Fatou, then project onto increasingly many Hilbert basis vectors.
Posterior means commute with these projections. The squared norms and energy
integrands increase monotonically to their Hilbert values, while the finite
endpoint variances converge to their bounded limits. Consequently

    integral_0^1 F_(aux,h)^H(p_h,B_h) dh
       <= R_(0+)-R_1 <= E0.

This pays the original second moment. It never sums coordinate supremum
norms, which would be dimension dependent and could diverge.

The two path comparisons used for intrinsic short increments contain only
the squared Hilbert triangle inequality and nonnegative endpoint weights.
Their constants are independent of feature dimension. AE2 first gives ordinary
vertical energies with increments of size at most `h^(1/sigma)`. The actual
posterior density ratio at that scale changes those ordinary weights to
minimum weights. SE11's two-shear-edge inequality then gives

    N_theta^(H,short) <= C F_(aux,h)^H.

Integrating costs at most `C E0`. This does not compose the invalid general
ordinary-to-minimum-weight inequality without the posterior density ratio.

For the long increments, Hilbert conditional-expectation orthogonality gives
the exact common-observation variance identity

    integral integral p(z)q(w)||B(z)-tilde B(z+w)||^2 dz dw
       = integral p||B||^2 - integral tilde p||tilde B||^2.

Insert `tilde B(z+w)` between `B(z)` and `B(z+u)`, multiply by
`min(p(z),p(z+u)) min(q(w),q(w-u))`, and use the two-term squared triangle
inequality. The first term is at most twice this variance loss. In the
second term set `z'=z+u`, `w'=w-u`; the common observation is unchanged,
and the same bound applies. This gives the exact factor four in AHE1.2.
Infinite-dimensional passage is justified by writing the variance loss as
the nonnegative squared conditional error before using monotone convergence.

On `2^j h^(1/sigma)<=r<2^(j+1) h^(1/sigma)`, choose
`ell_j=4*2^(j sigma)h`. The common-observation overlap is uniformly positive,
and the radial measure of this interval is a constant times
`h^(-1)2^(-j sigma)`. Thus

    N_theta^(H,long)
       <= (C/h) sum_(j>=0) 2^(-j sigma)(R_h-R_(ell_j)).

For every `A>=1`, the exact endpoint change of variables gives

    integral_epsilon^1 (R_h-R_(Ah))dh/h
       = integral_epsilon^(A epsilon) R_h dh/h
           - integral_1^A R_h dh/h
       <= E0 log A.

This identity remains valid if the endpoint intervals overlap. The integrand
on the left is nonnegative, so monotone convergence applies as epsilon tends
to zero. Summation costs `C E0 sum_j 2^(-j sigma)(1+j)`, which is finite for
every fixed positive sigma. The family is defined at all positive smoothing
scales, so `ell_j>1` presents no endpoint problem. Combining long and short
increments proves AHE1.1 with no dependence on Hilbert dimension.

## One actual prior and one triangular smoother

Condition all history labels on the same current-phase observation `(t,Z_t)`.
Bochner conditional expectation preserves the Hilbert norm bound; the angular
conditional expectation remains independent of jump radius. Construct joint
measurable versions by product-measure disintegration, and use annular Jensen
for the residual. The latter reduces the stated actual-law energy. This gives
the actual one-time forward equation without replacing the path law or claiming
a Markov projection.

Fix physical time and use the same prior `rho_t` and same triangular `S_h`
for every component. Let `c0=lambda0/2`. The posterior of the full coefficient
minus `c0` is

    S_h[(k-c0)rho_t]/p_h
      = A_(theta,h) + <B_h,c(t,w)> + d(t,w) + R_(w,h).

It lies in `[lambda0/2,Lambda0-c0]`, even if the summands separately have
either sign. The exact convolved forward equation and scalar entropy pair
inequality therefore use this full posterior. Only its adverse displacement
term is split. Since `c(t,w)` and `d(t,w)` are independent of the observation
point, the difference of `d` is zero and the other three differences obey
the squared three-term bound.

For the angular term, at each fixed direction the label `A(.,theta)-c0`
is independent of radius. AHE1 in the real one-dimensional space pays its
integrated directional cost by at most `C(C_A+c0)^2`. Sphere integration is
finite. The needed variance is a single variance over all radial scales
for that direction.

For the Hilbert term, the deterministic increment vector may depend
arbitrarily on radius and angle, but pointwise Cauchy--Schwarz gives

    |<Delta B_h,c(t,w)>|^2 <= R ||Delta B_h||^2.

It is bounded outside the posterior norm before polar integration. AHE1
then pays this entire term by `C R E||b_t||^2<=C R^2`. There is no attempt
to run a different posterior variance for each radius, and no replacement
of the triangular family by EAD's two-oblique family.

For the remainder, fix both physical time and physical increment. The same
triangular vertical score bounds the posterior gradient energy by
`C h^(-2/sigma) E|r_t(w)|^2`. Integrating a short vertical segment and using
the local density ratio gives the factor `|w|^2 h^(-2/sigma)`. For arbitrary
displacements, minimum weights, the squared triangle inequality and conditional
Jensen give the bound `4 E|r_t(w)|^2`. Therefore

    integral min(p_h,p_h') |R_(w,h)'-R_(w,h)|^2
       <= C min(1,|w|^2 h^(-2/sigma)) E|r_t(w)|^2.

For `|w|<1`, split the h integral at `|w|^sigma`; it is at most
`[2/(2-sigma)] |w|^sigma`. For larger increments it is at most one.
Tonelli therefore pays exactly the stated weighted energy `E_R`. The
label `r_t(w)` is fixed while h varies, and no increment-label diagonal
is identified with an auxiliary jump.

## Actual entropy rectangle and limit

All summands are bounded under AHE2's assumptions: in particular the
remainder is bounded by the full coefficient bound plus the bounds on
the other summands. At fixed positive h, the full smoothed jump flux has
uniform `L1` second-derivative bounds. Centered differences pay the small
jumps and mass pays the finite large-jump rate. These justify Fubini and
the weak forward identity for arbitrary measurable base dependence.

The transport commutator is the single isotropic triangular commutator.
Its weak-test cutoff argument and the volume-preserving characteristic
chain rule do not assume a finite first velocity moment. This matters
because the stipulated spare beta moment can have beta below one.

One can retain SE/AE's nonnegative entropy
`H(p)=integral (1+p)log(1+p)`. Its full-posterior pair inequality gives
positive physical dissipation, and the same auxiliary generator satisfies
`-partial_h H(p_h)=E_(aux,h)<=E_(M_h)`. The integrated coefficient error
is bounded by

    C[T(1+C_A^2+R^2)+E_R].

The initial smoothing-scale entropy is integrable at zero by the triangular
kernel supremum bound. The scale-one entropy is uniformly bounded, and
the physical terminal edge is nonnegative. Integrating the rectangle hence
gives a uniform superlinear entropy bound at scale epsilon. Passing through
the approximate identity and convex lower semicontinuity yields absolute
continuity of the actual spacetime occupation and the asserted bound for
`rho log_+rho`, which is dominated by this nonnegative entropy. The stated
finite-moment convention is sufficient; no stronger moment was introduced.

## Global-row communication and limitations

If the residual has a pathwise global logarithmic square bound `B`, its
weighted energy on a normalized horizon is at most a structural multiple
of `T B`. The decomposition persists under actual deterministic-time
conditional restart. Under kinetic dilation, directions are unchanged,
the deterministic factors/correction are composed with deterministic time
and increment maps, their uniform bounds are unchanged, and logarithmic
measure is invariant. Normalized compact initial states give uniform
entropy constants after those restarts.

The already reconstructed RGL density-cylinder confinement and open-box
accessibility argument therefore applies. It uses occupation integrability
and strict positivity of occupation of positive-volume spacetime sets,
not positive endpoint densities or Markov uniqueness. Conditioning on an
initial tag preserves the actual characteristics. The deterministic removed
testing channel contributes zero posterior displacement and no residual
energy; only the ellipticity constants of the full residual law change.

No material gap or repair was found. The coefficient structure is additional:
the angular field must be radius independent, the Hilbert increment factor
must be deterministic in physical time/increment, and the residual energy
must be finite. The proof does not give a uniform entropy or Holder theorem
for arbitrary bounded measurable increment families.
