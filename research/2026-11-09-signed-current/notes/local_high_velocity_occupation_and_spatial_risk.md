# Local high-velocity occupation and the physical spatial posterior

Date: 2026-11-09 UTC. Author: `/root`.
Abbreviation: LHV.

Status: **written auxiliary theorem; independent audit requested**. The first theorem is an actual-law occupation estimate. The second combines it with OPRT's receiving trace to improve the physical spatial-risk bound on a fixed spatial box. Neither is a copied-current estimate or a resolution of the target.

Provenance: OST already proves a velocity-oscillation partition and a general high-speed occupation estimate; RTC and QVE already prove the ordinary global zero-copy spatial risk bound O(sqrt(alpha)). The high-speed refinement below can also be read from OST by charging its first block to the initial high-velocity event. Root independently derives it here with a bounded Dynkin test. `/root/receiving_trace` independently identified the same refined tail from OST and suggested the expanding receiver average that cancels the dimension factor. No claim of a new global sqrt(alpha) theorem is made.

## 1. Actual kinetic law and a local high-velocity tail

Let Z=(X,V) be an existing conservative kinetic law on [0,T], with

    X_t=X_0+integral_0^t V_s ds,

pure-jump càdlàg velocity, no continuous velocity martingale part, and zero drift under symmetric truncation. Its predictable jump compensator is

    q_t(w)|w|^(-d-sigma) dw dt,
    q_t(w)=q_t(-w),  0<=q_t(w)<=Lambda,
    0<sigma<2.                                      (LHV1)

It can depend on the full past and on an initial tag. No Markov property, spatial regularity, or lower row bound is required in this section. Suppose

    P(|V_0|>R)<=M_0 R^(-sigma), R>=1.                (LHV2)

Compact initial velocity support is a sufficient special case, with M_0 depending on that support. No initial spatial moment or spatial support is needed.

For A>=1 and R>=1,

    integral_0^T P(|X_t|<=A, |V_t|>R)dt
      <= C A (1+M_0+Lambda T) R^(-sigma-1).          (LHV3)

C depends only on d,sigma and fixed cutoff choices. The bound is on the actual law with all jumps retained.

### 1.1. Velocity tail used at the two genuine faces

The elementary truncation/Doob argument gives

    P(sup_(t<=T)|V_t|>R)
      <=C(1+M_0+Lambda T)R^(-sigma), R>=1.          (LHV4)

Indeed split at |w|=R/8, after restricting |V_0|<=R/4. The probability of at least one larger jump is at most C Lambda T R^(-sigma). The remaining compensated martingale has expected bracket at most C Lambda T R^(2-sigma), and its compensation drift is zero by evenness. Doob's L2 inequality supplies the same tail power. The initial exceptional event is paid by LHV2. Adjusting fixed constants covers R in a bounded interval. This is the same weak-critical tail mechanism used in QVE6; it needs no first absolute velocity moment.

### 1.2. A bounded Dynkin test

Fix a coordinate unit vector e, and choose smooth functions:

- zeta is bounded, increasing, with zeta'>=c_zeta>0 on [-1,1]; for example tanh with a fixed normalization.
- chi is nondecreasing, equals 0 on (-infinity,1/2], equals 1 on [1,infinity), and lies in [0,1].

Set

    Phi_(A,R,e)(x,v)=R^(-1) zeta((e.x)/A) chi((e.v)/R).
                                                               (LHV5)

Its transport derivative is nonnegative everywhere:

    v.grad_x Phi=(e.v)/(AR) zeta'((e.x)/A) chi((e.v)/R)>=0,

because chi vanishes where e.v<=R/2. On |e.x|<=A and e.v>=R,

    v.grad_x Phi >= c_zeta/A.                       (LHV6)

For the actual even nonlocal generator, pairing w and -w yields

    |L_t Phi(x,v)|
       <= C Lambda R^(-1)
          integral min(|w|^2/R^2,1)|w|^(-d-sigma)dw
       <= C Lambda R^(-sigma-1).                    (LHV7)

The x factor is bounded, so no unbounded derivative of a velocity direction depending on x appears. This is one reason to use fixed coordinate directions.

Dynkin's formula, first localized, gives

    E integral_0^T v.grad_x Phi(Z_t)dt
       =E Phi(Z_T)-E Phi(Z_0)-E integral_0^T L_t Phi(Z_t)dt.
                                                               (LHV8)

For sigma<=1, do not justify this by a nonexistent E|V_t| bound. Stop first in growing phase/velocity balls. The test is bounded, the collision term has the uniform bound LHV7, and the transport term is nonnegative. The stopping times tend to T pathwise because càdlàg paths are bounded on a compact interval. Bounded convergence for the faces and collision integral, followed by monotone convergence for the nonnegative transport integral, gives LHV8 and its finiteness.

At either actual face t=0,T,

    |E Phi(Z_t)|<=C R^(-1)P(e.V_t>R/2)
                 <=C(1+M_0+Lambda T)R^(-sigma-1).    (LHV9)

Equations LHV6--9 bound the positive-coordinate slab occupation. Apply the same test with -e, then sum over coordinates. If |V|>R, one signed coordinate exceeds R/sqrt(d); |X|<=A lies in every corresponding slab. Rescaling R by sqrt(d) proves LHV3. Both genuine time faces are retained.

## 2. An expanding receiving average removes the dimension loss

Now assume the common strong Markov and tag hypotheses of OPRT, together with q>=lambda>0. Let

    b(t,z)=P(I=1|Z_t=z),
    r(t)=E(I-b(t,Z_t))^2,

and let b^tr be OPRT's canonical ordinary receiving trace. Define its full-row energy density and total energy by

    e(t)=E integral q(t,Z_t,w)
                   [b^tr(t,Z_t+(0,w))-b(t,Z_t)]^2 nu(dw),
    E_T=integral_0^T e(t)dt<=r(T)-r(0).              (LHV10)

For R>=1 use the normalized receiver ball of radius R, not a fixed ball:

    g_R(t,x)=|B_R|^(-1) integral_(B_R) b^tr(t,x,v')dv'.
                                                               (LHV11)

This defines a measurable score in [0,1]. The lower row bound ensures that the union of cutoff receiving measures and dt mu_t^X(dx)dv' have the same null sets: for an incoming velocity v, every v' other than v has a positive jump density in some cutoff. Thus the canonical trace determines this receiver average at almost every ordinary (t,x); no arbitrary receiving-null values enter it.

For an incoming |v|<=R, Jensen and |v'-v|<=2R on B_R give

    |b(t,x,v)-g_R(t,x)|^2
      <= |B_R|^(-1) integral_(B_R)
                      |b(t,x,v)-b^tr(t,x,v')|^2dv'
      <= C_(d,sigma,lambda) R^sigma
           integral q(t,x,v,w)
                   |b^tr(t,x,v+w)-b(t,x,v)|^2nu(dw).  (LHV12)

The factor |B_R|=c_d R^d cancels the apparent dimension power. Outside |v|<=R the squared loss is at most one.

Let c(t,x)=P(I=1|X_t=x), and define the local physical spatial risk

    S_A=integral_0^T E[1_(|X_t|<=A)(I-c(t,X_t))^2]dt.
                                                               (LHV13)

Conditional projection, first onto the full phase and then onto position, gives

    S_A <= integral_0^T r(t)dt
             +C R^sigma E_T
             +integral_0^T P(|X_t|<=A,|V_t|>R)dt.    (LHV14)

All quantities here retain the actual physical time. The score g_R is only a comparison estimator; c is the ordinary spatial posterior of the same law.

## 3. Local improvement, with its exact limitation

Combining LHV3 and LHV14, put B=1+M_0+Lambda T and obtain

    S_A <= integral_0^T r(t)dt
               +C[R^sigma E_T+A B R^(-sigma-1)].    (LHV15)

For 0<E_T<=A B choose R=(A B/E_T)^(1/(2sigma+1)). If E_T=0, send R to infinity; if E_T>A B choose R=1. Uniformly,

    S_A <= integral_0^T r(t)dt
       +C E_T
       +C(A B)^(sigma/(2sigma+1))
                         E_T^((sigma+1)/(2sigma+1)). (LHV16)

For a native family with r(t)<=C delta and E_T<=C delta, fixed T,A and a uniform weak-critical initial velocity tail imply

    S_A <=C_A delta^kappa,
    kappa=(sigma+1)/(2sigma+1)>1/2,  0<delta<=1.       (LHV17)

This is an improvement on a **fixed spatial box**. Under only a beta velocity moment, without LHV2, one instead retains the corresponding endpoint tail in LHV9; no critical-tail bound is asserted for an arbitrary moment-only initial law.

The global O(sqrt(delta)) rate is already in RTC/QVE and is not improved by LHV17. If one also pays the outside spatial tail only by P(|X|>A)<=C A^(-sigma), the optimization

    delta^((sigma+1)/(2sigma+1)) A^(sigma/(2sigma+1))
                  +A^(-sigma)

uses A of order delta^(-1/(2sigma)) and returns delta^(1/2). This exact loss explains why expanding a local box does not give a free global improvement.

Similarly, inserting a fixed spatial cutoff into a copied-current rectangle produces real transport/boundary terms. LHV pays its high-velocity occupation, not the entire cutoff current. It does not prove a time-retaining spatial density, arbitrary decoder transfer under a kinetic copy, or common occupation of the two tagged populations.

## 4. Native hypothesis check and next action

The common FPR/FOS near-bit law supplies OPRT's common Markov premise and the native risk bound. A uniform compact initial phase distribution, as explicitly used in QVE2 and in the prescribed compact-anchor applications, supplies LHV2. The tail premise must be checked anew for another initial birth law; it is not implied by an arbitrary finite sub-sigma moment.

Next executable test: retain a fixed compact spatial cutoff in the actual signed-current balance and determine whether its transport flux can be paid using LHV's local high-velocity estimate together with the full physical posterior jump energy. A local posterior-risk estimate alone cannot discharge that flux or the copied coefficient covariance.

## Exact provenance

- OPRT: `ordinary_posterior_cadlag_receiving_trace.md`, blob `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`; supplies LHV10 and the receiving version, with root audit `f8ebd377492dce6dd5eddc03628be838bda30ab3`.
- OST: `research/2026-11-08-endpoint-communication/notes/oscillation_partition_time_erased_spatial_density.md`, blob `c5797a8b33d7d6c8c57eddc1f406e256dc3e7277`; supplies the prior oscillation-partition route and high-speed estimate. Its first-block refinement agrees with LHV3.
- QVE: `research/2026-11-08-endpoint-communication/notes/quadratic_velocity_erasure_and_critical_tail.md`, blob `ae6486a799a14bd0bbc48131d3a8719e0e87e778`; supplies the already known actual weak-critical velocity tail and global spatial sqrt(delta) rate.
- RTC: `research/2026-11-08-endpoint-communication/notes/raw_tsc_cohort_decoder_and_copy_current_gate.md`, blob `63823e2abd360d50e506a018ab3124928fd72626`; earlier ordinary zero-copy decoder.

The proof and all extra assumptions are stated above; no whole-target conclusion is claimed.
