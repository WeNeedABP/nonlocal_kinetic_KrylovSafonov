# Independent audit: positive cell channels and entropy-weighted sources

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Identifier: **PCE28-AUDIT**, version 1.

Audited source:

- notes/root_positive_cell_channels_entropy_weighted_source.md
- PCE28 version 1
- exact Git blob 559287ad7c3006b25da1517bcbae6aab5bd2a8d1

Verdict: **NO_GAP_FOUND** at the stated same-law source, positive
dictionary, and polynomial factor-cost scope. No signed finite-factor
binary current is proved by the audited note.

## 1. Dependencies actually checked

The complete PCE28 note was read. Its source hash was checked locally.
The complete OGQ28 v2 partition/cancellation argument was reread, together
with the exact previously audited EWR28 v2 weighted derivative theorem.

- EWR28 v2:
  387989a2fc5d9c5fca1d5302bcd87f450345bf3a.
- My full EWR audit:
  receiving_audit_entropy_weighted_mark_residual.md,
  9db81169296e1f79c639257d25de417ddd445adf.
- OGQ28 v2:
  145d6b46de510e0bc0c8dd5dad341936d9149aab.
- CSP28 v2:
  63c7990674ab58bf8a66cecf64aeb09c3c618a56.
- The safe PEA exponent is used with its existing RQP28 scope;
  PCE does not apply PEA to a substituted physical law.

## 2. Partition, positivity, and fixed labels

A radial mesh of relative size epsilon and a projective angular mesh
of diameter O(epsilon) use O(epsilon^(-d)) cells per dyadic shell.
Every cell can be kept within its one declared dyadic shell.
The number of shells is

    O[1+log(4B/r_min)]
      =O[Z+log B+log(1/tau)],

with structural dependence on sigma. This gives PCE1 for all d>=1;
in d=1 the projective angular factor is constant.

Each centrally symmetric cell has finite positive stable mass.
The exact cell mean remains in [lambda,Lambda], and its difference
from lambda is nonnegative. Therefore

    qhat_h=lambda+sum_active(q_j-lambda)1_Ej

really is a full stable baseline plus finitely many nonnegative
finite-activity channels. It stays between lambda and Lambda and
is increment-even.

The sender vector contains EVERY declared cell coefficient and is
independent of h. The mark vector has its constant baseline entry
and at most one nonzero cell entry at any mark. Thus its norm is
at most sqrt(2), and PCE3 follows exactly. Activating whole shells
changes only the declared mark mask c_h, not the latent vector b.

The finite-activity assertion is at each fixed declared floor.
Individual cell intensities need not remain uniformly bounded as
r_min tends to zero. No such intensity bound is claimed or needed
for PCE7--8; a later channel argument must not silently add one.

## 3. Weighted first differences

For fixed actual CSP gradients beta_i, the derivative of the paired
kernel increment is

    D_w J_w K
      =[L^T grad K(.+Lw)-L^T grad K(.-Lw)]/2.

The EWR first-derivative estimate bounds its weighted norm by
C kappa(1+u^2), where u=kappa|w|. Integrating the second derivative
from w=0 bounds the same norm by
C kappa^2|w|(1+u^2). Taking the better bound proves PCE4.

After orienting the representative by evenness, every relative-cell
segment has length at most epsilon|w| and stays at mark lengths
comparable to |w|. Applying PCE4 on that segment gives exactly

    C epsilon min(u^2,u)(1+u^2),

as asserted in PCE5. The output gradients are held fixed throughout
this comparison. They are not differentiated or recomputed at a
representative mark.

The cancellation

    int_Ej(q(zeta,w)-q_j(zeta))nu(dw)=0

holds for every actual sender. Subtracting J_(w_j)K inside that
literal residual is therefore exact before integrating in the
sender law or against beta_i. No pointwise likelihood-ratio bound,
law substitution, or regularity of q in w is needed.

On active shells u<=C B. The small-u radial integral is bounded
by C int_0^1 u^(1-sigma)du. The large-u part is bounded by
C int_1^(C B)u^(2-sigma)du, plus smaller powers. Both are finite
for 0<sigma<2, and their sum is O(B^(3-sigma)). This reconstructs
PCE6, including the borderline sigma=1 logarithm inside the stated
larger power bound.

## 4. Core, receiving tail, and actual legality

The omitted small ball has kappa r_min<=tau^(1/(2-sigma))<=1.
The paired EWR second-derivative estimate gives

    C kappa^2 r_min^(2-sigma)<=C tau kappa^sigma.

Outside the active shells, after the small core, all remaining marks
have length at least c B/kappa. The declared outer cutoff 4B is
adequate because kappa>=1 on h<=1. Here qhat=lambda, so q-lambda>=0.
The two ACTUAL receiving terms are nonnegative against beta_i>=0.
The remaining sender term is bounded using the exact CSP Euler
inequality sum_i beta_i P_i<=Htilde. This gives the lower tail bound

    -C kappa^sigma B^(-sigma) E.

Its direction is correctly a lower bound for the signed binary
source. It is not an absolute tail estimate or an upper power bound.

At fixed positive delta and h0, the global CSP gradient bound and
the usual paired kernel L1 estimate make the complete actual source
pairing absolutely finite. The weighted polynomial-in-mark estimate
is used only on the active finite radius, not integrated over the
whole stable tail. Thus the EWR v2 legality repair is preserved.

Combining these three disjoint portions proves PCE7.

## 5. Integration and parameter selection

The complete law has bounded mass, and Htilde<=C P uniformly under
the declared delta log M_den bound. Also

    int_h0^1 kappa_h^sigma dh=log(1/h0)<=Z.

Integration over the fixed physical strip therefore gives PCE8.
The proposed choices require exactly

    s0>1,
    b sigma>1,
    a>1+b(3-sigma).

They make all three errors tend to zero. The cell count is
O(Z^(1+ad)), and the displayed safe exponent delta gives
delta log M_den ->0. There is no hidden factor 1/delta in the
source certificate.

## 6. Scope retained after audit

This is a genuine strengthening of the available dictionary
interface: its excess channels are nonnegative, its latent labels
are fixed, and its true source is paid in the actual binary
gradients. It does not establish a sign for a channel posterior
potential, a finite-factor rectangle theorem, or a kinetic Holder
estimate. Those remain separate mathematical obligations.

No repair to the audited source is requested.
