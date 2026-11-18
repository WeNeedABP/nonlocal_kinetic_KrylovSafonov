# Independent audit of signed Euler receiving reservoirs

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Identifier: **SER28-AUDIT**, version 1.
Verdict: **NO_GAP_FOUND** in the finite-receiving and conditional native scope.

## Frozen source

Audited `notes/material_signed_euler_reservoir_and_true_receivers.md`,
SER28 v1, git blob `45f9b6d416c4bb2c961f6db35cb2b7f3188280c6`.
The complete NTE28 and EGE28 dependencies were read in the EGE audit;
their genuine-test and true-stop requirements remain in force.

## 1. Finite removal at the full gradient

For nu_i/P_i=alpha_i and m=max alpha_i, coordinate monotonicity
and degree-one homogeneity give R(P-nu)>=(1-m)R(P).
The exact Euler weights satisfy

    sum beta_i nu_i/R
       =(1-2p)sum u_i alpha_i+p(alpha_0+alpha_1)>=p m.

Thus the source's finite secant has the correct direction,
coefficient 1/p, and FULL-population gradient. At p=1/2 a
complete single-color removal attains this coefficient. No
post-removal singular gradient is needed.

For actual dead receiving densities P_i^dead and J_i>=1 there,
N_i>=P_i^dead under the same positive output kernels. Since all
beta_i are nonnegative,

    R(P)-(1/p)sum beta_i(P)N_i<=R(P^alive)

follows pointwise. This statement includes arbitrary time atoms,
full color removal, and covariance mixtures indexed by true stop
time. It changes neither the stopped mass nor its prior.

A future phase test stopped at a true trigger has its then-current
covariance and clock. SER28 explicitly preserves that convention;
the algebra does not imply equivalence with a different common
terminal covariance.

## 2. Native power-deficit supermartingale

For d=1-u>=0 with u a bounded submartingale, d is a nonnegative
supermartingale. The increasing concave map d->(d/eta)^theta
therefore preserves the supermartingale property. At every
declared true receiver with d>=eta it is at least one, including
an initially stopped point.

Jensen gives the exact initial mean bound
E J_0<=(E d_0/eta)^theta. For the compensator K of u, the
concave power chain rule has the drift

    -theta d_-^{theta-1} dK

and nonpositive continuous and jump concavity remainders.
Taking expectations therefore proves SER5. Positive
regularization justifies the singular endpoint and monotone
limit of the nonnegative compensator integral. A nonnegative
supermartingale started at zero stays zero, consistent with
that limiting convention.

The curvature ratio is exactly theta J/(1-theta).
Maximizing G x^theta-1-theta(x-1) over x>=0 gives
x=G^{1/(1-theta)} and value
(1-theta)[G^{1/(1-theta)}-1], including G=0 by its boundary
maximum. The full-tail warning is necessary: the Gaussian
ratio is not bounded, and the envelope alone gives no
uniform upper clock.

## 3. Coarse and fine faces

The initial domination N_i<=r P_i is pointwise. Combined with
Euler homogeneity it yields
S>=(1-r/p)R exactly. A total-mass bound alone cannot replace it,
and the note does not do so.

At a fine observation, the finite secant bounds the signed
full-population functional by the genuine alive risk, provided
the claimed live spatial separation is independently established.
This uses the true receiving population and needs no missing
mass reweighting.

For a fixed final dual gradient beta*, concavity gives
R(P_initial)<=beta* dot P_initial because
R(P*)=beta* dot P*. This verifies the last fixed-test coarse
comparison, with the same positive-quadrant or legitimate
limiting conventions as the original gradient.

## 4. Scope retained

The signed functional may be negative, and no positive part is
inserted into its evolution. Differentiating beta(P) produces
actual mixed current terms. A fixed Gaussian dual test has its
linear PKC clock, which need not be the small-p entropy clock.
Multiplication by the native reservoir is not automatically a
submartingale operation.

These are correctly retained as remaining dynamic obligations.
The lemma repairs a finite receiving and normalization interface;
it does not prove the full signed propagation estimate or the
authoritative regularity target.

No repair is requested.

Fixed active deadline: 2026-11-18 04:39:15 UTC.
