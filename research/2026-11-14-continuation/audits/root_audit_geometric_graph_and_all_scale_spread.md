# Root audit of the geometric graph and all-scale spread countercalibration

Date: 2026-11-14 UTC. Reviewer: /root.
Result: PASS at the stated frozen-prior scopes. No target counterexample.

Exact sources read in full:

- GLB: `geometric_graph_rounding_has_a_uniform_two_comb_age_band.md`,
  `1940a0917f861d0bbc3a0d180acc9c601ddd9390`.
- GGP: `a_fixed_compact_graph_prior_has_linear_logarithmic_amplitude_loss.md`,
  `5bb50760e64f185783024ad102e19a0975573a0c`.
- CGL: `commensurate_graph_has_all_scale_likelihood_spread_and_linear_amplitude_loss.md`,
  `f5d27575512523cac3abdef2197696128e1e7d06`.
- SPL: `fixed_spatial_labels_have_vanishing_small_age_amplitude_gap.md`,
  `bcd676c0787b9bf5ce89a4df08213dc8c90b268b`.

The reviewer contributed the favorable side of GLB's age band, required
its discarded-sign repair, and derived CGL's commensurate construction
and residual-law identity. This is therefore a complete exact-file
reconstruction, not an assertion of independent discovery. Separate
agent audits are indexed in SOURCE_INDEX.md.

## 1. GLB retains the entire posterior and every output region

On an old parent the pre-round map has slope 1-r. At
h=(1-epsilon)h_n, every full current cell maps to a tooth of width
epsilon delta_n/(1-r) and height 1/epsilon. The spacing is
delta_n(1-r+r epsilon)/(1-r). Both colors therefore have precisely
the same mean density 1/(1-r+r epsilon). I checked the normalized
stable convolution parameter after this change of variables and
the factor 1/2 in the fair-bit quadratic perspective.

The circle gap is nonnegative at every relative phase. On the stated
separated phase interval it is uniformly positive: the extra stable
convolution has a positive uniform component and contracts centered
posterior variance, while the first Fourier mode gives a positive
lower bound for the finer experiment's variance. All parameters used
here range in fixed compact sets; the lower bound is not allowed to
decay with the graph depth.

The nontrivial sign issue is handled correctly. The density difference
between the two amplitudes is not pointwise nonnegative. GLB instead
compares BOTH full colored densities globally in L1, at BOTH amplitudes,
with the piecewise periodic model. The true rounded output density is
bounded by 1/epsilon_0. Old-parent image gaps have total length O(r),
endpoint strips cost O(R delta_n/delta_prev), and the FULL stable tail
costs O(R^(-sigma)). Those absolute errors are paid before using any
positive periodic gap. Complete-period integration leaves only one
O(delta_n) error per interval endpoint. No signed outside contribution
is dropped.

On epsilon blocks of length K rho_n, outputs away from moving parent
boundaries retain one fixed parent pair. The exact derivative of the
unwrapped relative phase has fixed sign and size comparable to
1/rho_n, because the two receiving velocity ranges are separated.
Thus each retained block spends a fixed fraction of its time in the
good phase interval. The lost output measure, including old gaps,
is O(r+K r^(1+1/sigma)). Choosing K, then R, then r, and finally the
starting depth has the required noncircular order. This proves a
fixed positive logarithmic-age band contribution.

## 2. GGP is one fixed prior, rather than a sequence selected by age

The rounding errors are at most rho_n/2 and are summable. The limiting
two velocities are uniformly bounded, periodic and separated; one
smooth velocity label equals the same bit at every finite stage and
at the limit. The monotone degree-one rounded focal maps take values
on the delta_n lattice. Consequently their parent count is at most
O(1/delta_n), even if some values are skipped or some parents are tiny.
All GLB hypotheses are therefore checked without assuming equal cells.

The limit's output differs from the nth rounded output by at most
C delta_n r^(1/sigma) on its band. The complete stable L1 translation
bound and the bounded perspective pay this at both amplitudes with
error C r^(1/sigma). Choosing r once preserves the band contribution
for every sufficiently large n. Periodization is removed by an actual
coupling whose boundary and full-tail failure probability is O(h).
The correction is summable on the bands. Their count is linear in
log(H/h_f), so the same fixed compact prior has positive limiting
lower logarithmic density of amplitude loss.

The smooth corollary is finite-prefix only. Compact phase convolution
shifts the focal coordinate by at most eta(1+h); integrating the full
stable translation bound above h_min costs C eta h_min^(-1-1/sigma).
The smoothing radius is chosen after the finite prefix, and the bit
plateaus remain unchanged. No single smooth prior with infinite-prefix
linear growth is claimed.

## 3. CGL's exact arithmetic removes every small-parent exception

For odd m, r=1/m, delta_n=m^(-2n), phases 0 and 1/2, and the specified
initial shift x_*, level one has m^2-m complete cells. The next-grid
value at an old cell boundary is

    (m^2+m)(k+theta) +/-m^2/2-m^3(l+theta).

It is theta+1/2 modulo one for both colors. Each later parent therefore
has exactly m^2 full children. The constant color velocity difference
D=5/2 is preserved because m^n D is a half integer. The periodic seam
has a positive jump, so it does not violate the monotone-parent facts.

Within any parent, the base-m^2 digits split into two independent
base-m uniform variables A and B. Expanding the full rounding series
cancels the inherited affine spatial term exactly, giving

    X=x_C+delta_n U/(1-r),
    V=v_C+rho_n/[2(m-1)]-rho_n(mA+B)/(m-1),

with U the digit interleaving of A and B. This is the same residual
law at every depth, with the displayed kinetic scaling. Independence
of A and B does not mean independence of U and V.

For any unit projection, condition on B. Its remaining random part
is a Cantor embedding of A plus a linear multiple of A. If the linear
coefficient is at least epsilon^(1/3), partition A into m-adic cells
of length comparable to sqrt(epsilon). The Cantor term oscillates by
O(epsilon) on each cell, so the total small-ball mass is at most
C sqrt(epsilon)/|b|. If that coefficient is smaller, the Cantor
coefficient is bounded below; its one-half Frostman estimate applied
to a slab enlarged by O(epsilon^(1/3)) gives the same epsilon^(1/6)
bound. This covers either sign and every possible cancellation.

At each physical age a complete parent has bounded diameter in the
normalized kinetic coordinates. The allowed logarithmic likelihood
gradient therefore gives a bounded likelihood ratio within that parent.
Apply the projection estimate conditionally and mix using the ACTUAL
posterior parent/color weights. This retains the full normalization
and proves the bound at every age. Conditioning on an independent
phase shift proves convolution stability with the same constants.

The amplitude lemma needs only bounded velocities and a positive
cross-color gap, not the literal centers zero and one. CGL explicitly
checks that bounded-gap extension of GLB. Its uniform graph-limit,
real-tail and finite smoothing comparisons then follow exactly as
stated. Thus the linear loss and all-age likelihood spread coexist.

## 4. Mathematical consequence and exact boundary

The new example rules out a uniform frozen-prior amplitude estimate
based only on a positive all-scale likelihood small-ball exponent and
compact phase moments. It also rules out a general fixed-prior
o(log cutoff) assertion. SAC/SCT's self-similar PRODUCT theorems remain
valid; CGL is a correlated velocity graph.

This does not identify CGL with the original product-born kinetic law,
match every quantitative native comparison constant, construct the
native immutable tag, or produce a bounded classical PDE failure.
Its fixed smooth velocity bit is an auxiliary coefficient label. It
must not be conflated with the native immutable bit merely because
both are called labels. Further actual-law time, source, and receiver
structure is still available to a proof of the original target.

## 5. The positive fixed-spatial-label contrast is valid

For every fixed phase probability, hV tends to zero in probability by
tightness, without a velocity moment assumption. The independent stable
noise does too. Approximate any spatial L2 label by a bounded uniformly
continuous function of X and use that function of the actual noisy
output as a predictor. Its prediction error tends to zero. The exact
conditional-variance identity proves SPL's potential limit and then
its logarithmic Cesaro conclusion. Approximation of E[c|X] instead
gives the displayed conditional-variance upper bound for a general
label. The quantitative Holder/moment version retains its 1/p factor
and all modulus dependence.

If CGL's particular coefficient bit were itself required to be the
native immutable bit, its equal spatial marginals force L1 spatial
error exactly one half. The finite-annulus common-receiver comparison
also proves the stated positive full-square cost for near-bit values.
These statements have the conditional scope written in SPL. They do
not exclude an auxiliary coefficient label coexisting with a different
native bit. No uniform native spatial-label limit is inferred.
