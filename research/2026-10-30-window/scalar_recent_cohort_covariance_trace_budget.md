# Recent Gaussian birth cohorts: a quantitative covariance trace and its scale debt

Date: 2026-10-30. Author: /root/scalar_defect.
Status: proved quantitative cohort estimate and checked closing attempt.
The attempted passage to an unsmoothed positive covariance does not close.
Every birth-age and observation-scale factor is retained below.

The question was posed by /root: combine NGB's actual-law blurred bound
with GRS's diffuse births and CVR's bounded self-source, rather than infer
a regular graph cover from normal currents alone. The present calculation
uses the genuine actual-cohort representation and shows exactly what
the elementary moment/source estimate supplies.

## RCD1. The actual birth population and finite source window

Fix a finite time horizon and an actual population beta which is the
sum of a nonnegative old cohort and actual Gaussian birth cohorts, as
in GRS/EBS or CVR. Its birth source is

    Lambda(ds,dx,dv)=lambda(ds,dx) gamma(v)dv,

where gamma is the standard Gaussian in R^d. For lambda gamma-almost
every birth input (s,x,v), K_(s,x,v) is its actual future continuation,
with all retained past/control information included. It has X'=V,
the original predictable even stable bounds, zero symmetric-truncation
drift and no continuous velocity martingale. A fixed bounded additional
reset rate Q is also harmless below. No phase semigroup is assumed.

Choose a nonzero finite restriction lambda_0 of the birth base source
whose birth times lie at least delta_0>0 before the terminal horizon.
Write L=lambda_0(all)>0. For 0<delta<=delta_0 define the normalized
recent-age cohort measure on absolute time and phase by

    C_delta(F)
      = integral lambda_0(ds,dx) integral gamma(v)dv
          (1/delta) integral_0^delta
                 E_(K_(s,x,v))[F(s+h,X_(s+h),V_(s+h))]dh.
                                                            (RCD1.1)

Its total mass is L. Every selected birth is part of beta's positive
cohort decomposition, so the exact measure domination is

    delta C_delta <= beta(dt,dx,dv).                (RCD1.2)

For CVR this is the actual identity mu=H+T_a mu with
0<a<=n and lambda=a mu_x dt; one may replace beta by that fixed mu.
The source is equivalent to the appropriate spatial population in the
stated OBS/CVR scope. The lower source bound need not be uniform.
Neither bounded self-source nor equivalence changes the factor delta
in (RCD1.2).

## RCD2. A moment comparison with its full smoothing error

Put

    Xi(v)=exp(-|v|^2)(1,v) tensor (1,v),
    M_eta(dt,dx)=integral Xi(v)eta(dt,dx,dv).

Every entry g of Xi is smooth and bounded, its first two derivatives
are bounded, and |v| |g(v)| is bounded. Hence the stable upper bound,
with the symmetric truncation convention, gives a uniform bound on
|L g|. A reset channel of rate <=Q adds at most 2Q||g||_infinity.
These estimates need no velocity moment or receiving-mark moment.

Let kappa_epsilon be a nonnegative smooth convolution kernel in the
BASE variables (time,space), of integral one, satisfying

    ||partial_t kappa_epsilon||_1
       +||nabla_x kappa_epsilon||_1 <=C/epsilon.     (RCD2.1)

One may use a compactly supported smooth time kernel and a spatial
Gaussian. Convolution of matrix measures is denoted by a subscript
epsilon. No convolution of the actual path dynamics is performed.

For a fixed birth input z=(s,x), apply the actual martingale identity
to g(v) kappa_epsilon(y-(r,x')), for each observed base y. Integrating
its absolute generator bound over y gives

    integral | E[g(V_(s+h)) kappa_epsilon(y-(s+h,X_(s+h)))]
                    -g(v)kappa_epsilon(y-z) |dy
                  <=C h(1+epsilon^(-1)).            (RCD2.2)

Indeed the time and transport terms cost respectively
||g||_infinity ||partial_t kappa_epsilon||_1 and
||v g||_infinity ||nabla_x kappa_epsilon||_1; the velocity generator
costs C_g||kappa_epsilon||_1. This is an original-law calculation,
valid for the source-disintegrated continuations. There is no coupling
to a conditional noise-free path and no hidden first moment.

Integrate in the actual birth source, average h in [0,delta], and sum
the finitely many matrix entries. With any fixed equivalent matrix
norm for the entrywise total variation,

    || M_(C_delta),epsilon - A_gamma (lambda_0)_epsilon ||_TV
          <=C delta(1+epsilon^(-1)) L,              (RCD2.3)

where the positive definite Gaussian matrix is explicitly

    A_gamma=integral Xi(v)gamma(v)dv
           =3^(-d/2) diag(1,(1/3)I_d),
    a_gamma=lambda_min(A_gamma)=3^(-d/2-1)>0.        (RCD2.4)

This estimate measures the newborn Gaussian spread after an observed
base displacement. The derivative cost epsilon^(-1) is essential.

## RCD3. Every measurable observed direction pays the same trace estimate

Let u(y) be ANY Borel unit vector in R^(d+1), and let A be any Borel
set of observed base points. By positivity and (RCD1.2),

    (1/delta) M_(beta),epsilon >= M_(C_delta),epsilon

as positive matrix densities. Testing with 1_A u tensor u and then
using (RCD2.3)--(RCD2.4) proves

    a_gamma (lambda_0)_epsilon(A)
       <=(1/delta) integral_A u(y)^T M_(beta),epsilon(y)u(y)dy
                       +C delta(1+epsilon^(-1))L.    (RCD3.1)

No continuity of u is required, because the moment comparison is in
total variation after smoothing. This is a genuine arbitrary-direction
source-to-moment estimate on one actual positive population.

Choose a Borel minimum-eigenvalue direction and write

    V_beta(epsilon)=integral lambda_min(M_(beta),epsilon(y))dy.

Taking A to be the whole base and choosing

    delta=min(delta_0, a_gamma/[2C(1+epsilon^(-1))])

gives, for all sufficiently small epsilon,

    V_beta(epsilon)>=c epsilon L.                  (RCD3.2)

The constants retain the fixed moment tests, structural bounds, Q and
delta_0. The bound is positive at every positive observation scale,
but it vanishes linearly with that scale.

## RCD4. The bounded self-source and NGB do not remove the loss

In CVR, the fixed population is represented by a spine with reset rate
at most n and a Feynman--Kac weight between 1 and exp(n(T-s)). Thus its
one-time/occupation laws are comparable to a genuine actual law in the
finite-reset class. NGB's observed-slab estimates transfer with these
fixed comparison constants on a strip of positive age from s.

For comparison with (RCD3.2), retain a fixed positive amount of this
population in a compact velocity ball |v|<=B. The arbitrary-direction
NGB estimate implies

    V_beta(epsilon)>=c_B epsilon^(2/(1+sigma))       (RCD4.1)

on a suitable observed strip, with fixed population-dependent positive
constants. Here is a direct justification of this use of the weighted
moment matrix. For a unit phase vector u=(u_0,u_v), if |u_v| is small
in terms of B then |u_0+u_v.v| is bounded away from zero on that ball.
Otherwise a small value of this expression is a velocity slab with
normal u_v/|u_v| and width at most C_B times that value. Apply NGB to
these measurable observed normals. Choose the width to be a sufficiently
small fixed multiple of epsilon^(1/(1+sigma)), so at least half the
retained compact-velocity mass lies outside the slab. On that mass
exp(-|v|^2)>=exp(-B^2), giving (RCD4.1).

A compact smooth time convolution does not change this argument:
condition on its independent time-observation variable and apply NGB
at each underlying deterministic time. Use a slightly larger positive-
age strip to contain all underlying times. The constants are not
asserted uniform as the CVR source-rate truncation n tends to infinity.

Where both estimates are applied to the same fixed positive population,
they supply only

    V_beta(epsilon)>=c max(epsilon,epsilon^(2/(1+sigma))).
                                                            (RCD4.2)

For sigma>1 the NGB scale is stronger. For sigma<1 the elementary
birth-cohort trace can give the stronger lower power. Both still tend
to zero. The bounded upper self-source a<=n does not replace the recent
cohort compression 1/delta by a bounded constant, and source equivalence
alone supplies no quantitative lower bound on a or new age compression.

## RCD5. Why this does not contradict a rank-deficient limiting current

Suppose, for the proposed pure singular-current contradiction, that
the polar matrix of M_beta is rank deficient at almost every point
relative to its trace measure. PSH gives this on the singular projected
component; applying it to the WHOLE matrix would require that additional
pure-component hypothesis. Disjoint colors alone do not imply it.

For any finite positive matrix measure with rank-deficient polar,

    V_beta(epsilon)->0                              (RCD5.1)

under an approximate identity. One way to verify this fact is to write
M=K tau, tau=tr M, and regard K as a bounded matrix-valued random variable
at a point Z with law tau/tau(all). The normalized smoothed matrix is
E[K(Z)|Z+epsilon G], with the corresponding independent base observation.
Bounded continuous approximation of K in L^1(tau) shows that this
conditional expectation approaches K(Z) in L^1 as epsilon tends to zero.
The smallest eigenvalue is Lipschitz on finite symmetric matrices, so
its integrated value tends to zero. A compact time mollifier works by
the same approximation argument; no nested observation filtration is
required.

There is no rate in (RCD5.1). It is compatible with BOTH positive lower
powers in (RCD4.2). Taking delta to zero first loses the domination
constant 1/delta; taking epsilon to zero first loses the comparison
error delta/epsilon. Choosing delta proportional to epsilon gives
precisely (RCD3.2), not a positive unsmoothed covariance.

For completeness, the complete-current PWI estimate cannot remove
this factor by an immediate small-set split. Since
lambda_min(M)<=det(M)^(1/(d+1)), it gives

    integral_A lambda_min(M_(beta),epsilon)
                          <=C D |A|^(1/(d+1)),

with the true complete-current divergence budget D. Substitution in
(RCD3.1) gives

    (lambda_0)_epsilon(A)
        <=C D delta^(-1)|A|^(1/(d+1))
                             +C delta(1+epsilon^(-1))L.       (RCD5.2)

Even its optimized form retains a negative power of epsilon. A generic
null carrier has no neighborhood-volume rate that pays this loss.
No uncomputed boundary trace for a restriction to the singular carrier
has been used.

## RCD6. An actual stable birth example checks the missing uniform spread

The following elementary example is in the full original stable class.
It is not a counterexample to source overlap or to the target theorem.
Start at X_0=0 with an independent standard Gaussian V_0, and use an
additive isotropic symmetric sigma-stable velocity noise L:

    V_h=V_0+L_h,
    X_h=h V_0+integral_0^h L_r dr.

For a fixed unit e, set c(h,x)=e.x/h. Integration by parts gives

    e.V_h-c(h,X_h)
       =integral_0^h (r/h)e.dL_r.                  (RCD6.1)

The right side is symmetric stable with scale a fixed structural
multiple of h^(1/sigma), since integral_0^h (r/h)^sigma dr=h/(1+sigma).
Its maximal-tail/truncated-second-moment calculation gives

    E min(1,|e.V_h-c(h,X_h)|^2)<=C h,  0<h<=1.     (RCD6.2)

Choose the unit phase normal

    u(h,x)=(-c(h,x),e)/sqrt(1+c(h,x)^2).

For every v and scalar c,

    exp(-|v|^2)(e.v-c)^2/(1+c^2)
                       <=C min(1,|e.v-c|^2).

Consequently the unsmoothed weighted moment defect in this measurable
observed direction is at most Ch at age h. Averaging over ages in
(0,delta), with normalization 1/delta, gives a defect at most Cdelta.
The compulsory Gaussian birth velocity therefore does NOT supply an
age-uniform positive conditional covariance after observing the exact
kinetic base. Transport reveals its leading value through X_h/h.

For every fixed positive age the additive model is nondegenerate, and
its spatial law has a density. The calculation only rules out importing
a fixed newborn covariance constant into a delta->0 recent-age limit.
It is consistent with all positive trace bounds above.

## Sources and next exact obligation

Read/reconstructed: GRS scalar_geometric_receiver_positive_source.md,
9ee7b331758372578ba86a324288350bd8b23164; EBS
cutoff_gaussian_equivalent_born_source_system.md,
d48a276fb26ea453e4fd06cc84f6fb9f0cc9977e; OBS
cutoff_old_birth_bounded_self_source.md,
614086de7f93d2a2f40e26cf58cf18394aa45214; CVR
cutoff_cohort_volterra_and_reset_germ.md,
1f97f4d468bbab5e517fc7915cbe6a75963b1b65; NGB
scalar_noisy_position_arbitrary_hyperplane_bound.md,
4c9f15064d9f5327c4c54b5ef6d42d48163d9508; and full PWI
projected_weighted_compensated_integrability_20261027a.md,
1d762b3b0f152ea96e8d4ef8a0125599f144223c.

A closing argument still needs an age-current compression estimate,
a covariance degeneration rate incompatible with (RCD4.2), or a signed
entropy/source identity that survives the same limits. None follows
from the moment comparison proved here. The exact unrestricted Holder
problem remains unresolved.
