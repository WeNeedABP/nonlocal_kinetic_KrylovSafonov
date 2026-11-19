# Relative-square perturbations of uniformly available forecast intervals

Date: 19 November 2026 UTC. Author: `/root`.
Identifier: **GPI32**, version 1.
Status: proved composition of the GFI and FHP/FPN proper-class
theorems; independent audit requested. The unrestricted target is open.

## 1. Exact hypothesis and conclusion

Keep the COMPLETE target and all of its original domain, full
receiving-velocity, classical-solution and Euclidean-norm conventions.
Write sigma=2s, nu(dw)=|w|^(-d-sigma)dw, and let k be the original
increment multiplier. Suppose a reference a(t,x,v,w) has the same
increment evenness and bounds lambda<=a<=Lambda and satisfies BOTH
of the following additional hypotheses:

1. For a fixed theta in (0,1], every nonempty open original time
   interval J in (0,1) contains an open interval I with
   |I|>=theta|J| on which the ENTIRE original reference row is
   jointly almost everywhere a measurable function of
   `t,b_I x+(c_I-b_I t)v,w`, with real scalars (b_I,c_I)!=(0,0).
   The pair and interval may vary with J. The reference may be an
   arbitrary admissible measurable row at other times.
2. Jointly almost everywhere on the original equation base,

       int |k-a|^2/a nu(dw)<=M<infinity.                 (GPI1)

The integral is over ALL marks. No critical logarithmic mark norm
or finite-radius difference is substituted for it.

Then there is beta in (0,1), depending only on
`d,s,lambda,Lambda,theta`, for which the EXACT target estimate holds,
and its constant may be taken at most

       C(1+M)^((1+sigma)*beta/sigma),                    (GPI2)

where C has the same dependencies as beta. Neither beta nor C
depends on a switch count, a minimum segment duration, a focus
location, the scalar pair, or M. The displayed power is the only
claimed dependence on M. This permits suitable infinite temporal
switching plus arbitrary measurable spatial/velocity perturbations
whose FULL norm GPI1 is bounded.

## 2. Exact supporting sources

GFI32, `native_temporal_good_forecast_interval_holder.md`,
`31f38c42c1e04fd0402540e0c30f777d0b1c02c7`, with full review
`1fe6c5eac2fa437be873ee98cfa4b49be65ad683`, was read completely.
It supplies the precise good-interval selection, its own-time-scale
chart, and a fixed finite grid interval before both native limits.

FHP32, `native_forecast_relative_square_perturbation_holder.md`,
`46fd1b7e58b7241903ba4a6913965de91fb85826`, with full review
`a1b3a84519897d57da779c96ed18e72b56ea8b6d`, and FPN32,
`root_forecast_perturbation_scale_normalization.md`,
`4ec35b79ab8766a8c044bd39eb6d1f3d80bf6a8e`, with review
`f0e91aa85c378f768e882ea00edf002d9c1dbca6`, were read and
reconstructed. Their exact actual-law likelihood and local-domain
arguments are used, not a general assertion that a Holder estimate
is stable under a change of measure.

## 3. Communication and source under the actual comparison

First fix M<=1. Apply the same original sharp-failure reduction.
The good-interval condition is invariant under the exact affine time
change and Galilean kinetic dilation. As in GFI, each classical
stage supplies a native interval I_j in (0,6) of length at least
6theta. Its reference row admits the GFI3 chart with
`theta<=h_j<=1`, normalized pair of unit l1 norm, and uniformly
nonzero chart denominator on one later block. The finite
theta/16-grid selects ONE observation interval along the inner and
then outer subsequences. No convergence of the temporal partitions
or of the scalar pairs is assumed.

Repair/extend the reference through its forecast variables on the
chosen interval. At other times keep the given reference on the
original equation base and use an admissible baseline only for its
extension outside that base. Extend
the original row by this reference outside the original equation
base and on its exceptional base set, exactly as in FHP. The
original source is retained on its full-measure equation set, and
fixed-stage phase occupation pays exceptional sets. Put the SAME
constant core below the individually chosen small cutoff in both
rows, then remove the SAME fixed finite marked channel J before
either native limit. This is the original count-augmented residual
law used by LSP, not a new source law selected for its communication.

At each fixed stage both original and reference laws are genuine
finite interlacings above the common infinite-activity core, even
where the reference has no forecast structure. FHP5--7 therefore
give, conditional on ANY common entrance state or entrance law,

       E_P(dR/dP)^2<=exp(C M L)<=exp(C L),               (GPI3)

on each interval of length L<=6. No temporal switch bound was used
in the likelihood proof. Evenness retains zero annular drift and
the complete outer marks remain in the comparison.

Choose a common entrance distribution from the ACTUAL original
past at the selected good chart's entrance, with a fixed positive
mass of each tag in a fixed compact phase set. Upper-row moment
bounds supply this compact uniformly. Run the reference from those
same entrance sublaws. On the good chart NDF gives their uniformly
continuous original-position densities and uniform full support;
the GFI/FCF compactness argument yields a positive common spatial
mass m_theta on the fixed observation interval.

FHP's elementary projection comparison now transfers at least
`m_theta^2/(8 exp(6C))` common mass to the ORIGINAL tagged residual
laws. Use the projection retaining ordinary observation time and
original position, as in FHP. This common submeasure is tight by
the original moments and retains its mass through both native
limits. Original LSP makes the limiting tags mutually singular in
time-retaining original position, a contradiction. All source
identities, complete receivers, actual exits and ordered limits
belong to the original law throughout.

This proves the exact Holder estimate with uniform beta,C for
M<=1 and the stated theta. The reference needs forecast structure
only on the selected interval; arbitrary times outside it have
not been assigned a false NDF property.

## 4. Normalize M without changing the exponent or the good condition

Under velocity-radius r kinetic scaling, the FULL perturbation
norm is exactly bounded by r^sigma M. The reference good-interval
fraction theta is unchanged: every rescaled time interval maps to
one original interval, and the lengths of both J and I have the
same factor. The affine forecast formula is also preserved by the
exact UFC blowup identity.

Choose `r=r_*(1+M)^(-1/sigma)`, with the fixed structural r_* from
FPN's domain calculation. Its explicit translated cylinder fits
the original source/receiver strip, including points approaching
the open final time edge. On this cylinder GPI1 is at most one,
so the M<=1 exponent beta applies. Euclidean coordinate inversion
costs at most `C r^(-(1+sigma)*beta)` for nearby target pairs;
farther pairs use the original uniform bound. This is exactly GPI2.
The rescaled h source factor is at most one and the entire velocity
receiver fiber is retained, as in FPN.

This is a composition theorem with explicit original-law interfaces,
not a new unrestricted order range. The unrestricted target supplies
neither the quantitative good-interval condition nor the full finite
relative-square norm.
