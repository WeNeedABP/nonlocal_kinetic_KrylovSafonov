# Independent audit of RFA27's regenerative duration argument

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Audited file: `notes/alternative_regenerative_duration_area_formula_and_occupation.md`.
Frozen version: RFA27 v1, `2f3cbebe2b42e97d0de35f63f5808693e4d5af93`.

## Verdict

**NO_GAP_FOUND in the autonomous position-independent benchmark as stated.**
It lies inside the already established proper class identified by the
author. The argument does not extend to a general time/position-dependent
row merely because added reset clocks are independent.

## Duration law and almost-everywhere rank

With competing reset and observation clocks, the event count is geometric
with `P(N=k)=(kappa/(n+kappa))(n/(n+kappa))^k`. Conditional on N=k,
all k+1 durations are independent Exp(n+kappa). Autonomous,
position-independent flight paths can be sampled independently of those
durations and of preceding flights after a fresh reset.

Conditioned on those complete paths, the endpoint map from durations to
`(T,PX_T)` is Lipschitz on each bounded duration box because cadlag
velocity paths are bounded on compact time intervals. Its derivative
columns are exactly `(1,PV^j_(a_j))` almost everywhere. The first endpoint
may have an arbitrary distribution. Subsequent independent endpoints put
zero mass on every affine hyperplane, so the first m+1 columns are
inductively linearly independent almost surely at each fixed positive
duration vector. Fubini gives the required almost-everywhere statement
after conditioning on paths. For k>m, the same reasoning holds after
fixing the extra durations.

The area formula then maps the absolutely continuous duration law to an
absolutely continuous time-position law on N>=m. I checked the specific
primary source cited in RFA: Kiselev, Roquejoffre and Ryzhik,
*Appetizers in Nonlinear PDEs*, posted May 16, 2017, Theorem 1.2.2,
printed page 14 (PDF page 13):
<https://math.stanford.edu/~ryzhik/STANFORD/STANF272-17/book-splitchapt1and12.pdf>.
Its equal-dimensional Lipschitz area formula has precisely the null-set
consequence used here. Applying it on bounded boxes avoids a global
Lipschitz assumption on each full flight path.

Thus the singular remainder has mass at most
`P(N<m)=1-(n/(n+kappa))^m<=m kappa/n`, also after restriction to a
finite physical-time interval. No uniform integrability of the resulting
densities as n grows is inferred.

## Full support and the positive convolution component

The support proof keeps the actual residual law. Deleting marks larger
than r by the finite-rate likelihood is legal for each fixed r. In the
standard small-jump convention it changes the drift to
`int_(|w|<=r) wq(g(v+w)/g(v)-1)nu(dw)`: original evenness cancels the
bare odd part. The original Student ground bounds this drift and the
remaining quadratic bracket by constants times r^(2-sigma). The stated
maximal estimate therefore has the needed uniform-in-starting-velocity
scope. Returning to the original law costs a finite positive factor for
each fixed r and horizon; no uniform cost is claimed. Full support of the
receiver then proves full support of the one-flight time-position law.

The convolution positivity argument checks separately. If f is the
nonnegative L1 density of m+1 flights, then bounded compact truncations
f_j increase to f, and each f_j*f_j is continuous. Their increasing limit
provides a lower-semicontinuous representative of f*f. Full support makes
its positive open set dense in the open additive cone. For every z in
that cone, select an open U in its intersection with z minus the cone
where f*f is bounded below. Full support of f gives positive mass to
z-U, so f*f*f(z)>0 for this nonnegative convolution representative.
The first-flight convolution preserves positivity because its duration
has positive mass in every interval (0,t). All density representative
changes are harmless almost everywhere by Tonelli.

Each positive original color consequently has a positive absolutely
continuous occupation component on the same positive time-position
boxes. Their minimum has positive integral. This is a separate finite-n
overlap proof; it does not follow just from the singular remainder bound.

## Likelihood and unchanged scope

For fixed n, G_n/eta is bounded in the stated Gaussian-versus-Student
case. The reset-channel likelihood in RFA8 has total intensity correction
n and is strictly positive, with finite moments on a finite horizon.
It preserves all immutable original records and the residual dynamics.
Hence exact Borel graph events transfer at that fixed n. The note does
not pass their indicators through a weak n-to-infinity limit.

For general q(t,X,V,w), changing an early duration changes the start time
and position, and therefore the laws of subsequent flights. The
pre-sampled independent path representation and its derivative columns
are then unavailable. RFA explicitly identifies this missing dependency
instead of differentiating a rough row or omitting its response. This
is the material limitation, and no general target conclusion is audited.
