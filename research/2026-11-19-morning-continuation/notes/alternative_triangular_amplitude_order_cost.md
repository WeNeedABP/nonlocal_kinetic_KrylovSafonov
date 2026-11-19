# The amplitude cost forced by a transport-paid triangular family

Date: 2026-11-19 UTC. Author: `/root/alternative`.
Identifier: **AOC32**, version 1.
Status: auxiliary exact tradeoff inside the specified observer family;
independent audit requested. It is not an obstruction to every observer
or to a native signed-current argument.

## 1. A general positive amplitude schedule

Fix the conventions of HAT32 version 1,
`root_powered_triangle_observer_paid_horizon_order.md`, blob
`f2d483239ee24e3190f64f56c58f0141c39221b7`. Instead of the particular
amplitude `b h^epsilon`, let a(h)>0 be C1 and define

    M_h=a(h) int_(-h)^0 (1+u/h)^m (D_u)_*nu du,   m>0. (AOC1)

All assertions below are on one declared interval `0<h<=H`; take
`sup_(0<h<=H)a(h)<lambda` when physical payment is invoked. The transport
commutator has positive part

    C_h=(m a(h)/h) int_(-h)^0
                          (1+u/h)^(m-1)(D_u)_*nu du.

Differentiating M_h gives its true auxiliary-age measure A_h, and exactly

    C_h-A_h=[m/h-a'(h)/a(h)]M_h.                     (AOC2)

Thus, if a is nondecreasing and `h a'(h)<=m a(h)`, the age generator
is positive and is paid by the physical commutator after subtracting
the native vertical amount a(h). An upper bound a(h)<lambda keeps a
positive original vertical reserve. These are family-specific conditions.

## 2. Sharp order forces a vanishing fine amplitude

For r<R, compare the observer at R with kappa times the Levy measure
of the observer at r. On the shared slope range the exact ratio is

    [a(R)/a(r)] [(1+u/R)/(1+u/r)]^m.                  (AOC3)

Its essential infimum is a(R)/a(r), attained as u increases to zero.
As in HAT32, injectivity of `(u,w)->(uw,w)` off w=0 and homogeneity
of the characteristic quotient imply

    K_R=K_r^(amplitude kappa)*J for a probability J
          if and only if kappa<=a(R)/a(r).             (AOC4)

Suppose that for some fixed L>1 and kappa>1 this amplification is
available at every sufficiently fine scale, with R=Lr. Then

    a(Lr)>=kappa a(r).

Iterating from a fixed H gives, on h_n=H L^(-n),

    a(h_n)<=a(H)kappa^(-n)
            =a(H)(h_n/H)^eta,
    eta=log(kappa)/log(L)>0.                           (AOC5)

Hence an amplitude bounded away from zero at arbitrarily fine ages
cannot have this fixed-ratio amplification. The power schedule of HAT32
attains this tradeoff exactly when `kappa=L^epsilon`.

## 3. A matching lower bound on the direction-comparison constant

This cost can be tested without any original rough law. Work with a
normalized periodic phase reference density P=1 and a nonconstant
bounded smooth coefficient feature B depending only on velocity.
It may be embedded as `(1,B)` in a positive bounded coefficient cone.
For every observer slope u,

    B(z+D_u w)-B(z)=B(v+w)-B(v).

Thus the source-weighted coefficient square, its endpoint-minimum
version, and the corresponding perspective dissipation at constant
density are exactly the same for every slope. Write this positive
finite full stable energy as E_0. The total SLOPE weights in (AOC1)
and its derivatives give

    D_(A_h)=[a(h)+h a'(h)]E_0/(m+1),
    D_(C_h)=a(h)E_0,
    h^(-1)D_(M_h)=a(h)E_0/(m+1).                      (AOC6)

These are identities for the energies; the Levy measures themselves
have infinite total mass. Real physical marks are retained and the
velocity translation is read periodically. A nonconstant trigonometric
feature gives E_0>0, with small-mark finiteness by its smoothness and
large-mark finiteness by boundedness.

It follows that any universal comparison of the physical vertical
coefficient energy by the true auxiliary-age dissipation must have
constant at least

    (m+1)/[a(h)+h a'(h)].                              (AOC7)

Under the transport-payment inequality `h a'<=m a`, this is at least
`1/a(h)`. Comparison with C_h has precisely the same necessary lower
bound. For the HAT power schedule,

    (m+1)/[a(h)+h a'(h)]
        =(m+1)/[(1+epsilon)b h^epsilon].              (AOC8)

This verifies that the inverse-amplitude loss retained in HAT32's
Section 6 is not merely an artifact of a canonical-path estimate.
The same calibration works for every fixed power perspective since
at P=1 its coefficient dissipation is exactly the squared increment.
The periodic test is already enough to exclude a universal comparison
that includes periodic inputs. A Euclidean version follows by using a
fixed bounded trigonometric B and broad smooth probability densities
`P_R(z)=R^(-2d)F(z/R)`, then dividing each energy by `int P_R^gamma`.
At each fixed mark their normalized coefficient energies converge to
the periodic means. The bounded mark tail is uniformly negligible after
a large mark cutoff; the small-mark part is uniformly quadratically
bounded using smooth F and B. Thus the same ratios in (AOC6) are limits
of finite Euclidean input energies as well.

Combining (AOC5) and (AOC7), a uniformly amplified fine-scale horizon
order within this family necessarily entails at least the reciprocal
power cost along its geometric ages. This statement does not decide
whether an actual native signed current pays that cost through a
different identity, a source term, or its fine-face information.
