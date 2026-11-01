# A-insertion may change future Gaussian covariances

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: auxiliary proof, independent audit pending. This extends the
additive calibration but still excludes dependence on past non-A
Gaussian innovations. It does not resolve the unrestricted target.

## HCG1. A precise class with a genuinely changed future row

Retain SDE1's non-A clock `omega={(r_j,q_j)}` with stable lower small-q
intensity and finite upper q cutoff. Let A event times be an independent
rate-`kappa` Poisson process. Use independent random seeds for its
marks and independent standard Gaussian vectors `xi_j` for all non-A
marks. An arbitrary initial phase law is independent of future noises.

The A increment at each A event is any causal measurable function of
the initial state, the past clock configuration, the past A events and
their seeds, and its fresh A seed. Require a uniform conditional bound

    E[|w_A|^2 | the permitted incoming information]<=M_A. (HCG1)

This is a uniform bound on the mark kernel for every permitted
incoming history used by either schedule (or almost everywhere on
their actual Palm disintegrations). It is not merely a bound stated
on original-law histories with arbitrary undefined values elsewhere.

In particular the A rule does NOT depend on the non-A Gaussian
innovations `xi_j`. The non-A increment at `(r_j,q_j)` is

    w_j=A_j^(1/2)xi_j,
    lambda_0 q_j I_d<=A_j<=Lambda_0 q_j I_d,              (HCG2)

where the causal matrix `A_j` may depend on the same initial/clock/A
history but is independent of all Gaussian innovations. Matrices may
change at every non-A event and may respond arbitrarily to A events.
Position is the actual integral of velocity. Finite total q and HCG2
give a well-defined conditional Gaussian martingale sum.

An inserted A event generally changes later A increments and every
later covariance matrix. Thus its endpoint is NOT the old endpoint
translated by just `((t-r)w,w)`. Nevertheless the actual Palm gate
APG6 holds, with the same complete non-A clock observed, and hence
the accepted-source entropy is bounded uniformly in h, including
the initial physical-time edge.

## HCG2. Compare actual insertion and original evolution on one latent space

Fix `omega`, initial state, all ordinary A times/seeds, an insertion
time `r<=t`, and one fresh insertion seed. Run the original and
inserted causal A/covariance schedules with these same inputs.
The original schedule ignores the extra insertion seed. Let their
conditional endpoint Gaussian laws be

    N(m,S),  N(m',S').

The means contain the initial free transport and all A jumps. The
covariances contain all non-A Gaussian jumps. With

    S_0=sum_(r_j<=t)q_j L_(t-r_j)L_(t-r_j)^T,

both obey

    lambda_0 S_0<=S,S'<=Lambda_0 S_0.                   (HCG3)

In particular their ratio is uniformly positive definite. Writing
`k=2d`, the Gaussian covariance-only relative entropy is at most

    (1/2)[tr(S^(-1)S')-k+log(det S/det S')]
                    <=C_(d,lambda_0,Lambda_0).           (HCG4)

This is a comparison of the two ACTUAL conditional endpoint laws.
It does not replace either evolving law by an unconditional reference.

## HCG3. Subsequent A-mark changes still have a lag-squared spatial cost

Write `Delta m=(Delta X,Delta V)`. Before `r` the schedules agree by
causality. If there are n ordinary A events in `(r,t]`, their marks
can differ between the two schedules, but

    |Delta X|^2
      <=(t-r)^2(n+1)
              [|w_insert|^2+sum_future |w_j'-w_j|^2],
    |Delta V|^2
      <=(n+1)[|w_insert|^2+sum_future |w_j'-w_j|^2].      (HCG5)

Conditioning on the A event times and `omega` preserves the uniform
mark second-moment bound, because the fresh mark seeds are independent
and neither rule uses future event times. For a pair of coupled marks,
`E|w_j'-w_j|^2<=4 M_A`. Hence, after averaging all seeds and initial
data and the Poisson number of future A events,

    E[|Delta X|^2 | omega,r,t]<=C_(M_A,kappa,T)(t-r)^2,
    E[|Delta V|^2 | omega,r,t]<=C_(M_A,kappa,T).           (HCG6)

The constant is uniform in the arbitrary initial law and all allowed
schedule functions. No initial phase moment occurs because its
contribution to the two means cancels.

## HCG4. Keep rational velocity noise and pay both covariance and mean

Use RDG's independent rational current-velocity noise `U~p_R`. On
the latent comparison space translate the inserted endpoint Gaussian
mean only by `(Delta X,0)` and shift the rational noise by `Delta V`.
Equivalently compare the joint laws

    [N(m'+(0,-Delta V),S'), p_R(. -Delta V)]
            and [N(m,S),p_R].

Their sums have exactly the observed inserted and original endpoints.
Their relative entropy is bounded by

    C_(d,lambda_0,Lambda_0)
      +(1/2)Delta X^T(S^(-1))_(xx)Delta X
      +L_R |Delta V|.                                  (HCG7)

By HCG3, `S^(-1)<=lambda_0^(-1)S_0^(-1)`. Since `S_0` depends
only on the retained non-A clock, HCG6 can be used before averaging
that clock. The scaled inverse-clock bound STE2 yields

    E_omega KL(Palm_(r,t,R)^omega || P_(t,R)^omega)
       <=C_R+C_T(t-r)^2 t^(-2-1/alpha).                 (HCG8)

To justify the comparison of marginal endpoint laws, give the original
law the SAME auxiliary insertion seed on its latent space and then
forget all latent variables. Original endpoint distribution is
unchanged. The inserted endpoint uses the genuinely recomputed schedule.
Convexity/marginalization of relative entropy then proves HCG8.

## HCG5. Average insertion age and close the initial edge

Average HCG8 with the actual exponential A-Palm age law. Multiplication
by `c_h(t)=(kappa/2)(1-exp(-t/h))` gives, using STE5,

    E_omega[c_h(t)KL(Q_(h,t)^omega||P_t^omega)]
       <=C_R+C_T h^2 t^(-2-1/alpha).                   (HCG9)

On `[delta,T]`, this costs `C_R T+C h^2 delta^(-1-1/alpha)`.
On `[0,delta]`, use the universal actual Poisson bound APG8, not an
accepted-weight cap for the unweighted Palm count. For `0<t<=h`,
`c_h(t)<=kappa t/(2h)` and APG8 is at most `C+log(1/t)`; this
integrates to `C h(1+log(1/h))`. For `h<=t<=delta`, APG8 is at
most `C_T+log(1/h)` and `c_h<=kappa/2`.

Choose `delta=h^(alpha/(1+alpha))`. The full APG6 integral is bounded
by

    C_(R,T)+C_T h^(alpha/(1+alpha))(1+log(1/h))+C_T h.    (HCG10)

APG5 now bounds the entropy of every accepted recent population.
Together with RDG's actual source-escape assumptions this excludes
that source package for the whole HCG class.

## HCG6. What this removes and what it does not

HCG removes the exact-translation requirement for A insertion: the
future covariance row and finite-A increment rules may change after
the inserted event, and their actual change is explicitly paid.
The uniform covariance comparability costs only a dimension/contrast
constant; the lag-squared spatial mean cost is retained.

The remaining decisive restriction is conditional Gaussianity. The
non-A covariance schedule must not use the non-A Gaussian innovations.
If `A_j` depends on earlier Gaussian endpoints, conditioning on the
schedule does not leave independent standard Gaussian innovations;
the endpoint need not be Gaussian with the displayed covariance.
Treating its bracket as a conditional covariance would invalidate
HCG2. The unrestricted target permits precisely such dependence.
