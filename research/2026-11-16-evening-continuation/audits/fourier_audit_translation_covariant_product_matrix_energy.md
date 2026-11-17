# Audit of the translation-covariant product matrix energy

Date: 2026-11-17 UTC. Reviewer: `/root/fourier_contrast`.

CANDIDATE_VERSION: TCM26 v1,
`../notes/native_translation_covariant_matrix_product_scores.md`,
Git blob `692bc2ad4ff78ef45445ee8c54dc2b738383fdbf`.

VERDICT: **NO_GAP_FOUND in the stated exact product conjugation,
covariant score/energy identities and unchanged physical ledger.**
A positive-floor spanning-family clarification is recorded in Section 2.
The plain-copy connection, recent/source refit and source sign remain
unpaid as stated. This is not formal verification.

## 1. Review provenance and dependencies

The reviewer read the complete candidate and reconstructed the finite
jump change of variables, posterior stationarity, orthogonal group
adjoint, full-tail Student convolution, and physical shift signs.

The reviewer authored the previously shared SMB26 and NCF26 helper
lemmas. This review is independent reconstruction of TCM's additional
identities, not an independent-origin claim for those helpers.

Exact source versions used:

- SMB26 v1, `d90b6f4e2c44ac36c162b1fb3c7a360c02d1bb42`.
- NCF26 v1, `2f13418b8e84a6e5243070a0be7848c747f66b07`.
- NCM26 v1, `6f0089762906965e7e1f3752547c47d74484abe1`.
- The full NCM ledger audit,
  `fourier_audit_bounded_cone_matrix_native_ledger.md`,
  `5a2d826a0c37ac987fe01d456746d46a13a7fc51`.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
- HVR v1, `39f5d7e13dbbb32466bbae912a7c1c5a05834c14`,
  especially its complete Student/copy estimate HVR17.
- TBC, `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc`,
  including the exact copy law and its relative first/second scores.
- BLC26 v2, `9675387c07ba3257a62d1e6d53048a951022ab4a`,
  for the actual phase-box argument, used with the finite family
  specified next.

These supporting statements were read at their actual source paths
in the same working tree, not inferred from a navigation summary.

## 2. Feature geometry and fixed-floor positivity

The block rotations in TCM2 send each cosine/sine pair at v_j to
the pair at v_j+w_j. They are orthogonal, commute, and preserve
the leading constant coordinate. Thus psi(v+w)=T_w psi(v) exactly
on the REAL velocity space. No velocity quotient or periodic
physical dynamics is introduced.

The feature norm is one, and any two feature vectors have inner
product at least (1-a^2)/(1+a^2). SMB gives TCM3 with exactly the
stated constants.

For the actual recent predictor at a positive observation floor,
the old NCM family of d+1 velocity centers must be enlarged because
the feature dimension is now 2d+1. The same BLC7 proof applies to
the fixed centers

    0,    +(pi/2)e_j,    -(pi/2)e_j,    j=1,...,d.

Their trigonometric feature vectors span the full space: differences
of the two signs isolate the sine coordinate, and their sum minus
twice the vector at zero isolates the cosine coordinate for each j.
Small fixed disjoint velocity balls preserve a positive Gram lower
bound. BLC's actual reachability, compact natural-density comparison,
and positive recent mixture work for this finite compact family
without any change of law. The positive copy kernel then makes M
positive definite on every nonzero birth fiber. No uniform inverse
matrix bound is asserted.

For the literal product source, positive definiteness also follows
directly from eta>0, k_tau>0 and linear independence of the constant
and coordinate sine/cosine functions. Thus its source predictor Z
is smooth at each fixed positive floor.

The covariance of beta under eta is positive definite even though
the cosine means are not zero. A zero variance combination would
be a constant trigonometric function everywhere, forcing all its
nonconstant coefficients to vanish.

To bound L^g beta one uses the direct NLA generator: beta has
bounded first/second derivatives, the small transformed row and
canonical drift have uniform bounds, and the COMPLETE natural
large-mark rate is uniformly bounded. One must not silently use
NCF's stronger derivative DECAY for v/<v>, which these trigonometric
features do not have. The direct NLA argument supplies the required
uniform bound. Together with the retained actual eta reset it gives
TCM4 by the same scalar-square argument.

## 3. Exact conjugation and finite reweighting

In N_i(y+tau w) change the integration variable from u to v+w.
The kernel becomes k_tau(y-x-tau v), the feature becomes
T_w G(v)T_w^T, and the receiver becomes eta(v+w).
Conjugating by T_w^T,T_w gives exactly TCM6.

Orthogonal equivariance of the symmetric regression objective
then identifies K_w Z as the minimizer of the reweighted pair
K_w N_i. This is a statement about the TRUE product source,
not the current evolved population.

For the finite reweighting r_w=eta(v+w)/eta(v), the two least
squares stationarity equations give

    sum_i int r_w |Delta psi|^2
      =sum_i int (r_w-1)e_i dot Delta psi.

All factors belong to the same source prior at the same output.
For |w|<=1 the receiver's bounded log derivative makes r_w
bounded above/below and (r_w-1)^2/r_w<=C|w|^2.
Weighted Cauchy--Schwarz therefore gives TCM7. Neither a matrix
inverse bound nor an unconditioned velocity moment is used.

## 4. Covariant derivatives and their sign

At w=0, differentiation of K_w N gives

    tau partial_j N-[B_j,N].

Equating this with the derivative of eta(v+w) proves TCM8
with the displayed sign. The connection
D_j^cov=tau partial_j-[B_j,.] is a derivation of matrix products.
Applying it to NZ+ZN=2N1 yields exactly TCM10.

The relative Student score supplies the two-sided form bound
on H_i. NCM's ordinary and weighted Sylvester estimates then
give the first bound in TCM11. Its risk-weighted version follows
either from the same stationarity differentiation or from the
coordinate limit in TCM7. Repeating with the relative second
Student derivative gives the asserted bounded second covariant
derivatives. The rotation generators commute, so no extra
connection curvature appears.

These bounds are at the PRODUCT receiver scale, with no factor
a_tau^(-1). They are not claimed for the recent predictor W.

## 5. Full-tail generator and integrated energy

HVR17 proves the absolute paired Student/copy estimate. Its direct
proof is retained in TCM13:

- small marks use relative second derivatives and bounded-shift
  comparison of eta;
- for large marks ell_copy(w)|w|^(-d-sigma)<=C eta(w);
- eta*eta<=C eta follows by splitting the convolution according
  to which of its two arguments has size at least |v|/2.

This keeps the far incoming receiving region near zero. The
paired integral is finite for every sigma<2. It justifies
moving the covariant group generator through the product
integral and gives TCM12, as well as its two-sided Loewner bound.

For bounded matrix fields F,H with one factor integrable,

    int Tr[F K_w H]dy=int Tr[(K_(-w)F)H]dy.

This follows by changing y to y+tau w and using T_(-w)=T_w^T.
The even mark measure therefore makes the covariant generator
self-adjoint in the integrated trace pairing.

Apply it to E_i^2=(iI-Z)^2. Because K_w is an algebra
automorphism, K_w(E_i^2)=(iI-K_w Z)^2. Expanding that square,
the linear term sums to zero by the CURRENT source stationarity,
Sym(N1-NZ)=0. Its quadratic term is precisely

    Tr[(K_w Z-Z)N(K_w Z-Z)].

This proves the equality in TCM14, with no factor 1/2 missing
from the full even-mark convention. The Loewner bound on
L_copy^cov N_i, tested against E_i^2>=0, proves

    Ecal_B^cov<=C A_0^copy int R_B.

TCM7 pays small-mark energy before the limit; bounded Z and
the finite copy tail pay large marks. One can establish
self-adjointness first on finite annuli and then pass by these
bounds. All terms in this product energy are finite.

## 6. The actual physical loss and the untouched copy

For one actual physical mark,

    |(iI-W(y+tau w))psi(v+w)|^2
       =|(iI-T_w^T W(y+tau w)T_w)psi(v)|^2.

This is where orthogonality is essential. It rewrites the
reverse physical loss using SENDER G(v) and the exact current
coefficient-weighted matrices C_i in TCM15. SMB's finite
square identity gives Jcal_cov-Dcal_cov with the displayed
signs. The ordinary NCM feature reaction is included in the
rotation part of this expression and is not lost.

The independent copy changes y but leaves V and its feature
unchanged. Its square is therefore the PLAIN increment
W(y+tau w)-W(y). It is not K_wW-W. The literal source is
unchanged and still uses the current predictor. Thus TCM17
is the exact complete ledger.

At a fixed positive floor, K_wW-W=O(|w|) because the ordinary
output derivative and fixed rotation derivative are bounded.
Pairing the original even row cancels the odd linear part;
the small odd ground ratio leaves an integrable O(|w|^2)
remainder. The full natural large-row rate and copy tail are
finite. These are the same legality checks as NCM, with the
additional bounded rotation matrices. No transformed-row
evenness is assumed.

## 7. Accepted result and remaining work

The accepted new product estimate is a uniformly risk-weighted
all-tail energy for the COVARIANT source predictor. It has
exact source and feature provenance and no critical 1/tau
prefactor.

It does not yet bound the actual plain-copy energy of W,
replace W by the source Z, remove the coefficient covariance,
or give the literal source a sign. A source/current/connection
payment is still required to reach the native fine face.
The unrestricted mathematical target is unaffected by this
auxiliary verdict.
