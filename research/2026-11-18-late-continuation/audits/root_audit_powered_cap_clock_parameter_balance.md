# Audit of the powered-cap receipt certificate

Date: 2026-11-18 UTC. Reviewer: `/root`.
Source: NCB31 v1, `notes/native_powered_cap_clock_parameter_balance.md`,
Git blob `0e4f422a84ba5a5e54f642f57f420f3d6bc16907`.
Verdict: **NO_GAP_FOUND at the stated certificate-obstruction scope.**

I read the full source and the exact QHC31 v3 antecedent,
`74f6a9b538c5a9d186131d20dc2ddbe329e92b85`, and reconstructed
the cap, horizon and parameter calculations. NSG's existence of a
finite ordinary clock is retained only in its declared high-order
super-Gaussian regime.

The parameters z=n log(1+eta), c=n theta and L=z/c give the actual
fold cap F>=alpha L. A jump crossing that cap has h^n<=exp(-z),
and the nonnegative fold's maximal bound gives the stated AVAILABLE
mass certificate exp(-z) min(1,C_H/L). This is not a reverse estimate
for the actual receiver or its probability.

Integrating ((T-t)/H)^(-gamma) in the terminal horizon gives exactly
H[(H/r_f)^(gamma-1)-1]/(gamma-1), with logarithmic and bounded
limits at and below gamma=1. An interior unit positive receipt
realizes the same dominant small-age factor when gamma>1. The
normalizing H^gamma has therefore not been dropped.

For the fixed, uniformly controlled central-noise classifier used in
the note, its guaranteed live separation exp(-4L-C) requires
L<=C(1+log(H/r_f)) in that certificate. This is a requirement of
that particular available separation/noise comparison, not a
necessary condition for every actual classifier or actual support.
The scope restrictions in Sections 3 and 6 keep that distinction.

With x=log(H/r_f), QHC gives gamma>=b_0 z-B_0. If z and x both
tend to infinity, the logarithm of the available receipt certificate
is bounded below by

    -z+(gamma-1)x-log(1+L)-log(gamma-1)-C.

For large x this expression increases with gamma above its growing
lower bound. Substituting that lower bound gives a positive leading
term of order zx, against negative terms of order z and logarithmic
order. The fine-geometry upper bound on L is needed here and is
explicit. Hence the CERTIFICATE diverges. The fixed-power gamma<1,
gamma=1 and gamma>1 statements follow from the same exact horizon
integral and are correctly distinguished.

The note does not infer an actual cap-loss lower bound from failure
of an upper certificate. It correctly leaves changed observer
amplitudes, better undershoot or cap-probability estimates, shared
receivers, and a comparison to a simultaneously shrinking true
coarse gap open. The result does not invalidate the PES/NLA/CRV
history gates or resolve the original target.
