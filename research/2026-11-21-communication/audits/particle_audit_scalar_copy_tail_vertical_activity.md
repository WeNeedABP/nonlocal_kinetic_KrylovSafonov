# Independent audit of TVA36

21 November 2026. Auditor: `/root/height_particles`.

Candidate read and reconstructed in full:
`../notes/current_scalar_copy_tail_vertical_activity.md`,
Git blob `5c4dc1e16ef7637de015b1e1b27b95c7dd547bc1`.

**Verdict: NO_GAP_FOUND in T1--4 at the stated scalar additive-copy
scope.** The argument retains the distributional slope-boundary term
and all physical marks. It proves neither a rough-row density theorem
nor the posterior normalized-current comparison mentioned as its
intended application.

## 1. Exact scalar Levy density and derivative measure

For (r,w)->(x,v)=(-rw,w), 0<r<1 and |w|>1, the absolute Jacobian is
|w|. Thus the pushforward density is exactly

    n(x,v)=a |v|^(-2-sigma)1_(|v|>1)1_(0<-x/v<1),

and its mass is 2a/sigma. For v>1, its vertical derivative consists of
the interior signed density

    -a(2+sigma)v^(-3-sigma)1_(-v<x<0)

and the positive moving-boundary measure

    a v^(-2-sigma)delta_(x=-v).

The cutoff at v=1 contributes another finite boundary measure, but it
does not meet |v|>B when B>=2. The negative half is the reflected
calculation. Integrating the interior over its x interval of length v
and the boundary over v>B gives C B^(-sigma-1). This verifies T6 as
a total-variation estimate, not just a signed distribution identity.

## 2. Small-jump Schwartz factor and Poisson expansion

The small phase jumps are bounded and symmetric. Their characteristic
exponent is smooth: first derivatives use the compensated/sine form,
and second and higher derivatives use finite powers of the bounded
marks. The real exponent has lower bound

    c|(xi,eta)|^sigma-C

at high frequency, since the affine slope function eta-r xi is bounded
below by a fixed fraction of |(xi,eta)| on a slope set of fixed
positive length. Derivatives of the exponent have at most polynomial
growth. Therefore the characteristic function and its derivatives
decay faster than every polynomial; Fourier inversion makes q and
all its derivatives Schwartz.

I independently opened the primary Hou--Zhang paper at
<https://arxiv.org/html/2410.18614v2>. Lemma 2.2 states arbitrary
polynomial decay of every fixed derivative of the small-jump density;
its proof gives the same characteristic-exponent bounds. Theorem 1.1
is an additive-kernel theorem in the indicated setting and does not
itself contain TVA's extra integrated vertical tail power. The present
audit does not import a phase-dependent rough-row heat-kernel claim.

Independence of the small and large Levy parts gives T7. It converges
with all fixed vertical derivatives in L1, since one can put those
derivatives on q and sum lambda_big^N/N!.

## 3. The partition and integration by parts retain the large jump

For 1<=N<=R/8 take B=R/(4N)>=2. The q_near coordinate has
|x_0|<=R/2. A test supported in |sum x_j|>R therefore sees
sum_(j>=1)|x_j|>R/2, so some |v_j|>=|x_j| exceeds 2B.

The proposed smooth partition is valid. One may choose its denominator
D(S) smooth, bounded below on S<1, equal to S for S>=1, and with
bounded derivative. Each chi_j=phi(|v_j|/B)/D(S) is supported on
|v_j|>B, is uniformly bounded, and satisfies
|partial_(v_j)chi_j|<=C/B independently of N. On the relevant
convolution records its sum is exactly one. The values away from
that region do not affect the tested distribution.

For the vertical output derivative, the derivative in v_j is taken
while holding x_j FIXED in the two-dimensional density coordinates.
It therefore equals the derivative of the output test. Integration by
parts puts it on chi_j n_j, including the moving x=-v boundary already
computed. The product-rule total variation is bounded by

    C |partial_v n|{|v|>B}
      +(C/B)n{|v|>B}<=C B^(-sigma-1).

All other n factors contribute their full original masses. Summing
over j gives N B^(-sigma-1)lambda_big^(N-1), which is the stated
N^(sigma+2)R^(-sigma-1) factor. No derivative of a fixed-x tail cutoff
has been introduced, and no endpoint of the slope interval is omitted.

For a higher derivative order, put all but one derivative on q_near.
Its x support and uniform derivative L1 bound remain unchanged, so the
same final integration by parts applies to a possibly signed Schwartz
factor. This proves the same one-power gain for every fixed order.

## 4. All Poisson ranges and remainder terms

The q_far derivative has arbitrarily rapid decay in R. The Poisson
sum multiplies it only by a fixed exponential mass. For N>R/8, placing
all derivatives on q bounds the term by C_j lambda_big^N/N!; the
factorial tail is O_M(R^(-M)) for every fixed M. Bounded R is absorbed
by increasing the constant. The N=0 term is Schwartz.

Finally the remaining polynomially weighted Poisson series converges:

    sum_(N>=1) N^(sigma+2)lambda_big^(N-1)/N!<infinity.

These estimates justify summing the restricted derivative measures
and identify them with the already smooth derivative of K_1. They
prove T1. The undifferentiated version gives T2; the scalar stable
spatial marginal gives the same tail independently.

## 5. Full absolute paired activity and kinetic scaling

Vertical translation preserves |x|>R. Taylor's paired formula with
the j=2 case of T1 gives C|w|^2R^(-sigma-1) for |w|<=1.
The first-derivative translation inequality gives
C|w|R^(-sigma-1) for 1<|w|<=R. For larger marks, the four translated
mass terms are bounded by C R^(-sigma) using T2.

Their complete stable integrals are respectively bounded by

    C R^(-sigma-1),
    C R^(-sigma-1) integral_1^R r^(-sigma)dr,
    C R^(-2sigma).

This yields T3, with the logarithm only at sigma=1. All estimates are
before cancellation between marks. Inserting any bounded mark
multiplier consequently costs only its supremum bound.

Under x=h^(1+1/sigma)X and v=h^(1/sigma)V, the density Jacobian
cancels the output integration, and the stable mark integral supplies
h^(-1). This proves T4. Dividing its tail power by the ordinary
R^(-sigma) spatial tail gives exactly the three small-age rates
h^sigma, h log(1/h), and h^(1/sigma), at fixed positive spatial gap.

The d=1 restriction is essential to this proof. In higher dimension
the single-large-jump Levy measure lives on a lower-dimensional cone,
and a general transverse vertical derivative need not be a finite
measure. The scalar density and integration-by-parts argument are
not automatically available there.

## 6. Scope of the gain

TVA proves a quantitative full-mark derivative improvement for the
reference SFC kernel. It correctly leaves the mixed source-core/source-
tail posterior regime, the precise compact-family overlap lower bound,
and any time-dependent source-selection current open. In particular
one cannot conclude that both noises are in spatial tails merely
because the original two source supports have a spatial gap. The
candidate states that remaining comparison accurately.

