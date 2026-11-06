# Killed spatial overlap reduction with no exit-probability floor

Date: 2026-10-26. Author: `/root`.
Status: direct corollary of SPE and the already established RV6 algebra;
separate review requested. No lower overlap or target estimate is proved.

Inputs: `stopped_record_posterior_energy_20261026b.md` (SPE,
Git42e8cdb0b4034dbeb510aa53923073a3a79aae5b), its parent reconstruction,
and `relative_variance.md`, especially RV3/RV6. This is the old
variance/overlap algebra on the new stopped interface, not a claim that
the algebra itself is new. The gain is the absence of exit and velocity
tail floors in its near-extremal application.

## KSO1. Conventions

Use SPE's two distinct deterministic initial atoms with equiprobable
binary label I, common original SCI phase law, and first velocity exit
rho from B_R. Let

    mu_i,r^x(A)=P(Y_r in A, r<rho | I=i),  i=0,1,
    nu_r=(mu_0,r^x+mu_1,r^x)/2.

Each mu_i is a SUBprobability because of killing, but its normalization
is conditional on the initial label, not on survival. Define its common
spatial mass

    O_r=int min(dmu_0,r^x,dmu_1,r^x).

The minimum is defined using any common dominating measure. The full
live phase law p_r has spatial projection nu_r. Its canonical posterior
is eta_r(y,v)=P(I=1 | Y_r=y,V_r=v,r<rho). Let pi_(r,y) be the conditional
velocity probability under this live law and put

    beta_r(y)=int eta_r(y,v) pi_(r,y)(dv),
    V_r=int nu_r(dy) Var_(pi_(r,y))(eta_r(y,.)).

The notation V_r here denotes a nonnegative variance integral, not the
velocity process; it is used only inside this note. Zero-mass fibers
are irrelevant. Define D_r=R(0)-R(r) for the FULL absorbing-record
observation. SPE proves D_r<=delta and integral_0^T E_r dr<=delta, where

    E_r=int p_r(dy,dv) int_(B_R)
          K(r,y,v,v'-v)|eta_r(y,v')-eta_r(y,v)|^2 dv'.

## KSO2. Exact fiber algebra and coercivity

Let D_r^live=int p_r eta_r(1-eta_r). The dead component contributes a
nonnegative binary variance too, hence D_r^live<=D_r. Conditional
variance decomposition gives exactly

    D_r^live+V_r=int nu_r(dy) beta_r(y)(1-beta_r(y)).

Moreover dmu_1=2beta dnu and dmu_0=2(1-beta)dnu. Thus

    O_r=2 int min(beta_r,1-beta_r)dnu_r
                   <=4(D_r^live+V_r).                   (KSO2.1)

For H uniform on B_R and each fiber, the variance-minimizing property
gives

    Var_pi(eta)<=int pi(dv) int H(dv')|eta(v')-eta(v)|^2.

Indeed the right side equals Var_pi(eta)+Var_H(eta)
plus the squared difference of their means. Since the FULL SCI kernel
satisfies K>=lambda (2R)^(-d-sigma) between velocities in B_R,

    V_r<=C_R E_r,
    C_R=(2R)^(d+sigma)/(lambda |B_R|)
       =2^(d+sigma) R^sigma/(lambda |B_1|).              (KSO2.2)

KPF/SPE supply the common Lebesgue representative for every receiving
velocity. No prior velocity density bound or invariant weight is used.
There is no outside-velocity tail because all live velocities are in B_R.

Integration of (KSO2.1)--(KSO2.2) now proves

    integral_0^T O_r dr<=4(T+C_R)delta.                  (KSO2.3)

If instead branch laws include the factor P(I=i)=1/2, their common mass
is O_r/2, and the corresponding constant is 2(T+C_R).
This states both conventions explicitly.

## KSO3. Exact remaining lower bound

A structural estimate integral_0^T O_r dr>=o>0 for the actual two killed
spatial laws from the relevant sufficiently close interior initial
phases would imply delta>=o/[4(T+C_R)]. It would give the desired
near-extremal exclusion after the existing original PDE normalization
and consistency choices. Turning that exclusion into the complete
target estimate would still require its stated oscillation/scaling
bridge.

The upper bound KSO2.3 is now unconditional on this explicit SCI
interface. Its LOWER overlap premise is not proved. Individual survival
can be made large by short-time maximal bounds, but large surviving
masses need not overlap. Fixed-clock focusing and weak proximity neither
establish nor refute this integrated two-law lower bound.

The estimate concerns the SAME common phase kernel and its actual
killing rule. It does not allow separate hidden-label kernels, a
label-dependent continuation, or resetting a new lifetime at each birth.
Those changes would require different comparisons.
