# The critical weak velocity tail after time-collapsed streaming

Date: 3 November 2026. Author: `/root`.
Status: complete auxiliary derivation; independent audit requested.
The actual original process is unchanged. This is an endpoint refinement
of LVM, not an estimate for arbitrary physical-time-dependent tests and
not a resolution of the unrestricted Holder problem.

## VCW1. Statement

Let X'=V in one dimension on [0,T]. Assume V is cadlag, has no
continuous martingale part or symmetric-truncation drift, and has an
actual predictable increment-even jump row bounded above by

    Lambda |w|^(-1-sigma) dw dt,       0<sigma<2.

No lower bound, Markov property, coefficient regularity, position
moment, or independence of the initial position is needed. Suppose
|V_0|<=B almost surely. There is C=C(sigma,Lambda,T), with the harmless
choice of one fixed cutoff included, such that for every R>=4B+1 and
every Borel set A of finite Lebesgue measure,

    E integral_0^T |V_t| 1_(|V_t|>=R) 1_A(X_t)dt
                                      <= C R^(-sigma)|A|,       (VCW1)
    E integral_0^T 1_(|V_t|>=R) 1_A(X_t)dt
                                      <= C R^(-1-sigma)|A|.     (VCW2)

The first constant can be taken proportional to T for fixed sigma
and Lambda. Both inequalities hold for the full original tail, including
sigma<=1. In particular the time-collapsed high-velocity conditional
measure has the exact WEAK critical exponent 1+sigma. A strong moment
at that exponent is not asserted.

The same conclusions hold conditionally after a genuine stopping time
on a remaining interval of length at most T, whenever the starting
velocity is bounded by B. They are uniform in the starting position and
the incoming history. Genuine stopping at an additional exit only
reduces the positive occupation on the left.

## VCW2. A scaled odd cutoff has a uniformly bounded generator

Fix a smooth odd nondecreasing function chi with

    chi(v)=0 for |v|<=1/2,       chi(v)=sgn(v) for |v|>=1.

Set psi_R(v)=R^sigma chi(v/R). Its even-row generator satisfies

    |L_t psi_R(v)|<=C Lambda                           (VCW3)

at every state, uniformly in R and v. Indeed

    |delta_w^2 psi_R(v)|
             <=C min(R^(sigma-2)|w|^2,R^sigma).

The stable integrals on |w|<=R and |w|>R are respectively bounded by
C R^(sigma-2)R^(2-sigma) and C R^sigma R^(-sigma).
Evenness is used before estimating the small marks. No derivative of
the actual row is taken.

Also v psi_R(v)>=0 everywhere, and

    v psi_R(v)=R^sigma |v|       when |v|>=R.           (VCW4)

The actual upper-row maximal estimate gives

    P(sup_(t<=T)|V_t|>=R/2)<=C Lambda T R^(-sigma),
                         R>=4B+1.                    (VCW5)

For clarity, this estimate follows by splitting marks at a fixed
multiple of R. The probability of a large mark is at most its
compensator C Lambda T R^(-sigma). The compensated small-mark process
has bracket at most C Lambda T R^(2-sigma); the martingale maximal
inequality pays its displacement of order R. Symmetric truncation
introduces no drift. This argument is conditional on an arbitrary
past and requires no global first moment of V.

Since psi_R vanishes below R/2, VCW5 yields

    E sup_(t<=T)|psi_R(V_t)|<=C Lambda T.               (VCW6)

It pays endpoints at arbitrary localizing stopping times, not merely
the deterministic terminal time. The initial value psi_R(V_0) is zero
under the displayed threshold for R.

## VCW3. Product Ito and the endpoint occupation measure

For nonnegative smooth compactly supported phi, define its bounded
primitive F(x)=integral_(-infinity)^x phi(y)dy. Thus
0<=F<=||phi||_1. Localize the product formula at stopping times T_n
increasing to T, so the stochastic integral has expectation zero:

    E integral_0^(T_n) phi(X_t)V_t psi_R(V_t)dt
      =E[F(X_(T_n))psi_R(V_(T_n))-F(X_0)psi_R(V_0)]
           -E integral_0^(T_n) F(X_t)L_t psi_R(V_t)dt. (VCW7)

X is continuous and has finite variation on each individual finite
path interval, so there is no product jump or bracket term involving
F(X). For each fixed R the velocity test is bounded and smooth. One
may additionally stop on bounded phase sets before writing the formula;
VCW3 and VCW6 give the same bound independent of those stops.

The right side has absolute value at most C Lambda T ||phi||_1. The
left side is nonnegative. Fatou and VCW4 therefore give

    E integral_0^T phi(X_t)|V_t|1_(|V_t|>=R)dt
                              <=C R^(-sigma)||phi||_1. (VCW8)

This argument establishes the integrability it uses; a first velocity
moment is not assumed in advance. The positive Radon measure in x on
the left is consequently dominated by C R^(-sigma) dx. Approximation
of Borel sets proves VCW1. Division by R proves VCW2. A countable
rational or dyadic set of radii, followed by monotonicity, makes all
tail inequalities simultaneous for a density version when desired.

## VCW4. Useful precise consequences

For any 0<p<1+sigma, integrating VCW2 in R recovers the high-velocity
strong moment with its explicit endpoint loss:

    E integral_0^T |V_t|^p 1_(|V_t|>=R_0)1_A(X_t)dt
       <= C |A| R_0^(p-1-sigma)
                         [1+p/(1+sigma-p)],           (VCW9)

where R_0>=4B+1. More generally an increasing absolutely continuous
weight Phi has the bound obtained by integrating
Phi'(R) R^(-1-sigma). In particular the critical logarithmic moment

    E integral_0^T [|V_t|^(1+sigma)
          / log(e+|V_t|)^(1+epsilon)]
             1_(|V_t|>=R_0)1_A(X_t)dt <=C_epsilon |A| (VCW10)

is finite for every fixed epsilon>0. Adjusting a bounded initial
portion of the weight does not affect this claim.

In dimension d, each coordinate projection retains an even scalar
upper row with constant C_(d,sigma)Lambda. Applying VCW1--2 coordinate
by coordinate gives, for Q>=1 and R above a structural multiple of B,

    E integral_0^T 1_(|X_t|<=Q, |V_t|>=R)dt
                                      <=C Q R^(-1-sigma),       (VCW11)
    E integral_0^T |V_t|1_(|X_t|<=Q, |V_t|>=R)dt
                                      <=C Q R^(-sigma).         (VCW12)

Use |X|<=Q implies |X_j|<=Q, and the elementary comparison of a vector
tail with the finitely many coordinate tails at R/sqrt(d). These
bounds have a linear Q cost because only a scalar coordinate interval
is tested; no d-dimensional density is inferred.

For any fixed independent spatial observation noise G_h^x, the same
two bounds hold with |X_t+G_h^x|<=Q in place of |X_t|<=Q, uniformly
over its law. In each coordinate, convolve the already time-collapsed
tail measure with the probability marginal of G_h^x and integrate
over [-Q,Q]. The time-independent noise law is essential to this
argument. It does not justify testing an arbitrary moving set.

The full observed-velocity endpoint additionally needs the conditional
copy tail. It is treated separately in the companion copy note; it
does not follow from the unconditional sigma-stable velocity tail.

## VCW5. Why this does not produce the missing spacetime density

Every spatial test above is independent of physical time. With F(t,x)
the product formula has the additional term

                 E integral partial_t F(t,X_t)psi_R(V_t)dt.

VCW1 does not pay that term by an L1(dt dx) norm of partial_x F.
Therefore no arbitrary moving-set occupation estimate, joint spacetime
density, same-source entropy sign, or quantitative communication follows
from these endpoint bounds alone.

## VCW6. Provenance and novelty scope

LVM, `trace_actual_local_velocity_moments.md`, blob
`40797f3c3ec8a4a9f71d73bba2a8ce2d14f80878`, supplies the unbounded
substable odd-test method and the full-row spatial-flux application.
Its tests give strong moments strictly below 1+sigma. The present
scaled FLAT odd cutoff and the stopped maximal estimate give the
critical weak tail directly, without taking a divergent strong-moment
limit. GCO, `../2026-11-01-window/direct_galilean_collapsed_occupation.md`,
`b692a41d14d5a87192345bbba0ab9a31dbc10e64`, is the earlier bounded odd-test
and time-collapsed occupation antecedent. No first claim of collapsed
occupation regularity is made here.

BPT, `../2026-11-01-window/carrier_packing_bellman_subquadratic_pair_trace.md`,
`28148ced4a1c2442c0434694431d5f1527fc4dad`, already proves the all-order
subquadratic pair-crossing estimate using a lower stable floor. VCW
does not rebrand that result: it concerns an upper-row high-velocity
endpoint, needs no lower floor, and has no position moment. The full
unrestricted Holder target remains unresolved.

## VCW7. The strong critical moment already fails for the additive row

Take the constant isotropic stable velocity row, start at (X,V)=(0,0),
and set X_t=integral_0^t V_s ds. Its density is the reflected version of
the additive copy checked in CVM2. That exact two-sided kernel profile
implies, for EVERY t>0 and x,

    integral |v|^(1+sigma) k_t(x,v)dv=infinity.        (VCW13)

Consequently every spatial open set of positive finite measure and
every positive time interval have infinite corresponding critical
moment, by Tonelli. This actual constant-row example satisfies the
full stable lower and upper bounds. Thus the weak endpoint cannot be
replaced by a strong critical moment, even with bounded initial phase.
It is not a counterexample to the target Holder estimate.

The cited calculation is `trace_additive_copy_conditional_velocity_moments.md`,
CVM1--2: for a fixed x the lower kernel profile is at least
c_x |v|^(-1-d-sigma) at large |v|, whose radial critical moment is the
divergent integral integral dr/r. The physical/reflected spatial sign
does not change the conclusion. This sharpness statement uses an
additive-kernel lower bound only; VCW1--6 used no density theorem for
the arbitrary actual row.
