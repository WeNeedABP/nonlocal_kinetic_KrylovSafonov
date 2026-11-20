# Independent audit: power-height overlap and finite frame

Date: 20 November 2026. Reviewer: `/root/native_challenge`.

CANDIDATE_VERSION:

- `notes/duality_power_height_native_entropy.md`, Git blob
  `13e674b5622671006d849520c148cfacbeca39c2`.
- `notes/root_convex_height_observer_and_finite_frame.md`, Git blob
  `ed9a28cceb10c0c65171f68427f377a52c65ff9e`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate agent reconstructed the
derivatives, source minimization, finite-jump reserve, and frame comparison
from the supplied formulas. This is a written mathematical review, not a
formal certificate. The reviewer also read the previous exact matrix
action `9f6b30714c5459e2fba91c0d312930702b77895d`, current-target rectangle
`e0760d554a5a740c958cd6a54bbcff8a82896431`, mirror classifier
`31c4716bdcd5fa6fab244a338ba2447c36b1d9fd`, and unequal-row diagnostic
`9be10a771c666baaab4ca514bc77124a507b575e`.

SCOPE_CHECKED_AND_NOT_CHECKED: the elementary finite-channel identities,
their strict parameter range, the stated classical bridge product rule,
conditional native chain-rule consequences, and integrability of the
displayed classifier certificate were checked. The cited ZDH32 native
construction and its whole source/exit limit were not independently
reconstructed in this review. Their hypotheses remain inputs. No complete
clock rectangle, comparison of two different Fisher families, or strict
coarse-face conclusion is covered.

VERDICT: NO_GAP_FOUND in the stated finite-channel and conditional scopes.

## Reconstructed fragile step

Write `E=(a0^(-k)+a1^(-k))^(-1/k)` and
`T_i=(E/a_i)^(k+1)`. Differentiation gives

    E_ij=(k+1)(T_i T_j/E-delta_ij T_i/a_i),
    sum_i T_i a_i=E.

For `a_i=K[(u_i)^(-p) mu_i]` along an arbitrary simultaneous height
segment, weighted Cauchy--Schwarz yields

    (a_i')^2/a_i <= (p/(p+1)) a_i''.

Therefore the COMPLETE output second variation, including the changing
posterior, is bounded below by

    [(1-pk)/(p+1)] sum_i T_i a_i''
        +(k+1)(sum_i T_i a_i')^2/E.

The coefficient is strictly positive exactly when `pk<1`; choosing
`p>1` and `k<1/p` is consistent. This is joint convexity in the latent
height variables. It is not convexity in population densities and is not
a positivity claim for the original matrix current with heights frozen.

For a common added observation channel `K1=Q K0`, concavity and degree-one
homogeneity of E give `J1(m)>=J0(m)`. Applying the convexity remainder in
the base channel and subtracting `J1(h)` gives exactly

    J1(m)-J1(h)
      >= DJ0(h)[m-h] - (J1(h)-J0(h)) + base convexity reserve.

This proves the advertised finite changing-frame inequality without
identifying any posterior under the two different channels. The entire
old-feature heat increment remains as a nonnegative debit.

## Other checks

1. In PH4, after dividing by `F_p(u)`, the expression is
   `T' r^(-p)-(p+1)T+pTr`. Its minimizer is
   `r=(T'/T)^(1/(p+1))`, giving the stated sharp right side.
2. In PH6, `R_i=(E/a_i)^k` sums to one. The exponent on R is
   `(kp-1)/(k(p+1))=1-eta`; the exponent on S is eta. Jensen then
   supplies the sign. This uses one shared original rate at each source;
   it supplies no sign after arbitrary row-dependent observation.
3. The bridge identity has current `q p_s F_p'(U_i) A_s grad U_i`
   and birth `(q/2)p_s F_p''(U_i)|grad U_i|_A^2`. Integrating the
   birth and adding the finite entrance Bregman term counts the full
   endpoint convexity remainder once. The signed linear height term
   is separate and still needs its physical/Palm cancellation.
4. The conditional native source bound follows because F is decreasing
   and `-F_p'(u)<=p F_p(u)` for `u>=1`. The separation floor is the
   endpoint maximum of a convex decreasing power under the declared
   lower bound on the sum of heights.
5. The classifier uses `E_k<=min(a0,a1)` only; it does not need E_k to
   equal Brier risk. The tail `z^(-p) log z` is integrable at infinity
   for p>1. This does not remove the fixed-alpha simultaneous floor or
   license an integral to zero age before the ordered native limits.
6. For actual Gaussian covariance `2(C+sB)`, the heat equation is
   `partial_s a=div(B grad a)`. Integration by parts gives the exact
   debit in root equation (9) with no factor one-half.

## Limiting and application cautions retained

Finite bounded heights suffice for every derivative computation above.
Convexity for finite almost-everywhere unbounded heights follows by
truncation and domination by the finite unweighted output masses. A
supporting derivative or a quantitative second-variation reserve at an
unbounded endpoint still requires the displayed integrability; convexity
alone does not supply it. The candidates explicitly retain this point.

The old unequal-row Gaussian diagnostic is compatible with the result:
it concerns matrix-flux action with immutable heights, whereas this
convexity concerns variation of the heights in a fixed channel. It can
still obstruct an attempted free payment of the incoming heat debit.
The next valid calculation is to compare that exact debit with the
entire current-target source-plus-diffusion action on the same mark.
