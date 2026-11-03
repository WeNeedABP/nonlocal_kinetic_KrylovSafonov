# Independent audit of backward Burgers graph straightening

Date: 3 November 2026. Reviewer: /root.
Frozen source: pairing_burgers_straightening_graph_tubes.md,
a935b84da29d86a1e3d7c55344cef92f1fe33aad.
Verdict: NO_GAP_FOUND in BGS1--7 at the stated full-row actual-law scope.
This is a quantitative proper graph class, not the unrestricted Borel graph
exclusion or a solution of the Holder problem.

## Exact coordinates and transformed actual row

For smooth g with Lipschitz constant L, x=y-(T-t)g(y) is globally
invertible on the chosen interval because (T-t)L<=1/4. The fixed-point
argument gives surjectivity as well as injectivity. Differentiation gives
Db=Dg(I-(T-t)Dg)^(-1) and b_t+(Db)b=0. Hence, along the original X'=V,

    d(V-b(t,X))=dV-Db(t,X)(V-b(t,X))dt.

There is no replacement of the original future or approximation of a
coefficient evaluated on another path. The graph may grow linearly;
ordinary path localization suffices since a cadlag velocity is bounded
on each compact time interval pathwise.

The correct matrix order is A'=A Db. With this order Z=A(V-b) satisfies
dZ=A dV exactly. A is continuous adapted finite variation, so its
semimartingale cross term with V is zero. Both A and A^(-1) have norm
at most exp(1/2).

The transformed row is |det A|^(-1)K(A^(-1)z). The proposed lower
constant lambda exp(-d-sigma/2) and upper constant Lambda exp(d+sigma/2)
are valid: determinant and radial bounds each contribute their stated
factors. Evenness and zero symmetric-truncation drift survive the
linear transformation. The difference between the two truncation
ellipsoids is a symmetric annular region, and its odd drift integral
vanishes. No continuous velocity martingale is introduced.

## Concentration is applied to an actual scalar semimartingale

One fixed deterministic component e.Z has an increment-even
stable-comparable predictable row, obtained by integrating out the
orthogonal marks. The velocity part of inherited PTC applies after
conditioning on the entire starting history. It requires no initial
density or moment and no Markov restriction on this transformed row.

Crucially, the event |V_T-g(X_T)|<=r implies the FIXED scalar event
|e.Z_T|<=exp(1/2)r even though A_T is random. The proof does not condition
on X_T or choose a random scalar target center. An auxiliary integrated
coordinate for Z can be adjoined if one wants a kinetic pair; it does
not identify it with the old X.

A graph selected measurably at the starting stopping time stays fixed
under the conditional argument. A graph selected after observing the
future would not meet the hypothesis. Smooth mollification of a
globally Lipschitz graph converges uniformly, with the same L, so the
uniform smooth estimate passes to every Lipschitz graph.

## Holder threshold and averaged decoding complexity

For a C^gamma graph, mollification at scale a has error O(H a^gamma)
and slope O(H a^(gamma-1)). Balancing the error with r and using a
straightening interval of order (1+L_a)^(-1) gives precisely

    r delta^(-1/sigma)
       <=C[r T^(-1/sigma)+r+
              H^(1/(gamma sigma))
              r^((gamma(1+sigma)-1)/(gamma sigma))].

Thus the asserted exponent is positive for gamma>1/(1+sigma).
At equality, a little-Holder modulus contributes
omega(a)^(1+1/sigma); all remaining terms also vanish. This establishes
the claimed zero-graph conclusion at that little-Holder endpoint.
No optimality of the threshold is proved or needed.

Each terminal-time argument uses only spatial regularity of that
terminal graph. Therefore arbitrary measurable temporal variation is
permitted when the estimates are integrated on a buffered interval.
The bound is capped by one. Convergence in measure of
r^sigma L_r(t) to zero therefore gives L1-time convergence of the
probability bound, with no domination by an unbounded slope needed.

Solving the fixed-terminal bound for L_r gives the stated necessary
order r^(-sigma) complexity for a predictor with fixed positive success
probability, with the displayed m^(sigma/beta) factor and harmless
T^(-1) term. This is a restriction on Lipschitz approximations, not an
estimate on an arbitrary Borel decoder.

## Scope

JFG's actual single-time Borel decoder remains compatible. Its positive
graph mass cannot be treated as a uniformly regular graph satisfying
BGS. The finite-time-periodic numerical decoding probe also supplies no
uniform continuum slope control. Likewise BVC's bounded-BV compact
entropy potentials are not a physical velocity graph of the required
Holder class.

A positive-mass graph restriction with gamma>1/(1+sigma) is also
excluded whenever its spatial Holder extension norm is finite:
componentwise metric Holder extension supplies the global test graph.
The independent restriction corollary should retain its extension
convention, particularly at the little-Holder endpoint.

The actual unrestricted Borel graph/source-trace gate remains open.
