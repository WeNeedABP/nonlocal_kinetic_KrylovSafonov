# Independent audit of adaptive softness and matched-reference costs

Date: 2026-10-30. Reviewer: /root/scalar_defect.
Final reviewed source: current_selector_reference_action_obstructions.md,
b5f0088891fa8b50883ef43c80ef1433f67e5826.
Result: NO_GAP_FOUND in its stated selector-algebra and finite-sample
scope. The first version 942c503b0de8efe45033631bcd1254c432e90152 was
read in full. I requested the explicit restriction
0<alpha<min(1,sigma) for SRA3's first-difference Holder seminorm; this
was the sole change in the final reviewed version. I reconstructed the
proofs independently of the parent/source author's derivations.

Exact dependencies opened and read in full for this review: SSN,
current_saturated_selector_narrow_caps.md,
bf8d3eeedd4af68b9520c275a3cb1a452ccefc33, and LSF,
current_lacunary_selector_feature_obstruction.md. GQA was previously
read in full and independently audited at
ae9105d05414ada52e2324c29c989b9ae4b5a1a8.

## SRA-A1. Finite source and scalar-mean action

Let B={f>=theta}. Its measure is at most A, since the action integrand
is one there. On {f<=1} this pays the f^(2/3) integral over B. On its
complement the identity

    f^(2/3)=(f^2/theta^2)^(1/3)theta^(2/3)

and Holder with exponents 3 and 3/2 prove the exact quantitative
necessity A+A^(1/3)S^(2/3). This direction does not require extra
pointwise boundedness or an occupation density.

For sufficiency, integrability of f pays f^(2/3) on {f>1}. On a
sigma-finite measure space one may construct a strictly positive
integrable g from a countable finite-measure partition. Choosing
theta=c f^(2/3)+epsilon g gives S=cF+epsilon int g and
(f/theta)^2<=c^-2 f^(2/3), including f=0 by its zero numerator.
This proves the stated equivalence, not merely one possible power
threshold.

For the clipped-linear H used by SSN, the active-branch action relative
to m is exactly (a^2/m)min((f/theta)^2,1). Hellinger action is comparable
because all rows have fixed positive upper and lower bounds. The
soft-selector error |x|-x H(x/delta)<=delta/4 gives the stated source
certificate proportional to alpha int theta. Thus the algebra matches
the actual displayed selector rather than a different smooth cutoff.

## SRA-A2. The Hessian threshold and shell lower bound

A nonzero symmetric Hessian has an open angular cone on which its
quadratic form has absolute value bounded below. Taylor expansion of
the centered second difference is uniform on the sphere at a classical
point, so f is comparable with r^2 on that cone and is O(r^2) on all
angles. For sufficiently small r it lies below one. The criterion is
therefore exactly integral r^(4/3-1-sigma)dr, finite if and only if
sigma<4/3. Positive occupation of such points is properly stated as
an extra premise for an integrated impossibility claim. Tonelli supplies
that implication without assuming a phase density.

Below the threshold, the interval sigma<beta<2-sigma/2 is nonempty
precisely when sigma<4/3. The first endpoint is the finite-source
condition, and the second is square-action integrability for
f/theta=O(r^(2-beta)). The constants retain the Hessian/alpha size.

For the wave alpha b delta^sigma cos(v1/delta), the full stable
absolute curvature is O(alpha b) by scaling. On a mark ball around
pi delta e1 the centered increment has magnitude bounded below by
c alpha b delta^sigma, and the stable mass of the ball is c delta^-sigma.
If the total softness source is at most S0, Markov's inequality puts
theta<=2S0/nu(E_delta) on at least half that ball. The displayed action
lower bound c delta^-sigma min((b/S0)^2,1) follows directly.

The first-difference C^alpha estimate is valid in the now explicit
0<alpha<min(1,sigma) regime. The generator bound for every original
row follows from absolute curvature. The note correctly retains the
resulting forcing and its linear horizon cost; it does not silently
restore ancient homogeneous martingality.

## SRA-A3. Uniform mark balls and the Hilbert remainder tradeoff

In LSF's finite construction, replace each sampled mark by the ball
B((pi/eta_n)e1,c/eta_n). On it sin^2(eta_n w1/2) stays uniformly away
from zero. The coarser error remains at most
C eta_n^-2 sum_(j<n)eta_j^(2-beta), and the finer error remains at most
4 sum_(j>n)eta_j^-beta. Enlarging the lacunarity pays both uniformly,
so the exact saturated selector matrix persists on these balls and
open state patches. Their disjointness follows from the enlarged
frequency ratios. Scaling gives their common logarithmic-mark mass
c_d=int_(B(pi e1,c))|u|^-d du>0.

Averaging the factor c(w) preserves its norm bound. Jensen gives a
squared residual row sum at most B/c_d over all disjoint mark balls.
After subtracting the paired spatial rows and dividing by two, the
same bound holds for the residual row e_i. Pairing with an N by N
Hadamard matrix gives

    a N^2 <= ||H||_op (sum_i||d_i||^2)^(1/2)
                              (sum_n||c_n||^2)^(1/2)
                +||H||_F (sum_i,n |e_in|^2)^(1/2)
            <=N^(3/2)[Gamma+sqrt(B/c_d)].

Thus SRA4.4 has the correct powers and constants. Here, as in LSF,
arbitrarily large powers of two supply the Hadamard orders. Finite
selection of good state patches and mark averaging handle almost-
everywhere factorizations by Fubini; no particular actual occupation
of those patches is asserted.

## SRA-A4. Remaining scope

The small-mark classical limit is an angular state row. If it differs
from a fixed scalar on a positive angular set, a fixed gap on a smaller
positive angular set forces both stable and logarithmic square action
to diverge radially. In d=1 a state-dependent scalar can match that
limit, so the fixed-mean obstruction alone would not address such a
reference; the source says this explicitly.

Mere C2 continuity gives only a modulus-of-Hessian remainder. Neither
its square-Dini nor stable square integral follows without a rate.
Strict saturation can remove that remainder below a state-dependent
scale, but no uniform scale is supplied by classicality.

All global factor/remainder lower bounds are finite-field diagnostics
without an ancient PDE or actual tagged occupation. They therefore
exclude the specified algebraic shortcuts, not a bound using the full
sharp-family dynamics. No target counterexample or complete resolution
is present in the reviewed statement.
