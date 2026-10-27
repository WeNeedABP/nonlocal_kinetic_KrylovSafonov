# A subcritical large-velocity localization test and its exact losses

**Date:** 2026-10-27.  
**Status:** diagnostic calculations, author checked; no impossibility
claim for all localization methods and no PDE counterexample.  
**Motivation:** for \(0<\sigma<1\), a transport term of size
\(\alpha R\) could dominate an \(O(\alpha R^\sigma)\) velocity
selection or time-test debit. The unresolved issue is forcing the
required nonzero spatial gradient at the actual winning pair.

## SLV1. The useful scaling asymmetry

At a pure endpoint fiber with stable-weight error \(O(\alpha)\),
an annulus of velocity radius \(R\) and comparable thickness has
average error \(O(\alpha R^\sigma)\). A velocity cutoff of that
height and radius \(R\) has stable generator of size \(O(\alpha)\).
A fixed-time-interval localization of the same height costs
\(O(\alpha R^\sigma)\) in its time derivative.

If an actual contact also had a purely spatial test gradient of size
\(\alpha\), aligned with relative velocity of size \(R\), its transport
would be \(c\alpha R\). For \(\sigma<1\), this is larger than the
preceding debits for sufficiently large fixed \(R\).

The alignment and nonzero gradient are additional mathematical
requirements. The following tests identify where two natural ways of
forcing them fail.

## SLV2. One-sided spatial envelopes in dimension one

For a classical function on an interval \([a,b]\), consider
\[
 H(t,v)=\max_{x\in[a,b]}[u(t,x,v)-p x].
\]
At an interior winner, \(u_x=p\).
At a left-boundary winner, \(u_x\le p\); at a right-boundary winner,
\(u_x\ge p\).

Thus, for \(v<0\), the left boundary has the favorable sign for an
upper envelope:
\[
 u_t=Lu-vu_x\le Lu-vp.
\]
The right boundary needs separate exclusion. With only a global
near-upper bound \(u\le1+C\alpha\) and a known high competitor to its
left, a positive tilt \(p\gtrsim\alpha\) can exclude a sufficiently
distant right face. But then \(-vp>0\), which is the unfavorable
forcing sign.

To make \(-vp<0\), the tilt or velocity sign must be reversed.
The corresponding uncontrolled face is then an inflow face. The
saved low/high information on that face is only at one time and in
velocity average, and does not supply its required time-dependent
boundary comparison. The analogous calculation for an infimum
envelope has the same tradeoff.

This does not refute the subcritical scaling observation. It shows
that this simple outflow-boundary device cannot at the same time
enforce the favorable transport sign from the available endpoint data.

## SLV3. Quadratic characteristic confinement

A second proposal is to make physical winners follow ballistic
centers closely. Let a characteristic spatial confinement be quadratic
up to radius \(S\), with stable-integrable growth farther away:
\[
 \Phi_S(\xi)=S^2\phi(\xi/S),
\]
where \(\phi\ge0\) is smooth, \(\phi(\xi)=|\xi|^2\) for \(|\xi|\le1\),
and grows like \(|\xi|^q\) at infinity for a fixed \(0<q<\sigma\).

At its center, for an even stable-like kernel,
\[
 cS^{2-\sigma}\le L\Phi_S(0)\le CS^{2-\sigma}.
 \tag{SLV3.1}
\]
The exact scaling follows by \(h=S z\). The lower bound already comes
from \(|h|\le S\), where the increment is quadratic and nonnegative.
It is therefore not an artifact of the chosen far extension.

For the characteristic function
\(\Phi_S(x-\theta v-a)\), the corresponding centered source is
\[
                         \asymp|\theta|^\sigma S^{2-\sigma}
 \tag{SLV3.2}
\]
at its center. Suppose the characteristic reference time is in the
past and \(\theta\) is bounded above and below by positive constants.
Then a large receiving relative velocity \(R\) would place the
ballistic centers at separation comparable to \(R\), aligned with
that velocity. A proper purely spatial penalty could have favorable
transport there.

However the characteristic confinement's source at the weighted
maximum is now \(O(\alpha S^{2-\sigma})\).
The instantaneous stable-weight estimate IWD consequently supplies
remote-velocity mean deficits only at the scale
\[
                         k_R\alpha
                  \lesssim\alpha S^{2-\sigma}R^\sigma.
 \tag{SLV3.3}
\]
A quadratic spatial penalty controls winner displacement by
\(O(\sqrt{k_R})\) while the winner stays in its quadratic region.
To force the near-maximal winner to stay well inside that region, one
needs
\[
                  k_R\ll S^2,
 \quad\hbox{hence}\quad R^\sigma\ll S^\sigma,
 \quad\hbox{hence}\quad R\ll S.                       \tag{SLV3.4}
\]
But to make its uncertainty negligible compared with ballistic
separation \(R\), the proposed construction chose \(S\ll R\).
The requirements are opposite.

This is the exact scale loss in this proposal. Merely replacing a
sub-\(\sigma\) spatial confinement by a quadratic one on a large
finite region does not provide the desired positional accuracy at
remote receiving velocities.

## SLV4. Why a zero characteristic time does not repair this test

At \(\theta=0\), the characteristic spatial confinement is independent
of velocity and its jump generator is zero. This removes the
\(S^{2-\sigma}\) term at that instant.

But then the receiving ballistic centers do not move with the large
velocity, so the required spatial-gradient alignment is absent.
Moving to a later positive characteristic time would restore that
alignment, but the weighted pair deficit is only a supersolution.
A small value at the zero characteristic time gives an earlier-time
point estimate; it does not control later values. Using that missing
forward propagation would be an additional, unproved step.

A negative spatial potential can reverse the alignment in a backward
window, but an unbounded negative linear/quadratic potential destroys
the global weighted upper bound against a sub-\(\sigma\) velocity
confinement. A bounded replacement has a negative depth of order \(R\);
its weighted-maximum normalization can then incur an
\(O(\alpha R)\) debit, at the same scale as the intended favorable
transport. No useful cancellation of that debit has been shown.

## SLV5. Exact remaining action

A successful version of the \(R\) versus \(R^\sigma\) strategy needs
one of the following additional ingredients, none supplied by the
calculations above:

- a gradient-forcing spatial localization whose source and initial
  debit remain \(O(\alpha R^\sigma)\);
- an inflow comparison valid over the needed time interval;
- or a receiving construction that tracks the same physical positions
  more accurately than (SLV3.3)--(SLV3.4).

These are scope statements for this diagnostic, not a claim that the
full subcritical theorem is false or that all direct methods fail.

