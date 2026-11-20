# A relative covariance potential with the actual moving source label

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **RCP34**.
Status: exact overlap-relative auxiliary potential, including its
changing source-side covariance label and all auxiliary faces. A
stable dyadic version controls coefficient gradients and Hessians.
The original physical matrix/colour pairing and finite tail are not
claimed to be absorbed by this lemma.

Complete inputs read: WGA34 **d09617ec58fc9fa0ac515429574295336f209f24**,
TCM34 **307fc8cd6a3eb7f8a852e707097c9946581b17b1**, and SDP34 v2
(the full current text, whose first version is
**7f003fe727d098bcdeb3708811eeb7e1602f1fdc**). The kernel derivative
input below is exactly SDP D2--3, at the same autonomous stable
observation. No original rough-row heat-kernel estimate is used.

## R1. The one original carrier and its changing matrix label

At a fixed physical time let mu_0,mu_1 be finite nonnegative measures
on the SAME phase space, and let mu=mu_0+mu_1. They may be the two
actual passive populations. Keep their common original source row
attached to each source point. Let A_h(z) be a matrix label with

    |A_h(z)|<=L,       |partial_h A_h(z)|<=L_1/h.       (R1)

All matrix norms are Frobenius. These assumptions hold for the
normalized mean covariance label of either WGA's hard physical
variance cutoff or SFG's fixed soft cutoff at
R(h)=varrho h^(1/sigma). They do NOT mean that the row is spatially
differentiable or that its covariance label is independent of h.

For the hard cutoff WGA gives exactly

    R partial_R A_R=2(1-sigma/2)[G_z(R^2)-A_R].         (R2)

For the soft cutoff chi_R(theta)=(1+theta/R^2)^(-L_cut),
normalize the positive mean bracket by
Z_R=c int_0^infinity chi_R(theta)theta^(-sigma/2)dtheta.
The bracket identity gives

    A_R(z)=Z_R^(-1)c int chi_R(theta)theta^(-sigma/2)
                                      G_z(theta)dtheta.

Here lambda I<=G_z(theta)<=Lambda I and Z_R is a fixed constant
times R^(2-sigma). Since
|R partial_R chi_R|<=2L_cut chi_R, differentiation under this
integrable positive measure proves R1 with structural L,L_1.
This applies to the actual full-row or previously allocated residual
row; a common physical baseline must not be counted a second time.

Let K_h be a common positive auxiliary convolution and set

    a_i=K_h*mu_i,       m_i=K_h*(A_h mu_i),
    a=a_0+a_1,        B_i=m_i/a_i,
    pi=a_1/a,         M(a_0,a_1)=a_0 a_1/a.             (R3)

The m_i are the frozen SOURCE covariance-label numerators. They are
not the complete displaced small-flux numerators and are not obtained
by silently replacing the original physical mass with its potential.
If either colour has zero total mass, all relative statements below
are trivial; otherwise the positive kernel makes both a_i positive.

## R2. A concave lift which vanishes with the colour overlap

Fix epsilon>0 with epsilon L^2<=c_0, for a sufficiently small fixed
constant c_0 (one may first take c_0<=1/4). Define

    r_i=a_i-epsilon |m_i|^2/a_i
        =a_i c_i,       c_i=1-epsilon|B_i|^2,
    Psi_epsilon(a_0,a_1,m_0,m_1)=M(r_0,r_1).          (R4)

The domain |m_i|<=L a_i is a convex cone. Each r_i is positive and
concave there, because |m_i|^2/a_i is a convex perspective. M is
degree-one, increasing and concave, so Psi is also degree-one and
concave. Its comparison has NO additive mass floor:

    (1-epsilon L^2)M(a_0,a_1)<=Psi<=M(a_0,a_1).       (R5)

Write T_i=partial_(r_i)M(r), so

    T_0=(r_1/(r_0+r_1))^2,
    T_1=(r_0/(r_0+r_1))^2,
    sum_i T_i r_i=Psi,
    sum_i T_i a_i<=Psi/(1-epsilon L^2).             (R6)

All ensuing weights are these actual current T_i(r). In particular
they are not frozen at an incoming source or replaced by a raw mass.

## R3. Exact Gaussian auxiliary equation and its profile source

First take K_h to be a Gaussian with positive covariance derivative,
and put D_h=dot Sigma_h/2 and L_h=D_h:D^2. At fixed physical time,

    partial_h a_i=L_h a_i,
    partial_h m_i=L_h m_i+S_i,
    S_i=K_h*((partial_h A_h)mu_i),
    |S_i|<=L_1 a_i/h.                             (R7)

The exact perspective chain rule gives

    (partial_h-L_h)r_i
       =2epsilon a_i |grad B_i|_(D_h)^2
                                  -2epsilon B_i:S_i.        (R8)

Therefore, with pi_r=r_1/(r_0+r_1),

    (partial_h-L_h)Psi
      =2(r_0+r_1)|grad pi_r|_(D_h)^2
        +2epsilon sum_i T_i a_i|grad B_i|_(D_h)^2
        -2epsilon sum_i T_i B_i:S_i.              (R9)

The actual changing-label contribution is overlap-relative:

    |2epsilon sum_i T_i B_i:S_i|
       <=C epsilon L L_1 M(a_0,a_1)/h.             (R10)

There is no source derivative of the measurable row in R7--10.
Conversely, the source in R10 is genuine and cannot be omitted by
calling A_h a passive tag.

For small structural epsilon L^2, the positive terms in R9 also
control the ORIGINAL physical colour gradient:

    2(r_0+r_1)|grad pi_r|_D^2
       +2epsilon sum_i T_i a_i|grad B_i|_D^2
      >=c a|grad pi|_D^2
                     +c epsilon sum_i T_i a_i|grad B_i|_D^2. (R11)

To check the comparison, put s=(1-pi)c_0+pi c_1. Then

    grad pi_r=(c_0 c_1/s^2)grad pi
       +pi(1-pi)(c_0 grad c_1-c_1 grad c_0)/s^2.

The first coefficient is bounded above and below. Since
grad c_i=-2epsilon B_i:grad B_i, the squared error times a is
at most C epsilon^2 L^2 sum_i T_i a_i|grad B_i|_D^2;
indeed a pi^2(1-pi)^2 is bounded by a fixed multiple of each
T_i a_i. Young's inequality proves R11. The constant c does not
decrease to zero as epsilon decreases.

After spatial integration, if P_epsilon(h)=int Psi and
M(h)=int M(a_0,a_1), equations R9--11 imply

    P_epsilon'(h)>=c F_colour(h)+c epsilon G_A(h)
                                          -C epsilon M(h)/h, (R12)

where the two nonnegative quantities are the literal integrals in
R11. Gaussian derivative integrability and bounded first variations
justify the cutoff limit for finite mu without moments or a density.

## R4. Exact age faces, including a diverging fine weight

Let 0<ell<H and w(h)=(H/h)^delta, delta>0. Integrating R12 gives

    c int_ell^H w F_colour
       +c epsilon int_ell^H w G_A
      <=P_epsilon(H)-w(ell)P_epsilon(ell)
        +delta int_ell^H w P_epsilon(h)dh/h
        +C epsilon int_ell^H w M(h)dh/h.            (R13)

Both faces have been kept, with the displayed signs. In particular,
if epsilon<=c delta, the changing-label source has the same relative
age form as the delta bulk, while the coefficient-gradient reserve
still has its genuine amplitude epsilon. This is not permission to
use an unscaled G_A reserve. R13 holds at each actual physical time,
so integration against a nonnegative physical-time weight is allowed
without changing its carrier.

## R5. Stable observation: exact concavity action and dyadic derivatives

Now use SDP's autonomous kinetic stable observer

    Khat_h(xi,eta)=exp[-c int_0^h|eta-u xi|^sigma du].           (R14)

Its auxiliary generator L_h is the common stable generator in the
direction D_h^jump=(-h I,I). With the same actual S_i as in R7,
the chain rule at finite jump bands, followed by the nonnegative
Bregman limit, gives

    P_epsilon'(h)=D_Psi(h)-2epsilon int sum_i T_i B_i:S_i,
    D_Psi(h)>=0.                                  (R15)

More explicitly, with X=(a_0,a_1,m_0,m_1), its positive integrand
is D Psi(X)[X'-X]-Psi(X')+Psi(X), under the actual auxiliary stable
jump kernel. Even compensation has no linear remainder. R10 bounds
the profile source exactly as before. Thus R13 holds with D_Psi in
place of the Gaussian positive terms, but R15 by itself does not
assert a local-gradient coercivity.

There is a separate, precise dyadic derivative statement. Fix h and
freeze the label at its ACTUAL endpoint value A_h. Let the superscript
[h] mean that this fixed label is used at both ages h/2 and h, and set

    J_h=P_epsilon^[h](h)-P_epsilon^[h](h/2)>=0.      (R16)

Use the common increment L_h^inc with K_h=L_h^inc*K_(h/2).
For each colour its true intermediate source is a_i(h/2)dy, and

    B_i(h)=E[B_i^[h](h/2,Y)|i,Z].

The variance identity for r_i is exact:

    r_i(h)=L_h^inc*r_i^[h](h/2)
       +epsilon a_i(h) Var(B_i^[h](h/2,Y)|i,Z).     (R17)

First apply the increasing concavity of M between the two vectors
on the right of R17, evaluating its supporting derivative at the
larger, actual vector r(h); then apply Jensen to the convolution.
After integration this proves

    J_h>=epsilon int sum_i T_i(r(h))a_i(h)
                          Var(B_i^[h](h/2,Y)|i,Z). (R18)

SDP's full relative increment-kernel derivatives now give, for j=1,2,

    epsilon h^(2j/sigma)
       int sum_i T_i(r(h))a_i(h)|D_v^j B_i(h)|^2
                                                  <=C_j J_h. (R19)

For j=1 this is the conditional score formula followed by Cauchy.
For j=2 use the exact quotient identity

    D_v^2 B_i=E[(B_i^mid-B_i)(D_v^2 L_h^inc/L_h^inc)|i,Z]
                  -2 sym(D_v log a_i tensor D_v B_i).

Both relative increment derivatives and D_v log a_i have their
uniform stable scales, so the SAME variance in R18 proves R19.
The current entropy weights T_i remain outside this conditional
calculation. Spatial and mixed derivatives have the corresponding
kinetic scales. No posterior LSI is asserted.

The difference between the frozen-label intermediate potential and
the genuinely moving one is explicit. From R1,
|A_h-A_(h/2)|<=L_1 log 2. The first variations of Psi with respect
to the m_i are -2epsilon T_i B_i. Integrating along the bounded
label segment and using R6 yields

    |P_epsilon^[h](h/2)-P_epsilon(h/2)|
                                      <=C epsilon M(h/2).   (R20)

Thus the actual dyadic derivative budget is

    epsilon h^(2j/sigma) G_j(h)
       <=C_j[P_epsilon(h)-P_epsilon(h/2)
                                      +C epsilon M(h/2)].   (R21)

The right side is nonnegative after the stated correction because
it majorizes the nonnegative J_h. Treating the moving numerator as
a fixed tag would incorrectly delete the last term.

## R6. Weighted dyadic telescoping with no raw-mass residual

For ell<=H/2, the algebraic identity for ANY integrable P is

    int_ell^H w(h)[P(h)-P(h/2)]dh/h
      =int_(H/2)^H wP dh/h
        +(1-2^(-delta))int_ell^(H/2)wP dh/h
        -2^(-delta)int_(ell/2)^ell wP dh/h.         (R22)

Apply this to P=P_epsilon, retaining its actual fine face. The
ordinary passive-colour M(h) is nondecreasing under the common
convolution. R5 then gives from R21

    epsilon int_ell^H w h^(2j/sigma-1)G_j(h)dh
      <=C_j 2^delta M(H)
        +C_j(delta+epsilon)int_(ell/2)^H w M(h)dh/h,
    j=1,2.                                       (R23)

The stronger expression retains the negative last integral in R22
with P_epsilon. In the upper bound R23 it was only discarded because
it is nonpositive; no factor sup w and no total-mass error is used.
Constants can be taken uniform for 0<delta<=1. The only new profile
cost compared with a fixed tag is the epsilon M/h contribution.

For epsilon comparable to delta, R23 gives an actual coefficient
derivative budget of size coarse/delta plus the relative age bulk.
It does NOT give a fixed-size derivative reserve at an arbitrarily
small potential amplitude. This distinction matters when pairing
the physical matrix/colour covariance with an entropy Hessian.

## R7. What this does and does not replace in the finite-flux route

The normalized source label A_R has a simple, legitimate h equation,
while the full receiving prior/label pair in a finite-potential flux
has a more complicated moving profile. The present construction
therefore gives a valid alternative auxiliary numerator whenever
the actual small matrix flux has first been compared to
Z_R K_h[A_R mu_i], with that comparison's full colour error retained.
For the high-soft-cutoff stable observation, even Taylor expansion
can provide such a relative source-side comparison; its proof and
physical allocation are separate from R1--23.

The full original finite tail, the error between that source-label
numerator and the true displaced flux, the physical transport, and
the actual R_pot/Hessian pairing are still present. In particular,
R23 is an auxiliary bound at a fixed original carrier, not a claim
that the complete original physical entropy is monotone. No generic
full-phase adjoint Lq estimate or completed target proof follows.
