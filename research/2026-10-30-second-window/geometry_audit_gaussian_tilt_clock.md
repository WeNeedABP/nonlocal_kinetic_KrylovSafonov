# Independent reconstruction of the all-dimensional Gaussian-tilt clock

Date: 2026-10-30. Auditor: `/root/label_geometry`.
Frozen source: `root_all_dimensional_gaussian_tilt_clock.md`, Git blob
`86fa7af3b306a4043b5df81885b1d35ffba045de`.
Conclusion: **NO_GAP_FOUND in the stated frozen-row, actual finite-clock
cutoff, and weak-endpoint replica-spread scopes.** This audit does not
identify an infinite-activity limit or infer physical-time spatial
absolute continuity.

## GCA1. The Gaussian bridge and its terminal boundary

For the normalized endpoint tilt of `N(x,s I)`, `s=1-u`, the density
ratio lies in `[m/M,M/m]`. The lower covariance estimate follows by
taking the infimum over the scalar center AFTER applying the lower
density comparison; the upper estimate follows by using the old
Gaussian center as a trial center. Thus both eigenvalue inequalities
in GTC2 hold, without angular regularity of the tilt.

Differentiating its Gaussian integral gives

    D_x E_Q[B_1 | B_u=x]=Cov_Q(B_1 | B_u=x)/(1-u).

This is a symmetric matrix. The conditional-mean process is a
martingale under the endpoint-tilted path law. Its drift cancellation
can also be checked from the quotient of the two backward heat
solutions. Its martingale coefficient is precisely that Jacobian,
not the square root of the conditional covariance alone.

On every subterminal interval the h-transform has drift `grad log h`.
The relative-entropy identity bounds its Q-energy by `2 log(M/m)`.
Monotone convergence therefore pays the endpoint, while the bounded
Jacobian and bounded-density change of measure give the required L2
martingale extension. Terminal martingale convergence gives `M_1=B_1`.
Evenness is used to obtain the zero initial mean. Scaling by `sqrt(q)`
gives the displayed covariance bounds proportional to q. No terminal
derivative of the merely measurable f is taken.

## GCA2. Clock normalization and exact marginal rows

With `alpha=sigma/2`, direct evaluation of the Gaussian-mixture integral
gives

    integral g_q(w) q^(-1-alpha)dq
      =2^alpha pi^(-d/2) Gamma((d+sigma)/2)
                                      |w|^(-d-sigma).

The constant in GTC4 is its reciprocal. The row average a(q) remains
between lambda and Lambda and the normalized tilted endpoint is even
and centered.

The tails `H_k` are continuous, strictly decreasing bijections from
`(0,infinity)` to itself. The equation `H_k(Q_k(q))=H_0(q)` proves both
the comparison of Q_k with q and the pushforward identity. Its
derivative has exactly the powers displayed in GTC3; local absolute
continuity follows since the tail derivatives are locally bounded
above and away from zero. The comparison bounds make the derivative
globally bounded above and away from zero. A countable inverse-tail
definition supplies parameter measurability.

Consequently one fixed Poisson clock, with rate measure nu, and the
state-dependent endpoint law at transformed size Q_k(q) has EXACTLY
the original marginal stable row. The factor a(q) is removed by this
clock-size transport. It has not been silently replaced by a common
state-independent event rate.

## GCA3. Simultaneous jumps, compensation, and spread

At a common clock mark the product of the frozen endpoint laws is
invariant under each individual sign reversal. Its total truncated
second moment is bounded by

    integral min(1,N d L^2 q) nu(dq),

which is finite. The canonical symmetric drift vanishes. Passing from
the joint-vector truncation to a marginal truncation introduces an
odd, absolutely integrable term: it is supported where the joint jump
has norm greater than one and the marginal jump has norm at most one.
The joint large-jump measure is finite there.

On the mean-zero replica subspace of dimension `d(N-1)`, the independent
bridges have projected covariance bounded below by `l^2 q` and above
by `L^2 q`. Differentiation of
`(epsilon^2+|U|^2)^(-beta/2)` yields the two exact Ito terms in GTC5.
The stated dimension condition leaves the negative coefficient
`beta m_dim l^2 q/4`. Since the bridge has zero mean,

    E(epsilon^2+|U_u|^2)
       <=epsilon^2+|U_0|^2+m_dim L^2 q u.

Jensen applies to the negative power of this nonnegative scalar. The
resulting decrement is nonpositive at every q. On the band
`R_initial^2/m_dim <= q <= 2 R_initial^2/m_dim`, it is at most
`-b_beta R_initial^(-beta)`. Integrating that band gives exactly the
factor `m_dim^(sigma/2) R_initial^(-sigma)` and the constant in GTC16.
No second moment of the complete large-jump law is used.

## GCA4. Actual finite cutoff and its limit qualifications

The recursion at `q>=delta` is an actual finite-rate kinetic process.
The proposed rejection sampler has acceptance probability at least
lambda/Lambda and is measurable in the row and clock mark. Its private
randomness can therefore be chosen independently for each replica.

The centered endpoint Taylor estimate is

    |E phi(v+J_k(q))-phi(v)|
           <=(d L^2 q/2) ||D^2 phi||_op,infinity.

Its integral over `(0,delta)` gives GTC17 with the stated constant.
The marginal cutoff is indeed the soft Gaussian-mixture cutoff at
`Q_k(delta)`; it is not a cutoff in the physical jump norm.

If `epsilon^2>=m_dim delta`, the whole negative band used in GTC16 is
retained. Bounded-test Dynkin and Jensen then give the scalar differential
inequality with exponent `1+sigma/beta`, and hence GTC19. At fixed delta,
sending epsilon to zero would be invalid because the no-clock-event
probability is positive. For a weak endpoint limit along delta to zero,
first keep epsilon positive, pass its bounded continuous inverse-radius
test, and then decrease epsilon; this is precisely the qualified limit
claimed in the source.

Conditional iid given the entire finite common clock is exact when
the rows are the same own-state or own-history rule: each path is the
same recursive function of that fixed clock and its private initial
state/seeds. No stability of this conditional iid property under an
arbitrary infinite-activity weak limit is inferred. In particular the
uniform generator error does not pass a merely measurable coefficient
through weak state convergence.

## GCA5. The remaining geometric interface

The inverse-radius estimate concerns replicas drawn from the whole
conditional velocity law. Conditioning those same replicas to have
one common physical position changes the sampling law and is not part
of GTC19. The singular-base hyperplane condition concerns precisely
that latter disintegration.

Likewise the auxiliary bridge freezes physical position. In a completed
clock parameter the physical measure is the inverse-clock Stieltjes
measure, rather than operational Lebesgue time. Uniform ellipticity of
the interpolation alone does not pay a physical normal-current trace.
The source correctly retains these obligations. The gain audited here
is the all-dimensional exact row representation and its actual finite-
cutoff replica velocity-spread bound, without a spatial transport-map
regularity assumption.
