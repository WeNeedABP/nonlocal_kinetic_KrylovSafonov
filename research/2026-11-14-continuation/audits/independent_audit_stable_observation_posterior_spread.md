# Independent audit: stable observation posterior velocity spread

Date: 2026-11-14 UTC. Auditor: /root/independent_route.

**Verdict: PASS at the stated positive-observation-scale scope.**
Audited SPV v1,
`notes/stable_spatial_observation_has_uniform_posterior_velocity_spread.md`,
exact Git blob `a65d5e874a3511d4ceb96be96a482a99716c3874`.
The conditional PTC input and the SVS stable kernel bounds were
previously inspected in full; this audit reconstructs SPV's new
matching-kernel argument and its consequences.

## 1. The full-tail kernel step

The decisive estimate is valid uniformly in the observation point.
For phi_z(m)=chi(m)k(z-m), the first two derivatives of the product
are bounded by C_chi k(z-m). On a unit increment segment the stable
kernel remains comparable to its value at the center. Hence the
paired small-mark action is bounded by

    C_chi k(z-m) integral_0^1 r^(1-sigma)dr.

For the full outer marks, boundedness of chi reduces the incoming
term to k*nu_{|w|>1}. Splitting at half the distance of z-m proves
that this convolution is bounded by Ck(z-m): one factor has the
stable tail while the other has finite mass. This checks SPV6--8
with all large marks retained. No row derivative, receiving-row
symmetry, or Gaussian likelihood estimate is involved.

## 2. The actual last-interval increment and its conditional density

Differentiating SPV9 cancels both finite-variation transport terms.
The remaining increment is exactly c_r dV_r. The stable mark
Jacobian contributes c_r^sigma, and evenness removes the annular
change-of-truncation drift. Thus the focal clock is O(u), while
the position-only clock is O(u^(1+sigma)). The spatial scale ell
is the one required for those two calculations.

Bounded-test Dynkin applies without a first velocity moment.
After conditional expectation at s, the relative kernel generator
bound gives the two scalar integral inequalities needed for
Gronwall, including the lower bound in SPV12. Applying the cutoff
test, initially zero, gives SPV13. Its upper generator bound is
paid by the already bounded conditional expectation of k(z-M_r).
The event |M_t|>=1 is shared by all later slab choices. In
particular the argument does not compensate a future-selected
slab or replace its conditional probability by an unconditional one.

## 3. Posterior normalization and optimization

For each output y the incoming center C_s is F_s-measurable.
The estimate uniform in numerical z can therefore be evaluated at
z=(y-C_s)/ell. On the good increment, the stable likelihood ratio
is bounded, and conditional PTC applies to the actual V_t with
slab center b. On the bad increment, SPV13 pays the whole weighted
mass independently of that center. The conditional denominator
has the corresponding positive lower bound. Integrating over
incoming histories preserves the same relative estimate.

The center b may be chosen as a measurable function of y: at a
fixed output it is a numerical center for the PTC inequality,
not a future random center inside that conditional probability.
Open slabs and countable dense directions/centers provide the
simultaneous version. The numerator for each such fixed slab is
continuous in y at positive stable blur, so no uncountable
exceptional-set substitution is needed.

Balancing epsilon^beta u^(-beta/sigma) with u^kappa gives

    u=epsilon^[beta sigma/(beta+sigma kappa)],
    delta=beta sigma kappa/(beta+sigma kappa).

The required PTC radius condition is satisfied at this choice.
This verifies both exponents SPV16. All constants remain uniform
for c bounded below, even without an upper bound on c.

## 4. Consequences and limitations

The truncated negative-power pair energy follows by integrating
alpha r^(-alpha-1) times the uniform posterior slab bound.
The coefficient 1+C alpha/(delta-alpha) in SPV17 has the correct
normalization and finite range alpha<delta. The bounded dispersion
lower bound follows from one fixed sufficiently small slab, and
then gives the covariance matrix inequality whenever that matrix
is finite. No second moment is silently inserted in SPV18.

Because the estimates are pointwise in y, arbitrary nonnegative
output weights, including p^gamma and the bounded coefficient
weights from BSD, are legitimate. A terminal tilt bounded above
and below changes the posterior domination by at most M/m. A
merely bounded-above tilt, an arbitrary future-selected submeasure,
or the native fast Student ground does not have that conclusion.

The observation scale remains ell=c h^(1+1/sigma), and the velocity
spread remains h^(1/sigma). These scale losses are essential. The
result neither asserts an unblurred mixed carrier nor contradicts
RLO's outgoing singularity. It gives no automatic spatial entropy
bound, age ordering, source trace, or native signed-prefix closure.
No correction is requested.
