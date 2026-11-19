# Unequal original rows and an exact two-fiber sharp birth

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **TFB32**, version 1.
Status: proved static geometric calibration. No negative endpoint current,
classical original solution, or native time history is claimed.

SBB32 (`alternative_sharp_birth_curvature_and_shear_budget.md`, frozen
`f5401f8c96399cd869676458e39f58be575f96b9`) identifies the original-action
constraint L_low=L_high at an interior pure-spatial sharp birth. If the
two original rows are the SAME positive constant, that equality and
the all-mark inequality a_low>=a_high force equality after every common
velocity shift. The full cross-velocity sharp modulus then forces the
common fiber increment to be constant. This observation, communicated
by `/root/receiving`, invalidates a constant-original-row static
calibration which omits the original time constraint.

The conclusion is different for unequal original rows. The following
example retains the full sharp metric modulus and exactly equal
original actions with any strictly positive allowed row contrast.

## 1. An actual sharp metric extension

Let d>=1, 0<sigma<2, p=1+sigma, and
0<alpha<=alpha_0<min(1,sigma). Use the actual STF metric

    d0((x,v),(y,w))=(|v-w|^8+|x-y|^(8/p))^(1/8).

This is a metric: |x-y|^(1/p) is a metric and the product construction
uses the l8 norm. Its power d0^alpha is also a metric. Fix a spatial
unit vector e and put

    b_alpha(v)=(1+|v|^8)^(alpha/8)-1.

For 0<c<1 define the low fiber l_c(v)=-c b_alpha(v) and the full
metric McShane upper extension

    W_c(x,v)=inf_u { -c b_alpha(u)
                    +d0((x,v),(0,u))^alpha }.            (TFB1)

The low fiber has d0^alpha Lipschitz constant at most c, since
1+b_alpha(v) is the d0^alpha distance from (0,v) to (e,0).
Also b_alpha(v)<=|v|^alpha: apply (1+s)^q<=1+s^q with
s=|v|^8 and q=alpha/8<=1. The prescribed high-anchor value 1 is
compatible with the entire low fiber, since
1+c b_alpha(u)<=1+b_alpha(u)=d0((e,0),(0,u))^alpha; the reverse
signed comparison is immediate. Thus one may equivalently construct
the McShane extension from the data on the whole low fiber TOGETHER
with the high anchor, taking the additional candidate
1+d0((x,v),(e,0))^alpha in (TFB1). It does not change the infimum:
the low-fiber extension has value 1 at (e,0), as verified below, so
its own metric Lipschitz inequality bounds it by that candidate.
Consequently (TFB1) recovers the low fiber at x=0 and has the global
coefficient-one same-time sharp modulus. The infimum is finite and
attained: at large |u| its leading growth is (1-c)|u|^alpha.

At the other spatial plane,

    W_c(e,v)=1+phi_c(v),
    phi_c(v)=inf_u {b_alpha(v-u)-c b_alpha(u)}.             (TFB2)

Both b_alpha and phi_c are even. At the two anchor velocities,

    W_c(0,0)=0,        W_c(e,0)=1,        d0((0,0),(e,0))=1.

The second equality follows from
b_alpha(-u)-c b_alpha(u)=(1-c)b_alpha(u)>=0. Thus these are exact
unit pure-spatial sharp anchors. In particular ALL cross-fiber and
cross-velocity comparisons hold; this is not a collection of separately
permitted receiver values.

## 2. Full stable action comparison

Write nu(dw)=|w|^(-d-sigma)dw and

    B_alpha=int b_alpha(w) nu(dw),
    H_alpha,c=-int phi_c(w) nu(dw).

B_alpha is finite and strictly positive. Near zero b_alpha<=C alpha
|w|^8, and its outer stable integral is finite since alpha<sigma.
The following elementary doubling inequality is useful:

    b_alpha(u)<=256[b_alpha(v)+b_alpha(u-v)].              (TFB3)

Indeed b_alpha is increasing in radius, |u|<=2 max(|v|,|u-v|), and
b_alpha(2r)<=256 b_alpha(r) by concavity of s -> (1+s)^(alpha/8)-1.
For c<=1/512, (TFB3) and the competitor u=v give

    -256 c b_alpha(v) <= phi_c(v) <= -c b_alpha(v).        (TFB4)

These bounds already justify both full stable integrals, including
all small marks and the original tails.

For each fixed v, let u_c be a minimizer in (TFB2). Its value is at
most -c b_alpha(v). Using (TFB3) again gives

    (1-256c)b_alpha(v-u_c)<=255c b_alpha(v).

Hence u_c -> v as c ->0. Since phi_c/c>=-b_alpha(u_c), while
phi_c/c<=-b_alpha(v), it follows that

    phi_c(v)/c -> -b_alpha(v),
    H_alpha,c/(c B_alpha) -> 1.                           (TFB5)

The integral limit uses the full integrable domination in (TFB4).
For v!=0 the upper inequality in (TFB4) is strict. Move u a small
distance from v in the direction grad b_alpha(v): the new positive
term is O(|u-v|^8), whereas the first variation of -c b_alpha(u)
is strictly negative and of first order. Thus

    r_alpha,c:=H_alpha,c/(c B_alpha)>1.                   (TFB6)

One can choose c uniformly over alpha in (0,alpha_0] for any fixed
upper target r_alpha,c<1+delta. To verify this, normalize b_alpha by
alpha. On compact sets this family is continuous down to alpha=0,
where its value is log(1+|v|^8)/8. The normalized family has a common
integrable stable envelope, obtained from any exponent strictly
between alpha_0 and sigma. The last minimizer bound forces u_c->v
uniformly in alpha on compact v sets: b_alpha(r)/alpha is bounded
below by log(1+r^8)/8. Compact equicontinuity and (TFB4) now give
uniform dominated convergence. Finally B_alpha/alpha has a positive
uniform lower bound, so the ratio convergence is uniform as well.

## 3. Equal original actions inside every strict ellipticity interval

At the two anchors the symmetric second differences are exactly

    a_low(w)=-2c b_alpha(w),
    a_high(w)=2 phi_c(w).

Choose the constant original rows on those two fibers to be

    k_high=lambda,       k_low=lambda r_alpha,c.           (TFB7)

For any Lambda>lambda, (TFB5) permits a sufficiently small c>0
such that both rows lie in [lambda,Lambda]. The choice of c can be
uniform in alpha as above. Their original actions agree exactly:

    L_(k_low)W_c(0,0)=-lambda r_alpha,c c B_alpha
                     =-lambda H_alpha,c
                     =L_(k_high)W_c(e,0).                (TFB8)

The two full absolute curvatures are nonzero, but O(alpha) for fixed
c. The common-shift gap deficit is also nonzero:

    a_low-a_high=2[-c b_alpha-phi_c]>=0.

The row contrast compensates it exactly in (TFB8). There is no
violation of SBB32; its O(alpha) bound is attained at this order.
If instead k_low is chosen a little larger than the value in (TFB7),
the strict future-boundary inequality L_low-L_high<0 holds.
These are two frozen original row values. They can, for example, be
extended as a scalar row k(x) between the planes, independent of v and
w; that extension is even in the increment and even exchange-symmetric
in the two velocity variables. It still does not make W_c a solution
of the original PDE.

## 4. What this does and does not settle

This verifies that the full sharp two-fiber modulus plus exact original
birth-action equality does not itself force constant velocity fibers
once any original row contrast is allowed. Therefore the constant-row
rigidity cannot be used as an argument for the entire arbitrary-row
class. It also supplies a coherent structured input family for a
constrained numerical current test, rather than independent receiver
choices which might violate cross-fiber geometry.

The McShane extension need not be differentiable in x at the two
planes. It is not asserted to satisfy the original PDE or the spatial
first-derivative conditions at a classical sharp maximum. No time
derivative, ancient continuation, original martingale law, or negative
ECF/ODP current has been constructed. In particular this example is
not a counterexample to the target or to a source-sensitive integrated
history inequality. SBB32's actual classical time assumption and the
ODP32 history resources remain material additional requirements.
