# Independent audit: same-prior variance-power fidelity

Date: 2026-11-09 UTC. Reviewer: `/root/coefficient_potential`.

Frozen source: `notes/same_prior_variance_power_fidelity_and_native_faces.md`
(VFB), blob `7cf942cf905cc28f8542fb153470b73f7912fefa`.

Verdict: **NO_GAP_FOUND in the stated same-prior fidelity estimate,
optional maximal input, and native-face transfer.**

I read the complete frozen source, reconstructed its Hilbert-space,
stopping-time, and finite-mass arguments, and checked the precise
CPB11 native input. I did not write VFB. The current derivative
identity in VPC is not independently audited by this note.

## 1. Conditional projection and finite mass

Conditioning on one common observation gives a Hilbert space in
each fiber. Subtraction of its conditional mean is an orthogonal
projection. The reverse triangle inequality for the two projected
norms therefore gives VFB2, including its intermediate conditional
variance of `F-I`. For `0<p<=1/2`, the exponent `2p` lies in
`(0,1]`, so the nonnegative power map has the exact Holder bound
with constant one used in the source.

Integration under a finite measure of mass `m` gives

    int E[(F-I)^2|O]^p dmu <=m^(1-p) D_2^p.

This verifies VFB3 with the correct unnormalized factor, including
the zero-mass convention. The two posterior means remain separate.
The proof uses no replacement of the prior, no physical trace,
and no property of the observation beyond its being common.

## 2. Optional sampling and the native stopped input

For an initial binary tag and `0<=F<=1`, the absolute error is
exactly `Y=I+(1-2I)F`. Thus its martingale part is the original
square-integrable martingale multiplied by a bounded initial
random variable. It remains a martingale. At a bounded stopping
time, its expectation vanishes and its drift expectation is
bounded by the original total variation. Consequently
`E Y_stop<=delta` and the threshold argument gives
`P(sup Y>=a)<=min(1,delta/a)`.

A finite-grid approximation, or first hitting levels increasing
to `a` from below, handles a supremum attained only as a left
limit. Cadlag paths give the full path supremum. Integrating
`2a min(1,delta/a)` on `(0,1)` proves VFB5; for `delta<=1` the
integral is exactly `2delta-delta^2`, so the displayed upper
bound is valid. There is no missing martingale-bracket term in
this particular maximal estimate.

CPB11 explicitly bounds the initial L1 fidelity, drift variation,
and expected bracket of the bounded stopped native label. The
expected bracket supplies the square-integrable martingale
condition used here. The first-source selection is a subset of
the original path space, so evaluation at `S+c` is dominated by
the original path supremum without an event-count multiplier.

The source correctly retains that the stopped label may no longer
be a function of the un-stopped current phase after exit. The
fidelity theorem is about its actual joint random value, and does
not authorize a live classical derivative formula after exit.

## 3. The two faces and the fixed-power order

For a binary tag and finite mass at most one,
`Risk<=H_I<=Risk^p` follows respectively from `U^p>=U` for
`0<=U<=1` and the finite-mass Jensen bound. Combining this with
the uniform same-prior fidelity estimate gives exactly the fine
limsup and coarse liminf in VFB8. The DCA/NDC fine observation is
the already paid FIXED vertical channel; it is not replaced by
the identity observation.

Jensen over the total-age interval, whose length is `L_0`, gives
the factor `L_0^(1-p)` in VFB9, and the uniform fidelity term
integrates to `L_0 D_F^p`. All finite-mass and interval-length
factors check. The power must be fixed before the native error
tends to zero, as the source expressly requires.

Finally, a small difference of entropy amplitudes is not a small
signed derivative measure. VFB claims no such derivative control
and leaves the live-label bracket and mixed commutators explicit.
Thus the result supplies valid native faces for that route, while
its same-current derivative estimate remains unresolved.
