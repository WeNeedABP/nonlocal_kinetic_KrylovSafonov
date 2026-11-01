# Independent audit of the all-order frequency-reset estimate

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `direct_packet_spatial_reset_gain.md`, blob
`5e99708e729dcac0a5957bb1fa62d98b72c9023b`.
Outcome: **PASS.** This is a full-series result for the stated bounded
or moment-controlled write classes, not an unrestricted packet bound.

The positive Duhamel representation has exactly baseline rate lambda,
accepted rate J, and killing rate lambda-J. Its next accepted-event
probability is at most q after every history, including arbitrary
large frequency writes and arbitrary time dependence. Hence the
geometric accepted-count tail is valid without independence, and it
also proves nonexplosion of the killed process.

On a history avoiding small spatial frequency, every affine velocity
flight pays c M^sigma h^(1+sigma). The scalar minimum at a midpoint
zero is correct for every sigma>0, including sigma<1, because its
integrated power has exponent 1+sigma>1. Convexity across the flight
lengths gives the displayed (r+1)^(-sigma) factor. Killing removal
is legitimate after the explicit finite-count and frequency
localization. No unproved nonexplosive accepted-only process is used.
Its likelihood has the negative exponential of the retained killing
integral, which yields the asserted upper bound. The choice
n=ceil(X) gives both terms at most the displayed stretched exponential;
the prefactor three also pays X<1.

The bounded-write reset count is a deterministic displacement bound.
For moment control, the source correctly bounds an unconditional next
accepted-write moment, with zero reward upon killing or horizon exit.
It does not divide by a small acceptance probability. The i-th moment
then has the factor q^(i-1); subadditivity below exponent one and
Minkowski above it give the stated constants. These estimates retain
all signed excursions and return loops for one common coefficient.

For covariant frequency Zeta=Eta+s Xi, backward transport and each
write are handled with the correct signs. Its flight coercivity is
uniform in the possibly unbounded Xi: either the projected slope is
small and the intercept stays away from zero, or ordinary affine
coercivity pays the slope. The reset and moment arguments therefore
apply verbatim to the covariant writes m+s n. This is a separate
frequency mechanism from the mark-independent weighted energy.

The pointwise spatial Fourier decay implies precisely the stated
smoothness or H^b bounds by Fourier inversion. It does not imply a
joint phase density and does not remove the unrestricted reset event.
In particular the actual sharp writing examples retain order-q reset
probability when no write-size or covariant constraint is imposed.

## Added phase-box gate

The appended SRG7 was checked at source blob
`ef4b3c0ca75a82d7b9e6fe7db56caae5865b1853`: **PASS**. Outside the
anisotropic phase box, a flight either has large fixed spatial
frequency and pays its affine hazard, or has small spatial frequency
and must keep its velocity frequency above M. With x_i=M^sigma h_i,
these give min(x_i,x_i^(1+sigma)). The surrogate
g(x)=x^(1+sigma)/(1+x)^sigma lies below that minimum and has the
positive second derivative displayed in the source. Jensen and
n=ceil(M^sigma H) therefore produce a hazard linear in M^sigma H.
The same localized killing argument and count tail prove SRG16.
Allowing entry during a free flight is essential and is retained.
