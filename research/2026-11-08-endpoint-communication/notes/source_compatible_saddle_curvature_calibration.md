# A stationary source-compatible saddle defeats pointwise curvature absorption

Date: 2026-11-08. Author: /root/paired_trace.
Abbreviation: SCC. Status: **WRITTEN SOURCE-COMPATIBLE METHOD CALIBRATION; independent audit requested.**

This is NOT a counterexample to the exact Hölder target. It is a family of bounded smooth classical stationary solutions, with one fixed stable ellipticity tuple and zero original source, for which the pointwise absorption premise used in RVA fails. The family is uniformly C^1 in velocity, and its fan-integrated curvature stays bounded. The result therefore distinguishes a false pointwise bridge from the still-open integrated native bridge.

## 1. One fixed dimension, order and smooth profile family

Fix

    d=2,       sigma=7/4,       beta=3/2.              (SCC1)

Choose a smooth radial cutoff chi with 0<=chi<=1, chi=1 on B_4, and chi=0 outside B_8. For 0<e<=1 define

    F_e(v)=(v_1^2-v_2^2)(|v|^2+e^2)^(-1/4),
    phi_e(v)=chi(v)F_e(v),
    h_e(v)=M+phi_e(v),       M=1+8^(3/2).              (SCC2)

Every h_e is smooth and satisfies 1<=h_e<=2M-1 on the entire velocity domain. Indeed |F_e(v)|<=|v|^(3/2), so the cutoff contribution has absolute value at most 8^(3/2). The profiles are independent of time and position. Every full principal value below exists, and its symmetrized second-difference integral is absolutely convergent at each e>0.

We will construct increment-even rows k_e(v,w) with ONE fixed pair lambda=1 and Lambda_0<infinity, independent of e, for which

    L_{k_e}h_e(v)=0       for every |v|<1.             (SCC3)

Thus the original source is zero on any fixed time strip and any spatial domain. There is no shrinking-strip qualification.

## 2. The local Hessian is a uniformly scaled saddle

Write r=|v|, u=r^2+e^2 and z=r^2/u in [0,1]. For r>0, let c=cos(2theta), s=sin(2theta) and use the radial/tangential orthonormal frame. Direct differentiation gives

    D^2 F_e=2u^(-1/4)
      [ c A(z)             -s(1-z/2) ]
      [ -s(1-z/2)          -c(1+z/4) ],

    A(z)=1-5z/4+5z^2/8.                               (SCC4)

On [0,1], A decreases to A(1)=3/8, and 1-z/2>=1/2. Hence

    det D^2 F_e
      =-4u^(-1/2)[c^2 A(z)(1+z/4)+s^2(1-z/2)^2]
      <=-u^(-1/2)<0.                                 (SCC5)

The operator norm is at most C u^(-1/4), so the positive and negative eigenvalues have magnitudes bounded above and below by fixed multiples of u^(-1/4). At v=0 the direct formula is

    D^2F_e(0)=2e^(-1/2) diag(1,-1),

which has the same property. Since chi=1 on B_4, this exact Hessian calculation applies throughout the source ball B_1 and its fixed small receiving neighborhoods.

In particular, every source in B_1 has both positive and negative second differences on open cones of sufficiently small increments. This fact supplies positivity of the two full curvature integrals; the next section checks uniformity as the field becomes singular.

## 3. The full positive and negative curvatures have bounded ratio

Define for |v|<=1

    P_e(v)=int_R2 (delta_w^2 phi_e(v))_+
                                  |w|^(-2-sigma)dw,
    N_e(v)=int_R2 (delta_w^2 phi_e(v))_-
                                  |w|^(-2-sigma)dw.    (SCC6)

We claim that

    0<P_e(v),N_e(v)<infinity,
    sup_(0<e<=1, |v|<=1)
           max{P_e(v)/N_e(v),N_e(v)/P_e(v)}<infinity.  (SCC7)

Here all receivers, including the cutoff transition and the constant tail of h_e, are included.

### The singular regime

First omit chi. Put ell=sqrt(e^2+|v|^2), y=v/ell and eta=e/ell. Then eta>=0 and eta^2+|y|^2=1, and homogeneity gives

    F_e(v+ell w)=ell^beta F_eta(y+w).

The two uncut curvature integrals therefore scale as

    P_e^uncut(v)=ell^(beta-sigma) P_eta^uncut(y),
    N_e^uncut(v)=ell^(beta-sigma) N_eta^uncut(y).        (SCC8)

The parameter set {eta>=0: eta^2+|y|^2=1} is compact. Allow eta=0 by defining F_0(v)=(v_1^2-v_2^2)|v|^(-1/2), with F_0(0)=0. At every source in this parameter set, the source neighborhood is uniformly away from the joint singularity (eta,y)=(0,0), and SCC4--5 give a uniformly nondegenerate saddle.

The uncut integrals in SCC8 are continuous in (eta,y): for small increments a uniform local C^2 bound gives C|w|^2, and for large increments the bound C(1+|w|)^beta is integrable against the tail because beta<sigma. A possible receiver at the origin when eta=0 is away from the increment singularity and causes no difficulty, since F_eta is jointly continuous and bounded on compact receiving sets. Both signs are strictly positive by the saddle Hessian. Compactness gives constants c_*,C_*>0 with

    c_*<=P_eta^uncut(y),N_eta^uncut(y)<=C_*.            (SCC9)

The cutoff error is uniformly bounded. Indeed phi_e-F_e vanishes on B_4, while |v|<=1, so its nonzero increments have |w|>=3. Its absolute contribution is bounded by

    C int_(|w|>=3)(1+|w|)^beta |w|^(-2-sigma)dw<infinity.

The positive-part map is 1-Lipschitz, and the same is true for the negative part. Thus

    |P_e-P_e^uncut|+|N_e-N_e^uncut|<=C_tail.            (SCC10)

Since beta-sigma=-1/4, the common scaling in SCC8 diverges as ell tends to zero. Equations SCC9--10 give two-sided comparable bounds for P_e and N_e when ell is sufficiently small.

### The remaining compact regime

On ell>=ell_0>0, with 0<=e<=1 and |v|<=1, the cutoff curvature integrals extend continuously to e=0. The incoming source stays away from the cusp, giving a uniform small-increment C^2 bound; elsewhere joint continuity and compact support provide domination. They are strictly positive by SCC4--5 at the source. Compactness gives positive lower and finite upper bounds. This proves SCC7 on the remaining regime and hence everywhere.

The same argument also records the useful upper estimate

    P_e(v)+N_e(v)<=C(e^2+|v|^2)^(-1/8),  |v|<=1.      (SCC11)

The bounded cutoff contribution is absorbed because e^2+|v|^2<=2.

## 4. An exact fixed-contrast original kernel

Choose once

    Lambda_0=max{1, sup_(e,v in SCC7)
                       max(P_e/N_e,N_e/P_e)}<infinity.

For |v|<1 define

    a_e(v)=max{1,N_e(v)/P_e(v)},
    b_e(v)=max{1,P_e(v)/N_e(v)},

    k_e(v,w)=a_e(v) if delta_w^2 phi_e(v)>0,
              b_e(v) if delta_w^2 phi_e(v)<0,
              1      if delta_w^2 phi_e(v)=0.          (SCC12)

This is a measurable row, even in w, with 1<=k_e<=Lambda_0. Define the row to be 1 at source velocities outside B_1 if a global source convention is desired. The exact original kernel in the target notation is

    K_e(t,x,v,v+w)=k_e(v,w)|w|^(-2-sigma).             (SCC13)

Both positive and negative weighted integrals equal max(P_e,N_e). Hence

    L_{k_e}h_e=(1/2)[a_e P_e-b_e N_e]=0

at every admitted source. This proves SCC3. Each f_e(t,x,v)=h_e(v) is therefore a bounded smooth classical solution of the original target equation on Q, with h_source=0, for the ONE tuple

    (d,s,lambda,Lambda)=(2,7/8,1,Lambda_0).

The other nonnegative profile M-phi_e solves the same zero-source equation with the same row, because the operator is linear once that row is fixed. Thus both source signs, and even an exactly constant complementary pair, are available in this calibration. Their complementary height is the fixed number 2M, not a native alpha^(-1) height with uniformly bounded two-color initial seeds.

## 5. Pointwise absorption fails at the interior receiver zero

Swapping v_1 and v_2 reverses phi_e and preserves the radial increment measure and cutoff. At v=0 this gives

    P_e(0)=N_e(0).

For any fixed 0<R<=4 the truncated integrals are also exactly equal. Polar coordinates give

    P_(e,R)(0)=N_(e,R)(0)
       =4 int_0^R r^(-3/4)(r^2+e^2)^(-1/4)dr
       =4e^(-1/4)int_0^(R/e)
                         z^(-3/4)(1+z^2)^(-1/4)dz.   (SCC14)

The final integral increases to a finite positive constant as e tends to zero: its integrand is integrable both at zero and at infinity. Therefore

    P_(e,R)(0)=N_(e,R)(0) asymptotic to c e^(-1/4).     (SCC15)

Meanwhile h_e(0)=M, and for every centered receiving ball

    int_(B_r)h_e(v)dv=M|B_r|,                         (SCC16)

because phi_e is antisymmetric under the coordinate swap.

Fix any absorption factor theta in (0,1). If a constant C independent of e satisfied

    N_(e,R)(0)<=theta P_(e,R)(0)+C h_e(0),

then (1-theta)N_(e,R)(0)<=CM, contradicting SCC15. Thus the original source, full positivity, a fixed receiving mean, and fixed ellipticity do NOT imply RVA's pointwise small-factor absorption. In particular they do not imply RVA3's uniform relative lower-Hessian bound.

This is a stationary construction. Moving the observation time away from a terminal face or adding a fixed future source buffer does not repair that false pointwise implication.

## 6. Why this does not refute the target or the integrated fan program

The cutoff profiles have a uniform C^1 bound. Direct differentiation gives |grad F_e(v)|<=C|v|^(1/2) near zero, uniformly in e, and the cutoff region has fixed bounded derivatives. Away from zero convergence is smooth; near zero the preceding gradient bound also shows uniform gradient convergence to the cutoff cusp. In particular the family is uniformly Lipschitz in velocity and independent of (t,x), so it obeys every target Hölder exponent strictly below one with a uniform bound.

Moreover SCC11 is locally integrable in source velocity:

    int_(B_1)(e^2+|v|^2)^(-1/8)dv
       <=2pi int_0^1 r^(3/4)dr<infinity,

uniformly in e. Since h_e is independent of x and t, its negative curvature on any BFD fan with incoming velocities in B_1 is uniformly integrable over each fixed time horizon. No diverging BFD fan debit occurs.

The calibration therefore rules out one pointwise route to paying that debit while leaving open an integrated source-sensitive route. It also shows why merely promoting a proper-class normalized shape assumption to a consequence of the original source would be invalid.

## 7. Provenance and continuation

RVA: `relative_velocity_curvature_absorption.md`, frozen blob `57b73b881978fc0aaf528de5b8e9bd12d38e7182`, retains its extra hypothesis and remains valid. SCC targets only the unproved implication from the unrestricted source to that hypothesis or to its pointwise absorption conclusion.

BFD: `ballistic_receiver_fan_negative_curvature_debit.md`, frozen blob `3dd64119a0eeee9748fd4d15459f6ac83d0ea616`, is fully compatible with SCC because SCC's integrated fan cost is bounded and its complementary height does not diverge with bounded native seeds.

NEXT EXECUTABLE OBLIGATION: seek an integrated, source-sensitive control of the original fan cost that tolerates locally integrable curvature concentration such as SCC. A pointwise uniform small-factor absorption cannot be assumed.

No historical source or shared navigation file was modified.
