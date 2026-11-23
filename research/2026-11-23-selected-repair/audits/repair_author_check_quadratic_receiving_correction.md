# Author verification of the QRR37 coefficient correction

Date: 23 November 2026 UTC. Author/reviewer: `/root/established_results`.
Status: **AUTHOR_CHECK_CONFIRMED**. This is not an independent audit,
because the reviewer authored the original QRR37 note. The root's full
review is the independent check that identified the correction.

The full exact version 2 was retrieved and read from GitHub:
`notes/repair_quadratic_receiving_regularization_and_native_energy.md`,
blob `e978ef57c3ccae83717a14998134b4a37c7ddf36`. The original version
`c923c698fbefd64fefff4700846ca58af9be53ed` was rescued exactly and is
preserved at `versions/repair_quadratic_receiving_regularization_c923c698.md`.

The root correctly found that R1 must read

    g=c g_0+D^2/k, c=(k+1)/k, D=kr-s,

rather than `g=c g_0+(c/k)D^2`. Direct expansion verifies it:

    c[s^2+k(v-s)^2]-v^2
      =[(k+1)s-kv]^2/k=D^2/k.

The exact receiving identity, square allocation R3, relaxation R4,
minimizer bound R7 and quadratic lower bound R9 are unchanged. In
particular, for K_0=(1-eta_0)k,

    c R_(K_0)>=-c g_0-c D^2/(1+K_0).

The ratio of the last coefficient to the true D^2 coefficient in g is

    c k/(1+K_0)=(k+1)/(1+(1-eta_0)k)
                                      <=1/(1-eta_0).

Consequently the stated general relative constant is still correct.
For eta_0=1/2 it is at most 2, and the native energy coefficient is
`c k=k+1`. Thus version 2's R10 remains exactly

    P_Q>=-2g-(k+1)|Delta v|^2.

The correction does not add a small-mark factor. The finite-mass mark
bound, the native square-energy payment, the separate BRH allocation
and the explicit remaining small-mark obligation retain their prior
scope. Neither version establishes a complete rough-row current or a
new regularity sector.
