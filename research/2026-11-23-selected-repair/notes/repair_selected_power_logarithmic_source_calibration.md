# A logarithmic loss on an actual raw optimizer with honest source capacity

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **SPO37**.
Status: proved static same-prior, source-feasible selected calibration at
stable order one. It is not a native history or a counterexample to the
regularity target. It rules out a universal selected Cp physical-current
clock based only on the instantaneous interfaces stated here.

## 1. Statement and exact dependencies

Read URC37, exact `01bc46e766b3db1a7ba4e49e7868bb415ce4cf8c`,
and its independent audit
`5a20c23f74a78c3d2f667adef073d942edaf9195`; PHR37,
`c3e6befa130e3be442f415fcbaa1b2b8af151597`, audited at
`b945ff9e446801fdfb5e8201d00b2f02d374c004`; SPS37,
`c6d482634d11c24cb5a14405c3d8d46a8c757583`; and RME37,
`0f10fc3869bead25adb3f1fdb021a61af8840da5`. SLL37,
`c45d6175e30648f15fba481315bfb3dd9d5e9d13`, motivated the
large-shadow calibration, but the proof below retains the full physical
tail and the actual finite controlled annulus directly. DGI37,
`332f359e6954bc7e5f8a635f168da36dcbecfbbf`, states the conditional
Fisher-reserve criterion discussed in Section 8.

Fix `c>=2`, `0<u<1`, `0<rho<1`, a positive stable background a,
and constants delta,kappa_h,Q_0,Q satisfying

    a>delta+2kappa_h,
    Q_0>2delta+6kappa_h,
    Q>=Q_0+2kappa_h.                                    (O1)

At sigma=1 there are one common Gaussian prior, true complementary
receiving cap fields, source jets with the original full-J allowance,
and actual raw optimizing rows on one finite annulus such that

    J_selected
       =-[rho u^c(Q_0-2delta-6kappa_h)/pi_math]
                                      p log(1/p)+O(p),   (O2)
    N -> 2u^c.                                          (O3)

The coefficient in O2 is strictly negative. Here pi_math is the
usual circular constant, not the material price. The physical inverse
Gaussian scale is kappa=1. All fixed parameters may enter the O(p)
constant. No scalar forcing is needed in the declared source jets.

Every row in O2 actually maximizes the FULL raw objective subject to
its one original scalar curvature constraint. The multiplier is common
to all controlled marks at a source. The construction does not merely
assign an adverse row after seeing a frozen receiving current.

## 2. The actual three-atom Gaussian prior

Use the same phase Gaussian as URC, with precision matrix

    Gamma^(-1)=[[1,rho],[rho,1]]

in physical (x,v) coordinates. The source atoms are (-1,0),(0,0),(1,0)
with masses 1/4,1/2,1/4. The outer atoms have active color zero and
the center atom active color one. Every sending feature equals u.
Put k=c/p. The sufficient scalar observation Y has variance one,
source means -1,0,1, and physical velocity shifts rho*w. With
b=exp(-1/2), the exact color posteriors are

    r_1(y)=1/(1+b cosh y), r_0(y)=b cosh y/(1+b cosh y),
    a_i/P=u^k r_i.                                      (O4)

In particular r_0 is bounded away from zero, while r_1 is comparable
to exp(-|y|). The old Euler tests and backprojections are the actual
unweighted power tests

    T_*=(1-p)sum_i(a_i/P)^p, T_i=p(a_i/P)^(p-1),
    phi_j=K^*T_j.                                       (O5)

No source mass is included in an individual source test below; the
weights 1/4,1/2,1/4 are applied when summing source currents.

For each source j write

    C_j=u^k phi_i(z_j), Pi_j=k u^(k-1)phi_i(z_j).         (O6)

Pi_j is H times the original material price for f_i=H(1-u_i).
It stays bounded as p decreases: C_j=O(p), Pi_j=O(1).
The phase height H is any fixed positive number compatible with the
declared source bookkeeping; it cancels from the normalized formulas.

## 3. Outer profiles tuned to one exact raw shadow

At an outer source j let A_j^0(w) be its full paired raw coefficient
when both own receiving features remain u:

    A_j^0(w)=delta_w^2 phi_*(z_j)
       +u^k[phi_0(z_j+Lw)+phi_0(z_j-Lw)-2phi_0(z_j)].    (O7)

The outer posterior bound in O4 and bounded logarithmic derivatives
give, uniformly in w and small p,

    |A_j^0(w)|<=C min(p w^2,1),
    int (A_j^0)_+ dm<=Cp,
    int A_j^0 dm=-(2rho u^c/pi_math)p log(1/p)+O(p),     (O8)

where dm=nu(dw)/2 and nu(dw)=dw/(pi_math |w|^2).
For the last two claims, URC's uniform expansion on |w|>=1 is

    A_j^0(w)=-2u^c[1-exp(-p rho |w|)]+O(p),              (O9)

and on |w|<=1 the paired coefficient is O(p w^2). The outer
colored receiving term is uniformly O(p), because r_0>=const.
These estimates include all physical marks.

Set Lambda=p^(-3). For each w choose a symmetric receiving feature

    u_j(w)=u-Delta_j(w)/2,

where Delta_j solves the exact implicit equation

    A_j(Delta_j(w),w)=Lambda Delta_j(w),                 (O10)
    A_j(D,w)=delta_w^2 phi_*(z_j)
       +(u-D/2)^k[phi_0(z_j+Lw)+phi_0(z_j-Lw)]-2C_j.

Only the feature is changed; the old prior and its Euler tests remain
the ones in O4--O6. The true height curvature is H*Delta_j.

Existence, cap control, and all-mark error are elementary. A_j(D,w)
is strictly decreasing in D wherever u-D/2>0. Hence
Lambda*D-A_j(D,w) is strictly increasing. At D=0 its sign is
-A_j^0. There is a unique root on the interval between zero and
A_j^0/Lambda. Consequently

    sign Delta_j=sign A_j^0,
    |Delta_j|<=|A_j^0|/Lambda.                          (O11)

For small p, this interval keeps u-Delta_j/2 strictly inside (0,1).
The profiles are smooth and even in w by the implicit function
theorem. At w=0 the feature is exactly u, and
Delta_j(w)=O(p w^2/Lambda), so the sending jet is smooth.

On this root interval,

    |partial_D A_j|<=C k p exp(Ck/Lambda)<=C.             (O12)

Here the uniform Cp bound for u^k times the outer colored
backprojections is essential. It would be false for an arbitrary
colored posterior. Equations O11--O12 give

    |A_j(Delta_j,w)-A_j^0(w)|<=C|A_j^0(w)|/Lambda.

The elementary stable integral of min(p w^2,1) is O(sqrt(p)).
Thus the full stable error is O(sqrt(p)/Lambda)=o(p), and

    J_j:=int |Delta_j|dm<=C sqrt(p)/Lambda.              (O13)

No nonintegrable frozen colored tail is present on these outer
sheets: their own posterior is uniformly positive.

## 4. Finite controlled annulus and actual optimizer

Control only

    E_p={p<|w|<p^(-2)}.                                 (O14)

The original stable background a remains on every exterior mark.
Use the normalized source capacity

    c_j=-Q_0 int_(E_p)(Delta_j)_-dm+2kappa_h J_j.        (O15)

The full J_j in O15 includes the small core and the entire physical
tail. In particular its exterior contribution is not given a raw
control gain. The reference row Q_0 on negative curvature and zero
on positive curvature is feasible, with the exact slack 2kappa_h J_j.

For sufficiently small p, c_j<0. Indeed, multiplying O15 by Lambda
and using O8--O13 gives a negative leading term with coefficient
Q_0-2kappa_h>0. The omitted raw mass outside E_p is O(p^2):
the small core uses Cp w^2 and the large tail uses a fixed bound.
Also c_j>=-Q int_(E_p)(Delta_j)_-, so the feasible interval is
nonempty and c_j is attained.

Because O10 holds for EVERY mark with the same Lambda, the actual
finite-annulus raw optimization is exactly

    V_j(c_j)=max_(0<=r<=Q, int_E r Delta_j<=c_j)
                         int_E r A_j dm=Lambda c_j.     (O16)

For completeness, a binding row is explicit. Put gamma_+=2kappa_h
on positive curvature and gamma_-=Q_0-2kappa_h on negative
curvature. This uses c_j minus 2kappa_h J_(j,out). Increase its
used capacity by reducing its negative-curvature rate by
`2kappa_h J_(j,out)/int_E(Delta_j)_-dm`. Since c_j<0, this
reduction leaves a nonnegative rate; both rates remain below Q.
All these rows are even. Their raw threshold A_j-Lambda*Delta_j
is identically zero, so the usual partial-threshold allocation is
the actual optimizer, not an artificial alternative objective.

## 5. Center profile and its actual selected value

At the center retain URC's true receiving profile

    u_1(w)=u exp[-p rho(sqrt(1+w^2)-1)/c], u_0(w)=0.

Its normalized height curvature is

    Delta_1(w)=2u[1-exp(-p rho(sqrt(1+w^2)-1)/c)]>=0,
    J_1=int Delta_1 dm, c_1=2kappa_h J_1.               (O17)

The central own colored receivers are uniformly O(p): their live
factor exp[-rho(sqrt(1+w^2)-1)] cancels the growth of the actual
inverse-posterior backprojection. The full central raw coefficient
therefore has the same expansion as O9 on |w|>=1, and is O(p w^2)
on the small core. In particular

    0<=V_1(c_1)<=Q int_(E_p)(A_1)_+dm<=Cp.              (O18)

The first inequality uses the feasible zero excess row. Choose an
actual optimizer for this precise center problem; its value, rather
than an arbitrarily assigned center row, is used below.

The exact sending identity E_(N(0,1)) r_1^(-1)=2 implies

    Pi_1=2c u^(c-1)+O(p).

Using full stable integration of O17 gives

    int A_1 dm=-(2rho u^c/pi_math)p log(1/p)+O(p),
    Pi_1 J_1=(4rho u^c/pi_math)p log(1/p)+O(p).          (O19)

The source mass one half is still to be applied.

## 6. Honest source jets and the complete current

For f_i=H(1-u_i), prescribe the active material jet at each occupied
source by

    Y f_i/H=-a int Delta_i dm-delta J_i-c_i.             (O20)

At the inactive H cap set the material jet to zero. Then the original
reference row r_ref=Q_0 1_(E_p,Delta_i<0) satisfies EXACTLY

    Y f_i+L_(a+r_ref) f_i+(delta+2kappa_h)J_(f_i)=0,     (O21)

where J_(f_i)=H J_i includes all physical marks. The inactive-cap
inequality holds because its second differences are nonpositive and
a>delta+2kappa_h. Thus these are legitimate instantaneous common-field
source constraints, with zero scalar forcing and the stated strict
curvature margin. Smooth disjoint spatial neighborhoods extend the
receiving cap profiles and these occupied-source jets without changing
the prior. A global source-feasible native history is NOT asserted.

The exact material and physical derivative of the declared objective
at each source, with covariance held fixed, is

    S_i=a int[A_i+Pi_i Delta_i]dm+delta Pi_i J_i
                                      +Pi_i c_i+V_i(c_i). (O22)

This is the SPS complete identity. It includes the full base, active
receivers, signed material capacity, source slack through the raw
value, and the original full-J allowance. It has no extra copy term.

For an outer source, substitute O10 and O16 into O22. The terms
containing Pi_i*Delta_i, Pi_i*J_i, and Pi_i*c_i are o(p) by O13.
Replacing A_i by A_i^0 and restoring the omitted annular negative
part costs o(p)+O(p^2). Therefore

    S_j=(a+2kappa_h)int(A_j^0)_+dm
                -(a+Q_0-2kappa_h)int(A_j^0)_-dm+O(p).

After both outer source masses are included, their leading term is

    -[(a+Q_0-2kappa_h)rho u^c/pi_math]p log(1/p).        (O23)

At the center, O17--O19 and O22 give

    S_1=a int A_1 dm+(a+delta+2kappa_h)Pi_1 J_1+O(p).

After its mass one half is included, the leading term is

    [(a+2delta+4kappa_h)rho u^c/pi_math]p log(1/p).      (O24)

Adding O23 and O24 proves O2. Every reference and selected row uses
the same old prior, cap fields, material jets, and observer. There is
no observer-dependent optimization or replacement by an independent
posterior history.

## 7. A bounded intrinsic posterior floor preserves the obstruction

The same conclusion holds for the intrinsic-floor objective N_e with

    e=exp(-L_0/p), B_0=exp(-L_0), L_0>c|log u|.          (O25)

Use its own exact old Euler tests and repeat the outer implicit
equation O10 for those tests. The outer colored test remains uniformly
Cp after multiplication by u^k, because r_0>=const and e/u^k is
exponentially small. Thus O10--O16, the true cap bounds, and the
source/optimizer identities remain exact for this objective.

Here are the full-mark comparison details needed for the coefficient.
Let L_*=L_0-c|log u|>0. On observations |Y|<=L_*/(2p),
`e/(u^k r_i(Y))<=C exp(-L_*/(2p))`. The intrinsic colored tests
therefore differ from the unfloored ones by an exponentially small
relative amount, while the base test differs from T_*-2B_0 by an
exponentially small amount. The constant -2B_0 cancels from every
paired base increment. Gaussian convolution and its first two
derivatives preserve these comparisons uniformly for
`|w|<=L_*/(4rho p)`; the excluded own-noise event has Gaussian
probability exp(-C/p^2), which dominates every exp(C/p) Euler bound.

On |w|<=1 the paired errors are exponentially small times w^2,
so the singular small-mark measure is harmless. On
`1<=|w|<=L_*/(4rho p)` the uniform exponentially small errors are
integrable. On the remaining tail, the floored base is bounded, the
live central colored term is no larger than its unfloored Cp bound,
and the outer colored terms remain Cp. Its stable mass is O(p), so
this entire comparison costs only O(p). Sending material prices differ
by exponentially small amounts. This proves the same O2 coefficient
for the bounded-Euler intrinsic-floor objective.

Its observed value instead satisfies

    N_e ->2(u^c-B_0)>0,
    Z_e=N_e-U_e ->u^c-B_0>0.                             (O26)

The construction uses the N_e optimizer. It is not asserted to be
the optimizer of Z_e or of an augmented baseline objective. Any such
change would need its own raw/source analysis.

## 8. Fisher size, conditional criteria, and exact limitation

At the old three-atom prior the directional Gaussian Fisher is

    V_L=p(1-p)u^c rho^2 sum_i int P(Y)r_i(Y)^p
                                  |partial_Y log r_i(Y)|^2dY.

Both logarithmic derivatives are bounded and are nonzero on a set
of positive Gaussian-mixture mass. Dominated convergence yields

    V_L/p -> u^c C_F, 0<C_F<infinity.                   (O27)

For the intrinsic floor the exact Fisher includes
`(x_i+e)^p[x_i/(x_i+e)]^2` instead of x_i^p. It has the same
limit by the moderate-observation and Gaussian-tail argument above.

Thus, in units of the physical stable clock kappa^sigma, DGI's
positive reserve `p^beta kappa^(sigma-2)V_L` is of order
`p^(1+beta)`; at sigma=1 this is p^(3/2). The selected current
in O2 is negative of order p log(1/p). Therefore a universal
instantaneous estimate with that nonnegative reserve and a Cp mass
defect cannot follow from only these source-feasibility, cap, same-prior,
and raw-optimality assumptions. Even its weaker conclusion without
the positive reserve would fail. Subtracting a nonnegative genuine
covariance-copy debit cannot repair this negative physical value.

This does NOT refute DGI's native conditional program. The example is
a static common-field/source calibration. It has not been realized as
a native global sharp-field history with the required entrance and
fine-scale geometry, and no such history is inferred from O20.
In particular, rescaling this fixed posterior into a very small
Gaussian covariance also brings opposite source sheets close together;
native logarithmic separation constraints would have to be verified
separately. The literal copy and the native chronology are not replaced.

The correct implication for further estimates is narrower and useful:
the selected error should be allowed to be weaker than Cp, or should
explicitly use extra native information that excludes this calibration.
At sigma=1,

    p log(1/p)/p^beta =sqrt(p)log(1/p) ->0.               (O28)

Hence an honest selected p log(1/p) defect would still satisfy the
small-clock requirement after the scaled observer. This note removes
an unnecessarily strong generic target; it does not remove the
possibility of a positive o(p^beta) selected-current theorem.
