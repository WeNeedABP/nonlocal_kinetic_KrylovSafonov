# Independent audit of the actual-source final Fourier interaction

Date: 2026-10-29. Reviewer: /root/binary_current.
Status: **NO_GAP_FOUND in ASW1--4 at the stated fixed-source-weight,
bounded-spatial-band scope.**

Frozen candidate read completely:
`trace_actual_source_last_spatial_write.md`,
`97ef0950569af22273819e9d0ca35f8d6824be0e`.

The complete supporting CPG and ODP files were also read and reconstructed:

- `trace_continuous_packet_spacetime_fourier_gain.md`,
  `5933342a3db130864381b9b01d020f9b7f76faea`;
- `trace_one_interaction_dense_packet_occupation.md`,
  `637fa8ff9f02ca6f852b2c0bf39610112dd2f008`.

## Fixed actual weight and the line estimate

For fixed s,k,m and direction e, conditioning
`C_s exp(i(k.X_s+m.V_s))` on e.V_s gives an L2 function of that scalar
projection with norm at most `sqrt(E|C_s|^2)`. PTC is applied to the
unweighted actual projection, so correlation of the source weight,
position, velocity and original coefficient does not invalidate the
argument. The Schur kernel is bounded by `min(L,2/|u-u'|)`; the power
small-ball bound supplies operator norm `C L^(1-beta)`.

The weight must remain fixed while the line parameter varies. ASW1 and
ASW2 explicitly retain that requirement. Uniformity in e allows the
direction to be chosen as xi/|xi| separately for each fixed output xi.
It does not permit an arbitrary line-parameter-dependent decoder.

Dyadic blocks in y have length comparable to `2^j M`. Their Morrey
mass is at most `C A (2^j M)^(1-beta)`. The extra second-power mark
factor and this block growth are absorbed by `exp(-c 2^(j p))`, where
`p=1+sigma`. This reconstructs ASW2.2 with its stated uniformity in
the spatial frequency and velocity offset.

## The entire positive interaction measure is paid first

ODP's free-hazard identity gives total mass at most q for the positive
measure obtained by replacing Gamma by its variation. Cauchy--Schwarz
against that measure yields exactly one factor q, with one factor
`1-cos((t-s)xi.w)` remaining inside. ASW3.1 has the correct powers.
Every later integral is nonnegative; using Tonelli before finiteness
has been established is legitimate.

The early-source part s<a/2 has a strictly positive free-after interval.
The exponential in |xi| and the bound |F|^2<=A give an integrable mark
weight `min(|w|^2,1)`, uniformly in all Fourier shifts. Dropping the
spatial cutoff in this early part is therefore harmless.

## The late-source scaling and critical mark exponent

For R=|xi|>1, y=(t-s)R and M=R^(1/(1+sigma)), the identities are

    dh=dy/R,
    h^(1+sigma) R^sigma = y^(1+sigma)/R.

The line estimate therefore gives

    C A M^(-(sigma+beta)) min(|w|^2 M^2,1).

This is where the actual-law projection information is used. It replaces
ODP's free-before damping without pretending that an individual signed
Neumann iterate is itself a characteristic function of an actual law.

Maximizing this expression over M>=1 gives
`|w|^min(sigma+beta,2)` for |w|<=1. At sigma+beta=2 the low-scale
branch is constant up to M=1/|w|; its supremum has NO logarithm. A
logarithm would arise from a different integral, which ASW does not use.

For each fixed spatial shift n, `|xi+n|<=K` has volume `C_d K^d`.
After the displayed supremum the remaining integrand is independent of
xi,n,m, so that volume estimate is valid even for arbitrary dense shifts
and for Gamma depending on source time and on the physical mark.
The small-frequency region |xi|<=1 has the stronger second-power mark
weight and also fits the result for K>=1.

Since beta>0 and sigma<2, `min(sigma+beta,2)>sigma`. The full stable
radial mark integral is consequently finite. Integrating the source time
and using the per-mark variation bound epsilon reconstructs
`C q epsilon A K^d`, including the stated uniformity in Fourier support.

## Exact scope of the conclusion

The spatial Fourier transform of the final interaction is genuinely L2
in space and buffered time. Its inverse Fourier transform therefore
has an L2 representative; it need not be a positive density.

For the fixed live sharp-deficit weight `C_s=I-U_alpha(s,Z_s)`, the
original second-moment estimate gives A=O(alpha), so ASW yields
`C alpha K^d`. This is a useful controlled-band estimate. The K^d
factor does not permit removal of the spatial cutoff. Nor is there a
justified application of PTC to arbitrary signed iterates. The candidate
keeps both limitations explicit and makes no unrestricted occupation or
Holder conclusion from this final-step bound.
