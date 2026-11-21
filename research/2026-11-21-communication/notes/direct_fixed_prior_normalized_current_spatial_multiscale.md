# FNC36 — A fixed spatially segregated prior has finite unnormalized current and divergent normalized current

21 November 2026. Author: `/root/direct_proof`.

**STATUS:** genuine-full-copy, frozen-prior calibration, version 2; independent
audit requested. This is not an HSP descendant construction, a native
classical solution, or a counterexample to the target.

Version 2 adds the recovered RFA provenance and scope comparison; the
mathematical construction is unchanged. Exact version 1
`f6fe2e48488e4ea6f13e4cb503a1da3eee03b879` is preserved under
`versions/direct_fixed_prior_normalized_current_spatial_multiscale_f6fe2e48.md`.

The tagged prior in this note does NOT have a common receiving-velocity
product at birth. A separate common-rho receiving extension is supplied
only to check the static geometric/height information that it carries.
These are different measures and no budget is transferred between laws.
CBR2 already proves a finite normalized current at an exact smooth
common-rho birth prior. That theorem is not challenged here.

RFA, `../../2026-11-10-transport/notes/replicated_frostman_array_and_full_signed_current.md`,
blob `3da73618f27b9ac7c6d38ca000e4152c2ed4ce65`, was recovered and read
completely while this construction was being checked. It already gives
a stronger frozen FAMILY obstruction in several respects: a full signed
tempered-ballistic current, uniform Frostman bounds for every normalized
linear phase projection, a common FPR row and native-sized instantaneous
field deficits. FNC is not the first frozen-clock obstruction. Its narrow
addition is one FIXED prior for the exact full-phase SFC observer, with
the simultaneous finite unnormalized and divergent normalized integrals
in FNC5. It does not inherit RFA's signed, Frostman or frozen-field claims.

## 1. The precise frozen-current question

CLC36 pays the full unnormalized positive-before-mark current using
finite own-height moments and native phase separation. The following
fixed-prior example shows that such static information, even together
with spatial segregation and finite common-rho receiving height, does
not by itself pay division by the observed ambiguity.

Use the standard UNREVEALED reflected kinetic Cauchy copy SFC
(`e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`) in dimension one. Its
velocity mark measure is `nu(dw)=|w|^(-2)dw`. Fix

    A=1/pi,       lambda=2/pi,       Lambda=4/pi.             (FNC1)

The copy characteristic exponent and scaling are exactly

    Psi_h(xi,eta)=integral_0^h |eta-r xi|dr,
    k_h(x,v)=h^(-3)k_1(x/h^2,v/h).                          (FNC2)

In particular its velocity marginal at h=1 is the standard Cauchy
density `k(v)=1/[pi(1+v^2)]`.

At the fixed tagged prior, attach the common physical source row
`q(x)|w|^(-2)dw`, taking value lambda on every color-zero source point
and Lambda on every color-one source point. The positions of the two
colors will be disjoint, so one Borel function q can do this. It is
increment even and has the fixed full bounds in FNC1.

For observed densities p_i, set `p=p_0+p_1`, `b=p_1/p`, `v_b=b(1-b)`.
Then the actual CBR paired-current coefficients are

    a(b)=(1+2b)/pi,           delta_k=2/pi,
    S=b(x,v+w)+b(x,v-w)-2b(x,v),
    A_odd=b(x,v+w)-b(x,v-w),
    j=v_b delta_k S-(a(b)/4)(S^2+A_odd^2).                   (FNC3)

Every physical receiver and the full negative collision term occur
in this expression. Define

    D(h)=integral p_h b_h(1-b_h)dx dv,
    Q(h)=integral p_h(x,v) integral j_h(x,v,w)_+nu(dw)dx dv. (FNC4)

The positive part is taken BEFORE mark integration. The source CBR36
predecessor `binary_curvature_budget_and_fresh_receiver.md`, blob
`5dd3b3572b229db29b7b87e036d95964a0d24507`, supplies for each h>0
the full finite bound `Q(h)<=C D(h)/h` from this same copy's relative
scores. No new generic regularity of a physical rough-row law is used.

We construct ONE fixed finite tagged probability mu for which

    integral_0^1 D(h)dh/h < infinity,
    integral_0^1 Q(h)dh < infinity,
    integral_0^1 Q(h)/D(h)dh = infinity.                    (FNC5)

The last integrand is only needed where D>0; it is positive on all
the intervals used in the proof.

## 2. One finite atomic base prior has a strictly positive complete current

First use spatial Lebesgue measure only as an intermediate calculation.
Give color zero velocity zero and color one velocities -2 and 2, with
color masses 1/2 each and the color-one velocities equally weighted.
After integrating out the spatial copy, the observed velocity odds are

    b(v)/(1-b(v))=R(v),
    R(v)=[k(v-2)+k(v+2)]/[2k(v)]
         =(v^4+6v^2+5)/(v^4-6v^2+25).                    (FNC6)

Thus `R(0)=1/5`, `R(1)=R(-1)=3/5`, and

    b(0)=1/6,      b(1)=b(-1)=3/8.

At output (x,v)=(0,0) and mark w=1 one consequently has

    S=5/12,       A_odd=0,       v_b=5/36,
    a=4/(3pi),
    j=25/(432pi)>0.                                      (FNC7)

This is the full Brier current, not a small-power asymptotic or a
current obtained by dropping its negative square. Its algebra is also
the p=1 instance of the receiver-selection mechanism in LPC
(`e1532a3a30cdd79af7c3f6ce0c28b0b6e7a379af`), but all constants here
are explicit.

Now replace spatial Lebesgue measure by uniform probability on [-L,L]
for each color. At each of the three output velocities 0,1,-1,

    (2L) p_(i,L)(0,v) -> p_(i,Lebesgue)(v)

as L increases, by integrating the same nonnegative full-copy density
over [-L,L]. The common factor 2L cancels from every posterior.
Choose one finite L so the strict positivity in FNC7 survives.

Approximate the two uniform spatial laws by finite atomic probability
laws on two DISJOINT finite spatial grids. The copy density is bounded
and continuous at positive h, so their observed densities converge at
the finitely many required outputs. Choose one finite approximation
that again preserves strict positivity. Call this fixed tagged
probability `mu^base`. Its color-zero and color-one spatial supports
are finite and have a strictly positive separation delta_x. Its
velocities remain zero and +/-2 respectively.

Continuity in output, mark and positive copy age now gives compact
sets Omega in phase, W in the positive mark half-line away from zero,
and an age interval `J=[1-epsilon,1+epsilon]`, epsilon>0, such that

    p_h^base(z)>=c_base>0,
    j_h^base(z,w)>=c_base>0,
             z in Omega, w in W, h in J.                (FNC8)

Shrink these sets around the original strict point if needed. All
have positive Lebesgue measure. This creates a finite atomic,
spatially segregated base with a genuine complete positive current.

## 3. One fixed compact multiscale tagged prior

For integers n>=n_0, put

    r_n=exp(-n^2),       b_n=2^(-n),
    m_n=c_m 2^(-n),      sum_(n>=n_0) m_n=1,
    T_n(x,v)=(b_n+r_n^2 x,r_n v).

Choose n_0 sufficiently large for all geometric inequalities below,
and form

    mu=sum_(n>=n_0) m_n (T_n)_#mu^base.                  (FNC9)

This is a SINGLE fixed compactly supported phase probability, with
both color masses one half. No prior is chosen after the copy age.

The n-th spatial cluster has diameter at most C_base r_n^2, much
smaller than b_n. The clusters are disjoint, and every point of a
different cluster is at spatial distance at least `c 2^(-n)` from
the n-th cluster. Within a cluster, opposite spatial colors are
separated by `delta_x r_n^2`. Hence every atom in cluster k has
kinetic distance at least

    delta_* r_k

from every opposite-color atom in the entire prior, where
`d_kin((x,v),(y,u))=|v-u|+|x-y|^(1/2)` and delta_*>0 is fixed.

There is one common row q(x) with the values specified in Section 1.
For example choose disjoint small smooth bump neighborhoods around
the isolated color-one spatial atoms, avoiding all color-zero atoms;
put q=lambda plus (Lambda-lambda) times their sum and set q(0)=lambda.
The sum is locally finite away from zero, takes values in [lambda,Lambda],
and is Borel at the only accumulation point. Thus the full fixed row
is common to the tags and depends on source position only. Finite
heads can instead use a globally smooth row with the same assigned
values. Neither version supplies the missing native future chronology.

## 4. A whole-copy density tail bound used for ALL other clusters

We record an elementary bound so no unproved off-diagonal estimate
is needed. Uniformly for h in the compact interval J,

    sup_(|x|>=R,v) k_h(x,v)<=C R^(-gamma),
                   R>=2,     gamma=1/6.                (FNC10)

Indeed the norm `integral_0^h |eta-r xi|dr` is bounded below by
`c(|xi|+|eta|)` uniformly for h in J, after shrinking epsilon<1/2.
It is positive on the unit frequency sphere, and homogeneity and
compactness give the bound. Fourier inversion therefore gives a
uniform bound for k_h and all its first absolute derivatives.
The spatial marginal is Cauchy with scale h^2/2, so
`integral |x|^(1/2) k_h(x,v)dx dv<=C` on J.

If `k_h(z)=a>0`, its absolute Lipschitz bound gives a ball of radius
`c a<=1/2` on which the density is at least a/2. If the spatial
coordinate of z has magnitude R>=2, the half-moment on this ball
is at least `c R^(1/2) a^3`. Its uniform upper bound gives
`a<=C R^(-1/6)`, proving FNC10. This argument is uniform in v and
keeps the complete kinetic copy, including all of its tails.

For h=r_n s, s in J, consider outputs `T_n z`, z in a fixed compact
containing Omega and its velocity translates by +/-W. Relative to
any atom of a different cluster, the rescaled spatial displacement
has magnitude at least

    R_n=c 2^(-n)r_n^(-2).

Kinetic scaling and FNC10 therefore bound the sum of ALL other-cluster
observed densities, divided by the central scale `m_n r_n^(-3)`, by

    (C/m_n) R_n^(-gamma)
         <=C 2^[n(1+gamma)] exp(-2gamma n^2) ->0.       (FNC11)

This includes infinitely many finer clusters and every coarser
cluster. It is not a finite-head truncation. The same bound applies
separately to both color densities at each output needed by FNC3.
Since the nth cluster's scaled densities equal the fixed base densities,
the total posterior and its two actual receiving posteriors converge
uniformly to the base posteriors on the compact set in FNC8.

## 5. The complete ambiguity has an upper bound including every cluster

For any `0<beta<1`, FNC2 gives

    E[d_kin(W_h,0)^beta]<=C_beta h^beta.                  (FNC12)

The velocity marginal is Cauchy at scale h, and the spatial marginal
is Cauchy at scale h^2/2; their beta and beta/2 moments prove this
directly. No independence of the two coordinates is required.

Use the nearest-color classifier for the two spatially segregated
sets of phase atoms. At an atom of cluster k it is certainly correct
when `d_kin(W_h,0)<delta_* r_k/3`. The metric triangle inequality
justifies this even for the infinite supports and their accumulation.
Bayes variance is bounded by this classifier's zero-one error, hence

    D(h)<=C sum_k m_k min(1,(h/r_k)^beta).                 (FNC13)

For h=r_n s, s in J, the contribution of k>n is at most
`sum_(k>n)m_k=m_n`. For k<=n,

    sum_(k<=n) m_k(r_n/r_k)^beta
       <=m_n sum_(j>=0) [2 exp(-beta n)]^j <=2m_n

for large n, because `n^2-k^2>=(n-k)n`. Thus

    D(r_n s)<=C m_n,       s in J.                       (FNC14)

In particular the possible ambiguity caused by every other cluster's
copy tails has been paid, not ignored. Formula FNC13 also proves

    integral_0^1 D(h)dh/h
       <=C sum_k m_k[1+log(1/r_k)]
       <=C sum_k m_k(1+k^2)<infinity.                     (FNC15)

## 6. Positive local current at every scale and normalized divergence

The uniform posterior convergence in FNC11 and strict base positivity
in FNC8 imply, for n sufficiently large,

    j_(r_n s)(T_n z,r_n w)>=c>0,
    p_(r_n s)(T_n z)>=c m_n r_n^(-3),
                 z in Omega, w in W, s in J.             (FNC16)

The physical row still has the SAME two values at all incoming atoms,
so `a=(1+2b)/pi` and `delta_k=2/pi` exactly; there is no row-comparison
error in this passage. The full negative collision term is continuous
in these posterior values and remains included.

Integrate FNC16 over the actual output region T_n Omega and actual
mark region r_n W. The output Jacobian is r_n^3, while the full
Cauchy mark measure scales by r_n^(-1). Consequently

    Q(r_n s)>=c m_n/r_n,          s in J.                 (FNC17)

Together with FNC14 this gives

    Q(h)/D(h)>=c/r_n,             h in r_n J.             (FNC18)

The intervals r_n J are pairwise disjoint for large n and have length
`2epsilon r_n`. Each therefore contributes a fixed positive amount
to the normalized-current integral. Summing proves its divergence.
The inherited full bound `Q<=C D/h` and FNC15 simultaneously prove
the finite UNNORMALIZED Q integral in FNC5. Thus the distinction is
realized by the genuine full-copy current, not merely by a scalar
function satisfying an abstract rectangle balance.

## 7. Static finite heights and a separate common-rho receiving extension

Assign every phase atom in cluster n the height

    H_n=C_base+n^2,

where C_base is large enough for the fixed base geometry. Define an
extended field for color i to equal H_n at every own spatial atom in
cluster n and at EVERY velocity, and infinity elsewhere. The sublevels
are finite unions of closed spatial fibres, so the fields are lower
semicontinuous. At the accumulation position zero both heights are
infinite. Section 3's spatial gaps give, for every finite opposite
pair,

    log_+(1/d_kin(z_0,z_1))<=C(1+H_0+H_1).                (FNC19)

Let xi_i be the frozen prior's spatial projection. For any fixed
bounded probability density rho, the SEPARATE measures

    beta_i(dx,du,dh)=sum_(own atoms a in cluster n)
                   mu_i({a})delta_(x_a)(dx)rho(u)du delta_(H_n)(dh)

have an exact common unweighted receiving velocity and finite height
moment `sum_n m_n H_n<infinity`. Their receiving heights equal the
displayed fields, and FNC19 holds at all their equal-velocity pairs.
They supply the same kind of STATIC geometric and first-moment data
used by CBO. They are not the frozen phase prior mu, whose velocities
are color dependent, and are not declared to be an actual birth law
with unchanged future realization.

In particular the example does not refute CBR2, CDR36's actual
conditional receiver bound, or a propagation theorem using the
genuine Campbell chronology. It does show why an estimate for
`integral Q/D` cannot follow solely from a finite static height
moment, spatial color segregation, the full sharp copy kernel and
the full paired negative collision. The actual source/future
relation or another signed native constraint must be used.

The example only proves divergence of the positive-before-mark
normalized quantity. Negative contributions elsewhere may cancel
in the FULL signed current. No impossibility for a signed integrated
estimate is asserted.
