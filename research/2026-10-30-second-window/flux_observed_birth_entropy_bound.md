# The actual birth entropy is bounded without a phase source cap

Date: 2026-10-30. Author: /root/fractional_flux.
Status: written proof; independent audit requested. The remaining issue
is the observed spatial transport current, not a phase Radon--Nikodym cap.

## 1. Exact setting

Use one finite physical-time strip of USP or GMS. Let mu be the phase
population, M its base projection, and let the actual source be

    lambda(dz)B_z(dv),    z=(t,x),    lambda<=A0 M.

Assume the following bounds, all of which GMS supplies:

    sup_z ||B_z||_infinity<=K<infinity,
    integral log(1+|v|)mu(dz,dv)<infinity,
    integral lambda(dz) integral log(1+|v|)B_z(dv)<infinity. (OBE1)

For GMS, B_z=pi_z^W*Gamma, so the density bound is ||Gamma||_infinity.
Its integrated logarithmic moment follows from its paid second moment.
For USP's fixed Gaussian receiver the source bounds are immediate once
the indicated original logarithmic moment is available. No source density
relative to the raw phase population is assumed.

Let nu_h be an actual normalized recent cohort with nu_h<=mu/h and
uniformly bounded total mass L. Its base projection is N_h. Retain the
source lambda0 B with 0<=lambda0<=lambda. Apply a common nonnegative
spacetime convolution and a probability velocity observation p_R. Below
we use a smooth polynomial-tail density

    p_R(v)=c_(d,tau) R^tau(R^2+|v|^2)^(-(d+tau)/2),
    0<R<=1, tau>0.                                  (OBE2)

The case tau=1 is the Cauchy observation from OCE; tau>2 has finite
variance and admits VOC. R is held fixed when asserting the age estimate.

Write m_R,n_R and lambda_R for the observed phase densities. Let
r=n_R/m_R, q=N_h/M after the same base observation, and disintegrate

    m_R=M a_R(v),       n_R=N_h b_R(v),
    lambda_R=lambda kappa_R(v).

The observed base source still satisfies lambda<=A0 M, and kappa_R is
the observed source velocity conditional probability. All notation may
be read as Radon--Nikodym disintegration over the observed base measure.

## 2. Uniform source-relative conditional entropy

At every base point let pi be the original conditional velocity law
after common base observation, so a_R=p_R*pi. Jensen's inequality and
the explicit kernel lower bound give

    -log a_R(y)
       <=C+tau log(1/R)
          +(d+tau)log(1+|y|)
          +(d+tau)integral log(1+|v|)pi(dv).          (OBE3)

Indeed R^2+|y-v|^2<=(1+|y|)^2(1+|v|)^2 up to a fixed constant for
R<=1, and log of an average is at least the average of the logarithm.

The source density kappa before velocity observation remains bounded
by K after any common base mixture. Hence ||kappa_R||_infinity<=K.
Moreover p_R has a logarithmic moment uniformly bounded over 0<R<=1.
Using log(1+|u+v|)<=log(1+|u|)+log(1+|v|) therefore bounds the conditional
relative entropy by

    KL(kappa_R||a_R)
       <=C+tau log(1/R)
          +C integral log(1+|v|)kappa(dv)
          +C integral log(1+|v|)pi(dv).              (OBE4)

Integrating against lambda and using lambda<=A0 M pays the last term
by A0 times the ORIGINAL logarithmic velocity moment. The source moment
pays the other term. Thus, uniformly through common base observation,

    integral lambda KL(kappa_R||a_R)
          <=C0+C1 log(1/R).                         (OBE5)

The constants depend on the finite masses and moments in (OBE1), A0,
K,d,tau, and the chosen physical-time strip; they do not depend on h,
the cohort cap 1/h, the base observation width, or a phase source cap.

## 3. The birth test against the positive truncated logarithm

For any probability measures kappa_R,a_R and any measurable nonnegative
test F, the entropy variational inequality is

    integral F d kappa_R
       <=KL(kappa_R||a_R)+log integral exp(F) d a_R.

It follows directly from nonnegativity of the relative entropy with
respect to the normalized measure exp(F)a_R; bounded truncations and
monotone convergence justify its extended form.

Take F=log_+ r. Since r=q b_R/a_R,

    integral exp(F)a_R=integral max(1,r)a_R<=1+q.

After integrating in the base variable and using log(1+q)<=q,

    integral lambda_R log_+ r
       <=integral lambda KL(kappa_R||a_R)
                        +integral lambda log(1+q)
       <=C0+C1 log(1/R)+A0 L.                       (OBE6)

This also bounds the retained source lambda0_R, because its contribution
is nonnegative and lambda0<=lambda. In particular the smooth truncated
entropy of OCE has 0<=Phi_A'(r)<=log_+r for every fixed A>=1. Therefore

    integral lambda0_R Phi_A'(r)<=C0+C1 log(1/R)+A0 L. (OBE7)

No bound of the form lambda0_R<=A_R m_R was needed. A very large or even
unavailable phase source cap is not a reason to discard this estimate.

## 4. Consequence for the exact observed age entropy

At fixed R, set H_R(h)=integral m_R Phi_A(n_R/m_R), with fixed A>=1.
The numerator source in the age equation is (lambda0_R-n_R)/h. Since
r Phi_A'(r)>=Phi_A(r), (OBE7) yields

    (1/h)integral (lambda0_R-n_R)Phi_A'(r)
       <=-H_R(h)/h+[C0+C1 log(1/R)+A0 L]/h.          (OBE8)

The nonnegative denominator source contributes
integral[Phi_A-r Phi_A']lambda_R<=0 and is favorable.
Thus phase age damping survives with an explicit additive C_R/h budget,
even though only the BASE self-source is bounded. A physical-time cutoff
can be retained exactly; its existing cap/mass trace bound is unchanged.

Combining (OBE8) with OCE gives the following part of the entropy budget:

    H_R'(h)+H_R(h)/h
       <= P_R(h)+physical-time trace
          +C R^(-sigma)L
          +[C0+C1 log(1/R)+A0 L]/h.                 (OBE9)

Here P_R is the actual observed transport commutator. Global spatial
exhaustion is justified in GMS by its paid global first moments. The
inequality does NOT set P_R to zero: the current is the observed original
velocity flux, not the displayed velocity times the observed density.

For each FIXED R, every displayed collision/source contribution on the
right of (OBE9) is at most logarithmic after age integration. In contrast,
substituting R(h)=h^(1/sigma) in the source bound produces an additional
log(1/h)/h term. OCE's favorable common-scale derivative alone does not
cancel that term. No such cancellation is asserted.

## 5. The exact conditional-velocity identity identifies that scale term

For the untruncated Shannon perspective, write

    D_R=integral_v n_R log(r/q)
       =N_h KL(b_R||a_R)>=0.                        (OBE10)

This is exactly the difference between phase and base relative entropy.
The corresponding spatial entropy-flux difference is

    F_cond=integral_v K_R log(r/q)
                         -integral_v (r-q)J_R,

where J_R,K_R are the actual observed old/recent velocity fluxes. At fixed
R, subtracting the two entropy balances gives, with all terms interpreted
through the common regularization,

    (partial_t+partial_h)D_R+div_x F_cond
       =P_phase-P_base+C_phase
          +(1/h)integral_v lambda0_R log(r/q)
          -D_R/h-integral_v lambda_R(r-q).          (OBE11)

When lambda0=lambda on the interior birth strip, its first conditional
source term is

    lambda/h times
      [KL(kappa_R||a_R)-KL(kappa_R||b_R)].            (OBE12)

This difference is first written at fixed R, with the common strictly
positive base regularization and a compact base localization, where the
two integrals are finite under the stated moments. In any later limit,
retain the combined integral of log(b_R/a_R), or its justified one-sided
limit. One must not replace it by a subtraction of two divergent relative
entropies. In particular the displayed notation is not an assertion that
an unregularized infinity-minus-infinity difference is defined.

The negative second relative entropy is part of the exact identity and
must not be discarded in a proposed logarithmic cancellation. Formula
(OBE5) bounds the first term, but at an age-dependent vanishing scale it
does not by itself remove its logarithm.

The identity is stated for Shannon entropy because its chain rule is
exact. The smooth truncated entropy in sections 3--4 is what preserves
the direct age damping and small-mark regularity without a kink.

## Remaining mathematical obligation

At fixed velocity scale R, the birth entropy and collision remainder now
both have admissible at-most-logarithmic age budgets. To use EPD one still
needs a comparable bound for the actual observed transport commutator
and a justified phase-to-base passage. At a vanishing age-dependent R,
one may instead seek a SIGNED cancellation in (OBE11)--(OBE12), retaining
the actual source conditional law. The present proof supplies the exact
identity and bounds; it supplies neither of those missing conclusions.
