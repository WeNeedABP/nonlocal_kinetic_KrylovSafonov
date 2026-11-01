# Explicit complete-clock moment bounds for the physical and Doob priors

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: an explicit labeled version of inherited DBP/LTC estimates, not a
new zero-lag gate. It controls the FULL physical relative velocity flux;
GHC's Gaussian correction must be retained for the rational residual.

Inputs checked directly: `clock_disjoint_birth_probe_channels.md`, DBP1--4,
blob 0232fe7c171b01ec675076e2812631088fec4909; inherited
`age_logarithmic_transport_covariance.md`, blob
a26f66ec6201ce493183f98a141e3d2cbd0ffc4a; RAC2's terminal-weight decomposition.
Both source paths are in `research/2026-10-30-second-window/`.

## LVC1. Precise label and conditional exponential moment

Use the bounded-initial-velocity upper-q actual law of DBP. Let gamma be the
complete non-A time/scale clock, optionally including independent directional
labels of its centered scalar endpoints. It does NOT include future Gaussian
endpoint innovations or other data that would destroy the stated conditional
endpoint kernel. Let

    S_0(t)=sum_(non-A atoms r<=t) q_r.

Conditionally on gamma, the same actual non-A endpoint at its scheduled time
is centered and has its bounded Gaussian-tilt conditional moment estimates;
the finite independent A channel remains a Poisson channel. These are the
same complete-clock conditional characteristics used by NAC/RAC.

For each fixed vector eta, DBP3 bounds the conditional exponential multiplier
of a non-A endpoint by exp(C_eta q), uniformly in the incoming history.
Iterating conditional expectation through a finite small-q truncation and
using DBP's localization/Fatou passage yields

    E[exp(eta.V_t)|gamma] <=C_eta exp(C_eta S_0(t)).   (LVC1)

The independent A clock is averaged using its finite bounded-q Poisson
exponential formula; its contribution is absorbed in C_eta on the fixed
horizon. A finite collection of coordinate sign vectors then gives, for
any fixed c>0,

    E[exp(c|V_t|)|gamma] <=C_c exp(C_c S_0(t)).        (LVC2)

This is an explicit random bound, not a uniform conditional moment. The
unconditional finiteness follows because the upper-q clock has exponential
moments of S_0(T). The old physical weight, and the old terminal Doob weight,
are both between one and two; thus their conditional exponential moments
obey the same estimate with a factor two.

## LVC2. A sharper conditional recent second moment

DBP's accepted source receivers satisfy |V_r|<=B_* at their actual A-birth
time r, and their conditional receiving source rate is bounded by a constant.
After that birth, the original actual future satisfies

    E[|V_t|^2 | F_r,gamma]
       <=|V_r|^2+C(t-r)+C sum_(r<r_j<=t, non-A) q_j. (LVC3)

Indeed the deterministic scheduled non-A jumps have conditional variance
at most Cq_j and zero mean, while the still random finite A channel has
bounded conditional bracket rate. The estimate is conditional martingale
isometry, not a translated-path or Markov assertion.

Apply LVC3 to each actual accepted birth, multiply by its nonnegative
post-mark birth weight, and then apply the conditional A-channel Campbell
formula. For the physical recent population nu_h(t), this gives

    N_h(t|gamma)<=C,
    integral |v|^2 nu_h(t|gamma)
       <=C[1+h+sum_(r_j<=t, non-A)q_j exp(-(t-r_j)/h)]. (LVC4)

To check the clock factor, exchange its nonnegative sum with the source-time
integral. The coefficient of q_j is

    integral_0^(r_j) h^(-1)exp(-(t-r)/h)dr
       =exp(-(t-r_j)/h)-exp(-t/h)
       <=exp(-(t-r_j)/h).

The bound by C(1+S_0(t)) follows immediately. This estimate uses the bounded
accepted receiver and the original actual conditional future; it would be
incorrect to condition on endpoint innovations and keep the same variance
estimate without verification.

## LVC3. Terminal Doob prior before its birth

For s<=t, RAC's conditional recent terminal weight at current s has the
exact decomposition

    beta_s^t=exp(-(t-s)/h)Z_h(s)+R_s^t,
    0<=R_s^t<=a_max(1-exp(-(t-s)/h)).

Consequently its current-velocity second moment is bounded by the physical
recent moment in LVC4 plus a constant times the unweighted old second moment
at s. Thus

    integral |v|^2 nu_(s,t)(dv,dx|gamma)
                       <=C[1+S_0(s)],               (LVC5)

uniformly in h<=1 and s<=t<=T. Its mass is bounded by a_max. The future
remainder need not be independent of the actual state or its velocity:
its pointwise bound is sufficient. The original old exponential moment in
LVC2 similarly applies to the old Doob prior since its weight is at most two.

## LVC4. Conditional physical-flux covariance and its average

For either the physical prior or this terminal Doob prior, apply any common
independent observation, retaining gamma. Let m,n be the outputs, r=n/m,
and let b_m,b_n be posterior means of the ORIGINAL physical velocity. Put

    J_phys=n(b_n-b_m).

The inherited LTC posterior-tail proof applies to the fixed gamma pair.
With cap n<=m/h, recent mass N, old exponential moment B_c, and recent
second moment N_2, it gives

    integral |J_phys|^2/n
      <=2N_2+(2N/c^2)[L^2+2L+2],
    L=log_+(B_c/(Nh)).                               (LVC6)

Use B_c<=C exp(C S_0(T)), N<=a_max, LVC4--5, and the elementary bound
sup_(0<N<=a_max) N log_+^2(1/N)<infinity. Then

    integral |J_phys|^2/n
       <=C[1+S_0(T)^2+log^2(1/h)].                   (LVC7)

The zero-mass case is trivial. Averaging gamma uses only the finite second
moment of S_0(T), giving C[1+log^2(1/h)]. No uniform conditional moment has
been smuggled into that average, and no derivative of an acceptance rule
or source carrier occurs.

With spatial-only extra smoothing, the relative physical flux is exactly
minus the rational relative-noise flux, so LVC7 applies directly to RDG's
current coefficient. With a future Gaussian velocity observation, it bounds
the TOTAL physical flux; the rational-only current differs by the exact
Gaussian quadratic term in GHC. GHC identifies its expected value with the
full tilted-minus-vertical heat-loss difference for physical priors, but not
automatically for future-responsive Doob priors. Those distinctions remain.
