# Exact receiving-mean envelope for the selected power current

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **RME37**.
Status: proved finite-annulus relaxed lower bound with one common raw
dual multiplier per actual source. No positive current theorem or
native-history realization is asserted.

## 1. Frozen actual coefficients and the full scalar source level

Use PHR37, exact `c3e6befa130e3be442f415fcbaa1b2b8af151597`,
audited at `b945ff9e446801fdfb5e8201d00b2f02d374c004`, SPS37,
`c6d482634d11c24cb5a14405c3d8d46a8c757583`, and KHG37,
`81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8`. Read their complete
source, material, and raw-dual formulas. NLC37,
`75a9b5fc89f7c1515d6841243c96227649ddd756`, gives a separate
near-level capacity estimate but is not needed for the algebra below.

Fix one actual source with unique active feature `u in (0,1]`, one
positive-age stage, the actual prior, and the declared power objective.
Average its old Euler backprojections over the independent observer
BEFORE making any optimization or relaxation. Put

    C=u^k E phi_i(z), pi=k C/(H u),
    c_+(w)=E phi_i(z+Lw), c_-(w)=E phi_i(z-Lw),
    B(w)=E delta_w^2 phi_*(z), dm=nu(dw)/2.              (E1)

The intrinsic posterior floor is permitted and changes only these
actual coefficients. Both c_+ and c_- are strictly positive. The
actual own receiving features v_+,v_- belong to [0,1]. Write

    m=v_++v_-, d=H(2u-m),
    A=B+c_+ v_+^k+c_- v_-^k-2C+inactive births.          (E2)

The inactive births in E2 are nonnegative. A is the full actual raw
coefficient, including B. The old prior and all coefficients in E1
remain fixed when a lower-bound relaxation of receivers is made.

On a finite controlled annulus E let the excess box be [0,Q], with
reference width Q_0<=Q. Write

    N_-=int_E d_- dm, J_E=int_E |d|dm,
    c_min=c_0-Q_0 N_-+2kappa_h J_E, c_0>=0.             (E3)

Here c_0 retains the honest exterior and strict-slack contributions,
such as `eta+2kappa_h J_out`. It is not set to zero if those terms
are part of the calculation. KHG gives the actual capacity
`c_actual>=c_min`. The reference `Q_0 1_(d<0)` is feasible for
c_min, so the reduced raw problem is nonempty. Cases with zero J
are understood directly by the unconstrained value.

Let

    V_E(c)=max_(0<=r<=Q, int_E r d<=c) int_E r A dm.

The complete annular physical/source contribution, apart from the
separately retained scalar forcing and exterior current, is bounded
below by

    C_E=int_E [a(A+pi d)+delta pi |d|]dm
                                      +pi c_min+V_E(c_min). (E4)

This is a lower bound for the actual capacity because `pi c+V_E(c)`
is nondecreasing in c. Every material price in E4 is retained.

## 2. One common multiplier gives an exact finite-annulus formula

The raw fractional-knapsack dual yields

    C_E=inf_(lambda>=0) { (pi+lambda)c_0+
      int_E [ a A+a pi d+delta pi |d|
        +(pi+lambda)(-Q_0 d_-+2kappa_h |d|)
        +Q(A-lambda d)_+ ]dm }.                         (E5)

There is ONE lambda for all marks at this source. Letting lambda
vary with the mark would be a different and weaker relaxation.
The averaged raw threshold is `A-lambda d`; the shifted material
price is `pi+lambda`, exactly as in SPS. Formula E5 includes the
source slack through the true dual identity; there is no extra
material debit to add to it.

## 3. Exact cap-preserving minimization at a fixed receiving mean

For `0<=m<=2`, define

    M_w(m)=min_(0<=v_+,v_-<=1, v_++v_-=m)
                                     [c_+v_+^k+c_-v_-^k],
    A_min(w,m)=B(w)+M_w(m)-2C.                          (E6)

The integrand in E5 is increasing in A, because its A slopes are
a and a+Q, both positive. Therefore E2 may be replaced by E6 for
a lower bound. No observer-dependent row or refitted prior occurs.

For an explicit formula let `l=min(c_+,c_-)`, `h=max(c_+,c_-)`,
`s=(l/h)^(1/(k-1))`, and `m_*=1+s`. Strict convexity gives

    M_w(m)=m^k/[l^(-1/(k-1))+h^(-1/(k-1))]^(k-1),
                                      0<=m<=m_*,
    M_w(m)=l+h(m-1)^k,                 m_*<=m<=2.        (E7)

The cheaper receiver reaches its true cap one at m_*. Before that
point the receivers are proportional to `c_+^(-1/(k-1))` and
`c_-^(-1/(k-1))`; after it the cheaper receiver stays at one.
Both M and M' match at m_*. Thus M is strictly convex and C1.
This is the actual cap one, not an unconstrained power minimum.

Define `d(m)=H(2u-m)` and insert A_min and d(m) in the integrand
of E5 to obtain F_lambda(w,m). It follows rigorously that

    C_E >= inf_(lambda>=0) { (pi+lambda)c_0
                          +int_E min_(0<=m<=2)F_lambda(w,m)dm }. (E8)

Indeed, for each lambda every actual receiving mean has at least
the displayed minimized integrand; taking the infimum in the same
lambda preserves this inequality. If receivers can be freely varied
away from the frozen prior, E8 is exactly the corresponding relaxed
worst-case problem. No such freedom is claimed for a native field.

## 4. The inner minimization has finitely described candidates

The actual raw threshold in the relaxed problem is

    g_lambda(m)=A_min(w,m)-lambda H(2u-m).

It is strictly increasing in m: its derivative is
`M_w'(m)+lambda H>=0`, and M is strictly increasing away from
zero. Hence it has at most one zero m_lambda on [0,2]. This
threshold, if present, is found without changing the source multiplier.

On either curvature-sign half `[0,2u]` or `[2u,2]`, the function
F_lambda is convex. Its only pieces come from the capped power mean
and the nonnegative-part raw threshold. More explicitly let

    epsilon=+1, gamma=2kappa_h           on d>=0,
    epsilon=-1, gamma=Q_0-2kappa_h       on d<0,
    q=0 on g_lambda<0, q=Q on g_lambda>0.

On such an open piece its derivative is

    dF_lambda/dm=(a+q)M_w'(m)
          -H[a pi+epsilon delta pi+(pi+lambda)gamma-q lambda]. (E9)

Thus a minimum can be found among the boundaries
`0,2u,2,m_*,m_lambda` that lie in the relevant intervals and the
unique roots of E9 on each valid piece. If the right-hand target
for M' in E9 is nonpositive, that piece has no interior decreasing
then increasing crossing. No numerical minimization over a free
receiver field is required.

The only remaining outer optimization is over the ONE lambda per
source in E8. Its integrand has already minimized both curvature
sign branches. In particular, it is not legitimate to optimize
separate multipliers for the small-mark core and the annulus.

## 5. The paired raw-level envelope is a useful special case

At lambda=0 the threshold is the full paired raw level A_min=0.
Let `D(w)=2C-B(w)`. Maximizing the true receiving mean under the
constraint A<=0 gives

    m_level=M_w^(-1)(D),             0<D<M_w(2).

The maximizing receivers use the capped allocation in E7. If
D<=0, even zero own receivers leave the unavoidable nonnegative
raw value `B-2C`; if D>=M_w(2), both receivers at one give the
maximal mean and the remaining nonpositive raw clipping value is
retained. One must not force a nonexistent zero raw level in these
cases.

This paired level maximizes negative curvature and minimizes positive
curvature among receivers with the same raw bound. Setting each
individual receiving Euler test equal to its sending value is a
different restriction and need not maximize the paired mean.

## 6. Tail, law, and interpretation limits

E5--E9 are finite-annulus identities and lower bounds. The physical
background outside E remains in the full current, and its actual J
contribution remains in c_0. A numerical aggregate small-mark node
must carry its actual curvature in BOTH the background and J, and
may be controlled only if it is explicitly included in E. Exterior
tail control must likewise not be invented by giving it a raw gain
when it is outside E.

A negative value of the relaxed envelope is not a counterexample to
the native problem: receiver consistency, original barrier geometry,
actual history, and the literal copy may add further resources. A
positive value at a sampled multiplier or finite quadrature is not
a proof that the infimum or full tail is positive. Conversely, any
uniform lower bound for E8 that survives the exact exterior terms
would be a valid lower bound for the selected physical/source
current in the declared scope.

The purpose of this reduction is to make the unresolved selected
comparison concrete. It preserves the full passive base, true caps,
both curvature signs, original source curvature, actual material
price, enlarged-box headroom, and the common raw dual. It does not
assert that any of these remaining terms has already been paid.
