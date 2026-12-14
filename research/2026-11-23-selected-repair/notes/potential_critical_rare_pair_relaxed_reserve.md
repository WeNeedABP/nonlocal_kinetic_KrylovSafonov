# A critical rare-pair experiment retains a uniform relaxed fractional reserve

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **RPS37**.
Status: proved asymptotic stress-family estimate, including order-one
copy Fisher. It is not a general-prior coercivity theorem or a native
selected-history realization.

## 1. Purpose, exact sources, and contributions

The root proposed a central common source and two distant colored
sources as a test that has genuinely large Fisher at the critical power
scale. Unlike the small-amplitude high-frequency diagnostic GRD37,
this family cannot be dismissed solely by an absolute Cp clock.

Use GBF37, exact `5dbd13c471136738fe1439a6da5b4061959399d9`, with
root audit `0679d6fd79ca4ca02fbd9bacde227825ab75d37c`; GRD37,
exact `ab8c9c389379817e742eb178ebe9ea26b749ebf0`; and GMS37,
exact `6f0eb981f1b7ba3c1fdb9c21ef385a3876acd494`. The complete
sources were read. The fixed-mass L=0 three-atom limit was independently
derived by `/root/proof_frontier` and communicated while the present
author derived the exponentially rare L>0 version. The present note
combines those shared formulas, proves a uniform limiting reserve, and
includes the complementary color in the fixed-mass case. It is not an
independent audit of the shared input.

Everything below is one actual finite prior and its Gaussian observation
at one slice. The examples do not claim the native cap construction,
an actual evolved ordinary law, or source feasibility over time.

## 2. Exact one-dimensional experiment

Normalize the observation covariance to 1 and its physical direction to
L=1, so kappa=1. Fix parameters

    d>0, ell>=0, 0<a<1,
    D_p=d/sqrt(p), epsilon_p=a exp(-ell/p), 0<p<=1/4.

Here ell is a rarity exponent, not an Euler loss or observation length.
Set

    mu_p=(1-epsilon_p)delta_0
                     +(epsilon_p/2)(delta_(D_p)+delta_(-D_p)),
    nu_p=(epsilon_p/2)(delta_(D_p)+delta_(-D_p)).           (R1)

The remote color has source feature 1 at the two remote atoms and 0
at the central atom. These values can be assigned by a smooth bounded
field at the finitely many support points. The old experiment depends
only on those values; arbitrary true receiving values remain subject to
their positive surplus from GMS M11--M13.

Write K for the standard Gaussian density and

    P_p=K mu_p, A_p=K nu_p, R_p=A_p/P_p,
    f_p=R_p^(p/2), m=2/p, n_m=m-2,
    I_p=int P_p R_p^p,
    V_p=p(1-p)int P_p R_p^p |(log R_p)'|^2.              (R2)

Both colored mass and base mass are positive, and R_p is positive
everywhere. No intrinsic floor is required for these exact experiments.
With

    r_p(y)=[epsilon_p/(1-epsilon_p)] exp(-D_p^2/2)cosh(D_p y),

the likelihood is exactly R_p=r_p/(1+r_p). In particular

    (log R_p)'=(1-R_p)D_p tanh(D_p y).                    (R3)

Let

    B_p(z)=int K(y-z)R_p(y)^(p-1)dy,
    I_(p,w)=int P_p(y)R_p(y+w)^pdy.

The source symmetry gives the exact normalization

    (epsilon_p/2) B_p(D_p)=(epsilon_p/2) B_p(-D_p)=I_p/2. (R4)

GBF's fully source-and-mark relaxed constant-floor value is therefore

    Bcal_p(w)=I_p+(1-p)I_(p,w)
       -(2-p)(I_p/2) sum_(sign=+,-)
                [B_p(D_p)/B_p(sign D_p+w)]^(p/(2-p)).    (R5)

It is nonnegative for every w. The true receiving current is at least
this value, plus its exact nonnegative receiver surplus. For each fixed
p, the functions in R5 are smooth, the small-w value is O(w^2), and
0<=Bcal_p(w)<=I_p+(1-p)I_(p,w)<=2. Thus its full stable integral is
finite for every 0<sigma<2. No tail or small-mark cutoff is imposed.

## 3. The large-Fisher rare limit and its exact Gaussian rate

First take ell>0 and put

    A=ell+d^2/2,
    h(t)=(A-d|t|)_+,
    F(t)=exp[-h(t)].                                     (R6)

The elementary inequalities
`|log cosh x-|x||<=log 2` and
`|log(1+exp x)-max(x,0)|<=log 2` show uniformly in t that

    p log R_p(t/sqrt(p))=-h(t)+O_(a,ell,d)(p).            (R7)

Consequently, under the central Gaussian component of the base,
R_p(y)^p tends to exp(-A). The remote base mass tends to zero.
Equation R3 and p D_p^2=d^2 give, by bounded convergence under each
Gaussian component,

    I_p -> exp(-A),
    V_p -> d^2 exp(-A)>0.                                (R8)

For the Fisher limit, the central component has R_p->0 and
tanh(D_p y)^2->1 for almost every fixed y; its integrand is bounded
by d^2. The remote component is bounded by d^2 epsilon_p and vanishes.
Thus the Fisher in R8 is order one as p decreases, despite exponentially
small remote source mass.

At any fixed rescaled physical mark w=t/sqrt(p), the same bounded
convergence gives

    I_(p,t/sqrt(p)) -> F(t).                              (R9)

There is also an exact logarithmic backprojection limit:

    p log B_p(s/sqrt(p)) -> H(s),
    H(s)=sup_x [h(x)-(x-s)^2/2].                          (R10)

Indeed, after y=x/sqrt(p), the exponent in the Gaussian integral is
`[h(x)-(x-s)^2/2+O(p)]/p`. The O(p) is uniform because 0<=h<=A.
The Gaussian prefactor has logarithm o(1/p). The usual elementary
Laplace upper and lower bounds apply: a small interval about a maximizer
gives the lower bound; compactness plus the quadratic tail gives the
upper bound. This argument proves R10 for each s and locally uniformly
on compact s sets.

The supremum can be evaluated without an implicit variational remainder:

    H(s)=A-s^2/2,                         if |s|<=d,
    H(s)=max(ell+d^2-d|s|,0),             if |s|>=d.       (R11)

For s>=0 the maximum is at x=0 while s<=d, at x=s-d while
the latter lies in the positive tent, and then at a zero-height point.
Evenness gives the negative side. In particular H(d)=ell, consistently
with the exact R4 normalization.

Combining R4--R11, and retaining the exponent p/(2-p), gives the
pointwise limit of the complete relaxed value:

    Bcal_p(t/sqrt(p)) -> B_ell,d(t),
    B_ell,d(t)=exp(-A)+F(t)
       -exp(-A){exp[(ell-H(d+t))/2]+exp[(ell-H(d-t))/2]}. (R12)

All mean-changing scalar branches were already included in R5. The
limit R12 is not a mean-preserving or frozen-decision approximation.

## 4. Two quantitative regions with no rarity-dependent constant

Let b=d^2 and x=dt for t>=0. Normalize the limit by I=exp(-A).
For 0<t<=d/2, R11 gives

    B_ell,d(t)/I
      =1+exp(x)-exp(min(x,ell)/2)-exp(-x/2+t^2/4)
      >=exp(x)-exp(x/2).                                 (R13)

The last exponential before the inequality is at most one, and
min(x,ell)<=x. No assumption t<ell/d is necessary.
Useful consequences are

    B_ell,d(t)/I >=dt/2,
    B_ell,d(t)/I >=d^2 t^2/8.                            (R14)

For t>=2d, R11 instead gives exactly

    B_ell,d(t)/I
      =1+exp(min(x,ell+b/2))
           -exp(min(x,ell)/2)-exp(min(x-2b,ell)/2).       (R15)

This obeys the lower bound

    B_ell,d(t)/I >=min(1-exp(-b), exp(b/2)-1).            (R16)

For completeness, split into three ranges. If ell>=x, R15 is
`(exp(x/2)-1)^2+exp(x/2)(1-exp(-b))`. If ell<=x-2b, it is
`(exp(ell/2)-1)^2+exp(ell)(exp(b/2)-1)`. In the intermediate
case put z=x-ell in [0,2b] and r=exp(ell/2)>=1. The expression is

    1+r^2 exp(min(z,b/2))-r[1+exp(-b+z/2)].

It is increasing on 0<=z<=b/2 and decreasing on b/2<=z<=2b.
The two endpoint values are bounded below respectively by
1-exp(-b) and exp(b/2)-1. This proves R16.

These estimates give FIXED rescaled annuli, independent of d and ell:

    E_1=[1/4,1/2], E_2=[1/64,1/32].

If d<=1/8, R16 on E_1 gives B/I>=d^2/2. If d>=1,
R14 on E_1 gives B/I>=d^2/128. If 1/8<=d<=1, R14 on E_2
gives B/I>=d/128>=d^2/128. Therefore, for each d>0 and ell>=0,
at least one of these two fixed annuli satisfies

    B_ell,d(t)>=d^2 exp[-(ell+d^2/2)]/128.                (R17)

The statement includes ell=0 as a continuous formula; the actual
fixed-mass experiment at ell=0 is addressed separately next.

## 5. The fixed-mass corner and its complementary color

When ell=0, the remote source mass stays a and the central mass is
b_0=1-a. Put A_0=d^2/2, F_0(t)=exp[-(A_0-d|t|)_+] and
H_0(t)=(d^2-t^2)_+/2. The same exact calculation gives

    I_p -> I_0=a+b_0 exp(-A_0),
    V_p -> b_0 d^2 exp(-A_0),
    I_(p,t/sqrt(p)) -> b_0 F_0(t)
                        +(a/2)[F_0(d+t)+F_0(d-t)].      (R18)

The backprojection rate is H_0, and the relaxed limit is

    I_0+b_0 F_0(t)+(a/2)[F_0(d+t)+F_0(d-t)]
                 -I_0[exp(-H_0(d+t)/2)+exp(-H_0(d-t)/2)]. (R19)

Its b_0 part is exactly b_0 B_(0,d)(t), the limit in R12 with
ell=0. Its a part is nonnegative. To see the latter, observe

    H_0(s)>=(A_0-d|s|)_+,
    1+F_0(s)-2exp(-H_0(s)/2)
                         >=(1-exp(-H_0(s)/2))^2>=0.     (R20)

The remote slot therefore retains R17 with its own Fisher limit from
R18, with the same constant independent of a.

One may give the central atom the opposite color, so the source values
are genuinely binary rather than a remote slot plus a gray base. Its
posterior ratio is R_c=1-R_p and its colored measure is b_0 delta_0.
Its exact rate is

    h_c(t)=(d|t|-A_0)_+,
    H_c(s)=sup_x[h_c(x)-(x-s)^2/2]=d|s|.                 (R21)

Its limits are

    I_c=b_0+a exp(-A_0), V_c=a d^2 exp(-A_0),
    I_(c,w)->b_0 exp[-h_c(t)]
                     +(a/2){exp[-h_c(d+t)]+exp[-h_c(d-t)]},
    B_c(t)=I_c+I_(c,w)-2I_c exp(-d|t|/2).               (R22)

Because h_c is d-Lipschitz, I_(c,w)>=I_c exp(-d|t|), so

    B_c(t)>=I_c(1-exp(-d|t|/2))^2.                       (R23)

If d<=1 and t in E_1, R23 is at least V_c/256. Here
1-exp(-dt/2)>=dt/4 and I_c d^2>=V_c. If d>=1 and t in E_1,
t<=d/2 and the exact receiving value is

    I_(c,w)=b_0+a exp(-A_0)cosh(dt).

Thus B_c(t)>=a exp(-A_0)(cosh(dt)-1)>=V_c/32 on E_1.
The complementary slot is therefore covered by a fixed annulus as
well. In the ell>0 rare regime its Fisher tends to zero; its relaxed
value is still nonnegative and can be retained without estimating it.

## 6. Full stable and broad-Gaussian reserve conclusions

Let nu_sigma(dw)=c_sigma |w|^(-1-sigma)dw with the chosen positive
stable normalization, beta=sigma/2, and define the exact relaxed full
current J_p=int Bcal_p(w)nu_sigma(dw). The change w=t/sqrt(p) gives

    J_p/p^beta=int Bcal_p(t/sqrt(p))nu_sigma(dt).          (R24)

All integrands are nonnegative. Fatou on the fixed annulus supplied
by R17, rather than an unjustified global dominated convergence,
therefore proves

    liminf_(p->0) J_p/(p^beta V_p)
        >= c_sigma [4^sigma-2^sigma]/(128 sigma)>0       (R25)

for the remote slot, for every fixed d>0, ell>=0, and 0<a<1.
The constant is independent of those three fixed parameters. The
second annulus has larger stable mass, so E_1 gives the displayed
common bound. For the full binary experiment at ell=0, sum the two
nonnegative slots and replace 128 by 256 in R25. At ell>0 the
complementary Fisher tends to zero, so the remote estimate again
controls the nonzero limiting total Fisher.

Likewise, if W_p is Gaussian with variance B_var/p, B_var>0 fixed,
then sqrt(p)W_p has a fixed Gaussian law gamma_(B_var). Fatou yields

    liminf_(p->0) E Bcal_p(W_p)/V_p
       >=min(gamma_(B_var)(E_1),gamma_(B_var)(E_2))/128>0. (R26)

Use 256 for the full binary version. This is a genuinely positive
finite-Gaussian comparison at the broad physical variance 1/p,
for a stress family with Fisher of order one. Every true receiving
field has at least this constant-floor current by the exact surplus;
no pointwise source/mark minimizing field needs to be realized.

The order of quantifiers matters. R25--R26 are limits for each fixed
d, ell, a, with a common limiting lower constant. They do not assert
a uniform finite-p convergence rate when those parameters also vary
with p, or a result for arbitrary numbers of atoms, dimensions, fields,
or actual native histories. The selected rough-row residual and the
original material/source price are not included. The calculation
shows that this specific large-Fisher, exponentially rare stress does
retain the desired fractional-scale resource; it does not prove the
general defective current that would close DGI.
