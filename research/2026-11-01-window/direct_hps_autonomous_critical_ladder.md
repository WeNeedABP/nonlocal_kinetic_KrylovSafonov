# Autonomous critical packets: qualitative decay and compatible ladder loss

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: proved proper-class observations; independent audit requested.
This note gives neither an L2 occupation counterexample nor an occupation
upper bound for the full critical calibrated class.

## ACL1. Every actual autonomous positive majorant is spatially Rajchman

Work in one spatial and velocity dimension. Suppose the positive Fourier
majorant of an autonomous packet is realized by the actual law from phase
origin, as in PPM, and has a positive stable lower floor. Write

    F(t,xi,eta)=E exp(i xi X_t+i eta V_t)
              =P_(xi,eta)(the autonomous frequency process survives t).

Thus `F>=0`, and for every fixed frequency it is nonincreasing in `t`.
The lower-active velocity occupation estimate implies

    integral_0^T 1_{V_s=0} ds=0                    almost surely.  (ACL1)

One may obtain this by applying the inherited velocity projection
Frostman estimate on every buffered time interval and then exhausting
`(0,T]`. No assertion of a velocity density is needed.

Pathwise, `X` is absolutely continuous and `X'=V` almost everywhere.
For a spatial Lebesgue-null Borel set `E`, the one-dimensional area
formula gives

    integral_0^T 1_E(X_s)|V_s|ds=0.

Together with ACL1 this gives `integral_0^T 1_E(X_s)ds=0`. Equivalently,
each path's time-averaged spatial occupation is absolutely continuous;
the area formula yields this measure statement simultaneously for all
null sets. Taking expectation, the finite measure

    M_T(dx)=integral_0^T Law(X_s)(dx)ds

has an L1 density. Its Fourier transform tends to zero at infinity.
Positivity and monotonicity of `F` imply

    0<=T F(T,xi,0)<=integral_0^T F(s,xi,0)ds
                    =hat M_T(xi) -->0.             (ACL2)

Therefore `F(T,xi,0)->0` as `|xi|->infinity` for every `T>0`, uniformly
over terminal times bounded below by a fixed positive time. Every
characteristic dominated by this majorant has the same qualitative
conclusion, uniformly over its initial probability law.

This argument needs autonomy, actual positivity, and the positive stable
floor, but no mark calibration. It supplies no uniform rate. It does
not show that a fixed-time spatial law is absolutely continuous:
singular Rajchman measures are not excluded by ACL2. The time-dependent
critical focal example is compatible with ACL2 because its frequency
survival representation is not one autonomous semigroup as `t` varies.

## ACL2. One autonomous critically calibrated coefficient

Fix `0<sigma<2`, `p=1+sigma`, and `0<epsilon<a0`. Put `q=epsilon/a0`.
Choose a power of two `A_min` sufficiently large, and let

    A_j=A_min 2^j,             j=0,1,2,... .

Let `L_l` be an increasing sequence of integers tending to infinity,
chosen so that all following outer scales exceed the fixed initial
threshold, and put

    M_l=3*2^(L_l),       R_l=M_l^p.

Use a smooth even nonzero profile `0<=psi<=1` supported in
`1<|u|<11/10`, and the one autonomous coefficient

    k(x,v,w)=a0
      -epsilon sum_j psi(A_j w) cos(A_j v)
      -epsilon sum_l psi(M_l w) cos(R_l x+M_l v).     (ACL3)

All these mark shells are disjoint. The inner scales are powers of two;
an outer scale is three times a power of two, between consecutive inner
scales with ample separation for the chosen profile. Different outer
scales are separated by a factor at least two. Therefore

    a0-epsilon<=k<=a0+epsilon,
    ||Gamma_w||_TV<=epsilon.

Every Fourier write satisfies fixed critical calibration constants:

    |m||w|<=11/10,
    |n||w|^p<=(11/10)^p,
    |n|<=|m|^p.                                    (ACL4)

Inner writes have zero spatial component. Finite-shell interlacing and
the summable velocity-C2 tails `sum A_j^(sigma-2)+sum M_l^(sigma-2)`
give the actual law from phase origin within the same framework as HPS.
All Fourier words of ACL3 are nonnegative.

## ACL3. Every subset gives a compatible history of the same generator

Fix an outer scale `M=M_l`, `R=M^p`. Let `J` be the number of inner
levels satisfying `A_j<=M/16`. Then

    J=log_2 M+O(1),
    sum_(j<J) A_j < 2 max_(j<J)A_j <=M/8.

Fix a small `delta_0>0`. For every subset `E` of these `J` inner levels,
put `S_E=sum_(j in E) A_j`. At terminal spatial frequency `xi=R`,
choose the first backward waiting time in

    (M+S_E-delta_0)/R < h < (M+S_E+delta_0)/R.        (ACL5)

The selected outer negative write is `(-R,-M)`, so its landing state is

    Xi=0,       Eta=S_E+delta,       |delta|<delta_0.

Its incoming heat factor is bounded below uniformly in `M,E` because
`h` is comparable to `M/R=M^(-sigma)` and
`R^sigma h^p` is bounded. The selected outer rate is bounded below by
`c epsilon M^sigma`: on its shell the normalized incoming velocity
`Rh/M` lies in a fixed compact interval close to `[1,9/8]` on which
the shell cosine integral is positive. Integrating ACL5 therefore
gives a first-event factor at least

    c q/M.                                         (ACL6)

All constants may depend on `a0,sigma,psi,delta_0` but not on the scale,
subset, or subset size.

Now remove the selected inner levels in decreasing order, always using
their negative branch `(0,-A_j)`. Before removing a level `A_j`, the
remaining sum is between `A_j` and `2A_j`. Since spatial frequency is
zero, velocity frequency is constant on that free flight. Restrict its
waiting time to

    A_j^(-sigma) < u_j < 2 A_j^(-sigma).

The free heat factor is bounded below, and the selected shell rate is
at least `c epsilon A_j^sigma`; consequently each such event supplies
a factor at least `c q`. This bound is uniform over every subset length.
The total inner waiting time is at most

    2 A_min^(-sigma)/(1-2^(-sigma)),

which is at most `1/4` by the choice of `A_min`. After the final selected
write the frequency is `(0,delta)`. For every terminal time `T in [1,2]`,
the remaining free characteristic has a uniform positive lower bound.
For large `M`, the first waiting time is also less than `1/4`.

Thus the exact selected history contributes at least

    c_0 q M^(-1) (c_1 q)^(|E|).                    (ACL7)

The empty subset is included. These are genuine powers of the same
generator: the selected outer and inner bands all belong to ACL3.
There are no separately chosen or incompatible Fourier rows. Distinct
subsets have distinct binary subset sums, so their first-wait intervals
are disjoint if `2delta_0<A_min`; their marked histories are also distinct.

## ACL4. Full-series lower bound and its scope

Summing ACL7 over all subsets and using positivity gives

    F(T,R,0)>=c_0 q M^(-1)(1+c_1 q)^J
             >=c_2 q R^(-delta),                    (ACL8)

    delta=[1-log_2(1+c_1 q)]/p.

Decrease the fixed lower-bound constant `c_1`, if necessary, so that
`0<c_1<=1/4`. Then `0<delta<1/p` for every `q>0`. This is a compatible
all-orders exponent loss in an autonomous critically calibrated class.
It is consistent with the qualitative Rajchman conclusion in ACL1.

The same construction works uniformly for `|xi-R|<=z_0`, with any fixed
sufficiently small `z_0>0`: replace the denominator in ACL5 by `xi`.
After the outer write `Xi=xi-R`; over all subsequent flights its extra
velocity transport has magnitude at most `2z_0`. This changes only fixed
constants in the inner shell bounds and the final free heat. Therefore

    inf_(1<=T<=2, |xi-R_l|<=z_0) F(T,xi,0)
                                      >=c_2 q R_l^(-delta). (ACL9)

The frequency intervals can be taken disjoint. For the one coefficient
ACL3, ACL9 implies that spatial occupation on `[1,2]` does not have a
finite Fourier H^b norm for `b>=delta`: each such interval contributes
at least a fixed multiple of `R_l^(2b-2delta)` to the weighted integral.
At `b=delta` the infinite sum already diverges.

No claim of L2 failure is made: `delta` is strictly positive. This
construction also does not match or obstruct every candidate small
positive occupation exponent. Its role is to show that autonomous
critical calibration does not restore arbitrary spatial Fourier powers,
and that compatible repeated inner writes can worsen the one-event
pointwise exponent even with one fixed actual coefficient.
