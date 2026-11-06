# A bounded two-copy entropy with a logarithmic density source

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: complete auxiliary candidate, author checked; separate review requested.
The physical signed transport remains unpaid. This is not a proof of the
requested estimate.

This critical-cusp construction needs only two velocity samples and a direct
annular calculation. Its logarithmic source suffices for uniform projected
integrability if one signed transport bound is supplied. Unlike BCS, it does
not use a many-copy inverse-power generator theorem.

## CPL1. A bounded convex pair entropy

Work in d=1 and write 0<sigma<2. Fix any beta>0, for example beta=1. For
0<e<1 define the even smooth kernel

    H_e(A)=integral_e^1 z^(beta+sigma-1)(z^2+A^2)^(-beta/2) dz.

It satisfies 0<=H_e<=1/sigma. For a finite positive velocity measure f with
mass m>0 and posterior pi=f/m, set

    Phi_e(f)=m E_(pi tensor pi)H_e(V-W)
            =m^(-1)double integral H_e(v-w)df(v)df(w). (CPL1.1)

Set Phi_e(0)=0. Then Phi_e is convex, degree-one homogeneous, and

    0<=Phi_e(f)<=m/sigma.                          (CPL1.2)

For a direct convexity proof, use the positive Laplace mixture
(z^2+A^2)^(-beta/2)=Gamma(beta/2)^(-1)integral_0^infinity
t^(beta/2-1)exp(-tz^2)exp(-tA^2)dt, and the Gaussian identity

    exp(-t(v-w)^2)=sqrt(4t/pi)integral_b
                       exp(-2t(v-b)^2)exp(-2t(w-b)^2)db.

Thus Phi_e is a positive mixture of Q^2/m, where Q=int g(v)df(v) and
g(v)=exp(-2t(v-b)^2). Each Q^2/m is a convex perspective. Monotone
convergence as e decreases defines Phi_0 with the same bound and convexity.

## CPL2. Uniform critical-cusp estimates

Put P_e(A)=H_e(0)-H_e(A). There are positive constants c,C,r_0, depending
only on beta,sigma, such that

    0<=P_e(A)<=C |A|^sigma                         (CPL2.1)

for every A, and

    P_e(A)>=c |A|^sigma if e<=|A|<=r_0.            (CPL2.2)

The upper estimate follows by extending the positive deficit integral to
z in (0,infinity), substituting z=|A|u, and observing that

    integral_0^infinity u^(beta+sigma-1)
                [u^(-beta)-(1+u^2)^(-beta/2)]du

is finite. Its integrand is O(u^(sigma-1)) at zero and O(u^(sigma-3)) at
infinity. This is exactly where 0<sigma<2 is used. The lower estimate
follows by restricting z to [|A|,2|A|], taking r_0<=1/2.

Differentiating the smooth regularized integral also gives

    |H_e''(A)|<=C(e+|A|)^(sigma-2)
                         whenever e+|A|<=2,        (CPL2.3)

and a uniform bound for |A|>=1. For CPL2.3 use
|partial_AA(z^2+A^2)^(-beta/2)|<=C(z^2+A^2)^(-beta/2-1),
integrate z from e to infinity, and scale by max(e,|A|). The resulting
integral at infinity behaves as u^(sigma-3). These estimates remain uniform
as e decreases to zero, including at the regularized cusp.

## CPL3. Full-class pair generator: negative logarithm and bounded error

Let K_1(w),K_2(w) be any two even kernels satisfying

    lambda |w|^(-1-sigma)<=K_i(w)<=Lambda |w|^(-1-sigma).

For the difference A=V-W of two coordinate-only jump processes, its
instantaneous generator acting on H_e is the scalar even generator with
kernel K_1+K_2; the reflected second-copy increment has the same kernel by
evenness. There are c_*,C_*>0, depending only on beta,sigma, such that

    L_pair H_e(A)
       <=-c_*lambda log_+(1/(e+|A|))+C_*Lambda.    (CPL3.1)

Here log_+ y=max(log y,0). The coefficient functions may depend on both
current velocities or additional predictable state; only their pointwise
even bounds enter this calculation.

### Reconstruction of the annular sign

Write r=e+|A|. Choose a fixed large M so that the upper deficit bound at A
is absorbed by the lower deficit bound at both A+w and A-w whenever

    M r<=|w|<=r_0/2.

Such an M exists by CPL2.1--2: |A+/-w| lies between |w|/2 and 3|w|/2,
is at least e, and is at most r_0 after decreasing the fixed upper endpoint
if necessary. Therefore

    H_e(A+w)+H_e(A-w)-2H_e(A)
       =2P_e(A)-P_e(A+w)-P_e(A-w)
       <=-c |w|^sigma.                            (CPL3.2)

The lower kernel bound on this annulus gives a contribution at most
-c lambda log_+(c_0/r), with c_0>0 fixed.

Every positive contribution outside the annulus has a uniform upper bound
C Lambda. For |w|<=r/4, all receiving points stay at distance comparable
to r from the regularized cusp, and CPL2.3 bounds the centered increment
by C r^(sigma-2)|w|^2. Its stable integral is bounded. On
r/4<=|w|<=M r, CPL2.1 bounds the absolute centered increment by C_M r^sigma,
whose stable integral is again bounded. For |w| beyond the fixed annular
upper endpoint, use H_e<=1/sigma and the finite stable tail. These arguments
apply when r is sufficiently small. If r is bounded below, split instead
at a fixed small radius: local second derivatives are uniformly bounded
and the remaining jump rate is finite. This handles the entire real line.

Finally log_+(c_0/r)>=log_+(1/r)-C_{c_0}; absorb the constant using
lambda<=Lambda. Evenness supplies the factor 1/2 in the centered generator,
which only changes c_*,C_*. This proves CPL3.1 without assuming a favorable
sign for the near-resonant increments.

## CPL4. Actual-law entropy balance and bounded large-jump killing

Use the actual bounded-jump law of APC1: remove jumps larger than one and
retain their original uniformly bounded killing rate. Start at bounded
velocity, and spatially convolve by an admissible positive kernel as in
NDP1. Denote the spatially smoothed velocity measure by f(x,dv), its mass
by m, and its posterior variance by S. Source-conditioned averaging
preserves the even stable bounds at |w|<=1.

At fixed e the pair entropy has a bounded smooth velocity test. Collisions
preserve m, so differentiation of its two factors and CPL3.1 give

    (partial_t Phi_e)_(retained collisions+killing)
       <=-c_*lambda m E log_+(1/(e+|V-W|))+C_* m.  (CPL4.1)

Constants now include the structural tail and killing bounds. Removing
|w|>1 changes the full generator by at most C, since H_e is uniformly
bounded. Killing decreases the pair numerator, while differentiating
1/m increases Phi_e by at most Q_*Phi_e<=Q_*m/sigma. This is exactly the
large-jump killing convention, not an unrecorded spatial boundary sink.

After spatial integration, let T_e(t) be the exact physical-transport
contribution to d/dt integral Phi_e dx. If

    integral_0^T T_e(t)dt<=C_T                      (CPL4.2)

uniformly in e and spatial smoothing, both entropy endpoints are bounded
by CPL1.2. Integration of CPL4.1 and monotone convergence as e decreases
give

    integral_0^T integral m E log_+(1/|V-W|)dxdt<=C. (CPL4.3)

CPL4.2 is an UNPROVED premise. For transfer to PO it must be uniform over
the same bounded-velocity starts, time offsets and T<=1 as in APC4.

## CPL5. Logarithmic density coercivity and the precise conditional outcome

The function u->(1/2)log_+(1/u) is convex for u>0, with its extended value
at zero. Since E|V-W|^2=2S, Jensen yields

    E log_+(1/|V-W|)>=(1/2)log_+(1/(2S)).          (CPL5.1)

Purely algebraically,

    m log(1+m)
       <=C[m E log_+(1/|V-W|)+m^2 S+m].            (CPL5.2)

For m<=1 the mass term suffices. For m>=1 and S>=1/4, use
log(1+m)<=C m. For S<1/4, write
log m=log(mS)+log(1/S)<=mS+log(1/S), and use CPL5.1, absorbing the
fixed log 2 and log(1+1/m) into C m.

APC1's actual pressure budget controls integral_0^T integral(m+m^2)S.
Therefore CPL4.2 would imply the uniform bound

    integral_0^T integral m log(1+m) dxdt<=C.        (CPL5.3)

This already gives a projected occupation modulus: for a Borel spacetime
set E and every R>0,

    integral_E m<=R|E|+C/log(1+R).                 (CPL5.4)

Taking R=|E|^(-1/2) makes the right side tend to zero. Uniform integrability
and weak compactness of these spatial convolutions identify the projected
occupation density. Large-jump segment renewal and the conditional PO-to-
Holder bridge would then proceed as in APC4, using a modulus rather than
a claimed power. None of these conclusions is unconditional because
CPL4.2 is unproved.

## CPL6. Exact transport and its pressure-weighted dual cost

Let Phi_e be represented by its positive Gaussian mixture of F(m,Q)=Q^2/m.
For U=(m,Q), J=(j,J_Q), the exact integrated physical transport is

    T_e=integral_x integral_mixture U_x^T D^2F(U)J. (CPL6.1)

The degree-one Hessian annihilates U, so the local conditional mean may
be subtracted from J pointwise. Its quadratic dual cost is

    J^T D^2F J=2m p_g^2 |b_g-b|^2,

where p_g=Q/m and b_g=J_Q/Q. Weighted Cauchy--Schwarz and the positive
mixture give

    integral_mixture J^T D^2F J<=2m S/sigma.        (CPL6.2)

To see the exact bound before the final mixture, replace one Gaussian
feature by |V-b|^2 times that feature. Its integral is
E[|V_1-b|^2(z^2+(V_1-V_2)^2)^(-beta/2)]<=z^(-beta)S.
Then integral_0^1 z^(beta+sigma-1)z^(-beta)dz=1/sigma.

If F_e denotes the associated nonnegative spatial Fisher integrand,

    |T_e|<=(1/2)integral F_e/(1+m)dx
                        +(1/sigma)integral(m+m^2)S dx. (CPL6.3)

For linear Gaussian spatial smoothing of variance a, its auxiliary
dissipation is partial_a integral Phi_e=-(1/2)integral F_e. This is a
smoothing-parameter identity, not a physical-time estimate for the first
term of CPL6.3. The nonlinear diffusion generating the weight (1+m)^(-1)
has the nonzero commutator recorded in BCS5.7/TCG and the root's separate
countercheck. It cannot be inserted into the physical equation for free.

## Next concrete task

Unlike the many-copy inverse-spread functional, this entropy is a pair
kernel with an explicit critical cusp. Seek a nonlocal spatial primitive
or a signed Bony interaction paying T_e in CPL6.1 uniformly in e and the
spatial smoothing radius. Keep all secant-density, collision, and outer
flux terms; the earlier SBN failures remain relevant. The two-copy formula
is a specific new simplification, not a justification for dropping them.
