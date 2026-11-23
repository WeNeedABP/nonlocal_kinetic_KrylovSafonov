# Independent audit: finite-mean full stable excursions have critical receiving tails

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.

**CANDIDATE_VERSION:** `notes/contact_full_stable_excursions_force_critical_receiver_tails.md`, exact Git blob `b756d2890b876011ef75842faa8b3a5f87ac85bf`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate-agent mathematical reconstruction. The author first communicated the Fourier idea; the reviewer reconstructed that short argument before reading the frozen source, then read every statement and proof of the frozen version. No formal verification or external theorem application is claimed.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Checked R1--R10, their complete receiving-tail and stopping conventions, the logarithmic truncated-moment estimate, and the stated implications for finite-variance contact kernels. This does not construct the full infinite-activity stable-obstacle law, prove its physical communication, or resolve the original kinetic Hölder target.

**VERDICT: NO_GAP_FOUND** in the stated auxiliary scope.

## Most fragile step reconstructed

For the bounded test exp(i xi.(v-v0)), increment evenness removes the odd part of the generator and gives exactly

    L_s exp(i xi.(v-v0))=-a_s(xi) exp(i xi.(v-v0)).

The full stable lower and upper row bounds give

    lambda c_(d,sigma)|xi|^sigma<=a_s(xi)
                              <=Lambda c_(d,sigma)|xi|^sigma.

Stopped Dynkin is legitimate under the declared martingale identity because the test is bounded, its generator is bounded by C|xi|^sigma, and E tau is finite. The actual exit jump remains in V_tau. Taking real parts gives R5, with the minus sign on the generator producing the positive 1-cos terminal quantity.

The rough symbol need not converge as xi approaches zero. The exact useful inequality is instead

    D(xi)/|xi|^sigma >=lambda c E tau
            -Lambda c E integral_0^tau (1-cos(xi.(V_s-v0))) ds.

The last integral tends to zero by dominated convergence on the finite occupation measure. This proves the positive liminf. The upper bound follows directly from cos<=1 and the upper symbol bound. The distinction between a liminf and an asserted limiting symbol is essential and is handled correctly.

For every finite scalar Z, (1-cos(rZ))/r^sigma tends to zero because sigma<2. It is bounded by C|Z|^sigma. Hence a finite projected sigma moment contradicts the liminf. This also explains why the corresponding claim would fail at the Brownian endpoint sigma=2.

## Logarithmic divergence and subcritical moments

For small r, the positive liminf bounds D(re) below by a fixed multiple of E tau r^sigma. Integrating with r^(-1-sigma) from 1/R to r0 gives a logarithm. The same integral of the pointwise cosine deficit is bounded both by C|Z|^sigma, using the full frequency integral, and by C R^sigma, using 1-cos<=2. Their minimum gives R3 after Tonelli. No structural upper bound on the onset radius is inferred.

For R8--R9 I used the standard jump realization explicitly required in that section. Split at |w|=R/2. The expected number of large marks up to and including the stopped exit is at most C Lambda E tau R^(-sigma). The stopped compensated small-mark martingale has expected quadratic variation at most C Lambda E tau R^(2-sigma). On the event of no large mark, the velocity displacement equals this small-mark martingale, since source evenness eliminates every finite truncation drift. Doob's L2 estimate and a union bound give R9. The predictable stopped indicator includes a mark at tau; no exit overshoot has been discarded.

Integrating min(1,C E tau R^(-sigma)) against p R^(p-1) gives C(E tau)^(p/sigma) exactly for 0<p<sigma. For sigma>1, select p in (1,sigma). The resulting Lp bound on the stopped maximal velocity makes the stopped velocity martingale uniformly integrable, so its mean is v0. Its sigma moment, and hence its second moment, remain infinite. For sigma<=1, a finite absolute first projected moment would imply a finite sigma moment, contradicting R2.

## Scope and source checks

The row can be predictable and depend on the full history; neither the Fourier estimate nor the mark-splitting argument needs source-receiver symmetry, smooth row dependence, or a Markov uniqueness theorem. The no-additional-velocity-drift premise is essential. The full stable tails are also essential: a finite outer cutoff changes the low-frequency symbol to quadratic order, as the source explicitly states.

The consequence for compact contact kernels is exact: any nonidentity receiving kernel with finite conditional second moment cannot equal the terminal kernel of a full uniformly stable finite-mean excursion from that source. This does not rule out truncated approximations whose receivers lose sigma-moment uniform integrability as the outer cutoff grows. It also does not bound the cost of approximating such a kernel after changing or removing its rare far receivers.

**ISSUES / REQUIRED REPAIRS:** None found.
