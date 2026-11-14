# The balanced two-copy posterior: exact core current and source interface

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **BCP**, version 1.
Status: exact identities and a remaining construction gate; no target closure.

The opposite-color posterior pair has mass equal to the Bayes risk.
Its denominator derivative has a favorable exact cancellation under
a common physical jump channel. Estimating the extra posterior scores
absolutely before using this cancellation would lose a retained square.
The identity does not construct the correlated native child population
needed to cancel IRA's reaction.

## 1. Balanced marginals and their two-copy representation

At one fixed observation time let the two finite colored measures be

    N_i(dz,df)=n_i(dz,f)df,       p_i(f)=int n_i(dz,f),
    p=p_0+p_1,                  u=p_1/p,
    r_i(f)=|i-u(f)|,            a(f)=p_0 p_1/p.

The latent state z includes every variable suppressed by the ONE
observation. Work where p>0 and use the zero convention elsewhere.
Define the opposite-color pair measure

    Pi(dz_0,dz_1,df)
          =n_0(dz_0,f)n_1(dz_1,f)df/p(f).                (BCP1)

Its total mass is R=int a(f)df. Its two latent marginals are exactly

    N_0 r_0,       N_1 r_1,                              (BCP2)

because r_0=u and r_1=1-u. Their projected output densities are both
a(f). Equivalently, balancing a colored experiment by error magnitude
r_i makes its two projected colors equal, and its total mass is 2R.
This does not say that its latent parents or conditional physical rows
have become equal.

## 2. Exact positive source under a common forward jump channel

Let a common nonnegative jump rate k(f,w) act on both colors, first
with a finite mark cutoff. Its forward operator is

    L^*b(f)=int [b(f-w)k(f-w,w)-b(f)k(f,w)]nu(dw).        (BCP3)

Suppose partial_t p_i=L^*p_i. Put Psi(p_0,p_1)=p_0p_1/(p_0+p_1).
Its first derivatives are

    partial_(p_0)Psi=u^2=r_0^2,
    partial_(p_1)Psi=(1-u)^2=r_1^2.                     (BCP4)

For p'=(p'_0,p'_1), write p'=p'_0+p'_1 and u'=p'_1/p'.
The exact concavity remainder is

    grad Psi(p).p'-Psi(p')=p'(u'-u)^2.                  (BCP5)

The outgoing terms in the chain rule cancel by the degree-one
homogeneity grad Psi(p).p=Psi(p). Therefore the balanced density
satisfies the local exact identity

    (partial_t-L^*)a(f)
       =int k(f-w,w)p(f-w)[u(f-w)-u(f)]^2 nu(dw)
       =:G(f)>=0.                                      (BCP6)

In particular

    partial_t R
       =int p(f)k(f,w)[u(f+w)-u(f)]^2 df nu(dw).         (BCP7)

No symmetry of the common rate is needed for BCP6. For a constant
translation channel this is precisely the familiar nonnegative
forward mixing form, hence the negative reverse-time physical form.
The derivative of 1/p in BCP1 has not been discarded; it is what
produces BCP5 instead of an uncontrolled posterior-score term.

If instead

    partial_t p_i=L^*p_i+e_i,

then the full exact correction is simply

    (partial_t-L^*)a=G+sum_i r_i^2 e_i.                 (BCP8)

Thus the two-copy rewriting does not remove a signed residual source.
It identifies the favorable common-channel contribution exactly.
The finite-cutoff identities pass to full channels whenever the
original current's established integrability and cutoff passage apply.

For RKR, the constant original core supplies this common principal
form. With the native observation ground retained, its usual paired
ground commutators must still be included. RKR pays them by a bounded
risk term and a fixed fraction of the physical square. On small marks,
bounded relative ground shifts make the common-core form comparable
to the square retained in RKR. BCP does not assert that those
commutators vanish or that a correlated residual row has become common.

## 3. The exact color-row remainder

For clarity, suppose the observed colored rates are k_i(f,w), and set

    k_bar=(1-u)k_0+u k_1,
    c=u(1-u)(k_1-k_0)=Cov(I,k_I | F=f),
    Delta_w u=u(f+w)-u(f).

The integrated forward current is exactly

    partial_t R
       =int p(f)[k_bar(f,w)(Delta_w u)^2
                         -2c(f,w)Delta_w u]df nu(dw).    (BCP9)

This follows by expanding
E[k_I{(I-u(f+w))^2-(I-u(f))^2}|F=f]. With an original even
principal row, pairing w and -w turns the last term into the
usual signed coefficient-color second-difference term. Its ground
corrections remain those in PRC/RKR.

BCP6 is consequently a genuine favorable identity for the reserved
common core. It is not a proof that BCP1 has an autonomous favorable
generator under the entire latent, color-dependent observed row.

## 4. A balanced source would have the right mass and cubic loss

At the level of one observed measure, consider the proposed source

    B_i(dz,df)=beta r_i(f)N_i(dz,df),       beta>=0.      (BCP10)

Its total mass is 2beta R. Its loss measured with the ORIGINAL
posterior u is

    sum_i int r_i^2 dB_i
       =beta int a(f)[u(f)^2+(1-u(f))^2]df
       =beta int a(f)[1-2u(f)(1-u(f))]df.

Therefore

    beta R/2 <= source loss <= beta R.                  (BCP11)

At birth, each extended source is bounded by beta N_i, so any
nonnegative native error integral transfers with that factor at the
same displayed time. This is not yet a bound for its subsequent
physical descendants or for its full reference current.

The scaling is potentially useful: beta of order 1/(tau z) and
R of order 1/z would give an integrable extra mass rate in the
fine logarithmic variable, unlike CRF's mass-proportional feedback.
This observation is conditional on constructing BCP10 with the
required actual chronology and current; it is not such a construction.

## 5. Independent reference resampling loses the source gain

The loss in BCP11 depends on using the SAME output in the balancing
weight and in the source loss. If a physical parent is selected with
conditional weight E_ref r_i(F_0), then observed using an independent
fresh reference F_1, its source loss is a product

    E_ref r_i(F_0) * E_ref r_i(F_1)^2,                   (BCP12)

not E_ref r_i(F)^3.

A binary symmetric observation gives an exact test. Let I be fair and
F=I with probability 1-epsilon, F=1-I otherwise. Put
R=epsilon(1-epsilon). For EACH physical parent/color,

    E_ref r_i=2R,       E_ref r_i^2=R.

Independent resampling therefore gives source loss 2R^2, whereas
the coupled expression is R[1-2R]>=R/2. The constants cannot be
made uniform as epsilon tends to zero. This calculation is only an
interface countertest; it is not a native counterexample.

Keeping the selected reference variables instead preserves BCP11
at the birth face, but correlates those variables with the physical
history. The factorized M_t times K_(A tau) representation used in
RKP/IRA is then no longer automatic. In a two-copy representation,
even simultaneous common jumps do not by themselves preserve one
common observation through the two different reference transport
velocities. Its generator and reference dilation must be calculated.

BCP6 shows that the denominator/score part of such a calculation
should be kept signed: the common core has exactly the favorable
Jensen remainder. What remains is an actual correlated-source
construction retaining the residual full row, its common-output
transport, the reference-age faces, and native descendant fidelity.
No absolute O(1/tau) score estimate is asserted to be the sharp
answer to that question, and no cancellation is claimed without it.

## Source bindings and provenance

- RKR v1, `reference_kernel_bound_with_retained_physical_dissipation.md`,
  `bab46f6afa2c623590d1bcb012530cd2bbad71a4`.
- RKP v1, `d2e192bdf1acc218c770f314434f07260a7b53a8`.
- IRA v1, `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`.
- CRF v1, `90f2be565b9fe8606ec2d598baac9f15fae9e9c3`, for the
  contrasting exact mass cost of unweighted feedback.

Root proposed retaining the opposite-color pair and denominator
derivative instead of estimating the new scores absolutely. The
author reconstructed BCP4--9, then checked the balanced-source and
independent-resampling calculations. These are algebraic identities
with the stated dynamic hypotheses, not a new communication theorem.
