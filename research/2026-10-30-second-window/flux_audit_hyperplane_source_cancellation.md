# Independent audit of the fixed hyperplane-source entropy bound

Date: 2026-10-30. Auditor: /root/fractional_flux.
Source: root_hyperplane_source_entropy_cancellation.md, frozen Git blob
5758fe7f310a907214c449ef418cc55ca506b10f.
Verdict: NO_GAP_FOUND in HSC1--5 with the stated fixed-parameter order.
The two small regularization details below complete its use in RAD/OCE.

## Probability calculation

For eta supported on H, its convolution with the isotropic rational
kernel obeys the pointwise upper bound by the distance to H. Jensen
gives the displayed lower bound for the old convolution. Their common
R^3 factor cancels exactly, irrespective of whether the old law pi also
lies on H. The two remaining upper bounds are nonnegative:
the logarithmic growth in y and in the old velocity, and
2 log_+(1/|n.y-b|).

If the receiving normal projection has density at most M, additional
velocity convolution preserves that bound. Thus the normal logarithmic
singularity integrates to at most 2M. The noise's logarithmic moment
is uniformly finite at R<=1. This proves HSC2, with constants independent
of R, eta, n, and the hyperplane offset. No lower density for eta or
conditional recent moment is used.

For the actual compact increment receiver, every unit normal projection
of Gamma has the same finite slice-volume upper bound. Convolution with
the arbitrary prevelocity law preserves it. The source and old integrated
logarithmic moments are supplied by GMS. This remains valid when the
receiving prevelocity is not itself known to lie on H.

## Source retention and the zero-cohort fibers

Retaining births only from the fixed PSH base subset S is legitimate:
the whole old population and its whole denominator source remain in the
equations. The actual retained cohort is dominated by mu/h, so its
conditional velocity law lies on H_z whenever z lies in S and its base
mass q_h(z) is positive. Where q_h=0, its observed velocity density is
zero and the positive truncated logarithm is zero. The proof never has
to define the recent conditional probability or subtract conditional
KL terms there.

On q_h>0, log_+(q_h b_R/a_R) is bounded by log_+q_h plus HSC2's term.
The base part is paid by lambda0<=A0 m and integral m q_h<=L; the old
conditional logarithmic moment is paid by the same domination. Therefore
the full positive birth test has the claimed uniform constant C_*.
In d=1, old and recent laws on S are the same point mass, but this
extra equality is not needed for the higher-dimensional bound.

## Fixed-parameter posterior convergence

At fixed h,R, mu_R is a finite measure, nu_(h,R)<=mu_R/h, and the
observed retained source S0_R is absolutely continuous with respect
to mu_R, because lambda0<<m and the velocity kernel is strictly positive.
Approximating the raw bounded density ratio in L1(mu_R) by bounded
uniformly continuous functions proves convergence in probability of
the noisy posterior ratio to the original ratio. Absolute continuity
transfers that convergence to S0_R. The bounded continuous test
Phi_A' on [0,1/h] then passes the source expectation. A retained compact
continuous physical cutoff causes no difficulty.

This argument extends to the common vanishing positive background used
by RAD/OCE. Let m_e,n_e be the two observed measures and add a common
background b_e whose total mass tends to zero. If r_e=n_e/m_e and
r_e^b=(n_e+b_e)/(m_e+b_e), then at a fixed cap M>=1,

    integral m_e |r_e^b-r_e|
       <=(M+1) mass(b_e) ->0.

For the source, truncate its FIXED raw density f=dS0_R/dmu_R at level K.
Its observed bounded part is dominated by K m_e, while its omitted
mass is at most integral_(f>K) f dmu_R, independent of the observation.
This proves uniform absolute continuity of the observed S0_R relative
to m_e and transfers the background convergence as well.

Finally, on a fixed age interval [a,b] with a>0, the original positive
birth test is bounded by log_+(1/a) times the fixed finite source mass.
Thus dominated convergence permits the age integration before taking
the base-blur limit, even with the fixed choice R=R(h)=h^(1/sigma).
The uniform C_* bound is applied only AFTER those pointwise fixed-age
limits. No uniform joint base-blur/age/velocity estimate is inferred.

## Scope

The fixed physical source on the singular base now has an admissible
C_*/h positive birth budget after common base observation is removed in
the required order. This uses genuine spatial hyperplane structure and
does not conflict with FLC's velocity-only obstruction. The actual
transport current and its unblurred spatial logarithmic gradient remain
uncontrolled. The audit establishes no spatial communication theorem
or unrestricted Holder estimate.

## Follow-up source revision

The author incorporated the common-background passage and fixed-positive-
age dominated-convergence argument in source blob
3896414784e8c34896280245eb0d92da136c408c. I read those additions and
confirmed they agree with the reconstruction above. The NO_GAP_FOUND
verdict covers that updated source as well, with the same explicit
joint-diagonal and transport limitations.
