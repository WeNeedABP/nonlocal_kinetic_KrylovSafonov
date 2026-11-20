# Bounded full-increment parallel curvature forces an affine relation

Date: 20 November 2026. Author: `/root/native_challenge`, independently completing `/root`'s bounded-multiplier rigidity proposal.
Identifier: **BCR34**.
Status: proved global functional rigidity theorem and an exact conditional application to the full-current global dual. This is not a quantitative near-parallel estimate on varying native source measures and does not close the target.

Relevant research context: GST34 **fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**, RDI34 **4903daad66fdd056082233bfc6006885d3450e89**, TGS34 **535263eb8f4bc47371140456200d4b1c759c6dad**, and the bounded quadratic backprojections in PTS/TQB. No external rigidity theorem is invoked; the proof is given in full below.

## 1. Exact theorem

Let U,V be real bounded functions on R^d, with U in C^4 and V continuous. Suppose a scalar a(x) is bounded and

    U(x+w)+U(x-w)-2U(x)
       =a(x)[V(x+w)+V(x-w)-2V(x)]                 (R1)

for every centre x and every increment w. Then there are real constants A,B such that

    U=A V+B.                                     (R2)

When V is nonconstant, A can be chosen from the range of the multiplier at a point with nonzero second directional derivative; in particular `|A|<=||a||_infinity`. The constant case is included: if V is constant, U is constant; if U is constant, A=0 suffices.

The same conclusion holds if R1 is given for Lebesgue-almost every pair `(x,w)`, with the multiplier essentially bounded. A relation only on the support of an unspecified source measure, or only on a proper source box, is not covered.

## 2. Continuous V bootstraps to C^4

If U is constant the conclusion already holds, so suppose U is nonconstant. A bounded continuous function whose every second difference is zero is affine and hence constant. Thus there exist x_0,w_0 with `delta^2_(w_0) U(x_0)!=0`. By R1 the corresponding second difference of V and a(x_0) are nonzero.

Continuity of the two second differences shows that on a small ball B about x_0,

    a(x)=delta^2_(w_0)U(x)/delta^2_(w_0)V(x)

is continuous and bounded away from zero. Choose nonnegative smooth rho compactly supported in B with integral one. In R1 use `w=y-x`, divide by a(x), and average in x. This gives the exact representation

    V(y)=c U(y)
          +int [rho(x)/a(x)] U(2x-y)dx
          -int rho(x)V(2x-y)dx+C_0,
    c=int rho(x)/a(x)dx.                          (R3)

The first two terms are C^4 because U is C^4 and the averaging coefficient is integrable with compact support. The third is a convolution of the bounded function V with a smooth compactly supported kernel, and is smooth. The constant C_0 contains only the corresponding source-centre values. Hence V is C^4 on all of R^d. No differentiability of the original multiplier outside B is used.

## 3. The one-dimensional theorem

Now assume d=1 and both functions are C^4. If V'' is identically zero, boundedness makes V constant and R1 makes U constant. Otherwise choose a connected component J of `{V''!=0}`. On J, expansion of R1 at zero increment gives

    U''=a V'',           U''''=a V''''.            (R4)

In particular a=U''/V'' is C^2 there. Differentiating the first equation twice and subtracting the second yields

    a'' V''+2a' V'''=0,
    (a'(V'')^2)'=0,
    a'=C_J/(V'')^2.                              (R5)

The component J has at least one finite endpoint. Indeed, if J were the whole real line, V'' would have a fixed nonzero sign and V would be strictly convex or strictly concave on R, incompatible with boundedness.

At a finite endpoint x_*, continuity gives V''(x_*)=0. Local boundedness of V''' implies

    |V''(x)|<=C|x-x_*|

on J near that endpoint. Consequently the integral of `1/(V'')^2` diverges there. If C_J in R5 were nonzero, a would be monotone and unbounded near x_*, contradicting its bound. Hence a is a constant A on J.

Set F=U-A V. From R4, F is affine on J; write F(x)=m x+b there. The full, not merely infinitesimal, relation R1 at every centre x in J gives

    F(2x-y)=2F(x)-F(y)       for every y in R.     (R6)

Compose the reflections about any two centres x_1,x_2 in J:

    F(y+2(x_2-x_1))-F(y)=2m(x_2-x_1).             (R7)

The available translations include a neighbourhood of zero. Iteration and continuity therefore give F(y)=m y+b globally. Since F is bounded, m=0. This proves R2 in one dimension.

This argument explains exactly why the full increment family is essential. The differential relation `U''=a V''` alone does not imply R2.

## 4. Reduction in arbitrary dimension

If the Hessian of V is identically zero, V is affine and bounded, so again both functions are constant. Otherwise choose a point x_0 with `D^2 V(x_0)!=0`. The set of unit directions

    E={e:e^T D^2V(x_0)e!=0}

is open and dense in the unit sphere: a nonzero quadratic polynomial cannot vanish on an open set of directions.

For every e in E restrict R1 to the full line `x_0+t e`. The one-dimensional theorem applies because both restrictions and the restricted multiplier are bounded. Its affine slope must equal a(x_0), by the nonzero second derivative at t=0. Therefore

    U(x_0+t e)-a(x_0)V(x_0+t e)
       =U(x_0)-a(x_0)V(x_0)

for every real t and every e in E. These lines form a dense set of points in R^d. Continuity gives the same identity everywhere, proving R2.

## 5. Almost-everywhere version

If R1 holds for almost every pair, Fubini and continuity in w make it hold for every w at almost every centre x. Fix any remaining centre and approach it by such good centres. A subsequence of their bounded scalar multipliers converges. Continuity of U,V then gives R1 at the limiting centre with that one limiting scalar for every w. This fills the exceptional centres and reduces to the theorem above.

Equivalently, one may define the filled multiplier by the ratio for the first rational increment with nonzero second difference of V, and use zero when all such differences vanish. The preceding limiting argument guarantees consistency and the original bound. No source-measure lower bound is silently supplied by this extension.

## 6. Exact full-current parallel rewrite

At one fixed physical time and fixed spatial fibre, let the unweighted or declared weighted full-current age backprojections be

    Abar(v)=int_age w_age(h) K_h^* pi_h(v)dh,
    Bbar(v)=int_age w_age(h) K_h^* pi_h^2(v)dh.

All fixed positive ages are retained. These two bounded fields are C^4 in v by the actual observer derivative bounds. Let r(v) be the actual raw source posterior and s=1-2r in [-1,1]. The full unmasked current coefficient is

    c(v,w)=delta_w^2 Bbar(v)-2r(v)delta_w^2 Abar(v). (R8)

Suppose the single-global-number dual has an EXACT null relation

    c(v,w)=tau chi(t) s(v)delta_w^2 W_j(v)          (R9)

at all centres and increments in that fibre, where tau is a finite global scalar and chi(t) is the declared time weight. Define

    U=Bbar-Abar,
    V=Abar-tau chi(t)W_j.

Then R8--9 are exactly

    delta_w^2 U=-s(v)delta_w^2 V.                  (R10)

The multiplier is bounded by one, regardless of the size of tau. At every finite classical stage W_j is bounded and continuous, so V is bounded and continuous. The theorem gives

    Bbar-Abar=A_*[Abar-tau chi(t)W_j]+B_*,
    |A_*|<=1,                                    (R11)

with constants for that fixed time and spatial fibre. In particular an exact null current with nonconstant U forces W_j into the affine span of the two smooth backprojections when `A_* tau chi(t)!=0`.

The cases `U` constant, `A_*=0`, `tau=0`, and `chi(t)=0` have not been eliminated. The constants in R11 may vary with the spatial fibre and physical time. There is no derivative bound for those constants in this theorem.

## 7. Carrier and quantitative limitations

For a conservative finite-proposal construction whose marginal has a strictly positive full baseline density, an exact full-carrier almost-everywhere relation can be read as a Lebesgue-almost-everywhere centre relation. It must still concern all increments, not merely a controlled annulus. This is a legitimate conditional use of Section 5.

The GOT/GST LIVE killed carrier only supplies its live support. Positivity on that support does not make it a full velocity-fibre carrier. A relation restricted to a bounded source box cannot be promoted to R1: for example U(v)=cos v and V(v)=sin v obey R1 with a(v)=cot v on any small centre interval avoiding the zeros of sin, and that multiplier is bounded on that interval, although U is not affine in V globally. The same example with the unrestricted cot multiplier also shows why a bound at all global centres matters.

Finally, small `L1(mu_j nu)` distance to the parallel class under varying source measures is not an exact global relation. This theorem gives no quantitative stability constant and no compactness or lower-density transfer for that distance. A native limiting argument must establish its own fixed-carrier or sufficiently strong quantitative hypotheses. Thus R11 sharpens the exact global dual null class but does not by itself prove the needed strict tail comparison.
