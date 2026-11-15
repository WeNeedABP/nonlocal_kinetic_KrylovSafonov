# Relative full-mark band approximation for finite velocity profiles

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **RBA**, version 1.
Status: exact all-phase approximation and fixed-tuple enlargement;
no target proof or refutation sequence.

IRC's absolute-mark functional for a finite velocity Fourier profile is
the L1 norm of a real cosine polynomial. A relative approximation is
therefore available, with a band count proportional to velocity degree.
This can be useful when a growing-frequency search needs a concrete
finite-band comparison without an uncontrolled absolute quadrature error.

## 1. A self-contained L1 Bernstein inequality

Let p be any trigonometric polynomial of degree at most n>=1, with
period 2pi. Set

    theta_j=(2j-1)pi/(2n), j=1,...,2n,
    w_j=(-1)^(j-1)/(4n sin^2(theta_j/2)).             (RBA1)

The exact Riesz translation identity is

    p'(theta)=sum_(j=1)^(2n) w_j p(theta+theta_j),
    sum_j |w_j|=n.                                 (RBA2)

Here is a finite-Fourier verification, so no unquoted multiplier theorem
is needed. Define

    D_tilde(theta)=1+2sum_(k=1)^(n-1)cos(k theta)+cos(n theta)
                 =sin(n theta)cot(theta/2).

At the staggered nodes, -D_tilde'(theta_j)/(2n) equals w_j. The
discrete average of exp(i l theta_j) is zero unless l is a multiple
of 2n, in which case it equals (-1)^(l/(2n)). For each |k|<n, the
Fourier expansion of -D_tilde' therefore gives
sum_j w_j exp(i k theta_j)=i k. At k=plus or minus n, the two
half-weight endpoint frequencies both contribute i k/2, giving the
same identity. This verifies the first part of RBA2 for every basis
mode. Finally w_j has the sign of sin(n theta_j), and applying that
identity to p(theta)=sin(n theta) at theta=0 gives
sum_j |w_j|=sum_j w_j sin(n theta_j)=n.

Translation invariance and the triangle inequality now prove

    ||p'||_(L1(0,2pi)) <= n ||p||_(L1(0,2pi)).       (RBA3)

The same argument proves the corresponding sup-norm inequality; its
iteration is the velocity Bernstein estimate used in TCG. For a real
cosine polynomial P, both |P| and |P'| have equal integrals on the
two half-periods, so

    int_0^pi |P'| <= n int_0^pi |P|.                (RBA4)

When n=0, P is constant and its derivative is zero.

## 2. Relative Jensen deficit on a mark partition

Let I=[a,b] have length h, and let P_I be the average of P on I.
The fundamental theorem of calculus and Fubini give

    int_I |P-P_I|
      <= h^(-1) int_I int_I |P(x)-P(y)|dxdy
      <= h^(-1) int_a^b 2(r-a)(b-r)|P'(r)|dr
      <= (h/2) int_I |P'|.                         (RBA5)

Since int_I|P|-|int_I P| <= int_I|P-P_I|, summing over any complete
partition of [0,pi] with maximum cell width h_* yields

    int_0^pi |P|-sum_I |int_I P|
                             <= (n h_*/2) int_0^pi |P|.       (RBA6)

No cell is discarded, no root separation is assumed, and the estimate
is uniform over all coefficients and all multiple/nearby roots.

## 3. Exact consequence for the complete Cauchy collision class

Let f have velocity Fourier degree at most M_v, period 2R, in the
FRC/IRC normalization. At every phase z, its real mark polynomial
P_z has degree at most n=max(M_v-1,0). Write

    A(z)=(1/R)int_0^pi |P_z(theta)|dtheta,
    A_B(z)=sum_(b=1)^B |L_b f(z)|.

Here the B bands are the COMPLETE uniformly spaced wrapped bands
0,R/B,...,R, with their exact full physical Cauchy multipliers. Since
L_bf=-(1/R)int_(theta band)P_z, RBA6 gives the all-phase bound

    0 <= A-A_B <= [pi n/(2B)] A,
    A_B >= (1-pi n/(2B))A.                         (RBA7)

The lower bound is merely vacuous when its factor is negative. For
M_v<=1 the two functionals agree exactly for every B>=1. Both the
physical small-mark region and all folded tails are included.

## 4. One fixed contrast enlargement absorbs the mark approximation

Let the original normalized bounds be lambda_0,Lambda_0, with

    c=(lambda_0+Lambda_0)/2,
    d=(Lambda_0-lambda_0)/2.

Fix ONCE a number rho with 0<rho<lambda_0, and enlarge the tuple to

    lambda_1=lambda_0-rho, Lambda_1=Lambda_0+rho,
    d_1=d+rho, with the SAME midpoint c.            (RBA8)

Choose an integer B>=1 satisfying

    B >= pi n d_1/(2rho).                          (RBA9)

Then d_1 A_B>=d A. For the SAME explicit classical profile, define
its full-class old-tuple optimum and finite-band new-tuple optimum by

    H_old=(|Tf-cL_0f|-d A)_+,
    H_band=(|Tf-cL_0f|-d_1 A_B)_+.

The exact pointwise conclusion is

    H_band <= H_old.                              (RBA10)

The new finite-band row is explicit: with B_0=Tf-cL_0f, choose

    xi=clip(B_0/(d_1 A_B),-1,1),
    q_b=c+d_1 xi sign(L_bf),

using xi=0 when A_B=0. Its collision value is cL_0f+d_1 xi A_B,
so its source magnitude is exactly H_band. All coefficients remain
in the ONE new fixed tuple from RBA8; they are measurable and retain
the unchanged original smooth f. A bound already realized by an
arbitrary old-tuple row is therefore also realized, with no increase,
by this finite-band row in the enlarged tuple.

For example rho=lambda_0/2 gives lambda_1=lambda_0/2 and
Lambda_1=Lambda_0+lambda_0/2. At fixed original contrast the required
band count is O(M_v), with a fully displayed constant. The normalization
of the physical target bounds is still lambda_1/pi,Lambda_1/pi.

## 5. Scope for the current investigation

RBA is an exact comparison for finite velocity profiles, independent
of spatial Fourier degree and physical-time complexity. It is not a
claim that a floating sampled source bound is valid. Every complete
source supremum must still be proved over all physical times and
target phases, for example by the audited SCM implementation.

The band count grows with M_v. Therefore this comparison does not
contradict the fixed-library obstruction FSG or the HHC theorem;
their additional factor budget is not uniform in a growing-degree
family. Nor does growing that budget construct a target counterexample.
The useful conclusion is a controlled full-mark approximation and an
explicit fixed-tuple way to absorb its relative error.
