# Independent audit of HAC37: aligned receiving curvature and score clocks

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/root_hinge_aligned_receiver_ambiguity_clock.md`,
exact Git blob `a519455de178afb51eb9ef19d1f56b64e1583ed1`.
Verdict: **NO_GAP_FOUND in the stated receiving, source absorption,
and annealed score-clock bounds**. The complete current and closing
estimate remain unproved.

I read the full candidate and checked it against the exact HPE37
pair/source identity, NCF35 receiving barrier, and CFC35 capped
covariance moments. The Student receiving calculation is also
independently derived in NSC37/NSW37. This audit does not infer a
complete physical or observer-copy comparison from the clock bound.

## Regression-aligned receiving centers

For scalar covariance blocks A, B, C, the conditional velocity
variance is C-B^2/A and lambda=-B/A. The Gaussian score in A1 is
therefore standard normal in its d velocity coordinates. In the
actual future kinetic covariance B is nonpositive, so lambda>=0;
the general inequality needed is |lambda|sqrt(A)<=sqrt(C).

The centers u_i=y_v+lambda(y_x-x_i) have difference -lambda Delta x.
Using the same translated Student variable at both receiving
points removes the sender velocity difference from their kinetic
distance. The displayed d_lambda is consequently the actual NCF
distance of the two receivers, independently of the Student draw.

On |s_i|<=R, each sender is within R/kappa of its own receiving
center. The Student density with that width is bounded by
C(R/kappa)^sigma |u-v_i|^(-d-sigma). The even full curvature controls
the paired absolute height increments, and positivity gives the
factor two in front of the source height. This proves A4 without
an unproved mixed J/noise moment. Receiver displacements are paired
in velocity exactly as required by J_i.

## Exact source absorption and its range

On the HPE pair, h_0+h_1<2L and f_i<=h_i. Thus A4 gives
B_H(d_lambda)<=4L+C kappa^(-sigma)R^sigma(J_0+J_1).
The range 4L<B_0<=H is essential. The upper restriction ensures
that the clipped native barrier can reach B_0; it must not be
discarded when H is fixed and the age is sent to zero.

Multiplication by the central score weight contributes at most
C R^chi. The full pair has source marginals k P_i mu, while its
restriction to the central event has smaller marginals. HPE's
nonnegative full source therefore pays the restricted integral
with coefficient C L R^(sigma+chi)/(delta_src(B_0-4L)). No covariance
factor is pulled out of a source integral, and no independence of
the posterior slots is used.

## Covariance and noise exceptional events

The Gaussian identities imply |lambda Delta x|<=sqrt(C)(|N_0|+|N_1|)
and |Delta x|<=sqrt(A)(|N_0|+|N_1|). For ages at most one, the CFC
scalings bound d_lambda by C tau^(1/sigma)
(1+Q_N+|N_0|^2+|N_1|^2), as stated in A8.

With B_0=beta log(1/tau), beta<b_*/sigma, failure of the barrier
forces this last parenthesis above c tau^(-nu_0), where
nu_0=1/sigma-beta/b_*>0. The clipping is harmless precisely in the
already imposed range B_0<=H. Each pair marginal is bounded by
2mu K, so both squared whitened noises have uniform exponential
moments conditional on the observer. CFC gives exponential tails
for Q_N and all positive moments of g_N=tau^(2/sigma)kappa^2.

Splitting into large Q_N and large noise events, then applying
Cauchy--Schwarz where g_N is present, yields the barrier error
C tau^(-1)exp(-c tau^(-nu_0)). Gaussian score tails similarly give
C tau^(-1)exp(-cR^2), including every fixed score power chi. These
arguments require moment bounds, not independence between g_N,
Q_N, and the posterior packet. No inverse exponential covariance
moment is introduced.

## Parameter choice and what it does not prove

Choosing R^(sigma+chi) proportional to
epsilon delta_src(B_0-4L)/(C_0 L) makes the source coefficient at
most epsilon. The asserted fine-band estimate is subject to R>=1;
on this band B_0-4L and log(1/tau) are comparable with constants
depending on the fixed parameters. Hence the first residual has
exponent 2/(sigma+chi) on log(1/tau). The distinction between chi=0,
giving 2/sigma>1, and chi=sigma, giving 1/sigma, is correct and
material. A whole current with score growth cannot silently use
the stronger chi=0 tail.

The estimate is uniform in the later classical stage and H only
within the explicitly stated clipped-barrier age range. At the
logarithmic-in-H ages of FOC37, B_0 is of order log log H and this
range is compatible with large H. The candidate correctly does
not claim that its error is small enough for every Osgood exponent,
or that the physical excess, joint receiving reserve, and literal
removed copy are already dominated by this particular clock.

No correction to the frozen candidate is requested.
