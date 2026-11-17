# Regenerative flight durations and actual time-position occupation

Date: 2026-11-17 UTC. Author: `/root/alternative_route`.
Identifier: **RFA27**, version 1.
Status: complete benchmark inside an ALREADY ESTABLISHED proper class;
independent audit requested. The new calculation is the duration-area
formula and its explicit singular-mass remainder. It does not extend the
coefficient class of the inherited position-independent theorem.

## 1. Scope and inherited results

The inherited `research/2026-10-28-continuation/
position_independent_exact_holder.md` (XIH, blob
`94d5aba1342b871016686e06c4137afea11b685e`) already proves the complete
target-shaped Holder assertion for time-dependent ORIGINAL rows
`q(t,v,w)` independent of x. Its supporting
`coupling_nonlocal_doblin_fourier.md` (NDF, blob
`0f184cb691962419934f90accfa723bed27e1a36`) proves a substantially
stronger spatial Fourier smoothing statement than the absolute
continuity below. Both files were read in full for this comparison.

The autonomous launch-time path reuse is also already present in
`research/legacy-root/notes/2026-10-26b/
autonomous_receiver_spatial_overlap_20261026b.md` (ASO, blob
`d779f30c806369a4dd3a88847f95cc75cb0bfe32`), including quantitative scalar
two-color overlap with true gates. The scalar autonomous whole-graph
exclusion in `research/2026-11-01-window/
root_autonomous_borel_whole_graph.md` (ABG, blob
`b1ec2858cbc4cad3eaeb2569c03f29070c96e58e`) is another independent
established result. Neither is claimed anew here.

This note isolates a direct, finite-dimensional mechanism relevant to
the accelerated-reset TIME-occupation proposal. It uses one fixed row
and actual finite-rate laws throughout. It never passes an indicator
of a Borel set through weak convergence.

## 2. Exact law hypotheses

Fix `P:R^D -> R^m`, `PP^T=Id_m`. Let a conservative, time-homogeneous
Markov velocity family be GIVEN. Its paths are cadlag, and the kinetic
position is the actual integral

    X_t=X_0+integral_0^t V_s ds.

The family has no x dependence. These are hypotheses on an available
family, not a selection or existence theorem for arbitrary rough rows.
In the native application its generator is the complete natural row

    Q(v,dw)=q(v,w) g(v+w)/g(v) |w|^(-D-sigma)dw,
    lambda<=q<=Lambda,    q(v,w)=q(v,-w),
    g(v)=c <v>^(-D-sigma).                             (RFA1)

All residual jumps and the canonical natural drift are retained. We
require only the following qualitative endpoint input for the area
formula: for every a>0, a velocity flight started with the reset
receiver has an endpoint PV_a whose law charges no affine hyperplane
of R^m. This input holds for the exact ground-transform families used
in XIH/NDF: apply the original-even scalar terminal small-ball theorem
TPD26 in every direction, then the strictly positive finite-time
ground likelihood, and finally mix the starting velocity. No
quantitative constant uniform in the reset scale is needed here.

Add an independent reset clock of rate n>0, with receiver `G_n`, which
may be Gaussian `N(0,n Id_D)`. At each added reset the same autonomous
velocity family restarts from a fresh independent receiver. This
interlacing is an actual conservative Markov construction from the
given family. The following argument also works for any receiver
having the endpoint property above.

Let an independent observation time T have law Exp(kappa), kappa>0,
and let N be the number of ADDED resets before T. Put

    ell=n+kappa,       p=n/(n+kappa).

The competing clocks give exactly

    P(N=k)=(1-p)p^k,       k=0,1,... .                 (RFA2)

Conditioned on N=k, the k+1 flight durations A_0,...,A_k are independent
Exp(ell) variables, independent of the complete flight paths. The
first flight starts from the actual initial velocity; the subsequent
flights are independent copies started from G_n. Independence of these
complete paths from their durations is the point at which autonomy
and position independence are used.

## 3. The duration-area formula

Condition on the initial phase point and on all the complete velocity
flight paths `V^0,...,V^k`. Define

    Y_j(a)=integral_0^a P V^j_s ds,

    F(a_0,...,a_k)
      =(sum_j a_j, PX_0+sum_j Y_j(a_j)).              (RFA3)

This is the ACTUAL time and projected position at the observation.
On every bounded duration box, F is Lipschitz, since a cadlag velocity
path is bounded on each compact time interval. At almost every
duration vector its derivative has columns

    (1, P V^j_(a_j)),       j=0,...,k.                (RFA4)

For each fixed positive duration vector with k>=m, the first m+1
columns have full rank almost surely. Indeed the first endpoint may
have any distribution. Each subsequent endpoint is independent of its
predecessors and charges no affine hyperplane. Inductively it lies
outside the affine span of the preceding endpoints almost surely.
Fubini therefore gives full rank for almost every duration vector,
for almost every collection of flight paths.

When k=m, the equal-dimensional Lipschitz area formula implies that
F sends an absolutely continuous duration law to an absolutely
continuous law on R^(m+1). Explicitly, if B is Lebesgue-null, the area
formula gives

    integral_(F^{-1}(B)) |det DF| da=0.

Since the determinant is nonzero almost everywhere, `|F^{-1}(B)|=0`.
Apply this on a countable exhaustion of duration boxes. For k>m, fix
the remaining durations, apply the same argument to the first m+1,
and integrate them back. Thus

    Law(T,PX_T ; N>=m) << dt dx.                     (RFA5)

The standard area formula used here is, for example, Theorem 1.2.2
in the authors' posted *Appetizers in Nonlinear PDEs*, available at
<https://math.stanford.edu/~ryzhik/STANFORD/STANF272-17/book-splitchapt1and12.pdf>.
Only its null-preimage consequence above is used.

Consequently the actual occupation probability

    O_(n,kappa)(dt,dx)=kappa e^(-kappa t)
                             dt Law(PX_t)(dx)

has an absolutely continuous submeasure of mass at least p^m, and its
Lebesgue-singular part satisfies

    ||O_(n,kappa)^sing||
       <=1-(n/(n+kappa))^m <= m kappa/n.              (RFA6)

The same bound holds for its restriction to any finite time interval.
It is valid for each original immutable color and initial phase
mixture separately, after normalizing that color once. Formula RFA6
is an exact finite-n occupation assertion, not a diffusion-limit
inference. It is not a uniform-integrability estimate on the
absolutely continuous densities as n varies.

## 4. A qualitative common positive component in this same class

For completeness, the same argument gives the proper-class common
component without a Brownian limit. Assume G_n has full support and
the full natural family RFA1 is used. The flight law

    zeta=Law(A, integral_0^A PV_s ds),    A~Exp(ell),

has full support on the open additive cone
`C=(0,infinity) x R^m`.

Here is a direct support check that does not replace the full law by
an unproved truncated process. From a velocity in a small ball about
any prescribed v_*, remove its actual marks |w|>r on a fixed finite
time interval by the bounded finite-rate likelihood

    1_(N_(>r)=0) exp(integral lambda_(>r)(V_s) ds).

For fixed r>0 the full natural row has uniformly bounded intensity
lambda_(>r)<=C_r. Under this exact changed law the retained small
marks have quadratic bracket at most `C T r^(2-sigma)` and canonical
drift of magnitude at most `C T r^(2-sigma)`. The drift estimate uses
original increment evenness and `g(v+w)/g(v)-1=O(|w|)` uniformly for
|w|<=1. Choose r small and use the martingale maximal inequality to
keep V near v_* with positive changed-law probability. The original
probability is at least this probability times exp(-C_r T), hence is
positive. G_n assigns positive mass to the starting ball. Choosing
Pv_* equal to the desired displacement divided by the desired time
proves the support assertion.

By Section 3, `zeta^{*(m+1)}` has an L1 density f on C. It has full
support there. The convolution f*f has a lower-semicontinuous
representative: increase bounded compactly supported truncations
f_j to f, use continuity of each f_j*f_j, and monotone convergence.
Its strictly positive set is open and dense in C, because f*f has
full support. For each z in C, choose a nonempty open set U contained
in `C intersect (z-C)` on which f*f is bounded below by a positive
constant. The measure with density f gives z-U positive mass. Hence

    (f*f*f)(z)>0       for every z in C,              (RFA7)

with the nonnegative convolution representative; it is finite almost
everywhere. Thus `zeta^{*3(m+1)}` has a strictly positive Lebesgue
density on C.

Let zeta_0 be the first-flight law from the actual starting phase.
Its time coordinate has an Exp(ell) density. At exactly 3(m+1) added
resets, the joint observation law is a positive scalar multiple of

    zeta_0 * zeta^{*3(m+1)}.

For every t>0, zeta_0 gives positive mass to first durations in (0,t).
RFA7 therefore makes this convolution density strictly positive at
every (t,x), up to the harmless choice of density representative and
possible infinite values on a null set. Each positive original color
has such a positive component. On every common positive finite
time-position box the minimum of the two component densities has
positive integral. Their actual occupation measures cannot be
carried by disjoint Borel color graphs.

An original birth record S is retained, not replaced: apply the result
to each original normalized birth/color fiber, translate elapsed time
by S, and integrate with the original weights. On a strip after the
largest birth time, the same common positive component remains.
This is qualitative overlap only; XIH/NDF/ASO supply stronger
established conclusions in the relevant proper classes.

## 5. Fixed-rate equivalence and the exact general-row failure

If the original full natural law has its actual constant channel
`a eta(dv')`, add G_n resets by changing only that marked channel to

    a eta(dv')+n G_n(dv').

For Gaussian G_n and the native polynomial receiver eta, G_n/eta is
bounded for each fixed n. On [0,H] the exact likelihood is

    L_H=exp(-nH) product_(original channel marks)
                         [1+(n/a)G_n(V_mark)/eta(V_mark)].   (RFA8)

The bounded finite-channel likelihood is a true martingale and is
strictly positive. This gives mutual absolute continuity on each
finite horizon. It preserves the initial law, immutable I, original
S, and all residual dynamics. Accordingly an EXACT fixed Borel
space-time color graph of the original process also holds for this
modified law. No estimate uniform in n for L_H or its inverse is
asserted. Merely combining mutual absolute continuity with RFA6
would NOT itself pass an arbitrary Borel graph through n->infinity;
the common positive component in Section 4 is a separate argument.

For a general row q(t,X,V,w), the construction in Section 3 fails at
a precise location. Changing an early duration changes the absolute
starting time and position of every subsequent flight. Their full
path laws can no longer be pre-sampled as independent functions of
elapsed age. The derivative columns (1,PV^j_(a_j)) would then omit
the dependence of all later flight paths on those changed starting
data. A merely measurable row gives no derivative of that dependence.
Independence of the ADDED reset clock alone does not repair this.

Thus this note proves no general-q occupation density, no general-q
two-color communication, and no new target-shaped Holder theorem.
It records an exact finite-n benchmark and the genuine point at
which the accelerated-reset occupation proposal still needs a new
argument beyond autonomy and position independence.
