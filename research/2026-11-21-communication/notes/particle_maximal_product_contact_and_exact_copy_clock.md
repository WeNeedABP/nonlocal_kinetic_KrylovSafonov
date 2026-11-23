# MPC36 — A maximal-product contact identity and its retained copy clock

21 November 2026 UTC. Author: `/root/height_particles`, following a
direct-contact suggestion from `/root`.
**Scoped exact calculation; not a communication theorem.**

This note tests WTA36 at genuine single contacts rather than under a
Bayes posterior. It removes the receiving-activity normalization gate
from that particular calculation. The exact kinetic copy clock remains,
and the estimates presently available do not absorb it. This route is
parked at that explicit point.

## 1. Classical legal contacts

Use the physical orientation

    P=partial_t+v.grad_x+L_k,
    L_k f=PV integral [f(z+(0,w))-f(z)]k(t,z,w)nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,
    lambda<=k(t,z,w)=k(t,z,-w)<=Lambda.

Let F>=0 be a classical global height, with all required full-tail
integrals finite, and suppose PF<=A at the selected sending contacts.
Let g be the WTA36 tail-integral weight, with its fixed structural
exponents p=1/q, u=1+epsilon F, and b(F)=-g'(F)/g(F).

Fix T and a moving observation center y(t) satisfying y_x'=y_v and
y_v'=0. Put h=T-t and use the positive causal hard-cap density K_h of
HCC36. Define

    W(t,z)=g(F(t,z))K_h(y(t)-z),
    M(t)=sup_z W(t,z).                                      (M1)

Only an attained, legal, global phase maximizer is used below. If a
native extension has a source inequality only in a source box, legality
of that maximizer is an additional obligation. No cutoff commutator or
boundary source is omitted by the phrase "global maximizer."

At a time where the usual attained compact-contact Danskin calculation
applies and M is differentiable, let z_t be an active maximizer. Then

    grad_z W(t,z_t)=0,
    L_k W(t,z_t)<=0,
    M'(t)=(partial_t+v_t.grad_x)W(t,z_t)>=PW(t,z_t).    (M2)

The same local assertion can be read at a smooth strict maximizing
contact without invoking any global regularity of M. In particular M2
is not a conclusion from an arbitrary one-sided terminal-time maximum.

## 2. Every true receiver and the full original row

Write K=K_h(y-z), K'=K_h(y-z-(0,w)), and F'=F(t,z+(0,w)).
The exact product identity is

    PW=g(F) D K+g'(F)K PF
       +integral [g(F')K'-g(F)K-g'(F)K(F'-F)]k nu,
    D=partial_t+v.grad_x.                               (M3)

The paired form, or the usual odd small-mark compensation, is used
when necessary. Every term in M3 is evaluated at the same actual source
row. In particular no row is averaged over optimizer locations.

Since g'<0 and PF<=A, WTA36's exact all-receiver conjugate gives

    PW/W >= D K/K-A b(F)
                 +PV integral f_F(log(K'/K))k nu.       (M4)

The maximizer property also gives g(F')K'<=g(F)K. It is compatible
with M3, but does not turn any receiver height into a newly selected
independent variable: the minimization in M4 is just a lower bound
for the original receiving values.

HHD36 gives, for every fixed max(1,sigma)<r<2,

    log(K'/K)>=zeta.w-C_r h^(-r/sigma)|w|^r,
    zeta=grad_v log K_h(y-z),                            (M5)

where the gradient is with respect to the sending velocity and hence
has the appropriate negative sign relative to the noise score.
Applying WNC36 to the full original even row yields

    PV integral f_F(log(K'/K))k nu
      >=c|zeta|^sigma u^(p(1-sigma))
                      -(C_r/h)u^(p(1-sigma/r)).          (M6)

All constants include the fixed hard-cap observer parameters. They
are independent of epsilon except through the displayed u and b.

## 3. Exact kinetic age derivative

The causal density satisfies the exact identity

    partial_h K_h=B_h K_h+v_noise.grad_x K_h.

For the moving y chosen in M1, v_noise=y_v-v. Therefore

    D K_h(y-z)=-B_h K_h(y-z).                            (M7)

Combining M2, M4, M6, and M7 proves at the declared contact

    M'/M >= -B_hK_h/K_h-A b(F)
               +c|zeta|^sigma u^(p(1-sigma))
               -(C_r/h)u^(p(1-sigma/r)).                (M8)

Equivalently, at a genuine smooth interior spacetime maximum of
exp(-q(t))W, global in the phase receiver variable, one obtains

    c|zeta|^sigma u^(p(1-sigma))
       <=q'(t)+B_hK_h/K_h+A b(F)
                         +(C_r/h)u^(p(1-sigma/r)).       (M9)

No posterior relative activity a/g occurs in M8--M9. These are actual
single-contact inequalities and do not require identifying an HSP
auxiliary height with a deterministic envelope value.

## 4. What remains unclosed

Write Z=S_h^(-1)(y-z). HCC36 gives only the complete clock estimate

    |B_hK_h|/K_h <=(C/h)[1+|Z|log(2+|Z|)].              (M10)

HLS32 bounds the physical vertical score by

    |zeta| <= C h^(-1/sigma)log(2+|Z|).                (M11)

Consequently the positive term presently retained in M8 cannot be
used, on the basis of M10--M11, to absorb the full clock at arbitrarily
distant normalized outputs. Already at a fixed finite height, its
available growth is at most h^(-1)(log|Z|)^sigma, whereas the available
adverse clock bound has order h^(-1)|Z|log|Z|. This is a comparison of
the proved estimates, not a lower bound asserting that every output
attains the adverse clock size.

An actual two-colour contact constraint might still exclude the
offending contact regime, or a sharper jointly signed kernel/receiver
calculation might improve M8. Neither is proved here. The identity
alone gives no native same-time communication or regularity theorem.

## 5. Relation to earlier source and envelope routes

SXF35 v2 already proved a full-tail positive velocity score for a
super-Gaussian observer and exponential height weight when sigma>1.
Its coefficient (1+theta H)^(1-sigma) and exact kinetic material term
were explicitly retained; matching the velocity score to the kinetic
clock recovered a linear logarithmic price. WTA36 supplies a different,
all-order positive affine conjugate, but applying it at a maximizer does
not itself cancel the material derivative.

JPE34 already recovered the affine transport cancellation for a full
phase barycentric convex envelope, with its quadratic collision price
and genuine contact legality obligations. M1 is a single-product
maximum, so it uses no barycentric face identity. It also proves no new
normal-image or source transfer estimate of the kind left open there.

### Exact inputs

* WTA36, `particle_weibull_tail_height_affine_coercivity.md`,
  `b2871c04fcbef90f07a5fa9b5b36f5c694d55e43`.
* WNC36, `particle_weibull_nonaffine_original_row_cost.md`,
  `6a6f7d885c48c8fb4185272a5f4b9380f4d5afb9`.
* HHD36, `particle_hardcap_hessian_decay_and_holder_score.md`,
  `6c2c71442085f65e08840812a61c60ee935cc464`.
* HCC36, `direct_hardcap_copy_clock_and_native_noise_ceiling.md`,
  `4e832df0e8d5ec180915bb537d52f5bf02af307f`.
* SXF35 v2,
  `research/2026-11-20-duality-contact/notes/alternative_supergaussian_full_tail_exponential_source_v2.md`,
  `f497665753936711a9668db0f2a35b945e270f72`, with independent audit
  `cc32942f52964ffed8e584ab6277708c1c0235c6`.
* JPE34,
  `research/2026-11-20-duality-contact/provenance/envelope_sources/research/2026-11-20-duality-regularisation/notes/mollification_joint_phase_envelope_final_check.md`,
  `26fa2b1055d94d51794700d700c45b106509166f`.
