# Exact softness/action criterion and the remaining matched-reference cost

Date: 2026-10-30. Author: /root/sharp_current.
Status: complete auxiliary algebra and scoped constructions; independent
audit requested. The parent independently reconstructed the necessity
criterion and supplied its useful sufficiency formulation below.
No counterexample to the homogeneous ancient sharp family is claimed.

Inputs: SSN, `current_saturated_selector_narrow_caps.md`,
`bf8d3eeedd4af68b9520c275a3cb1a452ccefc33`; LSF,
`current_lacunary_selector_feature_obstruction.md`; GQA,
`cutoff_scalar_gram_quadratic_action.md`,
`ae9105d05414ada52e2324c29c989b9ae4b5a1a8`. The rowwise scalar/Hilbert
reference allowed by inherited RWL/EAD is retained explicitly; a
state-dependent reference is not dismissed merely because it differs
from GQA's constant scalar process.

## SRA1. An exact adaptive-softness criterion

Let (E,nu) be any sigma-finite measure space, let f>=0 be measurable,
and suppose int f dnu<infinity. For a positive measurable softness theta
define

    S=int theta dnu,
    A=int min((f/theta)^2,1)dnu.                         (SRA1.1)

There exists theta with BOTH S and A finite if and only if

    int_(f<=1) f^(2/3)dnu<infinity.                     (SRA1.2)

Necessity is quantitative. Let B={f>=theta}. Since nu(B)<=A and f<=1
on the set being tested, its contribution on B is at most A. On B^c,
Holder's inequality with exponents 3 and 3/2 gives

    int_(B^c,f<=1) f^(2/3)dnu
       <= [int_(B^c) f^2/theta^2 dnu]^(1/3)
            [int theta dnu]^(2/3)
       <= A^(1/3) S^(2/3).                              (SRA1.3)

Thus the left side of (SRA1.2) is at most A+A^(1/3)S^(2/3).

For sufficiency put F=int f^(2/3)dnu. This is finite, because on {f>1}
one has f^(2/3)<=f. Choose any strictly positive integrable g and set

    theta=c f^(2/3)+epsilon g,   c,epsilon>0.

Then S=cF+epsilon int g and A<=c^(-2)F. A positive integrable g exists
on every sigma-finite measure space. No regularity of theta is needed
for this algebraic criterion. When f and g are continuous away from
zero, this construction is likewise continuous there.

For an active SSN cap, f=|D_w U|/alpha and the proposed scalar mean row
is q=m-a e H(D_w U/(alpha theta)), e=+1 or -1. Its quadratic action
relative to m is exactly (a^2/m)A. Its Hellinger action is comparable
to A, since all multipliers stay in a fixed positive bounded interval.
The positive soft-error certificate in the cap calculation is a fixed
constant times alpha S. Therefore (SRA1.2) is the exact finite
source/finite mean-reference-action criterion for this selector algebra.
The measure space may include time and an actual occupation measure;
the criterion does not require a density for that occupation.

## SRA2. The classical threshold is exactly sigma=4/3

At one classical velocity point suppose D_v^2 U is nonzero. There is
an open angular cone on which |theta^T D_v^2 U theta| is bounded below
by a positive constant. On this cone, for sufficiently small r,

    c r^2 <= |D_(r theta)U|/alpha <= C r^2.

The upper bound holds on all angles. For stable nu(dw)=|w|^(-d-sigma)dw,
the small-mark criterion is therefore equivalent to convergence of

    int_0^1 r^(4/3) r^(-1-sigma)dr.                     (SRA2.1)

It converges precisely when sigma<4/3. Consequently for sigma>=4/3
NO positive adaptive softness can have both a finite source integral
and a finite quadratic action relative to m at this point. If such
nonzero-Hessian points have positive actual time-occupation measure,
Tonelli and SRA1 give the same impossibility for the integrated costs.
Their positive occupation is an explicit premise, not a consequence
of classicality or an assumed velocity density.

For sigma<4/3 the elementary power choice theta(w)=|w|^beta near zero
works whenever

    sigma<beta<2-sigma/2.                               (SRA2.2)

The first inequality pays the source and the second pays the quadratic
action. Its constants involve |D_v^2 U|/alpha and have no uniform bound
from classicality. SRA1 shows that allowing arbitrary softness does
not remove the integrability threshold at a nonzero Hessian.

This is an obstruction relative to the fixed scalar MEAN m. A
state-dependent scalar reference can match a nonzero small-mark limit,
so SRA2 alone says nothing against every such reference.

## SRA3. Even below the threshold, curvature does not bound the action

For any 0<sigma<2, consider the stationary velocity wave

    P_(alpha,delta)(v)=alpha b delta^sigma cos(v1/delta),
    0<delta<1, 0<b<=1.                                 (SRA3.1)

Its full absolute stable curvature is bounded uniformly in v by
C alpha b. At v1=0 take the mark ball
E_delta=B(pi delta e1,c delta) with a fixed sufficiently small c>0.
Then

    |D_w P|/alpha >=c1 b delta^sigma  on E_delta,
    nu(E_delta)=c2 delta^(-sigma).                      (SRA3.2)

For ANY softness with int theta dnu<=S0, at least half of E_delta
has theta<=2S0/nu(E_delta). It follows that

    A >= c delta^(-sigma) min((b/S0)^2,1).               (SRA3.3)

Thus an O(alpha) absolute-curvature bound and a fixed source budget
cannot give a uniform quadratic mean-reference action, even after
optimizing theta pointwise. The same holds on a nonempty open velocity
patch around v1=0. An integrated actual-law lower bound would require
occupation of these patches, which this calculation does not supply.

The wave's global velocity C^alpha seminorm is at most
C alpha b delta^(sigma-alpha) for 0<alpha<min(1,sigma), and for EVERY admissible
original row its generator is bounded in absolute value by C alpha b.
Adding it to a classical seed therefore perturbs the field very little
and adds bounded forcing of order alpha b. This gives a fixed-horizon
approximate-seed diagnostic. It does NOT preserve the homogeneous
ancient MRP martingality: on horizon T that added forcing costs
O(alpha b T). In particular AHB's logarithmic all-horizon budget cannot
be invoked for the perturbed seed. No actual homogeneous ancient
counterexample is asserted.

## SRA4. A bounded Hilbert reference cannot uniformly hide the LSF rows

The following strengthens the FINITE LSF construction to a decomposition
cost, while retaining its exact two anchors and sharp modulus. Enlarge
the lacunarity requirements in LSF3 harmlessly, and fix a small c>0.
Its exact Hadamard selector matrix then holds on the mark balls

    E_n=B((pi/eta_n)e1,c/eta_n),  n=1,...,N,             (SRA4.1)

and on 2N open state patches. Indeed the principal second difference
contains sin^2(eta_n w1/2), bounded away from zero on E_n; the coarser
error is at most C eta_n^-2 sum_(j<n)eta_j^(2-beta), and the finer
error at most 4 sum_(j>n)eta_j^-beta. The same strict dominance and
saturation proof as LSF3 applies uniformly on these balls. They are
disjoint, and for logarithmic mark measure ell(dw)=|w|^-d dw,

    ell(E_n)=c_d>0                                     (SRA4.2)

is independent of n. The state patches can be reduced so all these
identities hold uniformly there.

Suppose on these patches the row admits the decomposition

    q(z,w)=<b(z),c(w)>+r(z,w),
    sup_z||b(z)|| sup_w||c(w)||<=Gamma,
    sup_z int |r(z,w)|^2 ell(dw)<=B.                    (SRA4.3)

The Hilbert space is arbitrary and may be infinite dimensional. Then

    Gamma+sqrt(B/c_d) >= a sqrt(N).                     (SRA4.4)

To prove this, average c and r on each E_n with normalized ell measure.
The averaged factors still have the same norm bounds. By Jensen and
disjointness, each residual row has squared ell2 norm at most B/c_d.
Subtract the two spatial-branch rows and divide by two. The constant
mean cancels, giving

    a H_in=<d_i,c_n>+e_in,
    ||d_i||<=sup||b||,   sum_n|e_in|^2<=B/c_d.

Pair with the Hadamard matrix. Its operator norm is sqrt(N), and its
Frobenius norm is N. Thus

    a N^2 <= N^(3/2) Gamma+N^(3/2)sqrt(B/c_d),

which is (SRA4.4). Almost-everywhere decompositions follow by choosing
good states in the open patches and averaging in marks; Fubini suffices.

Consequently the canonical selector's pointwise small curvature and
sharp two-anchor geometry alone cannot supply both a uniformly bounded
Hilbert reference and a uniformly bounded GLOBAL log-square remainder.
A state-dependent scalar reference is one special rank-one case.
This is not a statement against the inherited sufficiently-long-window
RWL criterion with its own stated budget; (SRA4.3) is a global budget.

## SRA5. What remains for an actual matched reference

At a classical point for the original m0(w)=min(1,|w|^2), the small-mark
SSN limit is the angular row

    m-a S_alpha(U)H(theta^T D_v^2 U theta/(alpha eta(t))).

If it differs from a fixed scalar on a positive angular set, both its
stable Hellinger action and its logarithmic square distance to that
scalar are infinite. In d=1 it can instead be matched by a scalar
depending on the state. Mere C2 regularity gives only a remainder
bounded by C( alpha eta(t) )^-1 times the Hessian's continuity modulus;
neither its square-Dini integral nor its stable square integral is
automatically finite. Saturation may give an exactly constant row below
a state-dependent scale, but no uniform lower bound for that scale has
been paid.

GQA's deterministic scalar Gram does not persist merely by declaring
this random state reference scalar. EAD/RCE does admit suitable bounded
Hilbert references; SRA4 quantifies the separate remainder/factor cost
that must then be controlled. The LSF fields have no original ancient
PDE or actual tagged occupation, and SRA3's perturbation has a nonzero
source. Therefore none of these diagnostics refutes a bound using the
FULL homogeneous ancient sharp-family dynamics. Such a bound must use
that extra information rather than only curvature, local classicality,
and the displayed selector algebra.
