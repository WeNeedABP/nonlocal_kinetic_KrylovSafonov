# Independent audit of logarithmic separation potentials

Date: 2026-10-28. Reviewer: `/root/audit_row/vector_entropy_check`.

## Candidate version and review scope

**CANDIDATE_VERSION:**

- `rank_logarithmic_separation_potentials.md` (LSPT), Git blob
  `8e50f3037d8afcd68737b0bb04f99053b77c6b7a`.
- Supporting `rank_log_transport_dini_label_blur.md` (LDB), Git blob
  `77bbb229a15e1a8fba87e97ccff2d449c7209c28`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate agent reconstruction of
the complete frozen LSPT and LDB sources. The reviewer also read SCL's
weighted interface, in
`../2026-10-28-window/sharp_profile_conditional_logarithmic_separation.md`,
Git blob `de7dff72cb0deac73607ac114d288059704ab65a`. The audit uses no
earlier verdict as evidence and no numerical experiment or external
duality theorem.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Checked the finite hierarchical matching
behind LDB2, its use of the all-subcouplings quantifier, fixed-translate
nesting, finite adjacent-grid choice including boundaries, minority-charge
measurability, pointwise separation, occupation integrals, separated cores,
and the weighted domination statements. Also checked LDB3's scale sum and
LDB4's variance comparison. The actual failure-law derivation of SCL2.1
and its earlier PDE/martingale dependencies are imported hypotheses here,
not independently re-audited. No temporal trace, stopping-time evaluation,
Markov uniqueness, endpoint density, or unrestricted Holder conclusion is
certified by this audit.

**VERDICT: NO_GAP_FOUND** in this scope.

**ISSUES:** No repair required. The distinction between pointwise
separation at every defined time and finiteness only almost everywhere
for tagged occupation is essential and is preserved in the source.

## Reconstruction of the finite hierarchy

Fix one translate theta and depth N. At level N, in each fixed half-open
cell Q with tag masses a,b, match mass min(a,b) using the product of the
two normalized restrictions. If either mass is zero, use the zero
measure. Its two marginals are submeasures of the restrictions. The
remaining measure in Q has only the tag with larger mass.

Inductively, at the next parent match its two residual measures in the
same way. Each child has only one residual tag, so this operation adds
no pair having both endpoints in one child. After the operation the
parent likewise has at most one residual tag. Hence the final sum of all
matches has, for every cell Q at every level n <= N,

    gamma_(N,theta),t(Q x Q)
        = min(mu_0(t,Q),mu_1(t,Q)).

Later matches in ancestors cannot change this identity: both endpoints
cannot lie in Q once only one residual tag remains there. Marginal mass
is never reused. Countably many cells and finitely many levels give a
measurable subcoupling kernel, using only restrictions, measurable masses,
and products divided by positive masses. Since total occupation is
finite, kernels with infinite total mass need only be excluded on a
measurable null set of times; the coupling can be zero there.

For each pair off the diagonal the common-cell indicators form an
initial segment. If m is the largest common level, then

    |x-y| <= sqrt(d) 2^(-m),

so the number of common levels is at most

    1 + log_2(sqrt(d)) + log_+(1/|x-y|)/log(2).

This also bounds a pair having no common level. The diagonal has infinite
cost and therefore zero mass under every admissible subcoupling with
finite logarithmic budget. Integrating the displayed bound against the
single constructed coupling gives

    sum_(n=0)^N E_n(theta)
      <= C_L/log(2) + (1+log_2(sqrt(d))) M.

The coupling may change with N. This is harmless because the input
controls EVERY admissible same-time subcoupling by the same C_L; the
left side increases to its infinite sum independently of a coupling
limit. A bound for just one independently sampled opposite-tag pair
would not justify this step.

## Most fragile step: fixed translates separate every pair

The grids are theta + 2^(-n)(Z^d+[0,1)^d). Keeping theta fixed makes
them nested: every cell splits into 2^d cells at the next level. No
scale-dependent change of theta is made along a chosen hierarchy.

For r=2^(-n), the residues of 0, 1/3, 2/3 modulo r are a permutation
of 0, r/3, 2r/3. Indeed 2^n has residue 1 or 2 modulo 3. Therefore in
one coordinate the union of their boundary families consists of points
spaced r/3 apart.

Let delta=|x-y|_infinity satisfy 0<delta<1/12. A dyadic r exists with
6 delta <= r < 12 delta and n>=0. In each coordinate the CLOSED segment
between x_j and y_j has length at most delta <= r/6 < r/3, so it meets
at most one of the three boundary families. Choose any of the other
families. Both endpoints then lie in the same open interval between its
boundaries and consequently in the same half-open grid cell. The
coordinate choices give one theta in {0,1/3,2/3}^d. Nesting supplies a
common cell at every level 0 through n. This proves the claim even when
an endpoint lies on a boundary of one or two of the unchosen grids.

At a cell exactly one tag is designated minority, including a tie.
Consequently each common level contributes exactly one to

    P_0(t,x)+P_1(t,y),

regardless of the masses or whether the endpoints are charged by their
own occupation measures. The common levels give a lower bound n+1.
Since r < 12 delta and |x-y| >= delta,

    log_+(1/|x-y|)
       <= log(1/delta)
        < n log(2)+log(12)
       <= log(2)(P_0(t,x)+P_1(t,y))+log(12).

If delta>=1/12 the left side is at most log(12). If x=y, for every
fixed grid the two complementary minority indicators sum to one at
each level; thus P_0(t,x)+P_1(t,x)=infinity. The same inequality holds
in the extended nonnegative sense. These three cases exhaust all
pairs. There is no exceptional spatial set or boundary exclusion.

## Measurability, integral constants, and null sets

For a fixed cell Q, t -> mu_i(t,Q) is measurable. Comparing the two
masses and multiplying by 1_Q(x) gives a jointly Borel charge. The
countable sum over cells, levels, and the finite set of translates
therefore defines extended nonnegative Borel P_i. This argument does
not require a density, a disintegration in x, or a measurable optimizer.

Integrating the charge of the designated minority against its OWN
tagged measure gives exactly min(mu_0(t,Q),mu_1(t,Q)). Thus Tonelli and
the hierarchy estimate imply

    sum_i int P_i dnu_i
      <= 3^d [C_L/log(2)+(1+log_2(sqrt(d)))M].

For Phi_i=log(2)P_i+log(12)/2, the integral is explicitly bounded by

    sum_i int Phi_i dnu_i
      <= 3^d C_L
         + [3^d(log(2)+(1/2)log(d))+(1/2)log(12)] M.

This has the claimed C_d(C_L+M) form for every d>=1. It also covers
zero tagged mass. Every potential is finite almost everywhere for its
OWN nu_i; this does not mean both potentials are finite for either
measure, or that their sections are finite at every deterministic time.
Fubini gives the respective spatial almost-everywhere conclusion for
almost every t. If kernels are changed at a null set of times, setting
both potentials to infinity there preserves both the pointwise pair
inequality and the occupation integral. Nonnegative extended integrals
over these null sets vanish.

For the Borel core G_i(t,R_i), the pair inequality gives
|x-y|>=exp(-(R_0+R_1)) for every opposite-core pair. If |x-y|>=1 this
follows because R_i>=0; for smaller distance it follows by exponentiating
the logarithmic inequality. Taking limits gives the same bound for the
two closures whenever they are nonempty. No closedness of the original
cores is assumed.

The discarded mass B(R) is decreasing, and layer cake gives
int_0^infinity B(R)dR=sum_i int Phi_i dnu_i. Moreover

    (R/2) B(R) <= int_(R/2)^R B(u)du -> 0,

which proves R B(R)->0 for this fixed law. An integral bound shared by
a family gives a uniform O(1/R) estimate, but does not by itself give a
uniform little-o rate. The source explicitly makes that distinction.

## LDB and weighted-law interfaces

LDB3's random-grid classifier pays the original minority mass whenever
the observation and original point stay in the same cell. Averaging the
shift yields boundary-crossing mass at most M E|G|_1 h 2^n. On
(4^(-(n+1)),4^(-n)] the minority term has logarithmic length log(4),
and the crossing term integrates to (3/4)M E|G|_1 2^(-n). Summing gives
the stated (3/2)M E|G|_1 contribution and the Dini bound. The proof uses
no spatial moment of mu_i. For label variance, with p in [0,1],
min(p,1-p)/2 <= p(1-p) <= min(p,1-p), as claimed.

SCL2.1 is used here for precisely

    mu_i(t,dx)=E[1_(I=i) W(V_t) delta_(X_t)(dx)],
    W(v)=(1+|v|)^(-d-sigma).

If new occupations satisfy tilde_nu_i <= A nu_i with one fixed finite
A, their admissible subcouplings divided by A are admissible for the
original budget. Alternatively the SAME constructed potentials obey
sum_i int Phi_i dtilde_nu_i <= A sum_i int Phi_i dnu_i. The latter
also preserves the all-pairs separation without any new grid choice.
Restrictions to |V_t|<=B, or fixed whole-path restrictions implying
that inequality at each time, have A=(1+B)^(d+sigma). Extra alive
indicators only decrease these restricted measures. Adaptedness of a
restriction is immaterial to this measure comparison.

The weight has not been removed on all velocities. The argument also
does not give regularity of t -> Phi_i(t,X_t), access to exceptional
crossing times, or payment of a singular crossing current. These remain
distinct obligations for the original target. No repair to LSPT is
needed within its stated auxiliary scope.
