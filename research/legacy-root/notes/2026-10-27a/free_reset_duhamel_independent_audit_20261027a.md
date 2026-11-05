# Independent audit: actual-law free-reset Duhamel comparison

Date: 2026-10-27. Auditor: `/root/final_geometry`.
Candidate: `fast_reset_free_semigroup_duhamel_20261027a.md`,
frozen Git blob `f707303a6a8f89f3b3022b80274f23391c1a3e6b`.
Disposition: accepted as a complete auxiliary theorem. The full predictable
original jump component remains in the actual law. The unrestricted target
and the changing-law spatial-label trace remain unresolved.

The audit independently reconstructed the clock estimate before receiving
the candidate file; its zero/one/multiple-reset decomposition is included
as FSD4a in the final candidate. The entire final file and its exact hash
were then checked, including the distinct generator and measure-theoretic
obligations below.

## FSA1. A valid backward test, including the low-order case

For bounded Borel phi, convolution by a spatial Gaussian of positive width
r gives a bounded smooth terminal function with bounded derivatives of
every order. The free process has finitely many resets on a fixed interval.
Conditionally on those clocks, its final position is the initial position
plus the initial velocity times the first flight length, plus a Gaussian
sum from all subsequent flights. This representation gives bounded spatial
and velocity derivatives of the backward test, locally uniformly in time.
The free first-step equation, or direct differentiation of its Poisson
series, gives `partial_h u=A_0 u`. Gaussian reset marks have all moments;
there is no differentiability issue from their integration. The unbounded
transport coefficient requires localization in the actual state but does
not invalidate this local classical equation.

Applying Ito's formula along the actual process to `u_(t-s)(X_s,V_s)`
cancels the transport and reset operators pointwise against its backward
time derivative. Its only remaining drift is the original `L_K u`.
This cancellation is made before taking expectations. In particular no
finite first moment of the actual velocity is assumed for sigma<=1.

For each fixed q,r, the original-generator bound in FSD3 is deterministic,
uniform in the actual state and integrable in time. The process u is
bounded. Consequently its compensated local martingale on a fixed horizon
is bounded by a deterministic constant plus that deterministic drift
bound. It is a true martingale after localization is removed. Conservative
paths and bounded convergence justify the endpoint passage, even for an
arbitrary initial law. This establishes the Duhamel identity without
requiring an unbounded raw-velocity martingale.

## FSA2. The original coefficient and the auxiliary clocks remain separate

The clock expectation in FSD3 is exclusively a formula for the deterministic
FREE backward test. It is not conditioning the actual future on an independent
clock. The actual coefficient may depend on its full past, including tag
and reset history.

For a clock realization with first-flight length A and later Gaussian
spatial variance Q, the centered second difference of the backward test
is bounded by `C min(1,A^2|w|^2/(r^2+Q))`. Increment evenness converts the
original generator to this centered difference. Its stable upper bound
then gives

    |L_K u_h| <= C E_free[A^sigma (r^2+Q)^(-sigma/2)].

This uses only the radial integral of the displayed minimum; it does not
differentiate, freeze, or replace K. Tonelli is applicable to the
nonnegative bound. In particular the estimate is valid for every actual
predictable coefficient in the stated class.

## FSA3. Every future-clock edge is paid

With no future reset, A=h and Q=0. Its time-integrated contribution is

    r^(-sigma) int_0^T exp(-qh)h^sigma dh
                         <=C q^(-1-sigma)r^(-sigma).

After the first reset at s, its weight integrates to
`int_0^infinity q exp(-qs)s^sigma ds=C_sigma q^(-sigma)`.
For the remaining time u, write N~Poisson(qu). The fresh receiving mark
already contributes a Gaussian flight, so the correct covariance is

    Q_fresh=q sum_(j=0)^N ell_j^2 >= q u^2/(N+1).

The initial remaining flight is essential. The branch N=0 has probability
exp(-qu), and bounding its variance factor by r^(-sigma) gives an integral
at most `q^(-1)r^(-sigma)`. Including the first-reset weight therefore pays
the exactly-one-reset branch by the same edge term as above.

For N>=1 put b=sigma/2 in (0,1). If z=qu<=1, then
`E[(N+1)^b 1_(N>=1)]<=2 EN=2z`. If z>=1, concavity gives a bound
`C z^b`. The covariance inequality therefore gives the two bounds

    C q^(1-sigma/2)u^(1-sigma),       u<=1/q;
    C u^(-sigma/2),                  u>=1/q.

Their integrals are bounded by `C q^(-1+sigma/2)` and `C_T`, respectively.
Both integrations use precisely sigma<2. Multiplication by the first-reset
weight proves the uniform estimate

    int_0^T E_free[A^sigma(r^2+Q)^(-sigma/2)]dh
         <=C_T [q^(-sigma)+q^(-1-sigma)r^(-sigma)].

The casewise negative-moment calculation retained in FSD4 is consistent
with this simpler estimate. No zero-variance branch or near-terminal
boundary layer has been discarded.

## FSA4. Tagged L1 duality and the precise conclusion

The tag is measurable at initial time. Multiplication of the true
martingale identity by either tag indicator is therefore legitimate.
The pointwise generator estimate gives a bound proportional to that
tag's initial probability, uniformly over every terminal phi of norm
at most one. The free initial expectation agrees with the reference
law because its initial tagged distribution is the same. L-infinity/L1
duality now yields the claimed sum of tagged convolved L1 errors; the
two test functions used by this duality may be chosen separately for
the two tags. No actual unsmoothed density is invoked.

The bound is uniform for t<=T. Integrating an observation interval retains
physical time exactly and gives the same conclusion for the spacetime
tagged laws. The error tends to zero whenever

    q^(1+1/sigma) r_q -> infinity,

because the edge term equals `(q^(1+1/sigma)r_q)^(-sigma)`.
This includes every fixed power r_q=q^(-kappa) with
`0<kappa<1+1/sigma`. Under the separately stated FRF initial-law and
positive-time hypotheses, the established free Gaussian overlap transfers
to the actual convolved laws by the Lipschitz binary-risk integrand.

The actual comparison itself requires no initial velocity or position
moment. Those extra hypotheses enter only the cited reference-overlap
corollary. Neither statement gives a trace at zero noise under a changing
sequence of equivalent laws. Excluding LSP still requires the stated
additional trace along at least one sequence in the enlarged range.
