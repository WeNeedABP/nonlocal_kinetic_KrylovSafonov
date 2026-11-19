# Independent audit of OAC32

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.
Candidate: `notes/native_own_amplitude_endpoint_comparison_calibration.md`,
frozen blob `59b177240a99ab66b44aa179abd97c577d1784e0`.
Verdict: **NO_GAP_FOUND in the stated actual-prior auxiliary scope.**

Read the candidate completely. Reconstructed its use of STC32
`b6bc8cd06a7b3428bcdbbf7f2278c0a88e8d29ce` and SBC32
`9452ce0c485fbc8b9e25409b83e4ab1e8c1cdd1c`, whose complete arguments
I wrote and whose independent audits are explicitly cited by OAC32.

## Full densities and one fixed prior at all amplitudes

For fixed m>0 and tau in [1,2], the extra large-jump factor is
tau s^m<=2. Thus the joint-density upper envelope
g(v)=(1+|v|)^(-2-sigma) exp(-|v|^a) and the velocity marginal
h(v)=(1+|v|)^(-1-sigma) exp(-|v|^a) retain the SAME exponential
coefficient in the SBC convolution algebra. The small-jump Fourier
coercivity uses two interior slope bands on which s^m is bounded below;
their constants can be chosen uniformly over the compact tau interval.
The uniform exponential-tilt estimates and the zero-large-jump term
therefore also remain part of the full law.

For the lower bound p_tau(0,R)>=c g(R), the interval s in
[1-delta/R,1] has width comparable to R^(-1), s^m has a uniform
positive lower bound, and the exponential is exp(-R^a+O(R^(a-1))).
The small-jump density has a common positive neighborhood at zero:
its symmetric characteristic function is strictly positive, integrable,
and continuous in tau, while its derivative bounds are uniform. Hence
the one-large-jump lower bound and the bound at the origin are uniform.
No ambient positive density for a single slope packet is assumed.

The choice epsilon_R=g(R), independent of tau, is essential. The rare
atom and the tail from the color-zero atom are comparable on one fixed
ball near (0,R), uniformly in tau. Its actual posterior is bounded away
from both endpoints. At the origin the posterior tends to zero.
Restricting the actual Brier dissipation to these balls and vertical
marks near R gives D_B0>=c R^(-1-sigma)exp(-R^a)=c R epsilon_R.
The risk is bounded above by the rare mass plus the overlap of the
far main atoms. Their marginal tail begins at C_*R/2; since C_*>2,
its exponential is strictly smaller than exp(-R^a). This proves the
uniform risk comparison claimed in OAC7.

## Exact amplitude derivative and the fixed-amplitude conclusion

The same priors are convolved by a genuine semigroup with Levy measure
tau N_m. The bounded first variations of P0 P1/(P0+P1) are u^2 and
(1-u)^2. Symmetrizing the exact concavity defect gives precisely

    dE/dtau = (1/2) int N_m(de) int (P+P') |u'-u|^2.

The factor agrees with OAC6. Relative second derivative bounds give
an L1 bound on the generator at small marks; translation gives the
outer-mark L1 bound. On the positive-amplitude compact interval this
justifies the L1 chain rule. The nonnegative paired defect can then
pass through full mark truncations by monotone convergence.

Consequently its integral over tau is E(2)-E(1)<=C epsilon_R.
For R_n=2^(2n), the exceptional-amplitude measures are at most
C R_n^(-1/2), a summable sequence. Borel--Cantelli really produces
almost every ONE fixed tau, not a different optimizing amplitude for
each prior. For each such fixed observer, the endpoint-to-own-amplitude
ratio diverges along the actual prior sequence. The candidate correctly
makes no assertion about exceptional amplitudes.

## Scaling, semiconvexity, and the diagnostic coefficient

The mixture identity for D2 log P includes a positive covariance term;
therefore STC's fixed lower log-Hessian bound transfers to every prior
in the sequence. Under h_n=(c R_n)^(-sigma), the physical prior atoms
are exactly (0,0),(0,1),(0,C_*). The normalized own-amplitude
dissipation has no density determinant, while the vertical endpoint
acquires 1/h_n. These are the factors needed for the asserted failure
of OAC1 with fixed physical parameters.

Independently recomputed the quadratic check. The weighted second
moment exponent is A-1=m+(2-sigma)/sigma. With
I0=1/A, I1=1/[A(A+1)], I2=2/[A(A+1)(A+2)], the minimum of
I0-2 I1 xi_x+I2 xi_x^2 is 1/[2(A+1)] at xi_x=(A+2)/2.
The endpoint-to-mN_m small-frequency ratio is 2(A+1)/m, as stated.
This check is not used to replace the actual-prior construction.

## Preserved limitation

The construction disproves generic domination of the entire endpoint
by own-amplitude Brier dissipation alone, even under the stated actual
prior and log-semiconvexity conditions. It does not impose the native
original PDE, ODP32's martingale/fidelity/square-work/capacity ledger,
or the original source reserves. It therefore neither disproves the
complete current gate nor resolves the unrestricted target.
