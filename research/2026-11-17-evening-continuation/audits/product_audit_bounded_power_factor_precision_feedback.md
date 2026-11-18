# Independent audit of RQP28 v1

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: notes/root_bounded_power_residual_and_factor_precision_feedback.md.
Candidate git blob: 62246ec1d8e1772094cf98426f5eef508fa34f3b.
Verdict: **NO_GAP_FOUND in the stated approximation and parameter scope.**

The audit checked the candidate against PEA Sections 2--6, FRA6.1a--c,
and the complete JOP28 v1 construction. It does not claim a polarized
binary current or an unrestricted occupation theorem.

## 1. Bounded first variations and the normalization loss

For r=1+delta, direct differentiation gives all three cone derivatives
in RQP1. Their continuous limits at p=0 are zero because delta>0 and
the posterior B is bounded. The physical density derivative has bound
r M^delta. For p=p0+p1,

    partial_pi [p^r-p0^r-p1^r]=r(p^delta-pi^delta),

which belongs to [0,r M^delta]. At fixed delta>0 and fixed p>0,
letting pi approach zero shows why no uniform extra factor delta is
available in this absolute signed-L1 pairing. Dividing by the
coarse binary scale delta is therefore retained correctly.

The candidate does not subtract three one-sided energy inequalities.
That would not reconstruct the exact binary current: in particular,
the cross-power functional is homogeneous of degree r>1 and has a
positive radial Hessian direction.

## 2. Stable-kernel extension and uniformity in the small leg

After t=h s in the two-oblique symbol, the anisotropic scaling
S_h=(h^(1+1/sigma),h^(1/sigma)) is exact. The second family has
b2=1 and a2=lambda/4 independently of b1.

FRA6.1a explicitly obtains derivative L1 bounds by conditioning on
the second stable clock masses on two separated time intervals.
Their covariance lower bound and all required negative moments use
only this fixed second family. Thus its L1 derivative norms through
order two and its supremum are fixed at h=1. Convolving with the
first family's probability law cannot increase either quantity.
There is no hidden blow-up as b1 tends to zero.

For D0 and Di(h), the scaled translation length is bounded by
C h^(-1/sigma)|w|. The second difference estimate uses the second
derivative for small marks and total mass for large marks. Its first
mark derivative vanishes at w=0 and is bounded by the first derivative
at large marks; its second mark derivative is bounded by the second
kernel derivative. These facts yield all of RQP3.

Inspection of JOP Sections 4--5 confirms that only these L1 derivative
bounds, probability normalization, translations, and stable homogeneity
enter the reversible shell estimate and the full-tail sum. Its
Gaussian score is not used there. The same N^(-sigma) error therefore
holds for this fixed stable smoother, uniformly in the small leg.

The required range kappa~h^(-1/sigma), h0<=h<=1, gives shell count
O(Z+log N). Integrating kappa^sigma~h^(-1) gives the explicit factor Z.
The factor family is fixed over the entire auxiliary interval, as
required by the posterior auxiliary identity.

## 3. Explicit exponent supplied by the PEA proof

PEA's adverse small-leg density term is

    C delta R^2 epsilon_leg^sigma H_D2.

The positive density reserve is c delta H_D2, so choosing
epsilon_leg=c R^(-2/sigma) absorbs it with a structural c.
The remaining physical coefficient-variance term has O(1) weight on
M_D1. The auxiliary coefficient a1 is proportional to b1, giving
one loss O(b1^(-1)); a2 stays fixed. Thus posterior boundary
absorption requires, and is supplied by,

    delta R^2/b1 <= c,
    delta=c1 R^(-2-2/sigma).

The finite-edge and three-point constants used here are uniform for
1<r<=3/2. The initial power edge is bounded by
C^delta h^(-Q delta), with C uniform by Section 2 above; imposing
Q delta<=1/2 pays its h integral. This verifies the explicit SAFE
exponent without interpreting it as an optimality bound.

## 4. Self-consistent precision certificate

Write m=1+1/sigma. From R_H^2<=C(Z+log N)N^d, the displayed safe
choice delta=c[(Z+log N)N^d]^(-m) is legitimate. The normalized
absolute residual is consequently

    C Z (Z+log N)^m N^(dm-sigma).

For N=ceil(Z^r0), its power is 1+m+r0(dm-sigma). The sufficient
decay condition in RQP10 follows exactly. If dm>=sigma, the
displayed certificate itself grows with Z for every N>=2; the
candidate appropriately does not turn that upper-bound failure
into a lower bound on the true residual.

For d=1, sigma>1+1/sigma is precisely sigma>(1+sqrt(5))/2.
For d>=2 and sigma<2, d(1+1/sigma)>sigma. The OGQ exponent
min(1,sigma)-dm is always negative; its critical logarithm at
sigma=1 cannot improve the certificate. The declared width and
logarithmic tail extension are retained.

## 5. Audit conclusion

The bounded-gradient interface, the stable-kernel approximation,
the explicit small-leg exponent, and the coupled parameter
calculation all follow with the stated uniformities. The note
preserves the missing binary signed current, the possibility of
stronger signed residual cancellation, and the absence of any
fixed-exponent unrestricted phase-density limit.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
