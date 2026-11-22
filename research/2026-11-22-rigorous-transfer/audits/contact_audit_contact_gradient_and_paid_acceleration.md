# Independent review of CGA35 contact gradients and paid acceleration

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Reviewed source: `notes/communication_contact_gradient_and_paid_acceleration.md`.
Exact Git blob: **f5d7476a4eaffe760601f826a8ef57947b5ecd3d**.
Verdict: **NO_GAP_FOUND in the declared finite-law scope**.

This is an independent reconstruction of the written contact-gradient,
frozen-control and normalized-ledger arguments, not formal verification.
It does not certify a communication theorem or the unrestricted target.

## 1. Pointwise cone estimate

At a genuine smooth velocity contact, the upper supporting parabola for
G(v-w), combined with the separate global bound G(v+w)<=1, gives

    delta_w^2 G<=delta-p.w+(q/2)|w|^2.

On ell<=|w|<=2ell and p.w>=(|p|/2)|w|, the negative paired difference
is at least (|p|ell/2-delta-2q ell^2)_+. The cone has a structural
positive angular fraction in every dimension (one half-annulus in
d=1) and stable mass comparable to ell^(-sigma). The factor one half
in N changes only the structural constant. Rearrangement yields CGA3,
including the zero-positive-part case. No illegal one-sided singular
first-moment integral or row derivative occurs.

## 2. Construction and modulus passage

The finite control is chosen from the post-reset past and frozen until
the next deterministic mesh time. Conditional on that past, its phase
law is precisely the constant-c kinetic stable law plus the explicit
linear/quadratic acceleration shift. Thus positive-age densities and
the original a.e.-source evaluation remain valid. This argument does
not assert a density theorem for an arbitrary Borel feedback SDE.

N_ell only uses a finite annulus inside the declared classical receiving
box. At fixed ell its continuity, the continuity of grad_v G, and the
usual finite receiving P^R continuity give CGA5--6. The extra velocity
motion B Delta vanishes in the same fixed-stage modulus calculation.
The large-increment event uses the literal stable maximal probability.
The full negative curvature and birth are not truncated. Uniformity
under an extra honest stop follows by restricting the same nonnegative
error integral.

## 3. Normalized absorption and constants

Dividing the acceleration price by q gives

    C B[a/ell+ell+ell^(sigma-1)N/q].

CGA7 therefore spends at most v_q a/8 and eta N/(8q).
Weakening the remaining coefficients to 3/4, then using one quarter
of v_q for the scalar Young maximum, leaves the displayed half of
the damping and at least half of the N reserve. The coefficients in
CGA8--11 are consequently safe rather than sharp.

The reset gain and actual q at a stopping receiver have the inherited
RSC signs. Each finite reset is integrable before using the ledger;
its conditional variance is bounded by 2/q_0 from the elementary
contact identity. There is no circular martingale integrability claim.

For sigma>1, ell=v_q^(-kappa), 0<kappa<1, satisfies both absorption
conditions for every fixed B. For sigma=1 only the explicitly stated
small fixed B is covered. The note correctly makes no fixed nonzero
control assertion for sigma<1 by this argument.

## 4. Gradient and material resources

The retained damping gives E int a<=2 E_CGA/v_q. Jensen on the live
probability-time measure of total mass at most T gives the exact factor
T^(1-gamma)=T^beta in CGA13. Integrating the three terms in CGA5 gives
CGA14 with the stated full N reserve. Each term vanishes in the claimed
controlled regime, after the literal receiver and mesh errors are paid.

The normalized signed Dynkin identity for G has favorable reset and
normalization terms. Bounding the negative part of its controlled
generator by A alpha+(Lambda-c)P+B|grad_vG| pays its full absolute
action. Subtracting the paid reference collision and acceleration then
pays the ORIGINAL material derivative YG, as claimed.

For G^2 the negative-curvature reserve is multiplied by 2G. The gradient
term is multiplied by the same 2G, so its N contribution is absorbed
BEFORE that nonnegative G-weighted reserve is dropped. The deficit
factor satisfies 2G(1-G)<=1-G^2, and the power price is controlled by
the normalized squared deficit. Thus the stated doubled-cost argument
pays Gamma_c(G) and reset feature squares. The unweighted full N and
original Gamma_k(G) resources are supplied by the original G ledger,
not by pretending the G^2 reserve is unweighted.

## 5. The uncontrolled consequence at every order

For sigma<1, with m=max(E_0,v_q^(-1)) and ell=sqrt(m),

    E_0/(ell v_q)<=sqrt(m)/v_q,
    E_0 ell^(sigma-1)<=m^((1+sigma)/2).

Both vanish. The sigma>=1 case is simpler. To implement the written
order without a cosmetic mesh dependence, take E_0 here to be an
explicit upper budget with a preassigned small error allowance; choose
ell from that bound, then choose the final mesh to meet the allowance.
The fixed-stage modulus argument permits exactly this order. This is
the intended constructive reading of CGA16, not a new hypothesis.

## 6. Limits of this review

The same actual controlled law, original native field, complete
receiving integrals, true exits and finite control filtration are kept
throughout. The final maximal feature stop is an honest stop of that
law. No claim of regularity under arbitrary feedback, no unpriced
steering, and no comparison of a changing native field on merely close
paths is used. The two explanatory clarifications in Sections 4--5
above do not alter a source inequality or theorem scope.
