# A frozen source defect can persist for every scalar forecast direction

Date: 19 November 2026 UTC. Author: `/root`.
Identifier: **MFO32**, version 1.
Status: static full-mark conditional-source calibration; independent review
requested. No native sharp pair, zero birth or actual source strip is built.

RTO32, frozen `fb0b56d8546eb3380f1ddfb09eff801b66e1d19b`, excludes
pointwise payment of the forecast source defect for one prescribed chart.
Its single velocity oscillation can, however, be retained by choosing the
position-independent chart Y=V. This note tests that proposed repair. A
fixed finite collection of phases yields a defect for EVERY scalar linear
forecast at the tested time, with one common smooth bounded field and row.
The integrated native-history condition FCF18 remains open.

## 1. Gaussian projection and a finite family of phases

Work in dimension one with fixed 0<sigma<2 and strict contrast
0<lambda<Lambda. Put

    m=(lambda+Lambda)/2, r=(Lambda-lambda)/2,
    ell=lambda/2, U=Lambda+lambda/2,
    c_sigma=int (1-cos w)|w|^(-1-sigma)dw.

Let Z=(X,V) be a standard two-dimensional Gaussian. For an integer L
to be chosen once from the contrast, set

    xi_l=(2^l,1), l=1,...,L,
    S_n(Z)=sum_l cos(n xi_l.Z).

For every unit e in R^2, conditional Gaussian projection gives

    E[S_n|e.Z=y]
      =sum_l exp[-n^2 |xi_l-(xi_l.e)e|^2/2]
                                      cos(n(xi_l.e)y).       (MFO1)

At most one l can have |xi_l-(xi_l.e)e|<1/4. Indeed, if this held
for two distinct l,k, their determinant would be less than
(|xi_l|+|xi_k|)/4. If 2^l>=2*2^k, its actual absolute determinant
is 2^l-2^k>=2^(l-1), whereas
(|xi_l|+|xi_k|)/4 <=(3 sqrt(5)/16)2^l<2^(l-1).
Consequently

    E |E[S_n|e.Z]| <=1+(L-1)exp(-n^2/32),             (MFO2)

uniformly over ALL projection directions e, even if e depends on n.

For fixed L and n sufficiently large,

    E S_n^2 >= L/3,       E S_n^4 <=10 L^2.

The second moments follow from the Gaussian cosine formula. For the
fourth moments expand into exponentials: a zero signed sum of four
xi_l requires two plus and two minus signs, and
2^i+2^j=2^k+2^l has only the equal unordered-pair solutions. There
are O(L^2) such terms; every other term tends to zero as n increases.
The crude displayed constants suffice. Interpolation therefore gives

    E|S_n| >= (E S_n^2)^(3/2)/(E S_n^4)^(1/2)
             >= c0 sqrt(L),       c0=1/(3^(3/2)sqrt(10)). (MFO3)

## 2. One bounded original field and one bounded original row

Choose a fixed smooth function p(s)=s/sqrt(1+s^2). It obeys
|p|<=1 and s p(s)>=|s|-1. At the tested time set

    W(x,v)=h+epsilon S_n(x,v),
    k_*(x,v,w)=m+r p(S_n(x,v)),
    T W=a+epsilon c_sigma n^sigma k_* S_n, a>=0.      (MFO4)

Here 0<epsilon L<h/2 and h is small. The field is globally smooth
and bounded between zero and one, and the row is smooth in phase,
increment-even, and in [lambda,Lambda]. Since EVERY phase has
velocity frequency n, the FULL stable action is exactly

    L_(k_*) W=-epsilon c_sigma n^sigma k_* S_n,
    b_* W=a.                                         (MFO5)

This is one material jet for W, not independently chosen jets for
different hinges. To verify that the transport term causes no boundedness
problem, a smooth bounded time extension with this exact initial jet is

    W(t,x,v)=h+epsilon S_n(x-tv,v)
        +t[a+epsilon c_sigma n^sigma k_*(x,v)S_n(x,v)].

It is nonnegative on a sufficiently short interval depending on the
parameters. Its original source is specified only at t=0; no uniform
source strip is asserted. For F0=W and F1=1-W both original upper
source inequalities b_*F_i<=a hold at the tested time.

Choose FCF's smooth hinge thresholds d in [d0,2d0], with
h+epsilon L<d0/2 and 2d0<1-h-epsilon L. Their transition width is
d/4 and D_d=psi_d(d) lies in [3d/4,d]. At EVERY original velocity
receiver the low hinge is exactly

    H_d=1-W/D_d,

and the other hinge is zero. Thus the original low-hinge convex
remainder and its exact source reserve b_*H_d+a/D_d both vanish.
Use the actual FCF four-test weights with I=0 and alive=1.

## 3. Uniform lower defect for all common forecast rows

Any nonzero scalar forecast Y=bX+tau V at the tested time is a
nonzero multiple of e.Z for some unit e. That factor can be absorbed
into an arbitrary common row q(Y,w). Allow EVERY even row in [ell,U],
with no annular restriction. With s_d=a/D_d, direct substitution gives

    E[b_q H_d+s_d]
      =(epsilon/D_d){E[E(S_n|Y)
                    int q(Y,w)(1-cos(nw))nu(dw)]
                  -c_sigma n^sigma E[k_* S_n]}.        (MFO6)

The first term is at most U c_sigma n^sigma times MFO2. The second
uses MFO3 and the original row:

    E[k_* S_n]=m E S_n+r E[S_n p(S_n)]
                  >=r(c0 sqrt(L)-1),                  (MFO7)

because the Gaussian cosine means are nonnegative. Choose one finite L
so large that r(c0 sqrt(L)-1)>4U. Then take n sufficiently large
that (L-1)exp(-n^2/32)<=1. Equations MFO6--7 imply

    E[b_q H_d+s_d]
            <=-2U c_sigma epsilon n^sigma/D_d.        (MFO8)

This holds uniformly over every projection, every allowed row and every
threshold in the band. Since the positive part dominates the negative
mean, the integral of FCF's exact TOTAL conditional source violation
is at least 2U c_sigma epsilon n^sigma/D_d. Its first constraint
alone gives that bound; no different row may be used for other tests.
Restricting the control to a finite annulus cannot reduce the defect.

A probability average of thresholds also retains MFO8, even if the
row were allowed to read the threshold. Thus neither choosing a
favorable scalar forecast nor averaging these thresholds pointwise
repairs the example.

## 4. Small-height and joint-smoothing calibrations

For the one fixed L above choose

    h=alpha, epsilon=alpha^2/L, d0=sqrt(alpha),
    n^sigma=d0/epsilon,       a=A0 alpha.

Then uniformly over the population and thresholds,

    F0=O(alpha), 1-H_d=O(sqrt(alpha)),
    1-H_d^2=O(sqrt(alpha)),
    Gamma_q(H_d)<=C_L (epsilon/D_d)^2 n^sigma
                         =O_L(alpha^(3/2)).          (MFO9)

The bracket estimate uses the full stable integral of each squared
cosine increment and a finite-sum Cauchy--Schwarz bound. All marks
are retained. In contrast, MFO8 gives an order-one integrated-over-Y
instantaneous source defect uniformly in the forecast direction.

There is also a uniform static joint smoothing check. Normalize
|b|+|tau|=1 and take tau!=0. For A=X/tau and Y=bX+tau V, conditional
Gaussian variance gives

    Var(A|Y)=1/(b^2+tau^2)>=1.

The total variation of the complex Fourier-in-A measure retaining Y
is therefore exp[-zeta^2/(2(b^2+tau^2))]<=exp(-zeta^2/2). Thus the
same Gaussian population meets a strong joint smoothing bound in
EVERY nonfocus normalized chart. This is still a frozen statement,
not an identification with any actual NDF/FCF history.

## 5. The exact limitation

The example has one own-color population, positive small height, and
no native unit-sharp pair. It prescribes the original source only at
one time. Under the displayed scaling the material jet can have size
O_L(sqrt(alpha)) while the positive floor is O(alpha); a uniform
nonnegative source history cannot be inferred from this snapshot.

Consequently MFO8 does NOT refute FCF18. It rules out a new proposed
pointwise shortcut: selecting an optimal affine forecast direction
from static source, bracket and conditional-smoothing information.
The missing argument must still pay creation or persistence of the
conditional curvature oscillations over time on the SAME actual law,
or invoke further native sharp geometry.
