# A central common atom screens the entire binary complementary current

Date: 24 November 2026 UTC. Author: /root/challenge.
Identifier: **BTS38**, version 1.
Status: written static complementary-slot lemma; independent audit pending.
The argument concerns the exact scalar quadratic envelope. It does not
construct an actual temporal native history.

## 1. Four atoms, two binary colors, and the estimate

Fix the physical map Lh=(h,0), Gamma=pI, b=2, and

    z_r=(0,b), z_c=(0,0), z_- =(-1,0), z_+=(1,0),
    w=1/k,
    u_c=(1-w)/2, u_-=u_+=(1-w)/4,
    mu=w delta_(z_r)+sum_(i=c,-,+)u_i delta_(z_i),
    k=p^(-a), 0<a<1, c=(k+1)/k, m=2/p.             (1)

The rare original color has native value one at z_r and zero
at all common atoms. The complementary ORIGINAL color considered
in this note has native value zero at z_r and one at all common
atoms. It uses the SAME power p, not the larger gray power pk.

Initially use features constant on each entire physical source
sheet. A true compact native realization is supplied in Section 8.
Let the exact complementary source optimum be

    s_r=0, s_i=t_i>0, i=c,-,+.

The objective is the actual scalar QSE37 objective at prior (1).
No common source value is artificially forced to be equal to another.
The common symmetry only implies t_+=t_-, and even that equality
is not needed in the main estimates.

For every bounded even row q, the complete complementary current
satisfies

    |P_complement|
       <=C[k^(-2)+I_sigma(p)/k]+C exp(-c_0/p)         (2)

for 0<sigma<2, where I_sigma(p)=1 for sigma<1,
log(e/p) for sigma=1, and p^(1-sigma) for sigma>1.
All receiving marks are included.

After compactifying the actual features with true physical collar
radius R, the right side of (2) gains C k R^(-sigma), and the actual
native energy satisfies

    k E_native<=C k R^(-sigma).                     (3)

The constants in (2) are uniform in small p, with fixed a and sigma.
The primary rare-color calculation is separate.

## 2. An exact global common-sheet bracket

Write phi_j(x) for the one-dimensional N(x_j,p) density, with
x_c=0 and x_+/-=+/-1, and write phi_b(y), phi_0(y) for the
transverse Gaussian densities. Define

    P_c(x)=sum_i u_i phi_i(x),
    A_c(x)=sum_i u_i t_i^m phi_i(x),
    P(x,y)=P_c(x)phi_0(y)+w phi_0(x)phi_b(y),
    A(x,y)=A_c(x)phi_0(y), R(x,y)=A/P,
    B(z)=K_(pI)[R^(p-1)](z), J(z)=K_(pI)[R^p](z).  (4)

Let t_min and t_max denote the extrema among the three common
optimized sources. Since

    t_min^m P_c(x)phi_0(y)<=A(x,y)
                           <=t_max^m P_c(x)phi_0(y),

and R<=t_max^m, the maximum source equation gives t_max<=1/c.
For a receiver z=(x,0), the central common atom yields the
uniform estimate

    E_z [w K_r/P_common]^(1-p)
       <=(w/u_c)^(1-p)
                    exp[-(1-p)b^2/2]=:e_p.          (5)

The physical Gaussian factors cancel because z_r and z_c have
the same physical coordinate. The displayed transverse moment
is exact and independent of x. Since k=p^(-a),

    e_p<=C/k.                                       (6)

Subadditivity of the power 1-p and the lower bound for A give

    B(x,0)<=t_min^(2-m)(1+e_p)                      (7)

for every x. At a minimum common source its exact equation
1=t_min+(B/k)t_min^(m-1) therefore implies

    T_-:=1/[1+(1+e_p)/k]<=t_min<=t_max<=T_+:=1/c,
    T_+-T_-<=C/k^2.                                 (8)

The same bracket holds for every canonical complementary receiver
on the entire common physical sheet, whose native value is one.
For the lower comparison, use (7) with t_min>=T_- and the negative
exponent 2-m; for the upper comparison, use B>=T_+^(2-m).
Thus

    T_-<=s(x,0)<=T_+   for every x.                  (9)

In particular all common source-amplitude ratios have

    |log(t_i/t_j)^m|<=C/(p k^2).                    (10)

The last quantity may grow, but its coefficient relative to 1/p
tends to zero. That distinction is used below.

## 3. Tensor factorization of the negative-power backprojection

Set r=1-p and define the physical functions

    T(x)=A_c(x)/P_c(x),
    f(x)=w phi_0(x)/P_c(x)<=w/u_c,
    Z(y)=phi_b(y)/phi_0(y)=exp[by/p-b^2/(2p)].

Then the exact output is

    R(x,y)=T(x)/(1+f(x)Z(y)).                        (11)

For every u>=0 and 0<r<1,

    0<=1+u^r-(1+u)^r<=min(1,u^r)<=u^(r/2).         (12)

At a common transverse receiver Y~N(0,p),

    E Z^r=exp[-r(1-r)b^2/(2p)]
                         =exp[-r b^2/2]=:D_b,
    E Z^(r/2)=exp[-r(2-r)b^2/(8p)].                 (13)

Since r lies in [1/2,1] for small p, the last expression is bounded
by exp(-c/p). Combining (11)--(13) proves, along the common sheet,

    B(x,0)
      =K_p[T^(-r)](x)
          +D_b K_p[(w phi_0/A_c)^r](x)
          +Err_B(x).                                (14)

When normalized by any t_i^(2-m), the error and its first two
receiving-x derivatives are O(exp(-c/p)).
Indeed T^(-r)/t_i^(2-m) is bounded by exp(C/(p k^2)).
The error before physical convolution is uniformly bounded by
this factor times exp(-c/p), because f<=w/u_c<=1 for small p.
Differentiation on the outer one-dimensional Gaussian adds only
p^(-j/2) moments for j<=2. All such losses are absorbed by a
smaller fixed negative exponential.

Equation (14) retains the rare contribution. It does not discard
the negative-power tail merely because the rare posterior is small
at typical common observations.

## 4. Source-local constancy of both terms in B

Fix a small physical neighborhood |h|<=h_0 with h_0=1/16.

For the first term in (14), at common source i write

    T(x)/t_i^m
      =[1+sum_(l!=i)beta_l(x)gamma_l]
                        /[1+sum_(l!=i)beta_l(x)],
    beta_l=u_l phi_l/(u_i phi_i),
    gamma_l=(t_l/t_i)^m.

The range of gamma_l is bounded by exp(C/(p k^2)).
For the powers -r or p, deviation of this ratio from one is bounded
by that factor times C sum_l min(beta_l,1).
Gaussian half-moments at receiving centers x_i+h have a fixed
negative exponential for every l!=i. The fixed source separations
and |h|<=h_0 give the strict margin. Taking receiving derivatives
on the outer Gaussian adds only polynomial factors. Therefore

    K_p[T^(-r)](x_i+h)
         =t_i^(2-m)[1+O_(C^2)(exp(-c/p))].           (15)

Here O_(C^2) bounds the function and its first two h derivatives.

Near the CENTRAL common source,

    (w phi_0/A_c)^r
       =(w/u_c)^r t_c^(2-m)
          [1+sum_(l!=c)
              u_l t_l^m phi_l/(u_c t_c^m phi_0)]^(-r).

The same own-source Gaussian half-moment bound proves

    K_p[(w phi_0/A_c)^r](h)
      =(w/u_c)^r t_c^(2-m)
                          [1+O_(C^2)(exp(-c/p))].    (16)

Near either OUTER common source i, use the exact geometric-mean
lower bound

    A_c>=sqrt(u_c t_c^m phi_0 * u_i t_i^m phi_i).

It gives, after normalization by t_i^(2-m), a constant times
w^r exp(C/(p k^2)) times (phi_0/phi_i)^(r/2).
Under N(x_i+h,p) the expectation of the last factor is

    exp[-q(1-q)/(2p) -q x_i h/p], q=r/2 in[1/4,1/2].

For |h|<=1/16 this has a uniform strict negative exponent.
Its first two receiving derivatives have only polynomial losses.
Consequently

    K_p[(w phi_0/A_c)^r](x_i+h)
                    =t_i^(2-m) O_(C^2)(exp(-c/p)),
                    i=+,-.                          (17)

Equations (14)--(17) show that normalized B is exponentially
C^2-close to a constant near EVERY common sender. The constants
are different at the central and outer sources:

    B_c^*=t_c^(2-m)[1+D_b(w/u_c)^r],
    B_i^*=t_i^(2-m), i=+,-.                         (18)

No equality between these constants is asserted.

## 5. The positive-power test and the canonical receiver

The exact factorization (11) also controls J. Since

    0<=1-(1+u)^(-p)<=min(u,1)<=sqrt(u),

integration in the common transverse Gaussian gives an error
O(exp(-b^2/(8p))) uniformly in the physical variable. Hence

    J(x,0)=K_p[T^p](x)+Err_J(x),                    (19)

with uniform exponentially small first two receiving derivatives
for Err_J. The source-local half-moment argument from Section 4
then gives

    J(x_i+h,0)=t_i^2+O_(C^2)(exp(-c/p)).             (20)

The actual canonical receiver solves

    s+(B(x,0)/k)s^(m-1)=1.

Near each common source, (18) and its relative C^2 error imply
that s is exponentially C^2-close to the root for constant B_i^*.
At h=0 the exact canonical value is the original optimizer t_i.
Thus it is also exponentially C^2-close to that t_i.

This step uses relative B errors. In the implicit equation their
coefficient is (B/k)s^(m-1)=1-s<=1, and the derivative of the
left side in s is at least one. Further differentiation introduces
only fixed powers of m,k and 1/T_-, all polynomial in 1/p.
The exponentially large unnormalized value t_i^(2-m) is never
treated as a free bounded coefficient.

The exact matched raw test at native value one is

    Psi=c[(1-p)J+H(s)],
    H(s)=k[1-(2-p)s+(1-p)s^2].                       (21)

Equations (20) and the canonical estimates therefore prove that
Psi is exponentially C^2-close to a constant near each common
sender. Its paired current obeys

    |P_i(h)+P_i(-h)|<=C exp(-c/p)h^2,
                              |h|<=h_0, i=c,-,+.   (22)

## 6. Global common amplitudes and the rare sender

From (19), the range of J on the entire common sheet is at most

    t_max^2-t_min^2+C exp(-c/p)
                          <=C/k^2+C exp(-c/p).      (23)

Equations (8)--(9) give the same O(k^(-2)) range for the canonical
receiver. On this interval

    |H'(s)|=k[p+2(1-p)(1-s)]<=C,

because 1-s=O(1/k) and pk tends to zero for a<1.
Thus the entire common-sheet oscillation of Psi is bounded by
C/k^2+C exp(-c/p). Pair (22) through zero and use this bounded
oscillation outside the fixed h_0 neighborhood. The complete
common-source stable current is

    |P_common|<=C/k^2+C exp(-c/p).                   (24)

At the rare sender, the complementary native value and optimized
source are zero. Its price is zero and the complete raw test is
only c(1-p)J. All Gaussian centers have physical coordinates in
[-1,1], so

    |partial_x log R|<=2/p,
    |partial_xx log R|<=C/p^2, 0<=R^p<=1.

Differentiating R^p yields bounds C and C/p for its first and
second physical derivatives. Positive convolution preserves them.
The rare paired current is consequently bounded by

    C min(h^2/p,|h|,1).

Its prior weight is 1/k, so its full stable integral is
O(I_sigma(p)/k). Combined with (24), this proves (2).
This rare bound is sufficient; no unproved rare source-local
asymptotic is needed.

## 7. No fixed positive-height receiving annulus remains

In the two-source binary complement, its absent color at the rare
source can create a large negative-power response somewhere on
the common physical line. Here the central common atom has the
same physical projection as the rare atom. The exact estimate (5)
bounds that negative-power contribution uniformly along the
whole common line.

The actual common source and receiver values differ by only
O(k^(-2)), and the complete common matched test has that same
small global oscillation. This mechanism retains the canonical
receivers and the full negative-power convolution. An argument
that only inspects the ordinary posterior would not establish it.

## 8. True native collars and exact scope

The ideal sheetwise binary features need not be compact. For any
fixed p, replace them by smooth disjoint compact original features
whose values agree with the ideal ones on physical collars of
radius R about all four senders. Keep color1 identically zero
on the rare physical sheet.

The source values, Gaussian output, and source optimum do not
change. The receiving completion changes only outside the true
collars. For bounded native fields, J<=1, 0<=s<=b<=1, and the
source equation bounds the entire raw test and material price by
Ck. The full omitted-by-comparison tail is therefore at most
C k R^(-sigma), and is retained in (3). The native energy has the
same bound. Taking R sufficiently large AFTER fixing p makes
both errors arbitrarily small.

This is an exact finite-prior static statement. Source atoms may
also be approximated by sufficiently narrow smooth densities after
p is fixed if a density-only static formulation is required; that
additional approximation must retain the same source/current
continuity and is not an assertion about actual kinetic evolution.

The current estimate does not construct the temporal native
optimizer law, and it does not settle the Hölder target. Its role
is to test a proposed enhanced static reserve with a genuinely
binary complement and zero source gray mass.

