# Near the point-prior maximum, the original collision is uniformly coercive

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: proved auxiliary theorem; independent audit requested. This is
a fixed-prior, fixed-auxiliary-scale statement. It does not assume a
thin support or a spatial density, and it does not control the broad
complement or the separate physical transport term.

Inputs are the exact point-prior collision calculation
`duality_sharp_power_point_prior_collision_test.md`, blob
`67cec2e7f8a88c7f4d733191304df49202d98bbf`, and the general-prior
deficit identity
`duality_general_prior_collision_deficit_bound.md`, blob
`2c8f427adcf43ef47388a95075e010593157fd31`.

## 1. Statement

Retain all notation of the deficit note. In particular

    q=1+a in (1,2], epsilon=h^(p/2)/sqrt(2),
    J=Psi_m*, k_epsilon=J G_(epsilon^2), m epsilon^2<=1,
    F(mu)=W integral (S mu)^q(JS mu)^(1-q),
    W=M(epsilon)^a, C0=W r0^a,
    F_delta=F(delta_z), D=M F_delta-F(mu)>=0,
    U=D_mu F, d_mu(z)=F_delta-U(z)>=0,
    integral d_mu(z)mu(dz)=D.                             (N1)

For every fixed a in (0,1], there exists a positive
`eta_a=eta(d,b,sigma,a,lambda,Lambda)`, independent of h, m and mu
subject to the displayed scale restriction, such that

    D<=eta_a C0 M
      implies
    integral mu(dz)L_k U(z)
       <=-c_(d,b,sigma)lambda a^(sigma/2)
                                      C0 M epsilon^(-sigma). (N2)

Here every source may have its own arbitrary measurable increment-even
row between lambda and Lambda. All original receiving marks are used.
The threshold eta_a can be very small as a decreases to zero; no
polynomial lower bound for it is asserted.

## 2. Uniform relative derivative bounds for the smoothed Bessel kernel

There is C=C(d,b) such that, whenever `m epsilon^2<=1`,

    |grad k_epsilon(y)|<=C epsilon^(-1)k_epsilon(y),
    |D^2 k_epsilon(y)|<=C epsilon^(-2)k_epsilon(y),
    k_epsilon(y-w)<=exp(C|w|/epsilon)k_epsilon(y).          (N3)

Here the matrix norm in the Hessian bound can be the operator norm.
To prove this, put `delta=m epsilon^2 in (0,1]`, `R=|y|/epsilon`,
and scale the Gamma variance by `tau=epsilon^2 u`. Up to a positive
constant independent of R, the radial kernel is

    H_delta(R)=int_0^infinity u^(b-1)(1+u)^(-d/2)
                     exp[-delta u-R^2/(2(1+u))]du.

Let E_delta,R denote expectation under this normalized mixing density.
Differentiation of each Gaussian gives

    epsilon |grad k|/k<=R E[(1+u)^(-1)],
    epsilon^2 |D^2 k|/k
       <=E[(1+u)^(-1)]+R^2 E[(1+u)^(-2)].                 (N4)

For R<=16 the right sides are bounded. For R>=16, the contribution
of `u>=R/8` to the second term is at most 64. The probability of the
complement is largest when delta=1: decreasing delta tilts the
mixing law by an increasing function of u. At delta=1, its numerator
is at most

    C_b R^b exp[-(8/3)R],

because `1+u<=3R/16` on that complement. The denominator restricted
to `[R/2,R]` is at least

    c_(d,b) R^(b-d/2) exp[-(3/2)R].

For this last bound, the convex function
`u+R^2/(2(1+u))` has maximum at an endpoint of that interval, and
both endpoint values are at most `3R/2`. Consequently

    P_delta,R(u<R/8)<=C_(d,b)R^(d/2)exp[-7R/6].

Multiplication by R^2 still gives a uniform bound. The first term
of (N4) then follows by Cauchy--Schwarz. Integrating the logarithmic
gradient along a segment gives the last inequality in (N3).
Every differentiation is justified first at positive delta and
epsilon; the estimates are uniform as these parameters become small.

## 3. The source deficit controls the nearby first variation

Fix an original source z0. Let

    f0=S delta_z0, g0=Jf0, r_*=f0/g0,
    U_*=D_mu F evaluated at mu=delta_z0,
    E=d_mu(z0)/C0.

For every finite R and `E<=1`, there is
`A_(a,R)<infinity`, depending only on d,b,a,R, such that

    sup_(|w|<=R epsilon) epsilon^j
      |D_v^j(U-U_*)(z0+(0,w))|
         <=A_(a,R) C0 E^(a/q),       j=0,1,2.             (N5)

Only derivatives in the original source velocity occur here. No
derivative of an x-conditional prior or of the original coefficient
is taken.

### 3.1 The elementary power comparison

For all positive s,t and q=1+a in (1,2],

    a|s^(q/2)-t^(q/2)|^2<=B_q(s,t)
                              <=|s^(q/2)-t^(q/2)|^2.    (N6)

For the upper bound, divide by t^q and use concavity of
`u^(q/2)`. For the lower bound, the difference after dividing by
t^q is

    (2-q)u^q-q u+2(q-1)u^(q/2).

Divide it by `u^(q/2)` and apply concavity with exponent
`(2-q)/q` to `u^(q/2)`. The endpoints q=2 and positive limits
at zero follow directly. This proves both comparisons without a
constant that hides a negative power of the auxiliary scale.

### 3.2 The alpha term and a Gaussian likelihood bound

Normalize `R_mu=r/r0`, `T=r_*/r0`; both lie in (0,1]. The exact
Bregman identity at z0 gives, by (N6),

    E>=a int f0 |T^(q/2)-R_mu^(q/2)|^2/T
      >=a int f0 |T^(q/2)-R_mu^(q/2)|^2.                 (N7)

Since `2a/q<=1`,

    |R_mu^a-T^a|
       <=|R_mu^(q/2)-T^(q/2)|^(2a/q).

For `z_w=z0+(0,w)`, apply Holder with exponents q and q/a to
the Gaussian likelihood `D_v^j f_(z_w)/f0`. Direct Gaussian
integration yields, for j=0,1,2 and |w|<=R epsilon,

    ||D_v^j f_(z_w)/f0||_(L^q(f0))
       <=C_(d,j)(1+R)^j epsilon^(-j)exp(a R^2/2).        (N8)

The spatial Gaussian factors cancel: in the diagonal coordinate
`y=v+x/(2h)`, only a covariance-epsilon^2 Gaussian center is shifted.
The polynomial Hermite factors for j=1,2 have uniformly bounded
Gaussian moments for `1<q<=2`. Equations (N7)--(N8) give

    W |D_v^j S(r^a-r_*^a)(z_w)|
       <=C_(d,j)(1+R)^j exp(a R^2/2)
                           C0 epsilon^(-j)(E/a)^(a/q). (N9)

### 3.3 The beta term and the Bessel likelihood bound

The exact Bregman identity also gives

    W int g0 r^q<=[d_mu(z0)+q C0]/a,
    W int g0 r_*^q=F_delta<=C0.

Combine these with (N6) and Cauchy--Schwarz to obtain

    W int g0 |r^q-r_*^q|
       <=C C0 sqrt[E(1+E)]/a.                          (N10)

For each j=0,1,2, (N3) implies

    |D_v^j g_(z_w)|<=C_(d,b)epsilon^(-j)
                                      exp(CR)g0.

Thus, after multiplying the beta contribution by its coefficient a,

    aW |D_v^j SJ(r^q-r_*^q)(z_w)|
       <=C_(d,b)exp(CR)C0 epsilon^(-j)sqrt[E(1+E)].      (N11)

Because `a/q<=1/2` and E<=1, (N9)--(N11) prove (N5), with for example

    A_(a,R)=C_(d,b)[(1+R)^2 exp(aR^2/2)a^(-a/q)
                                                     +exp(CR)].

Enlarging the structural constant absorbs q<=2 and the numerical
square-root factors. The comparison is therefore uniform in h,m,mu
and z0, even though its modulus becomes weak as a tends to zero.

## 4. Transfer of the negative point-prior annulus

The audited point-prior calculation supplies `R_a>=1`,
`R_a<=C_(d,b)a^(-1/2)`, for which

    U_*(z0+(0,w))-F_delta<=-F_delta/2
                                    when |w|>=R_a epsilon,
    U_*(z0+(0,w))-F_delta<=0             for every w.   (N12)

Take `R=2R_a`. Inside |w|<=epsilon, use the j=2 estimate in
(N5) and the centered Taylor formula. On the remaining marks inside
R epsilon, use j=0. The total error in comparing the paired
generators on this ball is at most

    C_(d,sigma)Lambda A_(a,R)C0 E^(a/q)epsilon^(-sigma).

For all marks outside that ball, the global supporting-hyperplane
bound `U<=F_delta` gives

    delta_w^2 U(z0)<=2d_mu(z0)=2C0 E.

This bounds the entire unobserved receiving tail by
`C_(d,sigma)Lambda C0 E R^(-sigma)epsilon^(-sigma)`.
No comparison with the point-prior profile is required there.

On the annulus `R_a epsilon<=|w|<=2R_a epsilon`, (N12) gives
`delta_w^2 U_*<=-F_delta`. Define

    J_a=|S^(d-1)|(1-2^(-sigma))R_a^(-sigma)/(2sigma),
    c_F=2^(-d/2).

Since `F_delta>=c_F C0`, the total original generator obeys

    L_k U(z0)<=C0 epsilon^(-sigma)
           [-lambda c_F J_a+Lambda B_(a,R)E^(a/q)],     (N13)

where B_(a,R) is any fixed structural constant large enough to
cover both displayed errors. It is independent of h,m,mu and z0.
All complementary point-prior marks inside the comparison ball are
nonpositive, and every exterior original mark was retained.

Set explicitly

    e_a=min{1,[lambda c_F J_a/(2Lambda B_(a,R))]^(q/a)},
    N_a=lambda c_F J_a/2.

Then

    d_mu(z0)<=e_a C0
       implies L_k U(z0)<=-N_a C0 epsilon^(-sigma),
    N_a>=c_(d,b,sigma)lambda a^(sigma/2).                (N14)

## 5. Averaging the actual source rows

By (N1), the bad source set `d_mu>e_a C0` has mu mass at most
`D/(e_a C0)`. On it the general-prior bound (G9), followed by (G4),
is

    L_k U<=C_nu Lambda epsilon^(-sigma)
                           [(1+d/2)a C0+d_mu],
    C_nu=int[1-exp(-|u|^2/2)]|u|^(-d-sigma)du.

Integrating this and (N14) gives the explicit global estimate

    Collision<=epsilon^(-sigma){-N_a C0 M
       +[N_a/e_a+C_nu Lambda(1+(1+d/2)a/e_a)]D}.          (N15)

One valid threshold in (N2) is therefore

    eta_a=N_a/{2[N_a/e_a
                       +C_nu Lambda(1+(1+d/2)a/e_a)]}.  (N16)

It is positive and at most e_a/2. Under its premise,
`Collision<=-(N_a/2)C0 M epsilon^(-sigma)`, proving (N2).

## 6. Reaction, applicability, and the unresolved complement

At p=2/sigma the negative scale is
`-c lambda a^(sigma/2)C0 M/h`. The actual sharp-weight reaction
is at most `pd a C0 M/(2h)`. After choosing a sufficiently small
depending on the ellipticity tuple and order, the negative bound
dominates this positive reaction by any prescribed fixed factor.
This comparison keeps the exact reaction in the ledger; it does not
discard it or assert a sign for separate transport terms.

The theorem applies directly to any actual prior whose instantaneous
convexity deficit meets (N16). Its good set is defined by the actual
first-variation test, so no moving support decomposition, fictitious
conditional density, or replacement Markov row is introduced.

The complementary case `D>eta_a C0 M` remains a real obligation.
The polynomial-tail obstruction shows that its original collision
need not be negative, even for every sufficiently small a at one
fixed contrast. An intermediate focusing Gaussian prior can also
have a small sharp functional but a large physical spatial-current
contribution. Consequently (N2) is a new coercive regime, not a
complete broad-versus-thin closure of the kinetic theorem.
