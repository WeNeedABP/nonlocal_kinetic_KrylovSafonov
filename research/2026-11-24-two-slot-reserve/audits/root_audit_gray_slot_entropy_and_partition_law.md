# Independent audit of the paid gray-slot completion

Date: 24 November 2026 UTC. Reviewer: /root.
CANDIDATE_VERSION:
notes/transfer_gray_slot_entropy_energy_and_partition_law.md
Git blob 65997730d16853fb949f4a887fbfaeafab1b2467.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Independent-author algebraic and hypothesis reconstruction in root context.
Not a formal certificate or a fresh-context audit of the complete PDE target.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked G1-G20, G21's Euler bound, the finite-sum adaptation of the QSL
actual-law interface, literal current accounting, and parameter orders.
QSL's inherited SLO/RFL existence theorem is used with its original scope;
those upstream existence proofs were not independently reproved in this audit.
No enhanced finite-shift stable reserve is inferred.

VERDICT: NO_GAP_FOUND.

MOST_FRAGILE_STEP_RECONSTRUCTED:
Let A=Y+L_q and Gamma use the oriented integral. Disjointness gives
sum v_i<=1, so A g=-2 sum v_i A v_i-sum Gamma(v_i)<=2F.
For the convex decreasing phi_epsilon, phi' A g>=-2F L_epsilon.
Its Bregman remainder is the scalar relative entropy
(a+epsilon)log((a+epsilon)/(b+epsilon))-(a-b), which dominates the
squared square-root difference. The difference divided by b+epsilon
is 2y(y log y-y+1)>=0. Dynkin, phi(g_terminal)<=0 and
-phi(g_initial)<=L_epsilon*g_initial therefore give
int Gamma(sqrt(g+epsilon))<=L_epsilon(G0+2D).

The gray chain term has the correct adverse sign:
2w A w=A g-Gamma(w).
After substitution of A g, the entire three-feature material current is
sum beta_i A v_i-theta[sum Gamma(v_i)+Gamma(w)].
The two nonnegative terms making beta_i are each at most
2(k+1)v_i/(1+epsilon), so their difference has that same bound,
not twice it. theta<=(k+1)/(1+epsilon). Thus the negative chain
remainder is explicitly paid once.

SOURCE_AND_HYPOTHESIS_CHECKS:
QSL37 blob 6a6785bc7c7751d3f270abc2f932e53d56fc5a68 supplies the same
two source constraints, conservative true-receiver history, strict feasible
reference and bounded-test selector interface. G1 is retained exactly.
The third feature has no fictitious lower source inequality.
All three features are smooth at each fixed positive epsilon and are bounded;
the gray feature is not compactly supported, but it is constant outside the
original compact active region. QSL's bounded-test continuity/tight-tail
argument applies; no compact-support hypothesis on the new Euler test was
added. The new optimizer is explicitly a new law, with the same feasible set.

Two-homogeneity gives the exact endpoint decomposition
Z3=(Z2+Zgray)/(1+epsilon), and the zero-source test gives
0<=Zgray<=k(G+epsilon M). The unnormalized gray feature can exceed one,
but these algebraic value bounds hold for any bounded nonnegative feature;
normalization returns all three actual features to [0,1].

The summed Euler bound c(3+k) follows from J_j<=1 and stationarity
C_j=k s_j(b_j-s_j). Its material/copy formula has one covariance derivative
per actual slot and no extra derivative from the variational source.
The constant square-partition baseline is M.

ISSUES AND RETAINED LIMITS:
No material gap found in the auxiliary interface. Keep epsilon positive
during law construction; the entropy estimate is not uniform as epsilon
tends to zero. All energy allocations add their actual coefficients.
The new enhanced reserve must handle THREE possibly overlapping features.
It is not supplied by a theorem requiring two disjoint features.

CONSEQUENCE:
The gray completion has a paid energy and material cost
O(k log(1/epsilon)(G0+D)) and endpoint error O(k(G+epsilon M)).
With G0+D=O(1/H), k=p^-a, H=p^-b, epsilon=p^c,
a<b and a<c, these errors vanish. This preserves the conditional
parameter window while leaving its full partition-current premise open.
