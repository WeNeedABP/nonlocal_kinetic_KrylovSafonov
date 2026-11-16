# Independent audit of the finite-activity actual receiving and cross traces

Date: 2026-11-16 UTC. Reviewer: /root.

CANDIDATE_VERSION: FNT26 v3,
notes/native_finite_activity_harmonic_receiving_trace_and_actual_cross_leg.md,
Git blob 88af61c0382ad9242510aeb9abf12bf6705d40d1.
The complete v1 at 0c1c46dc1dd1b63c21fe780f75d33a5ee41aed2e was
reconstructed, followed by the exact v2 and v3 changes. Their prior
bytes are preserved in versions/.

REVIEW_MODE: independent worker's written reconstruction with shared
research context. The reviewer requested pointwise actual-kernel
identification for bounded tests and the raw Levy normalization
correction. These were supplied before the frozen version above.
No numerical test, formal proof assistant, or external expert review
is used for the verdict.

VERDICT: NO_GAP_FOUND for FNT1--22 under the uniform finite absolute
residual-activity premise, the same actual natural law and reward,
and the fixed source/reward gap. The unrestricted target remains open.

## 1. Pointwise actual bounded perturbations

The signed finite residual defines a kernel operator on bounded
Borel functions of norm at most 2K. Time-ordered Dyson terms have
the factorial bound stated in Section 1a. Absolute convergence
therefore gives both pointwise Volterra orders and uniqueness of
the bounded kernel solution on a fixed finite interval.

The positivity argument is separate and valid. Since b_-<=a0,
base marks can be removed with the displayed predictable thinning
probability. The total removed rate is at most K, even without a
common integrable mark envelope. Positive residual marks can be
sampled at a rate-K proposal clock with a Borel normalized mark
kernel. Between the finitely many modifications the additive path
is retained. At a deletion, restart at its pre-jump state with
independent future base increments; at an addition, restart from
the new state. Both modification counts have bounded compensators,
so localization rules out finite-time accumulation. Original evenness
makes the finite removed/added compensation drift zero. The resulting
conservative process has precisely the original generator.

For any existing actual law, Dynkin applied to the additive backward
test S_(t-r)f gives the second Volterra identity. On a positive
terminal-time cutoff that test is smooth; localization uses its
combined additive equation and the bounded residual, rather than
separately integrating an unbounded kinetic drift. Sending the
terminal cutoff to zero for smooth compact f is justified by local
semigroup convergence, cadlag paths with no deterministic jumps,
and bounded convergence. Equality of the resulting finite kernels
extends to bounded Borel f. The bounded perturbation uniqueness then
identifies every initial state's actual kernel with the Dyson kernel.
One-time uniqueness at each restart also identifies the path law.

The bounded-potential Feynman--Kac kernel satisfies Rg=g by the
bounded ground martingale identity. Hence Q^g=g^(-1)R(g .) is positive
and conservative at every initial point. Its canonical generator is
the full natural row and drift. For inverse identification, the test
W=g^(-(1+epsilon)) has transformed relative generator bounded above
because g^(-epsilon) has polynomial growth below sigma. The complete
large tail is therefore integrable. Stopped Lyapunov estimates give
a uniform (1+epsilon) moment for the inverse ground density, proving
uniform integrability of its stopped local martingales. The inverse
change sends any actual conservative natural law to the unique
original law. This closes the otherwise material all-initial-state
identification needed for an atomic parent spatial distribution.

## 2. Gaussian scores include the kinetic shear

Conditional on the sigma/2-stable subordinator, the additive phase
increment has covariance 2 int ((h-r)I,I)((h-r)I,I)^T dS_r.
Differentiating INITIAL velocity translates that Gaussian in the
(h e_j,e_j) direction. The two separated time intervals yield two
linear forms with uniformly bounded inverse after the h spatial
rescaling. Their smaller subordinator mass bounds the covariance
below. All inverse moments are finite by the explicit Laplace/Mellin
integral, with the stated h powers. Version 3 correctly uses
kappa0=c_(d,sigma)a0 for the raw Levy normalization.

Gaussian integration by parts gives the order-m Hermite score and
its squared expectation m!(a^T C^(-1)a)^m. Jensen is then applied
to the entire Gaussian/subordinator probability measure. Crucially,
integrating in the initial v gives

    int g(v+L_h)^2 dv=||g||_2^2

for each noise realization, although the score and L_h are correlated.
Thus no conditional independence or weighted pointwise derivative
bound is being assumed. Pure coordinate second derivatives and
ordinary L2 interpolation yield every beta in [0,2]. The estimate
holds for arbitrary bounded spatial dependence under the g envelope.

## 3. Actual harmonic norm and receiving energy

For fixed i, g|U-i| is affine in the same harmonic U and satisfies
the exact conjugated backward equation. Its finite residual forcing
has a g envelope: bounded small shifts use the rate K, and complete
large shifts use the Student/stable convolution estimate. The bounded
potential costs only the same envelope. Backward Duhamel therefore
estimates the actual field; it does not replace its law or reward.

The integral h^(-beta/sigma) is finite for beta<sigma. Choosing
ell=min(Delta,(1+K)^(-1),1) gives the displayed H_v^beta norm with
factor ell^(-beta/sigma)/(1-beta/sigma). Interpolating with the
literal receiving error, ||g|U-i|||_2^2<=Z epsilon_i, at order
sigma/2 gives the source power p=1-sigma/(2beta) and total age cost
ell^(-1), exactly as in FNT16.

Expanding the two energies on a symmetric finite annulus verifies

    E_(gg')(e)=E(ge)+2 int (L0g/g)(ge)^2.

The potential sign is PLUS. Its truncated ratios are uniformly
bounded; the interpolated unweighted energy is finite. Monotone
convergence on the positive left side and dominated convergence on
the potential prove the full identity. Only the constant form is
symmetrized. The actual row has already been bounded above, so no
sender/receiver symmetry of q is assumed. Integration over the SAME
finite source and its immutable bit yields FNT5 by Jensen.

For the optimized bound, with L=2+log(M/delta), the exponent satisfies
p=1/2-1/[2(L-1)]. The extra factor in epsilon^p/sqrt(epsilon) is at
most exp(1/2), and L^(L/(L-1))<=C L. This gives sqrt(M delta)log(e^2M/delta).
At L=2 the direct half-energy estimate supplies the endpoint bound;
zero error follows from any fixed positive p. These endpoint cases
are not being inferred from a singular interpolation formula.

## 4. Full actual propagation and the recent-rate factor

Section 1a supplies pointwise Duhamel for gQ^g_(s,t)f_t even with a
bounded Borel terminal test. Conservativity gives its g envelope.
Using beta=sigma/2 gives a velocity energy norm bounded by
C||f||[(t-s)^(-1/2)+(1+K)(t-s)^(1/2)]. Its time singularity is
integrable. Minkowski and the full ground identity therefore give
FNT20 at every source position, including atoms.

At finite mark annuli, the propagated cross is an actual finite signed
measure. Its pairing with a smooth compact full-phase test is the
cross source applied to the ACTUAL backward potential. One
Cauchy--Schwarz on the full source/receiver/mark measure bounds it by
C sqrt(M E_src)||f||_infinity. The same estimate for an annular
difference uses only its omitted receiving energy. Those energies
tend to zero, so the measures converge strongly in total variation.
Only after this step is the estimate extended to arbitrary bounded
phase tests. This verifies the actual, rather than reference, leg.

Exponential killing integrates h^(-1/2) and h^(1/2) to constants
times k^(-1/2) and k^(-3/2), respectively. The zero-order g norm has
a k^(-1) potential bound and is absorbed for k>=1. Multiplication
by the recent rate k gives precisely the sqrt(k) cost in FNT22.
The constants retain their allowed dependence on K and the reward
gap; neither can be discarded in a native limit.

## 5. Scope after review

The finite residual may be signed, depend measurably on phase and
time, and have no fixed integrable mark envelope. Uniform total
absolute residual activity relative to one constant row is still an
extra hypothesis. General principal-order rows can have K=infinity;
the same estimate with a divergent cutoff K proves no transfer to
the uncut row. The trace and actual cross estimates do not by themselves
bound the full HBT immutable source-minus-square.

The repository also has earlier overlap results under bounded quadratic
row action. FNT's activity premise can place it in that proper class;
this audit does not claim a new complete communication regime. Its
reviewed contribution is the same-law instantaneous receiving trace
and the full actual backward cross bound, with every tail retained.
