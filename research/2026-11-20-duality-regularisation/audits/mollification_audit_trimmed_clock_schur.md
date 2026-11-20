# Independent audit of the trimmed-clock Schur geometry

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope**.

The complete candidate read and reconstructed was
`notes/root_trimmed_clock_schur_noise_tail.md`, exact Git blob
**e013a9698eadfc8331986d956305bc6785bd3df7** (TCS34).
No target-theorem or source-carrier conclusion is included in this verdict.

## Independent reconstruction

For a positive stable clock of index `a in (0,1)`, put
`b_j=min(Q_j,z)` and `P2=sum_(j!=k)b_j b_k`. On
`sum Q_j-max Q_j>z`, the candidate's deterministic bound `P2>=z^2`
is valid in both cases `max Q_j<=z` and `max Q_j>z`.
The capped intensity integral is exactly

    int min(Q,z)c_a Q^(-1-a)dQ
      =c_a z^(1-a)/[a(1-a)].

The factorial Campbell identity therefore gives
`E P2=[c_a/(a(1-a))]^2 r^2 z^(2-2a)`. This proves the full trimmed-sum
tail with exponent `2a`, without taking the infinite first moment of
the original stable clock. This proof is shorter than the independent
truncated-Chernoff proof in MSG34 and establishes the same input.

The Schur complement is the weighted variance
`D=min_c sum Q_j(u_j-c)^2`. Choosing the time of the largest atom proves
`D<=r^2(sum Q_j-max Q_j)`. Adding atoms increases this minimum, so the
two separated-interval construction really proves the matching lower
tail, even in the presence of all the remaining small and large atoms.
The independent Poisson probabilities have size
`min(1,[r(h/r^2)^(-a)]^2)` as asserted.

The Gaussian regression coefficient is `theta=S1/S0`, and the residual
covariance is `2bD I`. Its conditional independence from the velocity
noise follows from the zero covariance of jointly Gaussian components.
Conditioning first on a standard Gaussian and using its finite `4a`
moment proves T5. Equivalently, the layer-cake identity is

    E exp(-H/D)=int_0^infinity H u^(-2)exp(-H/u)P(D>u)du.

It gives exactly the claimed two-mark exponent and its minimum with one.

## Conditional overlap and posterior pairs

For globally separated spatial cores with bounded velocities,
`|x0+theta v0-x1-theta v1|>=delta-2rV>=delta/2`.
Nearest-support classification followed by Cauchy--Schwarz on its two
regions gives a conditional Hellinger bound with a Gaussian exponential.
Averaging this exponential, rather than averaging errors before taking
square roots, preserves the `2a` tail exponent.

The pairwise version also checks. On a posterior pair with the displayed
separation, at least one single-colour residual exceeds `delta/4`.
For its posterior event probability `P_i(y)`,

    int sqrt(n0 n1)P_i
      <=sqrt[(int n_i P_i)(int n_(1-i)P_i)]
      <=sqrt[M_i epsilon_G M_(1-i)].

Here the first integral is the actual single-colour Gaussian tail mass;
the second is at most the other colour's total mass. This argument does
not require separated supports of the entire two measures and keeps
the other posterior events as positive terms. The bounded-velocity
condition cannot be discarded.

## Scope retained

TCS34 handles the strict-future Schur variance. The complete-current
Palm score has the extra remaining mark and is covered by MSG34, not
by TCS34 alone. Neither result identifies a native posterior population
as spatially separated or pays a history term by the original inverse-
power source. Those obligations are correctly left explicit.
