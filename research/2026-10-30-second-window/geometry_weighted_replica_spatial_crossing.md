# Weighted full-replica spatial crossing

Date: 2026-10-30. Author: `/root/clock_replica_regularization`.
Status: complete extension of FSC under its stated common-clock
hypotheses. The actual infinite-activity same-law construction remains
an independently supplied interface.

Source: `geometry_full_replica_spatial_crossing.md` (FSC, Git blob
`5eccf01dfd8c14c43888511249f7ce8301c67f49`). This note changes the
inverse-velocity weight while retaining the exact full-position test.

## WSC1. Statement

Write `n=d(N-1)`, `Y=PX`, `U=PV`, and
`R_epsilon=(epsilon^2+|U|^2)^(1/2)`. Let beta>0 satisfy

    n l^2>=2(beta+2)L^2.                                (WSC1)

In particular beta<n, since l<=L. For `0<t_*<T` and r>0, the actual
finite-cutoff GTC law obeys

    E integral_(t_*)^T 1_(|Y_t|<=r)
            |U_t|^2/R_epsilon(U_t)^(beta+1) dt
       <=C_(N,beta) r t_*^(-beta/sigma),                 (WSC2)

whenever `epsilon^2>=n delta`, with delta the clock cutoff.
For a justified infinite-activity actual law, decreasing epsilon gives

    E integral_(t_*)^T 1_(|Y_t|<=r)|U_t|^(1-beta)dt
       <=C_(N,beta) r t_*^(-beta/sigma).                 (WSC3)

The zero-velocity event has zero physical-time occupation by GTC's
positive inverse moment. Its value in the integrand is consequently
irrelevant. Formula WSC3 particularly strengthens FSC's estimate when
beta>1 and the replica velocities are close.

## WSC2. Pointwise jump estimate

For |b|<=1 put

    h_(epsilon,b,beta)(u)=b.u/R_epsilon(u)^(beta+1).

Under the full projected stable upper kernel from FSC2,

    |L_joint h_(epsilon,b,beta)(u)|
       <=C_(N,beta)R_epsilon(u)^(-beta-sigma).           (WSC4)

The proof is FSC2 with degree -beta in place of degree -1. If
R=R_epsilon(u), the Hessian on |z|<=R/2 is bounded by
`C_beta R^(-beta-2)`. The centered small-jump integral is therefore
at most C R^(-beta-sigma). On |z|>R/2 use
`|h(u)|<=R^(-beta)` and `|h(u+z)|<=|u+z|^(-beta)`.
Near u+z=0 the relevant integral is bounded by

    C R^(-n-sigma) integral_(|y|<=R/4)|y|^(-beta)dy
       <=C_(N,beta)R^(-beta-sigma),

because beta<n. Away from that region the same bound follows from
the stable tail mass. All constants are uniform in epsilon and b.

## WSC3. The favorable corrector and all transport terms

Take the same convex `psi_r(Y)=sqrt(r^2+|Y|^2)` as in FSC and set

    H_(epsilon,r,beta)
       =-U.grad psi_r(Y)/R_epsilon(U)^(beta+1).

The physical transport derivative is exactly

    U.grad_Y H_(epsilon,r,beta)
       =-[U^T D^2 psi_r(Y)U]/R_epsilon(U)^(beta+1)
       <=-[2^(-3/2)/r]1_(|Y|<=r)
                                      |U|^2/R_epsilon^(beta+1).

GTC5 and WSC1 give

    L_joint R_epsilon^(-beta)
       <=-c_beta n^(sigma/2)R_epsilon^(-beta-sigma).

Thus, for a fixed sufficiently large K depending on N,beta and the
structural constants,

    Phi=K R_epsilon^(-beta)+H_(epsilon,r,beta)

is nonnegative, lies between `(K-1)R_epsilon^(-beta)` and
`(K+1)R_epsilon^(-beta)`, and satisfies the desired full-generator
inequality with the displayed negative transport term. For a finite
cutoff the GTC inequality holds under `epsilon^2>=n delta`; the
absolute upper bound WSC4 is unchanged.

Bounded-test Dynkin, the nonnegative terminal Phi, and GTC's
deterministic-time inverse moment yield WSC2. For an identified
infinite-activity actual law, monotone convergence in epsilon and
the zero-occupation property of U=0 give WSC3.

## WSC4. Scope

This estimate is spatially localized and heavily penalizes small
velocity spread when beta>1. It does not estimate the conditional
velocity distribution at a fixed position. Applying it to the PSH
hyperplane requires a quantitative relation between simultaneous
spatial localization and the relevant velocity spread; that relation
has not been supplied here.

The spatial power on the right is still r. Replacing psi_r by a more
singular nonconvex radial function introduces both an unbounded
endpoint gradient and a positive radial transport contribution.
Neither is paid by WSC3. An improvement in the spatial exponent needs
an additional argument rather than a substitution in this formula.
