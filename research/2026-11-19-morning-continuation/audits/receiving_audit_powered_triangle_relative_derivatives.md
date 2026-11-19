# Independent audit of HTK32 version 1

Date: 2026-11-19 UTC. Auditor: /root/receiving.
Source: ../notes/alternative_powered_triangle_relative_derivatives.md
Frozen source blob: af04de376208212bdb2e8ad005a0bcff48378d9f.
Verdict: **NO_GAP_FOUND in the stated independent-observer scope**.
This is a written mathematical audit, not formal verification.

## 1. Normalization and full-tail packet domination

The HAT32 change of variables gives the fixed normalized Levy measure
int_-1^0 (1+s)^m(D_s)_*nu ds. The physical scaling is exactly
(x,v)=(h rho X,rho V), with rho=(b h^(1+epsilon))^(1/sigma).
Every derivative factor in HTK2--4 follows from this map; the normalized
shape is independent of epsilon.

I reconstructed the dyadic domination HTK8. Below the matching level,
the polynomial amplitudes form a geometric sum bounded by the stable
power. Above that level, the exponential packet density makes the
remaining sum bounded by the same power. For |w|>1 the entire sum is
exponentially decreasing and hence still dominated by the stable power.
Choosing delta relative to the strictly positive weight on the two
slope intervals leaves a positive full Levy remainder.

The packet second moments sum because sigma<2. Conditional on the
count array, their mean is zero by symmetry, and their summed conditional
variances are finite almost surely. Thus the infinite packet component
is a genuine convergent centered sum, not a finite-activity surrogate.
The independent remainder retains all original stable tails.

## 2. Conditional smoothing and the fragile promotion step

At the first level with both bins nonempty, the two distinguished marks
map to full phase by
(w1,w2)->(s1 w1+s2 w2,w1+w2).
The determinant is a nonzero power of s1-s2, uniformly separated from
zero on the chosen intervals. The two-mark density is positive everywhere;
its derivatives of order ell are bounded by C_ell 2^(j ell) times itself.
Convolution by all remaining marks, and averaging the slopes, preserves
this bound.

I checked the promotion step with the counts of all other bins fixed.
Inserting a mark into each empty bin at level j-1 changes J=j to J=j-1.
The exact Poisson probability ratio is the product of the inserted bins'
means, at least c2^(j sigma) for large j. The promoted count pair has at
most three preimages. The new conditional density is the old density
convolved with one or two additional packet marks.

Each added displacement has size at most C2^(-j) with a fixed positive
probability. The old conditional density's log-derivative bound therefore
gives a fixed pointwise lower comparison after that convolution. This
proves HTK11 after integration over the other counts. It does not rely on
an individual infinite array having positive probability.

Iteration gives super-geometric decay of F_j relative to an earlier
level, sufficient for every fixed derivative weight 2^(j ell).
The separate bound by P(J=j) times C_ell2^(j(2d+ell)) gives ordinary
uniform convergence of the derivatives. The positive J=0 contribution
proves strict positivity everywhere.

## 3. Relative derivatives and actual stable-mark action

The normalized proof establishes all fixed-order relative derivatives
globally. Scaling yields HTK2, including both b and h powers.
Integrating the score along a segment gives the exponential translation
ratio in HTK13. This is a relative-density bound and makes no assertion
of exponential tails.

For a fixed slope s, the derivative direction is s grad_x+grad_v.
Its normalized size is rho^(-1)(1+|s|/h), as displayed.
The small-mark centered second difference has L1 norm at most the square
of that quantity times |w|^2. The exterior range is bounded using the
probability mass of the three translates. Radial stable integration
therefore gives exactly HTK15, with factor
[b h^(1+epsilon)]^(-1)(1+|s|/h)^sigma.

This is finite at every positive age and applies to marked convolution
against finite source measures. It is not a uniform fine-age bound or
an assertion about the unsmoothed physical occupation density.

## 4. Half-amplitude score estimate

Linearity in b gives the genuine half-amplitude convolution split.
The half copy has velocity scale 2^(-1/sigma)rho, so the stated factors
2^(order/sigma) are correct.

I checked the application of RPI32 at the stated frozen blob
a78d0ff5da41a1e8a4c3ff2fc4fd29ce95cea5c3. Its bounded score premise is
now supplied by the packet theorem itself, in the exact velocity or
position derivative frame. Its same prior and same bounded Hilbert
feature are preserved. The fixed positive-age L1-to-Linfinity bound
makes the required power potentials finite for every finite source
measure.

Thus HTK17--18 have the correct inverse powers of b and h.
The result supplies an observer kernel input; it neither sums changing
physical mark labels nor controls the remaining native covariance
history or any unpaid domain boundary current.
