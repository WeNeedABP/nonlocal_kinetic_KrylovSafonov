# Independent audit of bounded-remainder Fisher stability

Date: 2026-11-01. Auditor: `/root`.
Source: `lower_activity_bounded_remainder_fisher_stability.md`,
Git blob `fac363b5f45351490cd0f2c4b867523f7c58a9d1`.
Verdict: NO_GAP_FOUND in RFS1--5 with the corrected definition of the
integrated Fisher-density difference, and the stated angular clock
nondegeneracy. The actual capped applications have finite individual
Fisher matrices, so their difference is literal. This result pays a
Gaussian-current perturbation, not the entire physical current.

## RAF1. Reconstruction of the cap-independent estimate

Write p=m+n, a=grad log(p/m), c=grad log(b/m). Pointwise expansion gives

    (p+b)|grad log((p+b)/m)|^2-p|a|^2
       =b|c|^2-pb/(p+b)|a-c|^2.

The same identity holds direction by direction for tensor squares.
Because b<=K m, the absolute integral of the right side is bounded by

    3 I(b||m)+2K I(m||p).

Both are finite for arbitrary finite latent priors. For the first, GRF
uses beta<=K mu and gives 8 B A[1+log(KM/B)]<=8KM A. For the second,
the LATENT numerator mu is dominated by mu+nu with cap one, hence

    I_e(m||p)<=8M A[1+log((M+N)/M)]<=8(M+N)A.

This use of reverse relative Fisher is decisive: the forward Fisher
of p relative to m can be arbitrarily large. The bounds therefore
give an absolutely integrable pointwise Fisher-density difference,
with its two-sided quadratic-form bound CK(M+N) Sigma^(-1).

The original unrestricted wording needed a precision correction:
without a cap or an entropy/moment hypothesis for nu relative to mu,
the two forward Fisher integrals need not be individually finite.
The corrected source defines their difference by the integrable
pointwise identity. It does not subtract two infinities. Under the
actual recent-cohort ratio cap, GRF also makes both forward integrals
finite. Polarization after whitening by Sigma gives RFS6 directly.

## RAF2. Gaussian-current contraction and the spatial base blur

With B(x,v)=(v,0), the Gaussian correction is

    Q_G=-(1/2)(B Sigma+Sigma B^T):J.

This has the same sign as GHC: Sigma_vx is negative for future
directions (-a theta,theta), so the spatial-square contribution to
Q_G is positive. The two-sided perturbation estimate may be paired
with this indefinite matrix using its whitened trace norm. Its
Hilbert--Schmidt square is exactly

    tr[Sigma_vv (Sigma^(-1))_xx].

A spatial-only base covariance contributes zero to B Sigma+Sigma B^T.
Adding it leaves Sigma_vv unchanged and decreases the inverse matrix
in Loewner order. Thus the bound is genuinely uniform as that base
blur vanishes, provided the FUTURE Gram is positive definite. This
does not assert uniformity when the future lag also vanishes without
the explicit inverse-lag factor.

## RAF3. Clock determinant and threshold reconstruction

For isotropic atoms the factor is sqrt(d) S0/sqrt(S0S2-S1^2).
The determinant equals the sum over unordered atom pairs of
q_i q_j(a_i-a_j)^2. Each atom has distance at least ell/4 from one
of the first/last quarter bands. Summing these pair contributions
(allowing a harmless factor two for double counting) gives

    S0S2-S1^2>=c ell^2 S0 min(Q_left,Q_right).

After a=ell u and q=ell^(1/alpha)z, a fixed rescaled cutoff gives a
fixed clock law. Its small-z activity supplies all inverse moments
of each band sum; bounded jumps supply all positive moments. This
pays C/ell.

With a fixed physical cutoff, split a band sum from its independent
complement. Its negative half moment is uniformly paid by z<=1.
The large-z square-root moment is bounded by the Poisson integral
of sqrt(z), namely integral_1^L z^(-alpha-1/2)dz. This is bounded for
alpha>1/2, logarithmic at equality and a power below it. Substitution
L=Q ell^(-1/alpha) gives exactly the three thresholds in RFS11:
ell^(-1), ell^(-1)log(1/ell), and ell^(-1/sigma).

The angular version retains the same scaling. Under DGI's quantitative
spanning-cap and two-time-band premise, the normalized small-z Gram
has all inverse moments. The independent large-z part has norm at
most C sum z_i. The same square-root integral pays its contribution.
No isotropic-to-rank-one replacement inside a nonlinear entropy was
made: this is a direct estimate for the actual chosen observation Gram.

## RAF4. Actual prior response and the remaining distinction

The estimate is pointwise in the retained clock. A positive remainder
beta_clock<=K_ell mu may therefore depend arbitrarily on that clock;
there is no differentiation of the measurable state row or future
source. For K_ell<=C min(ell/h,1), the scaled-clock result gives the
claimed O((M+N)/h) Gaussian-current remainder. Fixed-cutoff use has
the stated sigma threshold. Differentiating a family with varying
q cutoff would still require its cutoff boundary term.

This is not a bound on the total physical-current difference, which
has a spatial score not removed by the Gaussian identity. Nor does
it by itself license separate integration of bare Palm endpoint
entropy perturbations against an infinite clock intensity. Those
distinctions are retained in the source and remain material.
