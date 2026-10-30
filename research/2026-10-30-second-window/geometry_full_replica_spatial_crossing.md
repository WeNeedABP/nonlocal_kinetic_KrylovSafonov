# A full-replica spatial crossing estimate under the common clock

Date: 2026-10-30. Author: `/root/clock_replica_regularization`.
Status: complete generator calculation under the explicitly listed
common-clock hypotheses. An actual infinite-activity same-law coupling
must be supplied independently. The consequence is a small positive
spatial energy exponent, not spatial absolute continuity.

This revisits the missing localization in
`../../normalized_multicopy_rank_20261025.md` (NMR, Git blob
`c111b261cdae0ae4e7bd1db5bd734fb2db93b8d8`). Independent coordinate-stable
jumps have the line-alignment obstruction recorded in NMR3. The
full-dimensional GTC common-clock kernel has a different geometry:
its projected velocity kernel is comparable to an n-dimensional stable
kernel, and its radial inverse spread has a pointwise favorable sign.

## FSC1. Explicit hypotheses

Use N common-clock GTC replicas, set `n=d(N-1)`, and let

    Y=P(X_1,...,X_N),           U=P(V_1,...,V_N),
    R_epsilon=(epsilon^2+|U|^2)^(1/2).

Assume n>1 and `n l^2>=6L^2`. GTC5 at beta=1 gives

    L_joint R_epsilon^(-1)
       <=-c n^(sigma/2)R_epsilon^(-1-sigma).             (FSC1)

We also use the projected-kernel upper bound

    M_P(dz)<=C_N |z|^(-n-sigma)dz.                       (FSC2)

For completeness, FSC2 follows directly from GTC12. Each endpoint
density `k_i(w_i)g_(Q_i(q))(w_i)/a_i(Q_i(q))` is bounded above by
`C q^(-d/2)exp(-c|w_i|^2/q)` since Q_i(q) is structurally comparable
to q. Its product is bounded by
`C_N q^(-Nd/2)exp(-c|w|^2/q)`. Integration against
`q^(-1-sigma/2)dq` gives `C_N|w|^(-Nd-sigma)`. Integrating in the
d-dimensional kernel of P gives FSC2. Individual sign symmetry implies
central symmetry of the projected kernel. No source--receiver symmetry
is used.

For a finite clock cutoff, FSC2 remains valid as an upper bound, and
FSC1 holds when `epsilon^2>=n delta`, where delta is the clock cutoff.

## FSC2. A uniform jump bound for the normalized linear current

For any vector b with |b|<=1, let

    h_(epsilon,b)(u)=b.u/(epsilon^2+|u|^2).

The projected stable upper bound and central symmetry imply

    |L_joint h_(epsilon,b)(u)|
          <=C_N R_epsilon(u)^(-1-sigma),                (FSC3)

uniformly in epsilon, b, u, and the frozen row. Here is the complete
scaling argument. Put R=(epsilon^2+|u|^2)^(1/2). On |z|<=R/2,
the centered second difference is bounded by
`C |z|^2 R^(-3)`: throughout that segment
`epsilon^2+|u+tz|^2>=c R^2`, and the Hessian is at most CR^(-3).
Its stable integral is at most C R^(-1-sigma).

For |z|>R/2, the value at u is at most R^(-1). For the translated
value use `|h_(epsilon,b)(u+z)|<=|u+z|^(-1)`. On
`|u+z|<=R/4`, one has |z| comparable to R, so its integral is

    <=C R^(-n-sigma) integral_(|y|<=R/4)|y|^(-1)dy
    <=C R^(-1-sigma),

which is finite precisely because n>1. On the remaining region,
`|u+z|^(-1)<=4/R`, and the tail mass is at most C R^(-sigma).
The same argument applies to the other translated value. This proves
FSC3 without an inverse moment of the other N-1 coordinates and without
the invalid coordinate-line radial sign from NMR3.

## FSC3. A convex test localizes every replica position at once

For a spatial radius r>0 use the globally convex function

    psi_r(y)=(r^2+|y|^2)^(1/2).

It satisfies

    |grad psi_r|<=1,
    D^2 psi_r>=0,
    D^2 psi_r >=(2^(-3/2)/r)I  on |y|<=r.

Define the normalized current

    H_(epsilon,r)(Y,U)
       =-U.grad psi_r(Y)/(epsilon^2+|U|^2).

The exact physical transport derivative is

    U.grad_Y H_(epsilon,r)
       =-[U^T D^2 psi_r(Y)U]/(epsilon^2+|U|^2)
       <=-[2^(-3/2)/r]1_(|Y|<=r)
                                  |U|^2/(epsilon^2+|U|^2).
                                                               (FSC4)

At each fixed Y, FSC3 applies with `b=-grad psi_r(Y)`. Hence
`|L_joint H_(epsilon,r)|<=C_N R_epsilon^(-1-sigma)`, with a
constant independent of r. Select a fixed K large enough that

    K>=2,       K c n^(sigma/2)>=C_N,

and set

    Phi_(epsilon,r)=K R_epsilon^(-1)+H_(epsilon,r).

Then

    0<=(K-1)R_epsilon^(-1)<=Phi_(epsilon,r)
                              <=(K+1)R_epsilon^(-1),

and FSC1--4 give the POINTWISE full-generator inequality

    (U.grad_Y+L_joint)Phi_(epsilon,r)
       <=-[2^(-3/2)/r]1_(|Y|<=r)
                                  |U|^2/(epsilon^2+|U|^2).
                                                               (FSC5)

There are no omitted localization terms. The globally convex psi_r
itself localizes the entire replica-position spread, and all remaining
transport production is nonpositive. The positive inverse-spread
corrector pays the whole absolute jump error.

## FSC4. Occupation small balls and the conditional consequence

Fix 0<t_*<T. Bounded-test Dynkin and the nonnegative terminal value in
FSC5 give

    E integral_(t_*)^T 1_(|Y_t|<=r)
                        |U_t|^2/(epsilon^2+|U_t|^2)dt
       <=C_N r E R_epsilon(U_(t_*))^(-1)
       <=C_(N,t_*) r.                                  (FSC6)

The last inequality is GTC19 at beta=1. It is uniform in r, in the
initial law, and in every finite clock cutoff satisfying
`epsilon^2>=n delta`. At fixed epsilon the test, its physical drift,
and its jump generator are bounded; no endpoint inverse moment at a
random localization time is needed.

If the actual infinite-activity common-clock coupling has been
justified, decrease epsilon to zero in FSC6. GTC's inverse moment at
each deterministic positive time implies `P(U_t=0)=0`. Fubini and
monotone convergence therefore give

    E integral_(t_*)^T 1_(|PX_t|<=r)dt <=C_(N,t_*) r.     (FSC7)

Alternatively, suitable weak path/occupation limits of the finite
cutoff can pass the same inequality by first keeping epsilon fixed
and testing continuous functions supported in |Y|<r; this statement
does not identify the limiting original martingale problem.

Under a justified conditional iid construction, write rho_(C,t) for
the conditional position law given the complete common clock C.
If N samples all lie within r of their first sample, then
`|PX|<=sqrt(N)r`. Thus FSC7 implies

    E_C integral_(t_*)^T integral
              rho_(C,t)(B(x,r))^(N-1) rho_(C,t)(dx)dt
       <=C r.                                           (FSC8)

Jensen on the finite measure `dP(C) dt rho_(C,t)(dx)` gives

    E_C integral_(t_*)^T integral
              rho_(C,t)(B(x,r)) rho_(C,t)(dx)dt
       <=C r^(1/(N-1)).                                  (FSC9)

Consequently the conditional spatial pair energy is integrable over
clock and physical time at every exponent

    0<gamma<1/(N-1).

This is a genuine spatial consequence of the common-clock geometry.
It does not condition velocities on an exact common position, and it
does not turn that conditional distribution into the unconditional
replica distribution.

## FSC5. Why the target remains open

The exponent in FSC9 is positive but generally small. Finite Riesz
energy at a positive exponent permits singular measures; it is not
uniform integrability relative to Lebesgue measure. For example,
classical Cantor-type probability measures can have positive finite
energy and still be supported on Lebesgue-null sets.

At the deterministic-test level, bounded-gradient convexity supplies
curvature of size r^(-1) on a ball of radius r. It does not supply
r^(-n) curvature there with the same endpoint bound. Obtaining an
L^p spatial density from this method would require a further estimate
on directional velocity distribution, a suitable determinant/convex
potential argument, or another mechanism paying the larger spatial
concentration cost. The exact singular-base and immutable-label
obligations in the checkpoint therefore remain unresolved.
