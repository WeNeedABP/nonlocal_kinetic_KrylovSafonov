# Birth-anchored Student comparisons remove spatial source moment assumptions

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **BAM27**, version 1.
Status: complete auxiliary proof; independent audit requested.

The actual original first-source spatial law need not be compact and
need not have high moments. For partial Student observation, compare
each conditional transition to the Student profile centered at ITS OWN
birth position, then integrate the same positive comparison factor.
This proves PPC/PCM's conditional velocity moment estimate on the
unchanged original source family. The birth position is conditioned on
inside the proof, not revealed in the final observation.

## 1. Exact law and claim

Fix ambient dimension D, observed dimension m<=D, an orthogonal
coordinate projection P, a finite horizon H, and Student exponent
beta>m. Use NML's full actual natural law, rebuilt in this fixed D,
with its complete receiving tails and genuine product birth

    mu(ds,dx,di) eta_D(dv),
    eta_D(v)=c_D <v>^(-2(D+sigma)).                    (BAM1)

Here mu is ANY finite nonnegative birth measure. The original bit I,
birth S and position X_S have arbitrary joint distribution under mu;
only V_S is independent with the declared receiver. Every conditional
continuation is the common full natural law at its true birth record.
No compactness, density, or spatial moment of mu is assumed.

For each record choose a deterministic current time t=t(s) with
0<=t(s)-s<=H. This includes a fixed absolute time on eligible births
and a fixed elapsed age. The same argument works after any
nonnegative birth-measurable weighting or disintegration of mu.
It does not assert the same conclusion for an arbitrary future weight.

Let

    Y=PX_t+epsilon Z_m,          0<epsilon<=1,
    k_epsilon(r)=c_(m,beta) epsilon^(beta-m)
                                   (epsilon^2+|r|^2)^(-beta/2),

with noise independent of the whole physical law. For any p>=0 with

    beta+p<D+2sigma,                                  (BAM2)

and every nonzero original color, the canonical positive-kernel
posterior satisfies at EVERY output y

    E_i[<V_t>^p |Y=y]<=C epsilon^(-beta).              (BAM3)

The same bound holds with <V_t>^p replaced by
(1+sup_(S<=r<=S+H)|V_r|)^p. Constants are structural in the fixed
parameters and do not depend on source location, source/color mass,
or individual classical regularization norms. The actual source law
is unchanged and the final observation remains only Y (together with
any original records already declared observed).

## 2. Uniform conditional displacement moments at the true birth

Condition temporarily on a birth record a=(s,x,i). Since the receiver
is exactly eta_D and independent of that record, NML10 applies with
the SAME constants for every a. Put

    M=1+sup_(s<=r<=s+H)|V_r|,
    D_t=P(X_t-x).

The actual kinetic path identity, without a projection of its generator,
gives |D_t|<=H M. Therefore

    E_a[M^(beta+p)]<=C,
    E_a[<D_t>^beta <V_t>^p]<=C.                     (BAM4)

Only the full path moment of order beta+p is used. The base point x
never appears in this bound. Uniform tightness also gives a fixed R_H
such that

    P_a(|D_t|<=R_H)>=1/2                             (BAM5)

for every birth record. These statements hold for regular conditional
versions at mu-almost every record; alternatively define them directly
by the same actual common transition kernel from each record.

## 3. Pointwise comparison with the SAME anchored profile

Write k_1(r)=c_(m,beta)<r>^(-beta). For epsilon<=1,

    epsilon^(beta-m) k_1(r)<=k_epsilon(r)
                                      <=epsilon^(-m) k_1(r).     (BAM6)

The elementary inequality <r-d><=sqrt(2)<r><d> and its version with
r and r-d interchanged give

    2^(-beta/2)<d>^(-beta) k_1(r)
       <=k_1(r-d)<=2^(beta/2)<d>^beta k_1(r).          (BAM7)

At fixed a=(s,x,i), define the conditional output density and moment
numerator

    f_a(y)=E_a[k_epsilon(y-PX_t)],
    n_a(y)=E_a[<V_t>^p k_epsilon(y-PX_t)].

Use r=y-Px and d=D_t. Equations BAM4, BAM6 and the upper half of
BAM7 yield

    n_a(y)<=C epsilon^(-m) k_1(y-Px).                (BAM8)

Equations BAM5--7 give the matching lower bound

    f_a(y)>=c epsilon^(beta-m) k_1(y-Px).            (BAM9)

Both bounds have the IDENTICAL anchored profile. They are pointwise
in y, uniform in a, and integrate every physical receiving velocity.
The path-supremum version uses E_a[M^p<D_t>^beta] in BAM8 and the
same BAM4 moment threshold.

## 4. Mix before forming the posterior quotient

Let mu_i be the finite original birth measure of color i and set

    K_i(y)=int k_1(y-Px) mu_i(ds,dx).

If mu_i has positive finite mass then 0<K_i(y)<infinity at every y,
without any source moment or density assumption. Integrating BAM8--9
over that SAME mu_i gives

    n_i(y)<=C epsilon^(-m) K_i(y),
    f_i(y)>=c epsilon^(beta-m) K_i(y).               (BAM10)

Dividing these two finite positive quantities proves BAM3. The source
mass and geometry cancel together, not through a lower bound on an
individual fiber mass. The final formula is the posterior for the
original mixed law; it is not the posterior with X_S added to Y.

If original S is observed, carry out this argument on each existing
S-disintegration, with the identical uniform constants. If a finite
collection of source records is retained, perform the same operation
on each record. Unobserved birth variables are integrated in BAM10.
Nonnegative birth-measurable weights merely replace mu_i by another
finite measure. No independence between physical future trajectories
and the source record is assumed beyond the genuine initial receiver.

## 5. Consequences for the current partial-observation program

Choose one finite p_*>=4 and one fixed D with

    beta+p_*<D+2sigma,       beta>m.                 (BAM11)

Applying BAM3 at p_* and conditional Lyapunov gives

    sup_(i,y) E_i[<V_t>^q|Y=y]
                   <=C epsilon^(-q beta/p_*),       0<q<=p_*.
                                                            (BAM12)

This is exactly the conditional input used in PPC27/PCM27 and in
PJD27/PJF27 at q=2,3,4. Their stated compact projected birth premise
can therefore be dropped WHEN BAM1 and BAM11 hold. Their fixed-noise
current estimates and pressure/damping schedule are otherwise unchanged.
Their covariance hypotheses still require the stated positive elapsed
time buffer; BAM itself does not need that buffer.

In particular full velocity affine regression under partial position
observation retains the pressure payment

    Pcal<=C_2 epsilon^(-2beta/p_*) R
               +(C_4/c_reset)epsilon^(-4beta/p_*) J,

where c_reset is the actual full-velocity reset covariance constant
from PJF. This consequence uses PJF's exact algebra; BAM supplies only
its missing native source moment interface. The Student observation
cost and the unresolved coarse/fine boundary obligation remain.

This result does NOT upgrade the spatial tail of the original first
source to order D+2sigma. CND27 v1 incorrectly assumed a compact
first-source spatial support; its version-2 repair instead uses the
inherited small original spatial tail. BAM avoids needing such a tail
for conditional velocity moments by anchoring at each true birth.

## 6. Optional compact spatial gate, with its exact chronology

A compact-source version is also available if needed for a different
argument, but it is not needed for BAM3. Suppose the original native
first-source measures have per-color masses at least m_*>0 and uniform
spatial tail C R^(-p_0), with any fixed 0<p_0<sigma. These follow from
the compact original initial phase, original stable maximal estimate,
first-source multiplicity at most one, and structural normalization.
If mass bounds are stated at each birth time, bounded source intensity
gives the corresponding tail bound for that time density as in FPC7.

Choose one structural R so C R^(-p_0)<=m_*/2. Retain the event
|X_S|<=R at the ORIGINAL first source S, with its already prescribed
gray/box gate. Since X is continuous, X_S=X_(S-); this is a predictable
sender restriction independent of the receiving velocity. A discarded
first event is discarded: the clock is not restarted to select a later
source. The retained source still has the exact form

    1_(|x|<=R) mu(ds,dx,di) r(v)dv

before natural transformation and receiver eta_D afterward. Both
colors retain structural positive mass. Normalize the ONE retained
total mass, preserving all original S/I records. The complete original
and natural continuations, all later marked events, and true exits are
unchanged. All nonnegative counted NLA fidelity integrals restrict
before this normalization, so they keep their linear defect budget.

This optional restriction is a declared different cohort. It must be
used consistently in every subsequent current and face if chosen; it
is not silently substituted for the unchanged source in Sections 1--5.

## Exact sources and scope

- NML v2, `4e3c82f3e99140dcb5623cce6f500514d923e758`: complete
  product-born natural path moments uniform in birth coordinates,
  exact fixed-dimension lift, and full-law reconstruction requirement.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`: genuine original
  first source with r0=r, exact natural receiver eta, unchanged complete
  continuation and counted/receiving fidelity. Complete source read.
- FPC, `df7c59b45683c4dee3b570780eceb1469e283adc`: exact first-event
  product disintegration, color masses, and inherited small spatial
  moment. Complete source read during the CND source audit.
- PCM27 v1, `6cc817637fb8b69842e01e71e1bdaba4457a3731`, and PPC27 v1,
  `ceb96e2862ca84afb144935e06228a8e17aaa501`: conditional-moment uses.
- PJD27 v1, `7c4456fac3bac84b92c570fd5897ce467114bdbb`, and PJF27 v1,
  `0352461eec735d72ba6aaee31b351df48c361325`: retained pressure payment.

The anchor comparison is derived here directly. Root independently
recognized the same conditional-mixture cancellation after the source
audit raised the missing compact-support issue. No target regularity,
projected Markov law, or future-conditioned color is presumed.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
