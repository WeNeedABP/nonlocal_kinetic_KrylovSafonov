# Root audit: full scalar flux with a paid countable reveal

Date: 2026-11-09 UTC. Reviewer: `/root`.

Reviewed the complete FAR source, `notes/full_scalar_flux_annular_reveal_and_normalized_birth.md`, frozen blob `db7602eb027fb385a6367eb568d494b47da9d89e`, together with its stated EAS, FLS and FBC dependencies. The root had previously contributed discussion of annular backgrounds, but did not author FAR. This is a written mathematical audit of the precise auxiliary claims, not a proof of the target.

## Checks

1. The positive annular sum recovers every original scalar radius. For large annuli the receiving-localized mass has size `M a^(1-sigma)`, including incoming velocities far from the receiving support. The indicator in the reset background is necessary and is retained. The small background is uncut; otherwise the common-prior stable convolution comparison would fail.
2. The first derivative of the segment kernel is continuous at the inner and outer annular endpoints. Its only atomic second derivative is the central cusp. After division by the large-annulus mass, the cusp has size `1/(M a)`. Integrating the reset background over a copy-width interval pays it by `M/epsilon`, giving `1/(a epsilon) <= 1/(M epsilon)`. No incoming-row or incoming-indicator derivative is taken.
3. The small-bin normalized estimate uses componentwise comparison with the SAME prior under additional stable convolution. Its risk is monotone in the stable time; the current coefficient is oppositely monotone. The large-bin group instead has one common scale-M coefficient and requires no ordering of its possibly different tag masses. Summing the two group bounds gives FAR13 and the finite logarithmic birth clock FAR14.
4. The actual gamma source is a subchannel of the original row. The bin marks need not be disjoint physical thinnings: they are weights of the same actual events with an independent auxiliary index. For small bins, `q_j h_j/Gamma_M` is uniformly bounded and has mean at most `q_j`. For large bins the mark moment exponent is exactly `-p(sigma-1)+(p-1)(1+sigma)=2p-1-sigma`. The strict choice `1<p<(1+sigma)/2` makes the sum of p-th roots finite. The compensated-jump inequality then controls joint bin, tag and phase variation, not just its hidden marginal.
5. The source in each bin uses the genuine incoming density `d_j` and genuine receiving subpopulation. Both retain the same tagged position projection. The square identity therefore has the stated true refit, the spatial directed source is zero binwise, and the four-face transfer is for complete signed currents. No positive part is transferred by total variation.
6. The native inheritance bound retains the reset incoming envelope of order `|v|^(1-sigma)`. Multiplying stable shift moderation by this envelope costs only `K^2` on `|v|<=K`; it must be applied to a FINITE even gamma majorant. On the complementary incoming set the actual critical velocity tail gives `K^(1-2sigma)`. Balancing those powers gives the stated exponent `(2sigma-1)/(2sigma+1)`. This estimate is on each fixed physical horizon, and true POST conditioning is performed before compensation and countable limits.

## Scope and verdict

**NO GAP FOUND in FAR's stated auxiliary claims.** The full-flux construction is scalar and assumes `1<sigma<2`. Its complete normalized estimate concerns the revealed literal birth. It does not propagate scores to descendants, identify an ordinary and weighted tensor, discard the receiving complement, or construct a faithful local diffusion. The source has its displayed generally noneven receiving part, which remains an explicit source. The final temporal bridge is expressly unproved.

