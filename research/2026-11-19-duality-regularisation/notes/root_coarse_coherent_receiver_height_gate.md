# A receiver-relative height criterion for the coarse coherent face

Date: 2026-11-19. Author: `/root`.
Status: exact conditional comparison and quantitative remaining gate. This is a synthesis interface for the positive matrix Brier route, not a proof of the target or a new estimate for the missing receiver-weighted height.

## 1. Common output component on the original two laws

For each original anchor colour i, let P_i be its actual law and let H_i>=0 be its declared terminal native height. Work at fixed original parameters and classical stage. A sigma-field G contains the original current history and any explicitly revealed clock data. The observation O is obtained from G by the SAME independent observation-noise channel as in the coherent bridge construction.

For a feature parameter vartheta>0 set

    h_i=E_i[exp(-vartheta H_i/2)|G],
    N_i(A)=E_i[h_i^2 1_(O in A)],
    P_i^O(A)=P_i(O in A).                                      (C1)

The original clock/law and terminal target are not changed. If the full observer includes the clock, O denotes that joint output throughout.

Suppose gamma is a common finite submeasure,

    0<=gamma<=P_0^O,   0<=gamma<=P_1^O,   b=gamma(total)>0.      (C2)

Define its original receiver-weighted terminal height by

    H_gamma=(1/b) sum_i integral E_i[H_i|O=y] gamma(dy).         (C3)

An infinite value is allowed and gives only the trivial bound below. No ordinary phase density is assumed.

## 2. Exact coherent coarse lower bound

The common-channel conditional independence in C1 gives

    E_i[h_i|O]=E_i[exp(-vartheta H_i/2)|O].

Conditional Jensen twice therefore yields

    E_i[h_i^2|O]
       >=(E_i[h_i|O])^2
       >=exp[-vartheta E_i(H_i|O)].                           (C4)

Let mu dominate the two output laws and gamma, with densities p_i and r respectively. The observed weighted density n_i satisfies

    n_i>=p_i exp(-vartheta m_i)>=r exp(-vartheta m_i),
    m_i=E_i[H_i|O].

Since xy/(x+y)>=min(x,y)/2 for nonnegative x,y,

    integral n_0 n_1/(n_0+n_1) dmu
       >=(1/2) integral exp[-vartheta max(m_0,m_1)] dgamma
       >=(1/2) integral exp[-vartheta(m_0+m_1)] dgamma
       >=(b/2) exp(-vartheta H_gamma).                        (C5)

The last step is Jensen under gamma/b. Every measure in this comparison is an ORIGINAL output or a submeasure of it. This is not a bound on a new conditioned physical process.

The result applies equally to a finite physical-time output measure, with its total time weight retained in b. It also applies if N_i are own-colour subpopulations of the full two-feature population: adding the other nonnegative subpopulations only increases the homogeneous Brier risk, whose two first variations are nonnegative.

## 3. What an unconditional source estimate actually supplies

If only the original expectations E_i H_i<=S_i tau are known, C2 gives

    H_gamma<=[(S_0+S_1)tau]/b.                               (C6)

The division by b is real. Thus an unconditional source budget yields the valid but potentially very small lower bound

    (b/2) exp[-vartheta(S_0+S_1)tau/b].                       (C7)

For a time-averaged coarse face with terminal target t+R, its numerator is the corresponding original integral of the terminal heights; one cannot replace t+R by t. In particular the coherent terminal family retains the future-lag source price.

The earlier receiver-relative duality work,
`duality_source_relative_overlap_and_joint_colour_criterion.md`,
`509c2275b94f4739f12c04d90243fa63213e85c7`, already isolates original receiver-weighted losses rather than an independent new law. Formula C3 is the analogous conditional height needed by this particular coherent coarse face. The elementary Jensen comparison itself is not asserted to be a new general principle.

## 4. The strict inequality that still has to be proved

The new positive matrix action,
`challenge_positive_matrix_brier_risk_log_coercivity.md`,
`3c2c2d115d14b0a7ea09f0dfe0fb458bf1744cd5`,
and the actual clock/source estimates do not alone give a contradiction.
After integrating the EXACT signed kinetic rectangle, a sufficient test would have the form

    total adverse history + bracket + other boundary/source terms
                   < (b/2) exp(-vartheta H_gamma),             (C8)

with the fine native face vanishing and every other retained face assigned its correct sign.

A weighted exponential-feature classifier may turn a microscopic history bound into a power of its observation scale R. If its contribution is estimated by `A exp[-c vartheta log(1/R)]`, making vartheta large beats the coarse exponential only when

    c log(1/R)>H_gamma,                                      (C9)

and then only after the remaining bracket and boundary terms in C8 are also paid. Those other terms may grow with vartheta. Neither C9 nor C8 follows merely from summability of the history estimate.

Likewise, replacing C3 by C6 can be far too expensive when the common output mass b is small. This is a diagnosis of that certificate, not a theorem that the actual H_gamma is large and not a counterexample to the target.

## 5. Next concrete action

Construct a common output component gamma for the SAME small-amplitude full-phase Gaussian observer used by the positive matrix action, and estimate C3 using the original receiving source/capacity. Compare its bound, the actual bracket payment, and all time/lag faces in C8 before optimizing vartheta or R. A logarithmic receiver-height estimate would be qualitatively stronger than dividing an unconditional source by a rare common mass, but no such estimate has been proved here.

A capped terminal lag would change the coherent characteristic target and introduce an additional time-target derivative. The honest source inequality is not automatically valid after revealing the complete future clock. Such a modification must write and pay that new derivative explicitly; it is not a free way to erase the future-lag term in C6.
