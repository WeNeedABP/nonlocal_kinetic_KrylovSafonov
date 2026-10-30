# Same-law infinite-activity lift to the Gaussian-tilt clock

Date: 2026-10-30. Author: `/root/same_law_clock`.
Status: proof complete on canonical standard-Borel path spaces, subject to
independent audit. No weak-limit identification or uniqueness assumption is
used. No physical-position smoothing conclusion is asserted.

The frozen-row formulas and constants are those of
`root_all_dimensional_gaussian_tilt_clock.md` (GTC, Git blob
`86fa7af3b306a4043b5df81885b1d35ffba045de`). This note removes GTC7's
infinite-activity, existing-law qualification by lifting an ALREADY GIVEN
pure-jump kinetic martingale law. The original marginal law is retained
exactly. It does not assert that a finite-cutoff recursion converges to a
selected weak solution.

## SLC1. Precise setting

Fix `0<sigma<2`, `alpha=sigma/2`, and the GTC clock measure

    nu(dq)=c_(d,sigma) q^(-1-alpha)dq.

Let an existing cadlag velocity V, with `X_t=X_0+integral_0^t V_s ds`,
have jump measure with predictable compensator

    dt k_t(w)|w|^(-d-sigma)dw,
    k_t(w)=k_t(-w),       lambda<=k_t(w)<=Lambda.              (SLC1)

The continuous martingale characteristic and the velocity drift for
the usual symmetric truncation are zero. The row may be a predictable
function of the entire own history, including an initial bit, controls,
or additional own-state coordinates. Work on a standard-Borel canonical
path realization with countably generated raw histories; complete the
filtrations after the constructions. This includes the usual cadlag
martingale-problem realization with a Borel row `k(t,X,V,w)`, and a
canonical encoding of the actual marked histories used in this project.
No claim about a nonstandard, non-disintegrable abstract probability
space is needed or made.

All statements below can first be made on an arbitrary finite horizon
`[0,T]`. The clock configuration space is the standard configuration
space that is locally finite on every set with finite `dt nu(dq)` measure.

## SLC2. Independently mark the actual jumps, then transport their sizes

For every actual nonzero jump w, attach a fresh random variable

    G ~ Gamma((d+sigma)/2, rate 1),
    u=|w|^2/(2G).                                           (SLC2)

The fresh gamma variables are independent of the original whole path
and of one another, and are revealed only at their respective jumps.
One explicit enumeration uses disjoint jump-norm annuli and successive
jump times in each annulus. The progressive marking filtration preserves
the old martingales. Equivalently this is the independent marking
construction for an integer-valued jump measure.

The conditional law of u at a jump w has density

    g_u(w)nu(du) / |w|^(-d-sigma),

because it is the inverse-gamma density with shape `(d+sigma)/2` and
scale `|w|^2/2`. Therefore the joint `(u,w)` compensator is exactly

    dt k_t(w)g_u(w)dw nu(du).                                (SLC3)

Use the predictable pre-jump row to define the GTC tail map

    a_t(u)=integral k_t(w)g_u(w)dw,
    H_t(u)=integral_u^infinity a_t(r)nu(dr),
    H_0(q)=(c_(d,sigma)/alpha)q^(-alpha),
    Q_t(q)=H_t^(-1)(H_0(q)),
    q=Q_t^(-1)(u)=H_0^(-1)(H_t(u)).

These maps are predictable jointly in the positive size argument; a
rational inverse-tail definition suffices. GTC9 transforms SLC3 into

    dt nu(dq) P_(t,q)(dw),
    P_(t,q)(dw)=k_t(w)g_(Q_t(q))(w)dw/a_t(Q_t(q)).             (SLC4)

Thus the projection N onto the `(t,q)` coordinates has the deterministic
compensator `dt nu(dq)` in the enlarged history filtration. There is
exactly one clock atom at each original nonzero velocity jump, and no
other clock atoms. Simultaneous distinct clock atoms at one physical
time have probability zero.

The clock is a Poisson random measure relative to this enlarged
filtration, not merely a random measure with the correct expectation.
Here is a direct characterization. For nonnegative bounded g supported
on a finite-nu set, the compensator identity makes

    exp[-integral_0^t integral g(q)N(ds,dq)
        +t integral(1-exp(-g(q)))nu(dq)]

a bounded martingale on `[0,T]`. Its conditional increment formula
gives the Poisson Laplace functional on every interval after a fixed
time, independently of the entire past history. Products of such tests
on consecutive intervals, followed by monotone classes and exhaustion
of the clock mark space, give the full Poisson random-measure law and
future-increment independence. The same independence holds after
stopping times by right-continuous approximation, first on finite clock
bands and then by exhaustion.

In particular the clock's future is independent of the original state,
the attached past marks, and all other own-history information available
at the current time. This fact is the essential input to the following
tensorization; marginal characteristic identities alone would not be
enough.

## SLC3. Causal conditional laws and preservation of old martingales

Write Pi for the Poisson law of the complete clock on `[0,T]`, and let
`K(n,dx)` be a regular conditional distribution of the complete original
history x given that clock. For every bounded history-measurable
random variable A available at time t, future-clock independence gives

    E[A | complete N]=E[A | N restricted to [0,t]].           (SLC5)

The same statement for the strict past follows by increasing rational
times. Hence K is a causal conditional kernel: the law it assigns to
own histories through t depends only on the clock through t. A common
version is obtained for the countable generators of the canonical raw
histories; the resulting integral identities extend by monotone class.

Define N replicas by

    Pbar(dn,dx_1,...,dx_N)=Pi(dn) product_i K(n,dx_i).         (SLC6)

Their complete trajectories are conditionally iid given the complete
clock, and every replica has EXACTLY the original path law. Their initial
states are iid with the original initial law and are independent of the
clock, because SLC5 at time zero gives that independence.

Each old martingale is still a martingale in the joint past filtration.
Indeed, for a coordinate-i martingale increment `M_t-M_s`, test against
a bounded clock-past function and products of coordinate-past functions
`a_j(x_j)`. Integrating the other coordinates in SLC6 replaces each
`a_j` by `K(n,a_j)`, which is a clock-past function by SLC5. The remaining
expectation is therefore zero by the ORIGINAL martingale property.
Integrability is unchanged because each marginal law is unchanged.

Similarly the clock remains Poisson relative to the full joint past:
after integrating the coordinate-past tests, only a clock-past test
remains, and the future increments under Pi are independent of it.

These observations do not alone determine the correlations of the
simultaneous velocity jumps. That is supplied by the Palm calculation
in the next section.

## SLC4. A single-copy Palm transition identity

Let `n+delta_(t,q)` denote insertion of one clock atom. Write `x_<t`
for the strict own history and `Delta v_t` for the velocity jump. Then
the following identity of history-and-jump measures holds for
`dt nu(dq) Pi(dn)` almost every `(t,q,n)`:

    K(n+delta_(t,q), d x_<t, Delta v_t in dw)
       =K(n,d x_<t) P_(t,x_<t,q)(dw).                        (SLC7)

The row in the right side is evaluated at the strict original history.
If the own coefficient rule uses other past coordinates, they are part
of `x_<t`. Clock past can also be retained as an explicit argument.

For completeness, SLC7 follows from the compensator, future independence,
and the Poisson Mecke identity; it is not an assumption about conditional
independence at a jump. Test with a bounded predictable history function
`F(t,q,x_<t,n_<t)`, a bounded endpoint function f, and an arbitrary
bounded function H of the ENTIRE clock. Restrict `(t,q)` to a set of
finite intensity, so all sums below are integrable.

At a clock stopping time, future-clock independence allows H to be
replaced, inside an expectation of a current-jump measurable summand,
by the average of H over an independent Poisson future. Denote this
average by

    h(t,q,n_<t)
      =E[H(n_<t+delta_(t,q)+N' restricted to (t,T])].

It is a predictable function with q as its mark argument. The marked
compensator SLC4 therefore gives

    E sum_(t,q in N) F(t,q,X_<t,N_<t) f(Delta V_t) H(N)
      =E integral dt nu(dq) F(t,q,X_<t,N_<t)
             [integral f(w)P_(t,q)(dw)] h(t,q,N_<t).         (SLC8)

The strong stopping-time form of future independence justifies the
first replacement: enumerate the finite-band clock events and sum.
Exhaustion handles all finite-intensity tests.

Apply Mecke's insertion formula to the left side after disintegrating
the original history given N. It becomes

    integral dt nu(dq) Pi(dn) H(n+delta_(t,q))
      integral K(n+delta_(t,q),dx)
           F(t,q,x_<t,n_<t) f(Delta v_t).                    (SLC9)

On the right side of SLC8, causality SLC5 says that the conditional
expectation of `F integral f dP` depends only on `n_<t`. Consequently
the average over the independent future can be restored to H, and
that side becomes

    integral dt nu(dq) Pi(dn) H(n+delta_(t,q))
      integral K(n,dx)F(t,q,x_<t,n_<t)
             integral f(w)P_(t,x_<t,q)(dw).                  (SLC10)

The same calculation allows H to depend measurably on `(t,q)` as well.
Measurable functions of `(t,q,n+delta_(t,q))` generate the sigma-field
of `(t,q,n)` under the integration measure: delete the distinguished
inserted atom to recover n. Thus SLC9=SLC10 for these tests proves SLC7,
first on countable generating fields and then as an identity of kernels.

There is no illicit evaluation of an arbitrary conditional-law version
on a Poisson-null set here. On a finite clock band, the law of the
inserted configuration, integrated over `(t,q)`, is absolutely
continuous with respect to Pi by Mecke, with density the band count.
Hence a Pi-null modification of K changes neither side of the integrated
identity. The countable band exhaustion handles the sigma-finite case.

## SLC5. Product jump kernels in the same-law replicas

Apply Mecke to SLC6 at a shared atom. Conditional on the inserted clock,
the replica histories have the product law
`product_i K(n+delta_(t,q),dx_i)`. Apply SLC7 in EACH factor. The result
is the product of the strict-past laws times the product endpoint law.
Consequently the joint marked jump measure has predictable compensator

    dt nu(dq) product_i P_(t,x_i,<t,q)(dw_i).                 (SLC11)

This is precisely GTC12, now for the ACTUAL existing-law replicas at
infinite clock activity. It remains valid for merely measurable own-row
rules and does not pass such a rule through weak convergence. Every
replica jumps at every shared clock atom and has no additional jumps:
this is an almost-sure single-copy property, inherited by the finite
conditional product.

The product endpoint kernel is invariant under every individual sign
reversal. Its joint Levy integrability follows from GTC4. Every marginal
has the original characteristics, and passing from a marginal truncation
to a joint-vector truncation changes drift only by an integrable odd
term, whose integral is zero. The joint continuous covariance is zero,
as all diagonal continuous covariances are zero. Thus the joint velocity
process has exactly the pure-jump characteristics used in GTC5.

This proves a same-law infinite-activity common-clock representation and
conditional iid coupling, rather than existence of some weak solution
with a convenient joint kernel.

## SLC6. Actual inverse-spread estimate without a cutoff

Use the GTC constants

    l^2=(lambda/Lambda)^2 lambda^(1/alpha),
    L^2=(Lambda/lambda)^2 Lambda^(1/alpha).

Let P remove the replica mean in `R^(Nd)`, set `m=d(N-1)`, and assume

    m l^2 >= 2(beta+2)L^2,       beta>0.

The frozen Gaussian-tilt bridges are only auxiliary calculations of the
actual kernel SLC11. They give, as in GTC16,

    L_joint (epsilon^2+|PV|^2)^(-beta/2)
       <=-c_* m^alpha (epsilon^2+|PV|^2)^(-(beta+sigma)/2).

At fixed epsilon the test and its derivatives are bounded, and the
joint Levy bound makes Dynkin's formula legitimate. The transport part
vanishes on this velocity-only test. Jensen and the scalar differential
inequality give

    E (epsilon^2+|PV_t|^2)^(-beta/2)
       <=[c_* m^alpha (sigma/beta)t]^(-beta/sigma), t>0.     (SLC12)

There is now NO cutoff condition `epsilon^2>=m delta`. Monotone
convergence as epsilon decreases to zero yields the actual estimate

    E |PV_t|^(-beta)
       <=[c_* m^alpha (sigma/beta)t]^(-beta/sigma).           (SLC13)

This holds for each positive deterministic time and any original
initial law. No large-jump second moment is assumed. Only the bounded
inverse-radius test is used in Dynkin, and the Gaussian bridges are
integrated one frozen clock size at a time.

## SLC7. Conditional velocity laws charge no affine hyperplane

There is a useful stronger consequence than absence of atoms. For any
fixed unit vector e, apply the same bridge proof to the orthogonal
projection

    (v_1,...,v_N) -> (e.(v_i-v_average))_(i=1)^N.

Its rank is `m_e=N-1`; its lower and upper covariance bounds remain
`l^2 q` and `L^2 q`. Choose N large and beta so that

    beta>d-1,
    (N-1)l^2>=2(beta+2)L^2.

Uniformly over e, SLC13 then gives

    P[(sum_i |e.(V_i(t)-V_average(t))|^2)^(1/2)<=r]
       <=C t^(-beta/sigma) r^beta.                          (SLC14)

Let U be the centered d-by-N replica matrix. On `|U|_F<=A`, if U has
rank less than d, a unit vector e satisfies `e^T U=0`. An `(r/A)`-net
of the unit sphere with at most `C_d(A/r)^(d-1)` points contains e'
such that `|e'^T U|<=r`. The union bound and SLC14 give

    P[rank U<d, |U|_F<=A]
       <=C A^(d-1)t^(-beta/sigma)r^(beta-d+1).

Let r decrease to zero and then let the integer A tend to infinity.
For every positive deterministic t,

    rank U_t=d almost surely.                               (SLC15)

For d=1 the sphere has two points, and the same proof uses beta>0.

Let `mu_(t,n)` be the conditional velocity law given the complete clock.
By SLC6, the conditional N-replica law at t is `mu_(t,n)^(tensor N)`.
SLC15 implies that this product gives zero mass to affinely dependent
N-tuples, for Pi-almost every n. If ANY affine hyperplane H had
`mu_(t,n)(H)>0`, all N replicas would lie in H with probability at least
`mu_(t,n)(H)^N>0`, a contradiction. Therefore

    mu_(t,n)(H)=0 for EVERY affine hyperplane H,
    for Pi-almost every n, at each fixed t>0.                 (SLC16)

The hyperplane may depend on the clock. No countable selection of random
hyperplane normals is required; SLC15 is an assertion about the whole
rank-deficient configuration set. Fubini also gives the corresponding
statement for almost every time along almost every clock.

## SLC8. What remains missing for the research target

SLC16 concerns the velocity distribution conditional on the complete
common clock. It does NOT concern the velocity distribution conditional
on a common physical position. A mixture over positions of measures
supported in position-dependent hyperplanes can have the SLC16
property. Thus this result does not contradict the singular-base
hyperplane theorem by itself.

The auxiliary Gaussian-tilt bridges still freeze physical position.
Their uniform ellipticity is not physical-time Brownian ellipticity.
No spatial density, relative uniform-integrability estimate, normal
current trace, scalar same-law PDE identification, or Holder estimate
is inferred here. The gain is narrower and exact: the full-dimensional
common-clock replica construction and its inverse-spread estimates now
apply to ANY existing canonical law in the stated class, without a
finite-activity cutoff or a measurable-coefficient weak-limit passage.
