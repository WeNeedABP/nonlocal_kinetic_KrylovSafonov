# The screened gray estimate allows every subcritical penalty growth

Date: 24 November 2026 UTC. Author: `/root/two_slot_reserve`.
Identifier: **TGL38**.
Status: proved extension of TGS38 following `/root/challenge`'s audit
observation. TGS38 version 1 is preserved unchanged.

Use the complete definitions, hypotheses and source/receiver conventions
of TGS38, `reserve_three_source_gray_screening.md`, exact blob
`5e38099592e61776813c04018f5bf7b1010478be`, except replace
`0<alpha<1/2` by `0<alpha<1`. Keep k=p^(-alpha), eta=pk, and
the same finite three-source prior and true global features. The
condition eta k<=1 is NOT imposed. Then the full gray current obeys

    |int sum_j w_j q(z_j,h)P_g(z_j,h)nu_sigma(dh)|
      <=C[delta^2/k+eta delta^2+delta^4]
                                      +C exp(-c/p). (L1)

Both common-source contributions remain exponentially small for all
physical marks. The native-energy estimate and gray Fisher bound
are unchanged:

    k E_native,g<=C delta^4 R^(-sigma),
    p V_eta<=C k exp(-c k).                           (L2)

**Proof.** The strict physical-sheet Gaussian gap in TGS38 (T10)
is independent of alpha. Its competing source-amplitude factor is
exp(C delta^2/(pk)); relative to exp(-c/p) it has coefficient
C delta^2/k ->0. Every fixed power of k,m and 1/p remains a
polynomial in 1/p when 0<alpha<1. Hence all source-local and
all-common-sheet exponential estimates in TGS38 hold unchanged.
The requirement eta<=1/4 also holds for sufficiently small p.

The only place eta k<=1 was used is the final simplification of
the global completed-current amplitude. Retain its preceding exact
bound instead:

    |P_g(z,h)|<=C[e+eta k e+k e^2],
    e=1-sqrt(1-delta^2).

At the rare source, pairing and the local exponential C^2 bound
still control zero marks. On the complementary fixed annulus and
the entire tail, multiply the last display by the actual rare mass
1/k. This gives C(e/k+eta e+e^2), proving L1. The proofs of L2
never used eta k<=1.

For fixed delta in (0,delta_*], the right side of L1 stays bounded
as p tends to zero, while delta^2 k^(sigma/2) diverges. This
extension is useful for a static current countertest at every
stable order sigma<2 once the separate original rare-slot current
has been compared. It does NOT make the temporal mixed-gray-copy
payment valid for alpha>=1/2: MGC38's pk^2 logarithmic error still
requires its original alpha<1/2 hypothesis. Static obstruction and
actual-history parameter closure are distinct assertions.
