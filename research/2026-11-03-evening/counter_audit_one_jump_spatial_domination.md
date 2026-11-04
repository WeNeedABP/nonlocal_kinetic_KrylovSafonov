# Independent audit of one-jump spatial domination and its sharp order

Date: 2026-11-04. Reviewer: /root/counterexample.
Candidate: root_one_jump_spatial_domination.md,
Git blob 1ae2662f9af83a633d39a78b2e6177c4411e6ba3.
Conclusion: NO_GAP_FOUND in the exact actual-law and sharpness scope.

I read and independently reconstructed OJD1--6, including the comparison
with the inherited OSD construction, which I had already read completely.

## OA1. Predictability and the correct target-set quantifier

For E_B=E intersect B of positive finite Lebesgue measure, its right-tail
mass is continuous in the cutoff point x. Therefore sign_E(x) is Borel.
Since X is continuous and adapted, sign_E(X_(t-)) is predictable. Both
possible mark intervals have exactly the same stable lower mass

    lambda integral_L^(2L) r^(-1-sigma)dr
       =lambda(1-2^(-sigma))L^(-sigma)/sigma.

The selected channel may depend on E without changing the original law.
The proof establishes the measure inequality separately for each Borel
E; it never requires one common successful event covering every E or
a pointwise-y family of crossing events.

The selection chooses a side containing at least half of E_B. This
is a statement about its Lebesgue mass, so the possible endpoint
X_tau has zero mass and does not affect the factor one half.

## OA2. Rare-event payment and the actual decomposition

The total intensity of marks larger than eta L is bounded by
Q=(2Lambda/sigma)(eta L)^(-sigma). From any stopping history,
no-large-jump survival for a remaining time l is at least exp(-Ql).

To justify OJD6 without treating a future event as predictable,
condition on the selected jump history first, lower-bound its
future survival, then apply compensation to the selected jump
with the predictable no-earlier-large-jump indicator. The latter
has mean at least exp(-Q elapsed time). Integration over the
first h/2 gives exactly

    P(G|F_s)>=(c_sel/2)h L^(-sigma)exp(-Qh).

The truncated small-jump process is a square-integrable martingale.
Changing the finite truncation to eta L creates no drift because
the row is even. The finitely many larger jumps stay as an
uncompensated finite sum; no first tail moment is used.

The conditional Doob failure is at most
C_fail h eta^(2-sigma)L^(-sigma). Choosing eta first, then C_0,
pays this against the ONE rare-event probability at the same
scale h L^(-sigma). On Qh<=log2 the numerical remainder is
c_sel/4-c_sel/8=c_sel/8. Restriction to A only multiplies both
uniform conditional estimates by P(A).

Thus OJD9 is a legitimate original-law subtraction, unlike the
invalid subtraction of a first-order noise error from a two-jump
probability.

## OA3. Geometry and the occupation factor

With L=C_0/h and C_0>=8R, the successful-path pre-jump velocity
has magnitude at most R+L/8<=L/4. Because tau-s<=h/2,

    |X_tau|<=R+C_0/8.

After the selected jump, its sign is fixed and its magnitude
lies between L and 2L. The original small martingale remains
bounded for the entire interval, so the post-jump signed velocity
lies in [L/2,3L]. It need not be independent of the selected mark.

The remaining duration is at least h/2. Therefore in the selected
direction the path moves at least C_0/4. The condition
C_0>=8(R+B_0+1) puts its endpoint beyond the corresponding end of B,
even in the worst pre-jump position. The post-jump position path
is bi-Lipschitz and monotone.

Consequently it covers the selected part of E_B, of measure
at least |E_B|/2, at speed at most 3L. Its occupation is at least
|E_B|/(6L). Multiplication by OJD9 yields

    c P(A) h L^(-1-sigma)|E_B|
        =c'P(A) h^(2+sigma)|E_B|.

All constants are uniform in s,h and the admitted predictable law,
with the stated dependence on the fixed compact-start/target data.
The tagged restart consequence only needs the same moment
localization already used in TVD.

## OA4. Generic optimality

Take one admissible constant stable law with V_s=0 and X_s at
a fixed positive distance d_0 from B. Reaching B within h requires
sup|V|>=d_0/h. Splitting at r=d_0/(2h), the large-jump probability
is at most C h r^(-sigma), and the small-martingale Doob bound at
threshold 2r has the same order. Both use the actual full stable
kernel. Thus the hitting probability is at most C h^(1+sigma),
and ordinary-time occupation is at most h times that quantity.

This proves the O(h^(2+sigma)) upper bound in OJD14. A lower
bound with any smaller power and positive h-independent constant
would fail for this compact-start example as h decreases to zero.
The conclusion is the optimal generic exponent under OJD's
assumptions; it does not exclude better occupation structure in
a special normalized sharp family.

## OA5. Exact insertion into the multiplicity theorem

MCD, counter_all_cells_fixed_amplitude_debt.md, frozen

    46da6108e81f64363a25ed307fab56c3e7a34a2a,

requires only the unchanged-law measure inequality
mu_i(H x E)>=c |H|^p Leb(E). OJD13 supplies it with p=2+sigma.
Thus the MCD exponent p-1 is exactly 1+sigma:

    integral_B TV^(1/16)(m(.,x);J)dx >=c e^(-1/(1+sigma))-C,

and the same bound holds for the integrated number of complete
crossings between levels 1/4 and 3/4.

For the OLU deficit rate e_alpha<=C[alpha log(2/alpha)]^theta,
this gives the denominator 1+sigma in the power lower bound.
This is a direct application of two stated theorems; it does not
assert a new same-time overlap or an upper oscillation bound.

The complete unrestricted target remains open.
