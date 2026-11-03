# A full-floor test of block-start additive reference refresh

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: complete auxiliary candidate; independent audit requested.
This is a limitation of one approximation interface. These kernels
are position independent, so the inherited XIH Holder theorem applies
to them. They are not counterexamples to the exact target.

The tested interface is CRB4 in
`alternative_cross_reference_block_contraction.md`, frozen blob
`1431332ef72663a0404c282f2d0c856d685f8dbd`: on a block, a deterministic
additive row chosen from the block-start history must have small
expected integrated discrepancy from the actual row.

## RRO1. One explicit actual class at fixed ellipticity contrast

Fix d=1, 0<sigma<2, and

    0<lambda<=a_-<a_+<=Lambda.

Let a(theta) be a 2pi-periodic Borel function equal to a_- on one
half of the circle and a_+ on the other; assign its finitely many
boundary points either value. For every integer N>=1 set

    k_N(v,w)=lambda+[a(Nv)-lambda]1_(|Nw|>=1),
    K_N(v,v+w)=k_N(v,w)|w|^(-1-sigma).                (RRO1)

The rows are Borel, increment-even, between lambda and Lambda, and
equal to the additive lambda row below delta_N=1/N. They have no time
or position dependence. Their actual velocity law is constructed from
a full additive lambda-stable process and independent proposals of
intensity

    (Lambda-lambda)1_(|w|>=1/N)|w|^(-1-sigma)dw dt,

accepted with probability (a(NV_-)-lambda)/(Lambda-lambda). The
proposal rate is finite for every N. This is literal interlacing, not
a weak existence assertion or a limiting controlled law. Integrating
velocity supplies the original kinetic position coordinate.

Under space/time scaling, the torus process

    Theta_u = N V_(u/N^sigma) mod 2pi

has a law independent of N, apart from its initial point. Its generator
on smooth periodic tests is

    A phi(theta) = lambda L_sigma phi(theta)
       +[a(theta)-lambda]
          integral_(|z|>=1)[phi(theta+z)-phi(theta)]
                                      |z|^(-1-sigma)dz.        (RRO2)

The full lambda-stable baseline remains present. The residual proposal
rate is the fixed finite number q=2(Lambda-lambda)/sigma.

## RRO2. Uniform actual mixing of the two row values

Let m be Haar probability on the circle and p_lambda,1 the circle
density at time one of the lambda-stable baseline. This density is
continuous and strictly positive, hence has positive minimum. This
can be seen either by periodizing the positive stable density or by
splitting a stable increment into two independent half increments:
the Fourier series gives continuous densities, each has full support,
and their positivity sets are open dense, so their convolution is
positive at every circle point.

The event of no residual PROPOSAL in a unit interval is independent
of the baseline and has probability e^(-q). Therefore the actual
transition kernel P_1 satisfies

    P_1(theta,E) >= e^(-q) integral_E p_lambda,1(y-theta)dy
                 >= epsilon0 m(E),                 (RRO3)

for a fixed epsilon0>0 depending only on lambda,Lambda,sigma.
For every u>=1, the Markov identity P_u=P_(u-1)P_1 gives the same
minorant. Each half-circle thus has actual probability at least
epsilon0/2, uniformly in the initial point and in u>=1.

No invariant measure formula is needed. In particular, conditional
on ANY known block-start history of the original process, at every
elapsed physical time u>=N^(-sigma), both row values a_- and a_+
have conditional probabilities at least epsilon0/2. Strong Markov
restart at a genuine stopping time follows from the same interlacing
construction. At the block starts of a noncoadapted coupling, the
statement applies whenever its stipulated conditional marginal path
law is this original process law.

## RRO3. A deterministic additive profile cannot predict the row

Fix a known block start and a duration tau measurable at that start.
Choose any additive reference profile c_u(w), Borel in elapsed time
and marks and measurable with respect to that block-start history.
It can depend on the whole past, the initial state, N, and tau. It
cannot use future physical noise. The conclusion allows arbitrary
increment dependence of c; restricting it to scalar profiles is not
being assumed.

Let A_u be any nonnegative bound for the absolute coefficient
discrepancy at the current actual state, for almost every mark w.
On |w|>=1/N the actual coefficient is a(NV_u). For every real number
c and every elapsed time u>=N^(-sigma), RRO2 gives

    E[|a(NV_u)-c| | block start]
       >= (epsilon0/2)(|a_--c|+|a_+-c|)
       >= (epsilon0/2)(a_+-a_-).                    (RRO4)

Apply this with c=c_u(w), and average w over the fixed annulus
1/N<=|w|<=2/N using normalized nu measure. This avoids any need to
evaluate an essential supremum at a selected exceptional mark.
Since A_u dominates that average, Tonelli yields

    E[integral_0^tau A_u du | block start]
       >= c0(a_+-a_-)(tau-N^(-sigma))_+,
    c0=epsilon0/2>0.                               (RRO5)

The additive reference can thus be chosen anew for every starting
point, and still cannot make the average discrepancy tend to zero
on a fixed positive-duration block as N tends to infinity.

For the CRB block duration tau=r^sigma,

    tau^(-1) E integral_0^tau A_u du
       >= c0(a_+-a_-)[1-(Nr)^(-sigma)]_+.           (RRO6)

This does not assert that the lower bound exceeds every possible
smallness threshold in another argument. It proves that arbitrary
accuracy of this particular additive approximation cannot follow
from ellipticity by freezing the row at a known start.

## RRO4. Refresh with durations chosen at their starts

Suppose a construction concatenates M such blocks, each with its
duration and new additive reference chosen at its start, and the
conditional original marginal path law just used. Write tau_j for
the durations. Summing (RRO5), using (x-b)_+>=x-b, gives

    E sum_j integral_(block j) A_u du
       >= c0(a_+-a_-)
            [E sum_j tau_j - N^(-sigma) E M].       (RRO7)

For a deterministic partition of a horizon T this is
c0(a_+-a_-)(T-M N^(-sigma)). The same conclusion holds with random
M when its expectation is finite, by first truncating the sum and
then using monotone convergence. Here every launched duration is known
at its start. The claim does not condition a path on survival until an
adaptively selected next refresh, and it does not apply (RRO5) to such
a future-dependent survival event. Thus a bounded refresh budget, or
even M=o(N^sigma), leaves a fixed positive total discrepancy on a
fixed horizon. Arbitrarily accurate freezing forces a refresh budget
of at least order N^sigma in this family.

CRB's contraction is priced on a physical block r^sigma at current
pair distance r. Subdividing a macroscopic initial pair block into
pieces of duration O(N^(-sigma)) does not preserve that hypothesis:
it would require current pair distance O(1/N), which the given initial
pair does not have. A new estimate must aggregate the many adaptive
centers before a macroscopic contraction can be inferred.

## RRO5. Arbitrary stopping-time refresh, with its correction paid

The following variant, proposed by `/root`, removes the duration-known-
at-start restriction with a slightly weaker constant. Suppose reference
profiles take values in [lambda,Lambda], are chosen at genuine stopping
times S_j, and remain deterministic functions of elapsed time and marks
conditional on F_(S_j). The next refresh can be an arbitrary later
stopping time. Let M count refreshes after the initial choice at zero,
and suppose E M<infinity. Put h=N^(-sigma).

For each deterministic t>=h, retain the last reference chosen at or
before t-h, and extend that SAME selected profile up to t regardless
of any subsequent refresh. Call its value c_old,t(w). It is
F_(t-h)-measurable. RRO3 applied over the deterministic interval of
length h implies, conditionally on F_(t-h),

    E average_annulus |a(NV_t)-c_old,t(w)| >= c0(a_+-a_-).

The actual currently selected profile c_t equals this old profile
unless at least one refresh lies in (t-h,t]. For values in the stated
interval, the two absolute discrepancies differ by at most
(Lambda-lambda) times that event's indicator. Its time integral is
bounded pathwise by h M. Thus

    E integral_0^T average_annulus |a(NV_t)-c_t(w)|dt
       >= c0(a_+-a_-)(T-h)
          -(Lambda-lambda)h E M.                    (RRO8)

No conditioning on absence of a future refresh is used. The same
necessary order-N^sigma refresh budget follows. This argument also
permits arbitrary reference increments through annular averaging.
Unlike (RRO7), it does not assert the same small coefficient c0 on
the correction term.

Selecting a fresh reference at EVERY instant to equal the current
actual row would set discrepancy to zero formally. That selected row
depends on the physical future noise within the block. Its endpoint
is not an independent additive noise, so CRB2's convolution/minorant
proof no longer applies. RRO1 provides an explicit actual setting in
which the distinction is substantive.

## RRO6. Remaining scope

The example does not exclude a noncoadapted coupling using the entire
common field, a memory construction with a new aggregation estimate,
or a profile-sensitive source argument. It supplies no failure of
Holder regularity: XIH already covers every k_N. It rules out treating
arbitrarily fine predictable additive freezing as a free application
of CRB's single-block estimate.
