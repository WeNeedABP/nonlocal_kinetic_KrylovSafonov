# Independent audit of the common forecast decoder

Date: 22 November 2026. Reviewer: `/root/original_communication`.
Candidate: CFD35-common,
`challenge_common_forecast_decoder_flip_rate.md`, exact Git blob
`2e0f728778119f128f95bf2aff83ea784af50699`.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope**.

I read and reconstructed the full candidate. The conclusions concern its
binary decoder, its natural periodic phase quotient and vanishing reset
variance. They do not imply full unquotiented phase mixing, a native
contact representation, or the target theorem.

## Exact decoder and Markov reduction

The half-open convention assigns 1/4 to offset 1/2 and 3/4 to offset 0.
Thus addition of 1/2 interchanges the two values even at both tie points.
Integer periodicity and this half-period covariance give

    a(k+a_(j-1)+I_j/L)=a_(j-1) xor a(I_j/L).

The exact preceding-flight identity X_(t_j)=Y_(j-1)+I_j holds regardless
of the earlier rounding outcomes. The stochastic integral I_j uses only
the stable increments of that single interval. Therefore the binary flip
variables are independent of the preceding reset history and independent
across j. Neither their independence nor the flip rate assumes that the
rounded integers themselves are independent.

## Rate and tails

The stable integral has characteristic exponent multiplied by

    int_0^Delta ((Delta-u)/(Delta r))^sigma du
                         =Delta r^(-sigma)/(1+sigma).

This is the exact time parameter of the SAME intensity-c stable process.
The upper bound follows from the finite large-mark count and the bounded
second moment of the compensated small-mark process, without taking a
full-jump first moment. For the lower bound, one mark in [3/8,7/16], no
other mark above 1/16 in absolute value, and a small-mark terminal value
in [-1/32,1/32] put the total in [11/32,15/32], strictly inside the flip
set. These events have probability at least a structural constant times
the stable time parameter. The decomposition uses symmetric truncation,
so no unrecorded deterministic drift remains. Hence p is comparable to
Delta r^(-sigma) for every fixed 0<sigma<2 in the stated small-parameter
regime.

## Periodic quotient and total variation

The quotient velocity is exactly a(xi_j)-xi_j modulo one; the rounded
integer disappears. Before applying this graph map, the position
quotient has the mixture law determined solely by the preceding binary
label and one fresh I_j/L modulo one. The difference of the two binary
label laws at time j-1 is (1-2p)^(j-1), which proves the candidate's
signed quotient formula.

The graph map is Borel and injective because its first coordinate is
xi itself. Its measurable inverse on its image is that first projection.
It therefore preserves the total-variation norm, not merely an upper
bound. In the stipulated small-Delta regime p tends to zero and is in
[0,1/2], where |1-2p|<=exp(-2p); this gives the displayed exponential
estimate with its factor two for the stated norm convention.

For the cosine readout, every post-reset value is exactly the current
binary tag. Retaining either fixed initial value throughout an interior
interval containing m resets requires no flip between those resets.
The probability is at most (1-p)^(m-1), even when the label at the first
reset in that interval is random. Thus the claimed interior-interval
failure of maximal tag retention is literal; it does not depend on an
initial-time artifact.

## Variance, law identity and limit order

Conditional barycentric variance is at most r^2/4 at each reset. The
reset martingale has at most N increments and starts with a zero reset
increment for both chosen initial states. Orthogonality and Doob give
the displayed quadratic and maximal bounds. No second moment of the
stable noise itself is required. The same-noise reference identities
for velocity and its time-integrated position are exact.

The interval 1/2<a<1/sigma is nonempty precisely for every sigma<2.
It gives both r^2/Delta tending to zero and Delta r^(-sigma) tending to
zero, while the number of macroscopic flips diverges like r^(-sigma).
There is no contradiction: small martingale reset variance does not
preserve the common decoder's information. No alteration or repair of
the candidate is requested.
