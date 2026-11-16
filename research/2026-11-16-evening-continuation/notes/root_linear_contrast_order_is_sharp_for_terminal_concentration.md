# Linear contrast order is sharp for uniform terminal concentration powers

Date: 2026-11-16 UTC. Author: /root. Identifier: LCS26, version 1.
Status: complete candidate; independent audit requested.

TPD26 gives an actual terminal-ball exponent c(d,sigma)lambda/Lambda.
This note shows that its order as lambda/Lambda decreases to zero
cannot be improved uniformly, even for kinetic spatial endpoints
from one fixed smooth compact spatial source times one fixed smooth
Student velocity receiver. The upper obstruction is a family of
actual rows; it is not a Holder counterexample or a claim of an
optimal numerical exponent.

## 1. Result and parameters

Fix d=2, sigma=1/4 and p=1/8. There are a fixed c>0, constants
C_0,rho_0>0, and one fixed smooth product initial law such that,
for every sufficiently small contrast ratio rho in (0,rho_0),
the following is true. There is an ellipticity interval with
lambda/Lambda=rho for which a uniform estimate

    P(|X_1|<=r)<=C_rho r^gamma,  0<r<=1,                (LCS1)

over all actual general-timewise Fourier-measure rows in that
interval and from that fixed source cannot hold if

    gamma>C_0 rho.                                      (LCS2)

Here C_rho may be any finite constant depending on the fixed
ratio and source, but it must be uniform over the row family.
The source does not depend on rho or on the row index.
Only order optimality, not equality of upper and lower constants,
is asserted. Raw stable-kernel normalization multiplies lambda
and Lambda equally and does not change their ratio.

## 2. A direct derivative of the Mellin integral

Use the normalized stable measure nu_sigma(dw)=c_sigma
|w|^(-2-sigma)dw, whose symbol is |eta|^sigma, and e=(1,0).
For b near zero define

    R_b(c)=int (1-cos w_1)|e+c w/|w|^2|^(-b)nu_sigma(dw).

R_0(c)=1. For each fixed c>0 it is twice continuously
differentiable in b on a neighborhood of zero, and

    A(c):=partial_b R_b(c)|_(b=0)
       =-int (1-cos w_1)log|e+c w/|w|^2|nu_sigma(dw).    (LCS3)

To justify differentiation, at w=0 the magnitude inside the
logarithm is comparable to c/|w|, and 1-cos w_1<=C|w|^2.
At its only zero w=-c e, inversion has a nonsingular derivative,
so the local bound is |w+c e|^(-b) times a logarithmic power,
integrable uniformly for b in a sufficiently small interval
inside (-2+sigma,2). At infinity the stable measure is finite
and the factor is bounded away from zero. These same majorants
pay two derivatives and a uniform Taylor remainder.

There is a useful elementary sign computation. After w=c z,
pair z with -z before taking the limit c to zero. The paired
logarithm is O(|z|^(-2)) at infinity, O(1+|log|z||) at zero,
and has only integrable logarithmic singularities at z=plus/minus e.
Since (1-cos(c z_1))/c^2<=z_1^2/2, dominated convergence gives

    lim_(c->0) c^(sigma-2) A(c)
      =-(c_sigma/2) int z_1^2 log|e+z/|z|^2|
                                      |z|^(-2-sigma)dz. (LCS4)

The displayed unpaired integral is understood by the symmetric
pairing just described; its angular integral is absolutely
integrable as a radial function. This is a limit of the original
absolutely convergent integral, not an arbitrary summation rule.

For a>0 put

    B(a)=int_0^(2pi) cos^2(theta)log|1+a exp(i theta)|dtheta.

The convergent logarithm Fourier series, followed at a=1 by
integrable dominated approximation, gives

    B(a)=-pi a^2/4,                         0<a<=1,
    B(a)=pi log a-pi/(4a^2),                a>=1.        (LCS5)

For a<1 only the second Fourier coefficient survives integration
against cos^2(theta). For a>1 factor out a and apply the first
formula to 1/a. Consequently the right side of LCS4 divided by
-c_sigma is

    (1/2) int_0^infinity r^(1-sigma) B(1/r)dr
      = pi/[2(2-sigma)^2]-pi/[8(4-sigma)]-pi/[8sigma]
      =-pi(sigma^2-4sigma+2)
                   /[sigma(4-sigma)(2-sigma)^2].        (LCS6)

The negative sign holds whenever 0<sigma<2-sqrt(2). In particular,
at sigma=1/4,

    A(c)=(272 pi c_sigma/735)c^(7/4)+o(c^(7/4))>0       (LCS7)

for all sufficiently small positive c. Fix ONE such c from now on.
It does not vary with b, rho or the row index.

## 3. The Mellin exponent is linear in the contrast ratio

Write A=A(c)>0. Taylor expansion at this fixed c gives

    R_b(c)=1+A b+O(b^2),             b->0.              (LCS8)

For sufficiently small b>0 set

    epsilon_b=1/R_b(c),
    lambda_b=1-epsilon_b,     Lambda_b=1+epsilon_b,
    rho_b=lambda_b/Lambda_b=(R_b(c)-1)/(R_b(c)+1).

Then

    rho_b=A b/2+O(b^2).                                 (LCS9)

Its derivative at zero is positive. By continuity it is strictly
increasing on a sufficiently small interval, and it parametrizes
every rho in some (0,rho_0). In particular b<=C rho_b there.

For this fixed contrast choose the two comparison exponents

    b_-=b/2,             b_+=2b<sigma.

Logarithmic convexity of the positive integral R_b, together
with R_0=1 and R_b>1, implies the strict inequalities

    epsilon_b R_(b_-)(c)<1,
    epsilon_b R_(b_+)(c)>1.                             (LCS10)

Indeed R_(b/2)<=R_b^(1/2)<R_b and R_(2b)>=R_b^2>R_b.
No assertion that a contrast chosen for one b works for a
different exponent is made.

RPF's rounded-label argument and discrete comparisons therefore
apply with these fixed b_-,b,b_+. For all large integers N there
are integer M_N<=C_b(log(eN))^4 and actual rows on [0,1]

    q_N(t,x,v,w)=1-epsilon_b cos(
          J_c(M_N(1-t)w).M_N[x+(1-t)v]),                 (LCS11)

with the baseline at t=1, such that their endpoints satisfy

    Phi_N(1;M_N n,0)>=a_b N^(-b_+),
                            N/2<=|n|<=N.               (LCS12)

These are RPF's same periodic clock and actual full-activity
laws. Their constants may depend on b, which is now fixed.

## 4. One source and positivity at all real frequencies

Use LPF's fixed source f_X=phi*phi_tilde, where phi is the
convolution of the uniform [-pi,pi]^2 probability density
with a fixed nonnegative compact smooth probability density.
Use one fixed Student eta(v)=C(1+|v|^2)^(-A_0), with 2A_0-d>p.
Their transforms are nonnegative everywhere, and f_X periodizes
to Haar modulo 2pi and under every integer dilation. The latter
gives the exact initial Haar law for the projected dynamics in
LCS11, even conditional on the initial velocity.

Each multiplier in LCS11 is one negative cosine. The exact FMP
equation has positive Neumann terms, as proved in LPF. Therefore

    Phi_N(t;k,ell)>=0 for ALL real k,ell.                (LCS13)

The actual upper stable bound and the fixed source give

    E|X_1|^p<=C,
    |Phi_N(1;k+u,0)-Phi_N(1;k,0)|<=C|u|^p.             (LCS14)

This constant is uniform in N and in sufficiently small b,
since Lambda_b<=2. With a sufficiently small a'_b>0 and

    a_N=a'_b N^(-b_+/p),

LCS12--14 imply Phi_N(1;M_N n+u,0)>=a_b N^(-b_+)/2
for |u|<=a_N and the selected annulus. These real frequency
balls are disjoint for all large N.

## 5. A Gaussian probe gives a small-ball lower bound

Put r_N=(M_N N)^(-1). Fourier inversion of the Gaussian and
Fubini against the probability law give the exact identity

    E exp(-|X_1|^2/(2r_N^2))
      =(2pi)^(-d/2)r_N^d
           int exp(-r_N^2|k|^2/2)Phi_N(1;k,0)dk.        (LCS15)

Its whole integrand is nonnegative. Restrict to the at least
cN^d disjoint frequency balls in Section 4. The Gaussian
factor has a fixed positive lower bound on them. Hence

    E exp(-|X_1|^2/(2r_N^2))
       >=c_b M_N^(-d) N^(-kappa)=:B_N,
    kappa=b_+(1+d/p)=34b.                              (LCS16)

For all sufficiently large N, 0<B_N<1. Set

    L_N=sqrt(2log(2/B_N)),       R_N=r_N L_N.

The Gaussian probe is at most one inside B_(R_N) and at most
B_N/2 outside. Therefore

    P(|X_1|<=R_N)>=B_N/2.                              (LCS17)

Furthermore L_N<=C_b sqrt(log(eN)) and R_N tends to zero.
For any fixed gamma>kappa,

    (B_N/2)/R_N^gamma
      =c_b N^(gamma-kappa) M_N^(gamma-d)L_N^(-gamma)
          ->infinity.                                 (LCS18)

The possible negative power of M_N costs only a power of
log(eN), because 1<=M_N<=C_b(log(eN))^4. This proves that
LCS1 cannot hold uniformly for gamma>34b. By LCS9,
34b<=C_0 rho_b after increasing a fixed C_0. Thus every
gamma>C_0 rho_b is also impossible, proving Sections 1--2.

## 6. Interpretation and exact limitations

TPD26 supplies a lower achievable exponent c_0 rho for every
existing original-even law, while this construction forces
the best possible uniform exponent to be at most C_0 rho
as rho decreases to zero. Both constants are fixed here at
d=2,sigma=1/4. The order in the contrast ratio is therefore
sharp. This does not identify the optimal exponent or constant.

All examples use the same smooth compact spatial source and
the same full smooth Student receiver. For each rho, a single
fixed ellipticity interval governs every member of its family.
The conclusion is about uniform terminal concentration, not
about a failure of any positive exponent at one fixed ratio.
It is fully compatible with TPD, positive-power concentration,
and the authoritative Holder conjecture.

In particular an argument that needs a contrast-independent
spatial Frostman threshold cannot obtain it from the original
stable bounds and a smooth product source alone. The actual
native near-bit law has additional structure, and this note
does not realize or disprove that structure.

## Source bindings and audit request

- TPD26, root_explicit_actual_terminal_power_and_near_constant_dimension.md,
  6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630; Fourier audit
  721f8252bd7cdc40aab6b7a7a0fb32ac1fce6b46.
- RPF26, dcc6037fe0d6a71ba4f88943ce7ebf8d87286e87; root audit
  54f58a03b546fed152e222804ae126569c18d1b0. Its proof applies
  to any two fixed powers satisfying LCS10 and 0<b_-<b_+<sigma.
- LPF26, 89f1761beb8b6e91c92177338718cc3c76fe5108: fixed source,
  real-frequency positivity and uniform moment continuity.
- FMP actual-law construction f61c863c3375a4b1fafcf8c65dceda872340ddc6,
  with audit 0b02deaf61f031ad5797c7af79dff6864a9435e5.

The new audit should reconstruct the paired derivative limit,
the angular logarithm integral, the fixed-c inversion of rho_b,
and the Gaussian frequency-ball argument with its exact loss
kappa=34b. There is no numerical asymptotic used as proof.
