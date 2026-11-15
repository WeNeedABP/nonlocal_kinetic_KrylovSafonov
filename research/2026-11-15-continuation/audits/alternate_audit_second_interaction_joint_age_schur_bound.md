# Independent audit: the logarithmic second-interaction occupation bound

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.
Verdict: **CHECKED / NO GAP FOUND in KSU's stated second-order scope.**

The exact source is
`../notes/lag_second_interaction_has_a_logarithmic_joint_age_schur_bound.md`,
blob `195cf3402445997e8c26f92b6d8e652b7490c0a1`.
I read and reconstructed the complete argument, especially the order
of shell sums, prefix suprema, age averages, and observation-time cells.
No numerical test is used as evidence for this analytic estimate.

Provenance: I authored the inherited DBI/DWG word formulas and coauthored
the concurrent LGC lower construction. I supplied those exact formulas
to the KSU author. The new joint-age Schur lemma and its second-order
upper application were developed by `/root/lag_flux`; the checking
below independently reconstructs that new upper argument. It is not
presented as an independent rediscovery of the lower example.

## 1. Full affine transition and first-age envelope

For R=|y|+|H|^(1/(1+sigma)), the scaling b=R^(-sigma)s normalizes the
constant and slope in y+bH so that both are bounded and at least one
has a structural lower bound. The affine integral equivalence gives
an action at least c min(s,s^(1+sigma)), valid also for sigma<1.
The upper mark bound is C(1+s)^2 min(R^2|w|^2,1). Its remaining s
integral is finite, giving KSU3 with the full stable beta_B(R).
The R=0 case has zero actual transition and is correctly separated.

On N<=|n|<2N, the first-age scales L=N^(-sigma/(1+sigma)) and
R_0=N^(1/(1+sigma)) satisfy R_0^sigma=L^(-1). The quadratic/bounded
centered-increment inequality and outgoing action therefore give
KSU4 POINTWISE, not merely after age integration. This is why its
common density L^(-1)psi(a/L) can be kept through the next interface.
No relation between a phase shift and its mark band enters either bound.

## 2. The sum/sup order in the central Schur lemma

For the dyadic physical shell E_l, its intensity is comparable to
k_l^sigma. Dividing the actual B-intersection intensity by the shell
intensity gives a positive fraction theta_(B,l), and the radial bounds
give beta_B(R)<=C sum_l theta_(B,l)g(R/k_l). Disjointness gives
sum_B theta_(B,l)<=1 at EACH shell.

The crucial legitimate order is

    sum_B sup_(n,T) sum_l theta_(B,l) E g(R/k_l)
      <=sum_l [sum_B theta_(B,l)]
                            sup_(n,T) E g(R/k_l).

The shell fractions are fixed physical-mark quantities; they do not
depend on n,T or on the waiting-age variable. Thus this operation does
not replace a sum of suprema by an unjustified supremum of a sum.
Positive truncation and monotone convergence handle the infinite shell
range. The waiting-age blocks are likewise summed only with their
positive rapidly decaying weights w_q.

For a uniform age interval of length L, conditioning on t and projecting
along H gives the small-ball scale |H|L. For a uniform time cell of
length delta=1/N, conditioning on a and projecting along S gives the
scale |S|delta. These are valid vector statements in every d, since
small Euclidean norm implies small norm of the chosen scalar projection.
The nonnegative floor |H|^(1/(1+sigma)) in R only improves the bounds.

The elementary KSU8 follows by separating R<=k and dyadic annuli above
k. For sigma<1 the result is O((k/U)^sigma), for sigma>1 it is O(k/U),
and sigma=1 has the single logarithm absorbed by the smaller stated
exponent min(1,sigma)/2. The high-k tail in KSU9 is immediate from
R<=D and 2-sigma>0. Hence only O(1+log_+(D/U)) shells remain exposed.

## 3. Uniform prefix scales, including arbitrary large mismatch

For |S|>=4N, H=n+S has size comparable to |S| uniformly on the output
annulus. The age average supplies U comparable to |S|L. Its floor
|H|^(1/(1+sigma)) is at most C|S|L because |S|>=N. On the qth age
block, the COMMON center Z_q=Z+qLS is independent of n and of the time
cell. The uniform deviation is

    C_h[|S|+(q+1)NL].

If Z_q dominates this deviation, every possible R is in one fixed
multiplicative scale range. Otherwise D/U<=C_h(L^(-1)+q+1), producing
only O(1+logN+log(q+2)) shells. In particular an arbitrary huge phase
shift produces no residual log|S| or log|Z| in this estimate.

For |S|<4N, either |H|>=N/2 and the age scale is at least NL/2>=1/2,
or |H|<N/2 and |S|>=N/2, so the time-cell scale is at least 1/2.
These two choices supply ONE structural small-ball lower scale uniformly
for every n, even though the valid choice may depend on n. The same
common center has deviation plus floor at most C_h N(q+2). Its dominant
and nondominant cases again give the claimed logarithmic shell count.

The weights w_q have finite sum against 1+log(q+2), so the ENTIRE age
tail is paid. This proves the stronger real-annulus version of KSU5,
which in particular contains the lattice version used later.

## 4. Exact second-word application

The displayed second-word frequencies agree with DWG's output-symbol
orientation. The positive order-two row-mass bound KSU10 follows by
first-jump induction and is used at the SAME output n,t.

Partitioning the age simplex by a long first, middle, or final interval
is exhaustive. For each partial coefficient, first bound its square
by its positive word mass times the uniform row-mass bound. Applying
the later envelopes to that mass is then valid. The proof does not
multiply an independent unweighted word integral by an unrelated
pointwise budget.

For the long first interval, its outgoing action gives exponential
damping in |n|; half is retained while the remaining word mass is
summed. This absorbs the complete dyadic lattice cardinality.

For the long middle interval, affine coercivity on an interval of
length at least h/3 and endpoints in [0,2h] controls both |n+S| and
|Z-tS|. Summing the second mark BEFORE its remaining waiting time
uses sum A_k<=|eta_1|^sigma and integrates the derivative of its
survival factor. KSU4 then supplies the common first-band budget.
The |S|>=N/2 case gains 1/N from time; the complementary case is
exponentially small in N. The translated lattice sum is uniform.

For the long final interval, the exact substitution r=t-u gives
eta_2=tn+Z+Z'-rN_2. Its fixed-length affine action therefore controls
N_2 and tn+Z+Z', as stated in KSU11. Integrating the second waiting
time to infinity with KSU3 and keeping the first-age average through
KSU4 produces exactly F_(B_k)(n,t), not a supremum over an unobserved
prefix state. This establishes KSU12 after the prior row-mass step.

Finally, the operations are in the following valid order:

1. Integrate the focal time exponential against F on cells of width
   1/N, retaining the supremum of each cell AVERAGE of F.
2. Bound that average by its supremum over the output annulus, then
   sum exp(-c|n+S+f n_k|^sigma) over the translated lattice.
3. Sum over the second bands with KSU5 for this FIXED first prefix S,Z.
4. Sum the first bands with their common beta_j(R_0) budget.

KSU13's time-cell weights sum uniformly because |n|/N>=1; projecting
along n also handles arbitrary transverse focal offsets. The cells
can be chosen in one bounded enlargement of [h,2h], as required by
the Schur lemma. Both signs contribute only fixed factors.

## 5. Result and limitation

The established bound is the uniform second Taylor-coefficient estimate

    int_h^(2h) sum_(N<=|n|<2N)|R_2(t;n,0)|^2dt
                     <=C M^2(1+logN)/N.

Summing dyadic blocks gives L2_t H_x^s for each s<1/2; the zeroth
spatial Fourier coefficient of this variation vanishes by conservation
of mass. The same Fourier/distribution identification as in DBI yields
the actual signed spatial occupation density for the finite family.

The estimate permits arbitrary mark/phase mismatch and every d and
sigma in the stated range. It does NOT assert that the first-age
envelope is preserved after another correlated interaction. An
all-order closed prefix norm, its order growth, and a full-law positive
regularity exponent remain unproved. No correction was requested.
