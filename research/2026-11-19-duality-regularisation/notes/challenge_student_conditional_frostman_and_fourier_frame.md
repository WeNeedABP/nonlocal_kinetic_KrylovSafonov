# Every-output conditional velocity concentration and a fractional Fourier frame

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: auxiliary consequence of inherited actual-law concentration and the current honest-cohort moment lemma. It retains the natural spatial blur. A nonlinear terminal-lag frame or unsmoothed spatial estimate is not proved.

## F1. Exact inputs and novelty boundary

The complete original-law projection theorem PTC was read: `research/2026-10-28-continuation/source_power_terminal_projection_concentration.md`, blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`. Its conditional velocity consequence is

    P(|eta.V_(s+a)-b|<=r | F_s)
       <=C min(1,(r/a^(1/sigma))^theta),              (F1)

for a structural theta>0, every unit eta and center b measurable at the birth time, all original predictable increment-even rows, and arbitrary initial tails.

The current Student moment lemma SM, `duality_student_observed_relative_cohort_moments.md`, blob `53de48491cca197fec21a7b1fc1d045650522173`, was also read completely. It retains the SAME actual histories killed at their first mark |w|>R epsilon, not the process conditioned on survival. Its Student likelihood comparison and all-order small-mark moments are the only other inputs.

The complete NGB source `research/2026-10-30-window/scalar_noisy_position_arbitrary_hyperplane_bound.md`, blob `4c9f15064d9f5327c4c54b5ef6d42d48163d9508`, and KCS v2 `research/2026-11-16-evening-continuation/notes/native_last_large_mark_conditional_velocity_spread.md`, blob `0122ccf44a308c0f833da3ceb8aa4bbbf0fd6cf9`, were read. NGB already gives arbitrary-observed-normal power slab estimates globally at the same intrinsic scale. KCS gives every-output covariance floors for its full natural law. The statement below instead gives an EVERY-OUTPUT scalar power slab bound in the honest ORIGINAL killed-cohort Student scope, and then an L2-label Fourier frame. The intrinsic scale itself is inherited.

## F2. Honest cohort and output density

Use SM's setup. The original birth cohort at time s has mass M and

    |V_s-v_*|<=epsilon,   h=epsilon^sigma,
    tau=first actual mark after s with |w|>R epsilon,
    Xi_t=X_t-(t-s)v_*,   delta=L h epsilon.

The original upper and lower stable bounds hold. Let t-s be between eta_0 h and h, where eta_0>0 is fixed. Observe Xi_t through

    Q_(delta,a)=P_delta*G_(2aI),  a>=0,
    P_delta(x)=c delta^(-d)(1+|x|^2/delta^2)^(-N/2), N>d.

Write rho_(t,a)(y) for the output density of the ALIVE measure. SM proves, at every birth history and for each finite exponent p,

    E[1_(t<tau)(Q_(delta,a)(y-Xi_t)/Q_(delta,a)(y-X_s))^p | F_s]
                                                         <=C_p, (F2)

and

    E[1_(t<tau)Q_(delta,a)(y-Xi_t)|F_s]
                              >=c_* Q_(delta,a)(y-X_s). (F3)

For clarity, F2 follows directly from the polynomial translation bound and the finite moments of the same small-mark maximal martingale: on alive paths |Xi_t-X_s|/delta is at most L^(-1)[1+sup|M_small|/epsilon]. The constants are uniform in all output y, additional heat a, original birth positions, and the cohort mass.

## F3. A scalar slab bound at every output

Let eta(y) be any Borel unit normal and b(y) any Borel scalar center. For each fixed y these are fixed parameters in F1. Holder with exponent p>1, applied BEFORE normalization and conditional on F_s, yields

    E[1_(t<tau)1_(|eta(y).V_t-b(y)|<=r)
                              Q_(delta,a)(y-Xi_t)|F_s]
       <=C_p Q_(delta,a)(y-X_s)
                         min(1,(r/epsilon)^[theta(1-1/p)]). (F4)

Indeed F1 bounds the probability of the slab for the FULL original continuation, which is an upper bound sufficient for the killed subset; F2 bounds the p-th moment of its likelihood. Neither independence of the two events nor a future-survival compensator is asserted.

Integrating the actual birth cohort and dividing by the pointwise lower density F3 gives, for every y,

    nu_y{|eta(y).V-b(y)|<=r}
         <=C_gamma min(1,(r/epsilon)^gamma),
    any 0<gamma<theta,                                (F5)

where nu_y is the conditional velocity law of the alive Student/heat-observed cohort. The denominator is positive and carries its actual mass. No small output-region probability is divided out. The constants may depend on gamma,eta_0,R,L,N and the structural tuple, but not on epsilon,y,a or M.

The pointwise statement automatically permits every nonnegative output weight A(y), with the SAME relative right-hand mass integral int A rho. In particular density-dependent weights and entirely measurable posterior normal fields do not require a separate rare-cohort argument.

For 0<zeta<gamma, integration of the slab tail also gives

    sup_(|eta|=1,b) int |eta.V-b|^(-zeta)nu_y(dV)
                                             <=C epsilon^(-zeta). (F6)

This is a scalar negative-distance moment; it does not assert a conditional velocity density.

## F4. A directional Fourier frame with the correct label norm

Fix y and a unit eta, and let B be any square-integrable label on the conditional alive history/velocity space. It may depend on hidden history; conditional expectation given V gives the same Fourier transform and only decreases its L2 norm. For every frequency cutoff K>0,

    int_R exp(-xi^2/K^2)
            |int B exp(-i xi eta.V)dnu_y|^2 dxi
       <=C K min(1,(K epsilon)^(-gamma)) int |B|^2dnu_y. (F7)

To prove this, Gaussian Fourier inversion makes the left side

    c K int int B(V)conj(B(V'))
                     exp(-K^2|eta.(V-V')|^2/4)dnu_y dnu_y'.

The absolute row integral of its kernel is bounded by

    C K min(1,(K epsilon)^(-gamma)),

uniformly in V, by F5 and an annular or layer-cake decomposition of the Gaussian. The same bound holds for the column integral. Schur's inequality on L2(nu_y) gives F7, including the actual label L2 norm. A bound only for |B|<=1 would not supply this operator statement.

Thus the Gaussian directional Plancherel factor used by the reference-law ABR proof has a fractional substitute in this conditional cohort setting: at high frequency the norm gains K^(-gamma) over the trivial K bound. It does not require a Gaussian conditional velocity law.

## F5. What remains to use this in a clock rectangle

ABR/GPR vary the terminal projection X+rV while keeping the actual current coefficient label fixed. F7 holds after the specified Student position observation; its conditional prior nu_y, and its denominator rho_y, change when that forecast parameter changes. Consequently F7 is not already a frame estimate for the nonlinear posterior coefficient potential int |n_r|^2/p_r. Replacing that moving denominator by a fixed one requires a proved relative comparison on the same actual cohort.

The base spatial blur delta=L h epsilon remains present, and the cohort has a true elapsed-age buffer eta_0 h. Repeating fresh cohorts produces their genuine birth faces and killing sources. No unsmoothing, Markov restart of a future-conditioned law, or uniform physical rectangle is inferred.

A concrete next step is to combine F7 with a relative comparison for the moving forecast observation on this SAME short cohort, retaining its original label and source. Merely substituting the global PTC bound for the conditional statement would lose the operator estimate needed for that attempt.
