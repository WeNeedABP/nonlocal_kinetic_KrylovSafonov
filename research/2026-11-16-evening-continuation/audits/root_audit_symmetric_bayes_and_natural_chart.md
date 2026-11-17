# Independent reconstruction of SMB26 and NCF26

Date: 2026-11-16 UTC. Reviewer: `/root`.
Status: CHECKED within the scopes below. This is a written mathematical
audit, not formal verification or an external expert review.

## Frozen sources and scope

- SMB26 v1, `../notes/fourier_symmetric_matrix_bayes_predictor_and_cone_risk.md`,
  blob `d90b6f4e2c44ac36c162b1fb3c7a360c02d1bb42`.
- NCF26 v1, `../notes/fourier_natural_bounded_chart_feature_generator.md`,
  blob `2f13418b8e84a6e5243070a0be7848c747f66b07`.
- NLA v2, `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
  blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`, exact natural
  generator, canonical compensation and retained product-reset channel.

Both source notes were read completely and their essential calculations
reconstructed. The bounded-chart proposal and generator objective were
discussed jointly before NCF was written; that co-derivation is disclosed.
The following audit does not enlarge either statement to the full
native risk ledger or the unrestricted Holder target.

## 1. Symmetric minimization and all source terms

For `M=M0+M1`, expand the loss as

    F(W)=Tr[M W^2]-2Tr[M1 W]+Tr[M1],  W=W^T.

Its derivative against every symmetric matrix vanishes exactly when
`MW+WM=2M1`. The integral formula `2 int exp(-tM)M1 exp(-tM)dt`
solves this equation and, by `0<=M1<=M`, lies between zero and the
identity. Thus the boundedness is proved rather than imposed after
optimizing. Expansion at the optimizer gives precisely
`F(W+H)-F(W)=Tr[H M H]` for symmetric H. Both trace forms of SMB6
follow by taking the trace of the Sylvester equation, with and without
one factor W.

When M is singular, positivity forces both color matrices to annihilate
its common kernel. The prescribed half-identity on that kernel and
the explicit entries on its complement are the limit under the
stated equal regularization. There are no omitted cross-block terms.
Risk values and the finite gap identity remain independent of the
irrelevant kernel block. The note correctly avoids claiming arbitrary
differentiability at a changing rank.

For a second pair N and its optimizer Z, evaluate its loss at the
CURRENT W. The exact difference is the refitted N-risk PLUS
`Tr[(Z-W)N(Z-W)]`. Consequently SMB9 and SMB10 have the stated signs.
In particular there is no license to replace an incoming loss by the
incoming Bayes risk. The envelope formula is used only in its declared
smooth positive-definite setting.

The output-shift calculation is also exact:

    F_A(W)-F_A(W+Delta)
       =2Tr[Delta(A1-AW)]-Tr[Delta A Delta].

All matrices W, Delta and A_i involved in this calculation are
symmetric. The linear trace vanishes when A_i=M_i by the symmetric
part of the Sylvester equation, not for an arbitrary receiving or
coefficient-weighted pair.

## 2. Sharp comparison with the original binary loss

For the common cone `psi=(1,a beta)`, `|beta|<=1`, the lower
inner-product bound `u.v>=1-a^2` holds for every pair of features.
Symmetry of W gives

    u.v=(Wu).v+u.(I-W)v.

Averaging over the two independent conditional color features,
applying Cauchy--Schwarz, then the weighted two-term inequality gives
exactly `R >= ((1-a^2)^2/(1+a^2)) P0P1/(P0+P1)`.
There is no unnecessary factor two. The scalar competitor `pI`
gives the stated upper bound. The equal-color two-feature example
in SMB14 achieves the lower coefficient, including the singular
a=0 limit. Normalizing by `sqrt(1+a^2)` gives

    ((1-a^2)/(1+a^2))^2 B <= R <= B.

This proof uses neither an inverse moment matrix nor a conditional
covariance lower bound. Its limitation to the specified cone is
essential: the nonnormal oblique-prediction example indeed makes
the unrestricted parallel-sum risk vanish.

## 3. The natural full-tail feature generator

The compensated natural generator is kept exactly as
`L^g f=g^-1 L_q(gf)-f g^-1 L_q g`. Original evenness pays the
paired local Taylor expansion; it is not asserted for the transformed
kernel. For h=g or g beta_j and R=<v>, the local contribution is
bounded by `C R^(-d-2sigma)`. The tail is split into endpoints
near the origin and endpoints of size comparable to or above R.
The former has finite total h-mass times `C R^(-d-sigma)`;
the latter is at most `C R^(-d-2sigma)`. These give the claimed
relative bound `|L_q h|<=Cg` with no derivative of q.

The SAME genuine reset in NLA has rate a_* and receiver eta. It
therefore yields

    Gamma^g(b.beta) >= a_* Var_eta(b.beta)
                    = a_* c_eta |b|^2.

The bounded natural drift `L^g beta` and this lower bound imply
`|L^g f_z|^2<=C0 Gamma^g(f_z)` for `f_z=z.psi`.
The exact product rule and Young's inequality then give

    L^g(f_z^2) >= (1/2)Gamma^g(f_z)-2C0 f_z^2.

This proves NCF10--11, with full receiving tails and canonical drift.
The compensation and finite square increment are legitimate for
every 0<sigma<2. A bounded constant estimate has not been integrated
against the infinite small-mark intensity.

## 4. A useful explicit consequence, with its exact limitation

For every FIXED `0<a<1`, NCF11 also implies constants c_a,C_a>0
such that, in Loewner order,

    L^g G+C_a G >= c_a I_(d+1).

Indeed add one more positive multiple of `f_z^2` to NCF10 and use
`|z0|^2<=2|f_z|^2+2a^2|zv|^2`. Constants may degenerate as a tends
to zero; a is fixed before the native limit.

At a frozen current symmetric predictor, this pays the REVERSE
feature-generator contribution by

    C_a R - c_a sum_i P_i Tr[(iI-W)^2].

Writing `p=P1/(P0+P1)` and `r=Pp(1-p)`, the retained negative term
equals `-c_a[P Tr[(W-pI)^2]+(d+1)r]`. It is a legitimate bounded
rate coercive term. It is not, by itself, a bound for a current with
critical inverse-age coefficients, a physical output-shift term, or
the incoming source at rate 1/h.

## Audit conclusion

No gap was found in SMB1--14 or NCF1--11 within their stated scopes.
They supply a bounded symmetric predictor, an exact source-refit gap,
a sharp scalar-loss comparison, and a full-tail natural feature
estimate. The full same-prior kinetic ledger must still retain its
receiving-matrix coefficient covariance, copy contribution, literal
source loss and all limits. No unrestricted regularity conclusion
follows from this audit.
