# Independent audit of the positive-envelope kinetic gain

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

CANDIDATE_VERSION: complete `positive_envelope_kinetic_gain_20261025c.md`
(PEG), Git blob `46b8be9ea1b25188a2e3fdca1a79bae410abfa72`, SHA-256
`b2e3da2abc4cc36a88c0d5c51612ef9ff94e90917f15524ea89e966dcc49ad9f`.
The local source was read completely and its Git hash verified.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate LLM reviewer from the author,
assigned the complete abstract lemma after independently auditing the CIW
averaging and energy construction. CIW3's exact resolvent calculation was
reused from that explicit reconstruction, not from a numerical test or
uninspected theorem. No additional agent or formal certificate was used,
and no source or checkpoint file was edited.

SCOPE_CHECKED_AND_NOT_CHECKED: PEG1--PEG4, including the local-velocity
Lp range, all epsilon exponents, the homogeneous norm dependence, and
the endpoint/low-level layer-cake conditions. The equation Tg=H and its
endpoint traces remain assumptions. No moving-weight energy solution,
comparison theorem, or reduction of the original target to these inputs
is inferred.

VERDICT: **NO_GAP_FOUND** in the stated abstract lemma.

ISSUES: none material identified. The strict range 2<p<q_star must be
retained: the two endpoint integrals used in this proof do not give
strong Lp at p=2 through the low-tail calculation or at p=q_star through
the high-tail calculation. Ordinary L2 itself is already an assumption
or follows from domination; no endpoint improvement is claimed.

## 1. Averaging input and the mollified envelope

CIW3 gives beta=s/[2(1+s)] for a compact velocity moment. Its endpoint
resolvent contribution has size A^(-1) after squaring and integrating
in temporal frequency, where A=|xi|^(s/(1+s)). Thus multiplication by
|xi|^(2beta) pays exactly that endpoint cost. This input requires only
g in L2, Tg in L2 H_v^(-s), and L2 traces, all supplied by PEG1 because
||g||_(L2(I))<=|I|^(1/2)||g||_(L-infinity_t L2).

For a velocity mollifier centered at v, its support radius is at most
one and its C1 norm is at most C epsilon^(-d-1). The averaging constant
is independent of that center. Integrating the squared estimate over
B_(R+2) gives PEG2.1 with m=d+1 and the norm N as defined. Constants
may depend on the finite interval length, as explicitly allowed.

Velocity convolution separately gives

    ||S_epsilon g||_(H_v^beta)<=C epsilon^(-beta)||g||_2,

by Fourier multipliers or L2/H1 interpolation. A fixed smooth cutoff
chi supported in B_(R+1) preserves this bound. Its multiplication
commutes with x differences, so the local-center estimate controls the
global H_x^beta norm of chi S_epsilon g. The Fourier inequality

    (1+|xi|^2+|eta|^2)^beta
      <=C[(1+|xi|^2)^beta+(1+|eta|^2)^beta]

combines the separate estimates into L2_t H_(x,v)^beta with bound
C epsilon^(-m)N. Since beta<1/4<=d, ordinary Sobolev embedding in
2d variables applies without a critical-endpoint issue.

Interpolating that spatial norm with L-infinity_t L2 gives
p0=2+2beta/d. More explicitly, the p0-th power is bounded by the
time-supremum L2 norm to power p0-2 times the squared L2_t Sobolev
norm. Therefore the sharper bound is

    ||chi S_epsilon g||_(Lp0)<=C epsilon^(-2m/p0)N.

Because epsilon<=1 and p0>2, weakening this to
C epsilon^(-m)N is valid. The optimization in PEG deliberately uses
that weaker power, so its claimed exponent is conservative rather
than overstated.

## 2. Positive domination and exact threshold optimization

The standard fractional translation estimate yields

    ||f-S_epsilon f||_2<=C epsilon^s||f||_(L2 H_v^s).

It is global in velocity; no boundary extension is needed. Since the
mollifier is nonnegative, f<=g implies S_epsilon f<=S_epsilon g.
For v in B_R, chi=1, and the inclusion

    {f>2L} subset {|f-S_epsilon f|>L} union {S_epsilon g>L}

is immediate. Chebyshev gives precisely

    |{f>2L}|<=C L^(-2)epsilon^(2s)N^2
                  +C L^(-p0)epsilon^(-m p0)N^p0.

All sets and norms in this display are on I times R_x^d times B_R
unless the larger global approximation-error norm is used as an upper
bound. Put L=Ny, y>=1. For

    theta=(p0-2)/(m p0+2s), epsilon=y^(-theta),

the first power of y is -2-2s theta and the second is -p0+m p0 theta.
They are equal, with common negative exponent

    q_star=2+2s(p0-2)/(m p0+2s)>2.

This proves the stated high-level distribution bound. Both original
terms lose all dependence on N after L=Ny, so this normalization has
introduced no additive constant independent of f,g.

## 3. Low thresholds and homogeneous layer cake

Domination also gives
||f||_2^2<=|I| ||g||_(L-infinity_t L2)^2<=|I|N^2. Thus for low
thresholds one has the ordinary bound C N^2 L^(-2), even though the
underlying x-domain has infinite measure. For 2<p<q_star, layer cake
splits at 2N and gives

    integral f^p
      <=C_p N^2 integral_0^(2N) L^(p-3)dL
          +C_p N^q_star integral_(2N)^infinity L^(p-1-q_star)dL
      <=C_p N^p.

The first integral converges because p>2; the second because p<q_star.
The harmless factors 2 from the level inclusion are absorbed into C_p.
If N=0, domination makes f=g=0 almost everywhere and the conclusion is
immediate. Taking the p-th root proves PEG1.1 with exactly homogeneous
linear dependence on N.

## 4. Scope of the measurable-weight example

For g=q(t,x,v)f with 1<=q<=kappa, the pointwise envelope condition is
automatic, and positivity of convolution is all that the proof uses
about this representation. No derivative or velocity Sobolev multiplier
property of q is invoked, and its possible dependence on t,x does not
affect any argument once Tg=H and all norms/traces are assumed.

Those inputs are substantial: boundedness of a moving q does not imply
T(qf) has an L2 H^(-s) source, nor does it supply a weighted energy or
comparison principle. PEG4 correctly leaves those interfaces open.
For the fixed common q(v) setting they can be supplied by the separately
audited CIW construction. The abstract gain is therefore valid and useful,
but it is not on its own a regularity theorem for general target kernels.
