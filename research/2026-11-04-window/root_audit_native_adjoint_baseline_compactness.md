# Independent reconstruction of native baseline-core adjoint compactness

Date: 2026-11-04. Reviewer: `/root`.
Subject: `core_native_adjoint_baseline_compactness.md`, frozen Git blob
`fcd0125b644a38dfbdd71e256ca5b569d6812ae9`.
Verdict: NO GAP FOUND in the corrected auxiliary scope. No unrestricted
Holder theorem or alpha-small core payment is certified.

I read NBC1--10 and reconstructed each of the following arguments.

The deterministic additive stable kernel has integrable derivatives of
every order: disjoint smooth annular Poisson channels at scales 2^(-j)
give two selected marks in separated time windows. Conditioning on counts,
times and the unselected values leaves these two values independent with
smooth annular densities. Their endpoint map has an inverse bounded
uniformly in the times. Derivative cost 2^(mj) is summable against the
superexponentially decaying probability of the first successful channel.
Stable scaling then gives the stated L1 velocity derivative bound.

The frequency block is applied to the OUTPUT convolution kernel in
`S_t mu=G_t*(Phi_t)#mu`. It is not commuted through streaming. Integration
of `min(1,(2^j t^(1/sigma))^(-m))` over age gives exactly 2^(-sigma j)
for m>sigma. This also applies to finite-measure sources.

Stopped Ito against the additive backward semigroup gives the alive-law
mild identity with a negative source at the true post-exit state. Its
total variation is at most the initial mass. Applying the preceding
kernel bound to the initial measure, bounded-rate coarse source, and
exit measure proves NBC1. The time diagonal of an atomic exit measure
has zero dt measure, so it does not create a missing zero-age term.

The velocity Holder bound on each frequency band and the truncated
multiplier yield the two summable geometric ranges. Their respective
denominators are alpha and 2-sigma-alpha. This verifies NBC2--4 and
also exhibits the nonuniform alpha loss. The finite classical identity
requires enough core integrability on the occupied source domain.
The author corrected the original overly broad compact-velocity sentence:
compact velocity alone would not bound derivatives in an unbounded x
domain. The compact native application has the required integrability.

The native velocity cutoff is one at every alive core receiver. Its
Holder seminorm stays bounded, because its amplitude cost is
L_n^(-alpha) times an O(L_n^alpha) envelope. Coarse receiving-tail and
true exit replacements cost the displayed L_n^(alpha-sigma) and
L_n^(alpha-beta), respectively. At fixed alpha, finite block tests
converge against weak occupations; tightness and the uniform block
tails justify passage through the whole series.

The original rough row is deliberately not integrated by parts as if it
were regular. The two native exact identities pass its limiting signed
pairing only through endpoint, transport and finite coarse terms. The
row-weighted norm NBC19 is a sufficient additional premise, not a
consequence of density regularity. The cosine multiplier diagnostic
fails the native small-source premise, as the source explicitly states.

Consequently NBC supplies a well-defined fixed-alpha baseline-core limit
on the new-law occupation. It does not prove that the surviving signed
response tends to zero as alpha decreases to zero.
