# What the exact product birth source does and does not force

Date: 2026-10-26. Author: `/root/assignment_coupling`.
Status: exact measure identities and a scoped dynamical diagnostic;
the full-class compactness/rigidity step remains open.

Read inputs: complete MI, MB, TVB (frozen
46ebd30b42b974c06cb65a1b933ec09c62d2e3bf), RCO
`original_renewal_cone_emission_20261026b.md`, CMD
`cantor_cone_measure_diagnostic_20261026b.md`, PFG and FVG/FPE.
The existing SHF/XH results are stronger than an autonomous spatial-UI
argument considered during this test; that argument is not presented
as new theorem progress.

## RPC1. Exact transport equation with the product source retained

Let mu_n(dt,dx,dv) be the expected live occupation of the n-th virtual
generation, with the same original killed Markov continuation in each
generation. Write m_n for its (t,x) projection and beta_n for its BORN
measure; these are distinct measures. With births at rate gamma H(v)dv
before T_b, the exact recursion is

    beta_(n+1)(dt,dx,dv)
        =gamma 1_(t<T_b) m_n(dt,dx)H(v)dv.             (RPC1.1)

For every smooth compactly supported test psi in the live kinetic
domain, avoiding the deterministic temporal endpoints,

    int [partial_t psi-v partial_x psi+L_K psi] dmu_(n+1)
                      +int psi dbeta_(n+1)=0.          (RPC1.2)

If the support meets a killing boundary or endpoint, its retained
outflow/terminal measure must be subtracted on the left. The sign in
RPC1.2 uses backward transport X'=-V. It follows by integrating each
child's original stopped Dynkin identity over births. No density is
divided out and no velocity product is claimed after positive age.

For an admitted convergent genealogical sum with coefficients chosen
so that its mass is finite, the same equation has a self-consistent
product birth source gamma m H, in addition to its initial source.
Equivalently, after an exponential normalization, this is the familiar
forward equation with a finite velocity-reset generator gamma(H-I).
It remains a genuine source term; it is not an extra velocity variance
already present in the current occupation measure.

MI applies to each finite population, or to a finite-mass sum when its
boundary and source masses are controlled. Its singular projected
component must be monokinetic. RPC1.1 does not contradict this statement
algebraically: births occur at zero-age endpoints, and their ensuing
occupation can lie in the absolutely continuous component instead.

## RPC2. Exact last-reset identity and its unresolved continuation kernel

Suppose qR is a real original finite reset channel of constant total
rate q on the admitted live states. Include ghost self-loops after death
only to keep the candidate clock defined. Let Q_(a,t)^L be the normalized
no-reset live transition, defined from the SAME original law by

    Q_(a,t)^L phi(z)
       =exp(q(t-a)) E_(a,z)[1_(no reset in (a,t])
                              1_(alive at t) phi(Z_t)].

It is substochastic. At a deterministic t, decomposition according to
the last real reset gives, for a nonnegative live-phase test phi,

    P_t^L(phi)
      =exp(-qt) beta_0 Q_(0,t)^L(phi)
        +int_0^t q exp[-q(t-a)]
                       P_a^L R Q_(a,t)^L(phi) da.      (RPC2.1)

One may first prove this for finitely many marked events by their
compensator/Markov decomposition, then use their Poisson tail. The first
term is the no-reset component. The second has exact product birth
velocity when R is H, but its continuation is Q^L, not free transport
and not a product measure.

Consequently a claim that every product birth instantly supplies a
uniform spatial density would be an additional theorem about
R Q_(a,t)^L. It is not a consequence of RPC2.1. KPF's fixed-SCI-cutoff
qualitative densities are not uniform estimates for that factor.
RCO's domination of renewed occupation by count-weighted original
occupation likewise gives only one-way domination.

## RPC3. A single dynamically compatible finite-reset diagnostic

The following example is OUTSIDE the stable lower-elliptic class. Its
purpose is only to show that the exact renewal equation and the product
source, by themselves, do not eliminate singular projected mass. Unlike
CMD's separate child kernel, it uses one common Markov continuation.

Take a nonatomic singular Cantor probability zeta on a bounded interval.
Start X_0=0, V_0 distributed as zeta. Between jumps let X'=V and V be
constant. At the events of an independent rate-q Poisson clock, replace
V by a fresh draw from one fixed bounded continuous compactly supported
density H. Reversing the transport sign gives the backward convention
without changing the diagnostic. This is
one actual piecewise deterministic Markov process. Its generator is

    v partial_x+q(H-I),

and its exact forward equation has source q m(dt,dx)H(v)dv and loss
q mu. All original-tag count, Palm, last-reset, and virtual-child
identities hold literally for this SAME process.

At every t>0, the no-reset component is

    exp(-qt) int zeta(dv) delta_(x=tv,v).

Its spatial marginal is singular and nonzero, and its velocity at each
occupied (t,x) is x/t. Thus the singular projected part is monokinetic.
On the other hand, condition on the number and times of resets and on
all variables except the last fresh velocity. If the last reset is at
a<t, then

    X_t=X_a+(t-a)U,       U distributed as H,

independently of X_a. The reset component therefore has a spatial
Lebesgue density. Its time-integrated projection is also absolutely
continuous. Singular parents can feed product births whose positive-age
occupation is entirely in the absolutely continuous part, exactly as
permitted by RPC1 and RCO.

This example does NOT satisfy the original increment-even stable
lower bound, the full original quadratic-variation production, or TVB's
uniform conditional terminal-slab estimate from every deterministic
start. It is not a target counterexample and is not offered as one.
It only isolates why the product birth source cannot be substituted
for a lower bound on current conditional velocity variance.

## RPC4. Why the full stable weak equation still matters

For a fixed characteristic line x=u0 t, a formal stationary balance of
a product source on that line by an absolutely continuous receiving
flux would involve H(v)/(v-u0). If H is positive near u0, this expression
is not locally integrable. This suggests a resonance mechanism, but it
is not a proof for an arbitrary measurable monokinetic center.

In particular one may not take the singular part after differentiating
the transport current and assume that it is the derivative of the
singular part. MB2--3 exhibit exactly this failure for finite moment
equations. An absolutely continuous current can have a singular
distributional derivative. Extending a fixed-graph resonance calculation
to diffuse singular transverse measures would require a new argument
for the FULL velocity-tested equation RPC1.2; TVB already excludes the
fixed/countable graph case by a different actual-law argument.

For autonomous kernels a last-reset proof can reuse one independent
no-reset velocity path across birth times and differentiate
X_parent(a)-int_0^(t-a)U_s ds. This is a valid alternative mechanism in
that subclass, but SHF/XH already give stronger position-independent
results. For arbitrary t,x dependence, that reused path has the wrong
continuation marginal at the other birth times. The present test does
not repair that previously identified ASO obstruction.

## Current precise obligation

The full-class question is whether the actual infinite original
activity forces a quantitative escape of singular projected mass
under the kernel R Q^L, or otherwise makes the TWO near-label-pure
PFG genealogies share time-visible spatial occupation. Product births,
finite reset counts, MI's monokinetic conclusion, and the distributional
identity RPC1.2 do not yet supply that estimate.

No full-class rigidity statement or dynamically compatible stable
counterexample was obtained in this test. The exact source and the
place where an additional continuation estimate is needed are preserved
here so that a later compactness argument does not silently omit them.
