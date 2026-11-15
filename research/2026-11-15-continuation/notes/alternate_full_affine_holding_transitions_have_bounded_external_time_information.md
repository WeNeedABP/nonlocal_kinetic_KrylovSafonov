# Full affine holding transitions have bounded external-time information

Date: 2026-11-15 UTC. Author: `/root/independent_route`.
Abbreviation: **HTI**, version 1.
Status: complete auxiliary proof; independent audit requested.

Provenance: `/root` proposed testing the entire waiting-age/physical-mark
transition, as a channel of an external uniform observation time, after
AMI. The proof below is a separate derivation from `/root/lag_flux`'s
fixed-input holding-clock mark theorem HMR. It uses AMI's general
reference-to-mixture conversion; it does not use HMR.

## 1. Exact channel

Let nu_sigma be the complete normalized isotropic stable measure on
R^d, with integral(1-cos(eta.w))nu_sigma(dw)=|eta|^sigma, 0<sigma<2.
Fix c>0. Let t be uniform on [0,1], and set

    y(t)=y_0-tS,        eta(s,t)=y(t)+sH, s>=0.

An arbitrary uniform external-time interval reduces to this form by
rescaling t and changing y_0,S. Fixing an incoming backward age a and
prefix (S,Z) in DWG gives precisely y_0=aH+Z and H=n+S.

The full affine holding transition is the joint probability channel

    K_t(ds,dw)=c[1-cos(eta(s,t).w)]
       exp[-c integral_0^s |eta(r,t)|^sigma dr] ds nu_sigma(dw). (HTI1)

It records BOTH the waiting age and the complete physical mark. It is
a probability unless H=0 and y(t)=0, because its waiting marginal is
the hazard density c|eta(s,t)|^sigma times its survival. An isolated
exceptional external time is immaterial. If all channels are the
identically-zero clock, give them the same no-event symbol; their
information is zero.

Write Kbar=integral_0^1 K_t dt. There is a structural A>=1, depending
only on d,sigma,c, such that, for every 1<p<3/2,

    integral_0^1 integral(dK_t/dKbar)^p dKbar dt
       <= A^(p-1) [(2-p)/(3-2p)]^(2-p).          (HTI2)

The right side tends to one as p decreases to one. In particular
the average relative entropy is at most log A+1. The constants are
independent of y_0,H,S, all phase frequencies, and the interval length.

The SAME assertion, after enlarging A structurally, holds if any
input-dependent portion of K_t is deleted and its mass is put at one
common no-event symbol. This includes the exact finite horizon
s<=max(t-a,0), or any other specified measurable horizon. No
renormalization conditional on the event is made.

This is a statement about the exact positive frequency-clock kernel
in the Duhamel representation. It is not a statement identifying that
clock with the original phase-process jump times.

## 2. A normalized product reference dominates the full joint kernel

For a fixed input t, put

    R=|y(t)|+|H|^[1/(1+sigma)] >0,
    a=y(t)/R,  b=H/R^(1+sigma),  u=R^sigma s.

Then |a|+|b|^[1/(1+sigma)]=1, and

    integral_0^s |y(t)+rH|^sigma dr
                         =J(u):=integral_0^u |a+vb|^sigma dv.

Affine norm equivalence, as in DWG, gives

    J(u)>=c_sigma[u|a|^sigma+u^(1+sigma)|b|^sigma].

Therefore there is k_sigma>0 such that J(u)>=k_sigma u for u>=1,
uniformly in a,b and d. Indeed either |a|>=1/2 or
|b|>=2^[-(1+sigma)]. Also |a+ub|<=1+u.

Define the finite positive constant

    Z_sigma=integral min(|w|^2,1)nu_sigma(dw),

and the radial probability reference

    m_R(dw)=Z_sigma^(-1) R^(-sigma)
                                min(R^2|w|^2,1)nu_sigma(dw).

Choose kappa=c k_sigma/2. Let Q_R be the product of m_R and an
exponential waiting law of rate kappa R^sigma. Its joint density is

    Q_R(ds,dw)=(kappa/Z_sigma) exp(-kappa R^sigma s)
                              min(R^2|w|^2,1)ds nu_sigma(dw).  (HTI3)

The cancellation of R^sigma and R^(-sigma) in this formula is useful.
Writing v=Rw, the elementary estimate

    1-cos((a+ub).v)
          <=2(1+u)^2 min(|v|^2,1)

gives

    dK_t/dQ_R
       <=(2c Z_sigma/kappa)(1+u)^2 exp[kappa u-cJ(u)]
       <=C_0(d,sigma,c).                         (HTI4)

For u>=1 the exponential is bounded by exp(-kappa u); for u<=1 all
remaining factors are uniformly bounded. Thus the full JOINT kernel
has a uniform bounded likelihood relative to Q_R. The small-frequency
singularity of the normalized mark law disappears because its hazard
factor is retained in HTI1. All physical marks and all waiting times
are included.

## 3. A common reference for the external-time channel

Let R(t)=|y_0-tS|+|H|^[1/(1+sigma)]. Form the probability reference

    Qstar = integral_0^1 Q_[R(t)/2] dt.           (HTI5)

The half-scale is deliberate. If r/R belongs to [1/4,3/4], the explicit
joint density HTI3 gives the pointwise lower bound

    Q_r >= (1/16) Q_R.                           (HTI6)

The exponential factor increases when the reference scale decreases,
and min(r^2|w|^2,1)/min(R^2|w|^2,1)>=(r/R)^2.

For S!=0 and a fixed external time t, set

    delta_t=(1/2)min(1,R(t)/|S|).

Choose a one-sided subinterval of [0,1] starting at t of length
delta_t. Lipschitz continuity of R gives, throughout that interval,

    R(t)/2 <= R(t') <= 3R(t)/2.

Hence R(t')/2 belongs to [R(t)/4,3R(t)/4]. Integrating HTI6 and using
HTI4 yields

    Qstar >= (delta_t/16)Q_[R(t)],
    dK_t/dQstar <=32 C_0 max(1,|S|/R(t)).         (HTI7)

For S=0 the same conclusion holds with a fixed structural bound,
directly from Q_[R/2]>=Q_R/4.

Projection of y_0-tS on S and the estimate R(t)>=|y_0-tS| reduce the
external-time singularity to the same one-dimensional integral as AMI:

    integral_0^1 max(1,|S|/R(t))^q dt
                                      <=2^q/(1-q), 0<q<1.      (HTI8)

Thus, for every 1<r<2, the REFERENCE Renyi moment satisfies

    integral_0^1 integral(dK_t/dQstar)^r dQstar dt
                        <=(64 C_0)^(r-1)/(2-r).  (HTI9)

No conditional independence between waiting age and physical mark was
asserted: the product measure is a dominating reference, and HTI4
was proved for their exact joint law.

## 4. Actual mixture and finite-horizon censoring

AMI9, with r=1/(2-p), converts HTI9 to

    integral_0^1 integral(dK_t/dKbar)^p dKbar dt
       <=(64 C_0)^(p-1)[(2-p)/(3-2p)]^(2-p),

which is HTI2. This uses the actual mixture Kbar; it does not replace
its denominator by Qstar without paying the order change.

For the stated censoring extension, let E_t be any measurable retained
part of the waiting/mark output, and put

    K_t^E = 1_(E_t)K_t + [1-K_t(E_t)]delta_partial.

Use the probability reference

    Qstar^E=(1/2)Qstar+(1/2)delta_partial.

On the retained part its likelihood is bounded by twice HTI7; at the
no-event symbol it is at most two. Since K_t^E remains a probability,
the reference moment is bounded by

    (128 C_0)^(r-1)/(2-r),

after enlarging C_0 to be at least one. The same AMI conversion proves
HTI2 for the ACTUAL mixture of these censored probability channels.
This covers an input-dependent finite horizon without conditioning on
the occurrence of a jump. Normalizing the retained subprobability
would be a different assertion and is not included.

Any deterministic measurable coarsening of the output, including a
physical-mark partition and an independent symmetric sign, satisfies
the same bound by conditional Jensen. An input-dependent *deletion*
was handled explicitly above; it was not treated as an ordinary
input-independent data-processing map.

## 5. Exact remaining prefix obligation

In DWG the input-dependent row of a fixed prefix is precisely affine
in the external observation time, so this theorem applies before that
time is reweighted by previous prefix likelihoods. It gives a
partition-invariant information bound for the complete next clock and
mark under a uniform external-time prior.

After conditioning on an observed prefix, however, the external-time
prior is generally not uniform on an interval. The common reference
Qstar and its likelihood bound do not by themselves control the next
moment under that posterior. AMI11 gives an explicit failure for
arbitrary priors even for the simpler mark-only affine channel. No
iteration through those posteriors, common-output spatial norm, or
amplitude-sum estimate is proved here.

The next useful question is whether the genuine prefix posteriors obey
a concentration or information inequality preserved by this exact
holding transition. The existing FIO/QFO conclusions remain unchanged
until that extra step is supplied.

## Exact inputs

- AMI v1, `alternate_affine_physical_mark_channels_have_bounded_interval_information.md`,
  blob `2011a75477151d8fcb1a5dcc6a5e9a2e72af7667`, specifically AMI7 and AMI9.
- DWG v1, `alternate_dense_interaction_words_retain_time_integrated_frequency_localization.md`,
  blob `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`, for the affine prefix geometry
  and its elementary affine norm equivalence.
