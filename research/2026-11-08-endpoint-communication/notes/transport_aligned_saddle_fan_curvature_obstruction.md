# A transport-aligned saddle makes the original ballistic fan curvature diverge

Date: 2026-11-08. Author: /root/paired_trace.
Abbreviation: TAS. Status: **WRITTEN FIXED-STRIP ORIGINAL-SOURCE METHOD OBSTRUCTION; independent audit requested.**

Version note: label-only repair from the colliding abbreviation TSC to TAS. The prior bytes are preserved exactly in `versions/transport_aligned_saddle_fan_curvature_obstruction.55099a5c4497.md`, Git blob `55099a5c449742f9193ede71bbe86b6947a2bdd7`. Mathematical content is unchanged.

This note extends SCC's stationary saddle by an exact kinetic change of variables. It disproves a uniform bound for BFD's unweighted negative-curvature fan cost from the original source, positivity and initial receiving seed alone. Both colors can obey the same zero-source row. It is NOT a target counterexample: all profiles remain uniformly Lipschitz on the target interior.

The frozen SCC proof and profile are `source_compatible_saddle_curvature_calibration.md`, blob `66e8758d03a4442b815fed069db318a53efeaa0f`. No SCC bytes are changed here.

## 1. Preserve the same fixed ellipticity tuple

Use SCC's d=2, sigma=7/4, bounded smooth phi_e, constant M, and exact rows k_e(z,y), valid at |z|<1. The fixed tuple remains

    (d,s,lambda,Lambda)=(2,7/8,1,Lambda_0).

Define on the original full domain D=[0,1] x B_1 x R^2

    z(t,x,v)=(t v-x)/4,
    H_(e,0)(t,x,v)=M+phi_e(z(t,x,v)),
    H_(e,1)(t,x,v)=M-phi_e(z(t,x,v)).                  (TAS1)

At every original source (t,x,v) in Q, |z|<1/2. Thus only the already constructed SCC rows inside their admitted source ball are used. At the original increment w, set

    ktilde_e(t,x,v,w)=k_e(z(t,x,v),(t/4)w),
    Ktilde_e(t,x,v,v+w)
                    =ktilde_e(t,x,v,w)|w|^(-2-sigma). (TAS2)

At t=0 the inner increment is zero; use k_e(z,0)=1. This convention does not affect the equation on Q. The multiplier is measurable, even in w and lies between 1 and the same fixed Lambda_0. No source-receiver symmetry is claimed.

## 2. Both original equations hold with zero source

The kinetic coordinate is an exact first integral:

    (partial_t+v dot grad_x)z=v/4-v/4=0.

Consequently T H_(e,i)=0 identically. For t>0, the full receiving substitution y=(t/4)w gives

    L_(ktilde_e)H_(e,0)(t,x,v)
       =(t/4)^sigma L_(k_e)phi_e(z)=0,                (TAS3)

with the negative sign for color 1, hence zero there as well. Every receiver is included in this substitution. At t=0 the profiles are velocity constant, so the collision term is zero directly.

Therefore H_(e,0) and H_(e,1) are bounded smooth classical solutions of the ORIGINAL target equation on Q, with h_source=0 and one fixed ellipticity tuple. The full nonnegative bounds are

    1<=H_(e,i)<=2M-1,
    H_(e,0)+H_(e,1)=2M.                               (TAS4)

The construction persists on any fixed substrip of [0,1], with a fixed future buffer if desired. There is no source blowup, shrinking-strip defect, auxiliary kernel replacement or discarded receiving tail.

## 3. Exact alignment with the zero-volume original fan

Take the actual initial physical anchor x_0=0 and a fixed incoming velocity ball B_V with 0<V<1. For 0<=t<=T<=1, the original straight receiver fan is

    (t,x,v)=(t,t v,v).

It stays in the source domain if, for example, T V<1. Along this fan, z(t,t v,v)=0 identically, for EVERY incoming v in B_V. Fix any finite increment radius R>0; choosing R<=1 keeps the following use of SCC14 within its displayed cutoff-free receiving radius for all t<=1.

Let P_(e,i,R),N_(e,i,R) denote the original truncated second-difference integrals of H_(e,i), with respect to original increments w. The full affine receiving transformation gives

    P_(e,0,R)(t,t v,v)=N_(e,0,R)(t,t v,v)
       =(t/4)^sigma P_(e,tR/4)^SCC(0).               (TAS5)

The equality of the two signs follows from SCC's coordinate-swap symmetry. Color 1 exchanges the signs, so it has exactly the same two quantities on this fan.

SCC14 gives, for t>0,

    P_(e,tR/4)^SCC(0)
       =4e^(-1/4)int_0^(tR/(4e))
                         y^(-3/4)(1+y^2)^(-1/4)dy.    (TAS6)

Put

    C_*=4int_0^infinity y^(-3/4)(1+y^2)^(-1/4)dy
          in (0,infinity).

For any fixed positive t, e^(1/4) times TAS6 tends to C_*, and it is bounded by C_* for all e,t. Dominated convergence in t therefore gives the exact fan asymptotic

    e^(1/4) int_0^T int_(B_V)
          N_(e,i,R)(t,t v,v)dv dt
       --> C_* |B_V| 4^(-sigma) T^(sigma+1)/(sigma+1)
          >0.                                         (TAS7)

Thus BFD's negative fan cost diverges like e^(-1/4). The positive fan cost diverges at the same rate. The original weighted collision cancels the two signs exactly, so the original source remains zero.

At the very same initial anchor,

    H_(e,i)(0,0,v)=M for every v,
    int_(B_V)H_(e,i)(0,0,v)dv=M|B_V|.                  (TAS8)

The initial receiving seed is therefore fixed and pointwise bounded on the entire fiber, stronger than the mean seed required in BFD.

## 4. The earliest false bridge and the surviving conclusions

TAS7--8 disprove an estimate of the form

    int_0^T int_(B_V)N_R[H](t,x_0+t v,v)dv dt
          <=C(fixed geometry, ellipticity,
               original source bound, initial receiving mean),

under the general original hypotheses alone. Adding the source's lower sign, a bounded global profile height, or an exactly complementary same-row partner does not rescue that uniform estimate: all are present here. The complementary height in this example is fixed, so this is not a native alpha-to-zero construction with both initial means bounded.

BFD's necessary debit is still correct: it says that growing native complementary height forces a large fan cost. TAS shows that large unweighted fan cost can also occur in a completely regular bounded family. Consequently a bound on that absolute cost is too strong as a universal consequence of the current source/seed hypotheses. RVA remains a valid proper-class theorem because its extra relative shape bound excludes TAS.

In particular, the following tempting inference is invalid:

    source-compatible curvature concentrations are locally integrable
    in velocity at every fixed physical point
    ==> they have a uniform integral on the original receiver fan.

SCC has a velocity-integrable singularity at one fixed receiver. The exact kinetic change of variables places that singularity at the fan's incoming receiver for every time and every fan parameter. The fan is a trace through a different physical position for each velocity, so a fixed-fiber L1 bound does not control it.

## 5. This family has uniform target regularity

SCC supplies a uniform bound on grad phi_e. On the target interior the derivatives of TAS1 satisfy

    grad_x H=-(1/4)grad phi_e(z),
    grad_v H=(t/4)grad phi_e(z),
    partial_t H=(v/4) dot grad phi_e(z),               (TAS9)

up to the color sign. These are uniformly bounded when |v|<=1/2 and 0<=t<=1. The profiles have a fixed global sup norm by TAS4. They are therefore uniformly Lipschitz in the Euclidean target coordinates and satisfy every target Hölder exponent below one with a uniform bound.

No target refutation follows. TAS is a counterexample to a proposed uniform absolute-curvature trace payment, not to regularity or to the existence of another signed native communication mechanism.

## 6. Exact continuation point

The plausible unrestricted replacement must retain a signed cancellation, a geometry-sensitive weight, or a genuine source/receiver law that does not charge all of TAS's cancelling fan curvature. Merely using both source signs to replace the weighted original collision by its absolute positive/negative parts is insufficient.

References:

- SCC: `source_compatible_saddle_curvature_calibration.md`, blob `66e8758d03a4442b815fed069db318a53efeaa0f`.
- BFD: `ballistic_receiver_fan_negative_curvature_debit.md`, blob `3dd64119a0eeee9748fd4d15459f6ac83d0ea616`.
- RVA: `relative_velocity_curvature_absorption.md`, blob `57b73b881978fc0aaf528de5b8e9bd12d38e7182`.

No historical source or shared navigation file was modified.
