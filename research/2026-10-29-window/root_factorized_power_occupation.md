# Power occupation estimates under a bounded Hilbert coefficient factorization

Date: 2026-10-29. Author: `/root`.
Status: complete auxiliary candidate; independent audit requested.
The pair Hessian and its nonlocal lower bound were independently checked
by `/root/binary_current` during derivation. The full weak-law and
rectangle assembly below still require an independent review.

This strengthens FRA/HFA's actual L log L occupation conclusion to a
genuine L^(1+delta) estimate. It does not extend their coefficient class
to arbitrary bounded mark dependence. The exponent depends on the
factorization bound.

## PEA1. Exact statement and inputs

Let 0<sigma<2, d>=1, 0<lambda<=Lambda, T<infinity. Let (X,V) be an
EXISTING conservative kinetic semimartingale on [0,T], with X'=V,
no continuous velocity martingale, zero symmetric-truncation drift,
and actual jump multiplier

    k(t,z,w)=<b(t,z),c(t,w)>_H,
    ||b(t,z)||_H<=B0, ||c(t,w)||_H<=C0,
    c(t,-w)=c(t,w), lambda<=k<=Lambda.              (PEA1.1)

Here H is a real separable Hilbert space, both factors are strongly
measurable, and R_H=B0 C0 is finite. The factors may depend arbitrarily
on physical time. The actual coefficient and law are never replaced.

There exist delta in (0,1/2] and a finite constant C, depending only
on d,sigma,lambda,Lambda,R_H,T, such that the actual phase occupation
has a density rho and

    int_0^T int_(R^(2d)) rho^(1+delta) dz dt <= C.    (PEA1.2)

No initial density or initial positive moment is required for this
phase assertion: its constants are uniform over all initial
probabilities. Conservativity and the stated actual characteristics
are still hypotheses, not an arbitrary-Borel existence theorem.

With an initial finite moment of order
0<beta<min(1,sigma), the full spatial occupation additionally belongs
to L^q(dt dx), where

    q=1+delta beta/(beta+d delta)>1.                (PEA1.3)

The spatial constant may depend on that initial moment. Bounded-
velocity restricted occupations have a projected L^(1+delta) bound
without a moment assumption.

Exact inherited analytic inputs, read for this derivation:

- FRA, `../../finite_rank_nonlocal_adjoint_entropy_20261027a.md`,
  `2f510031b18ab0f23d485fe1b806a6c45185c454`: the two-oblique
  probability convolution, exact positive transport commutator,
  fixed-positive-h kernel derivative bounds, and actual weak-law
  realization of the flowed equation.
- HFA, `../../hilbert_factorization_adjoint_entropy_20261027a.md`,
  `c925537ab77f4b2a0c4c42ca44f89dcf37324e93`: Hilbert posterior
  factorization and its dimension-free operator bound.

The extension to time-dependent c is direct in the equations below:
time is frozen in every auxiliary-flow identity and no physical time
derivative of either factor is taken. The new power argument and
the removal of the initial-moment requirement are paid explicitly.

## PEA2. Power and posterior potentials

For 1<r<=3/2 put delta=r-1. At a positive density p and a vector
q=p B, define

    F_r(p)=int p^r,
    Q_r(p,q)=int Phi_r(p,q),
    Phi_r(p,q)=||q||_H^2 p^(r-2)=p^r ||B||_H^2.

For a symmetric constant-coefficient stable direction D, set

    D_D^r(p)=(r/2) int int
           (p'-p)(p'^(r-1)-p^(r-1)) nu(dw) dz,
    H_D^r(p)=(1/2) int int |p'^(r/2)-p^(r/2)|^2 nu(dw) dz,
    M_D^r(p,B)=(1/2) int int
                  min(p,p')^r ||B'-B||_H^2 nu(dw) dz,

where primes indicate translation by Dw. Elementary Cauchy--Schwarz
on the one-dimensional power integral gives

    D_D^r(p) >=[4(r-1)/r] H_D^r(p).                  (PEA2.1)

The functional Phi_r is convex. For an infinitesimal displacement,
write dB=(dq-B dp)/p. Its Hessian quadratic form is

    2 p^r ||dB||^2
      +4(r-1)p^(r-1)<B,dB> dp
      +r(r-1)p^(r-2)||B||^2 (dp)^2.

Minimizing the last two terms in dp, or using Cauchy--Schwarz if
B=0, gives

    Hess Phi_r >= c_r p^r ||dB||^2,
    c_r=2(2-r)/r >=2/3.                            (PEA2.2)

This also pays finite jumps without a density-ratio restriction.
Along the straight segment (p_theta,q_theta) between (p,pB) and
(p',p'B'),

    dB_theta/dtheta = p p'(B'-B)/p_theta^2,
    int_0^1 p p'/p_theta^2 dtheta=1.

The latter identity includes p=p' by continuity. Hence Cauchy--Schwarz
in theta and p_theta>=min(p,p') imply

    <grad Phi_r(p',q')-grad Phi_r(p,q),(p'-p,q'-q)>
        >=c_r min(p,p')^r ||B'-B||^2.               (PEA2.3)

If p_h and q_h solve the same symmetric auxiliary equation
partial_h u=sum_i a_i L_(D_i(h))u, their chain rules therefore give

    -partial_h F_r(p_h)=sum_i a_i D_(D_i)^r(p_h),
    -partial_h Q_r(p_h,q_h)
                         >=c_r sum_i a_i M_(D_i)^r(p_h,B_h). (PEA2.4)

No claim that Q_r has the original r=1 exact posterior dissipation is
needed. Its convexity and the displayed lower bound suffice. Also

    0<=Q_r(p_h,q_h)<=B0^2 F_r(p_h).                 (PEA2.5)

The right edge now depends on F_r itself; the small factor r-1 below
is what allows it to be absorbed.

## PEA3. The adverse physical power term has a small factor r-1

Let a,a'>=ell>0 and p,p'>0. Orient so p'>=p and write

    a'p'-ap=a'(p'-p)+p(a'-a).

Young's inequality, followed by concavity of t^(r-1), gives

    (p'^(r-1)-p^(r-1))(a'p'-ap)
      >=(ell/2)(p'-p)(p'^(r-1)-p^(r-1))
           -C ell^-1 (r-1) min(p,p')^r |a'-a|^2.   (PEA3.1)

Indeed the coefficient left by Young is at most

    p^2 [p'^(r-1)-p^(r-1)]/(p'-p)
                           <=(r-1)p^r.

This proves the inequality also at large density ratios. At p=p'
the original left side vanishes and the formula follows by continuity.
The constants can be fixed uniformly for 1<r<=3/2.

Use FRA's two-oblique smoother with

    b2=1, 0<b1<1/2,
    c1=c2=lambda/4, a_i=c_i b_i,
    D_i(h)w=(-b_i h w,w), D0 w=(0,w).

Write p_h=P_h rho_t, q_h=P_h(b(t,.)rho_t), B_h=q_h/p_h.
The full posterior multiplier <B_h,c(t,w)> stays elliptic.
FRA's exact flowed physical equation is

    (partial_t+v.grad_x)p_h
       =L^*_(<B_h,c>-lambda/2)p_h
                           +(lambda/4)(L_D1+L_D2)p_h. (PEA3.2)

Test it with r p_h^(r-1). Applying PEA3.1 with ell=lambda/2 and
|<B_h'-B_h,c>|^2<=C0^2||B_h'-B_h||^2 gives

    partial_t F_r(p_h)
       +(lambda/4)D_D0^r(p_h)
       +(lambda/4)[D_D1^r(p_h)+D_D2^r(p_h)]
       <=C (r-1) C0^2/lambda M_D0^r(p_h,B_h).       (PEA3.3)

The harmless factor r is absorbed into C. No factor label is selected
as a function of auxiliary h, and no original coefficient is
differentiated.

## PEA4. A min-weight small-leg comparison

Put epsilon=b1/(1-b1), A=1/(1-b1), so D0=A D1-epsilon D2.
The small leg is taken FIRST, from z to y=z-epsilon D2 w,
then the main leg from y to z+D0 w.

Here is the needed elementary three-point inequality. If P,Q,R>0
are the densities at the three points and U,V,W are labels of norm
at most B0, then uniformly for 1<=r<=3/2,

    min(P,R)^r ||W-U||^2
       <=C min(P,Q)^r ||V-U||^2
          +C min(Q,R)^r ||W-V||^2
          +C B0^2 |P^(r/2)-Q^(r/2)|^2.             (PEA4.1)

To check it, first split ||W-U||^2 into twice the two squared
increments. If Q>=P/2, both required intermediate minima are at
least half the corresponding needed source weight. If Q<P/2,
use ||W-U||<=2B0 and

    |P^(r/2)-Q^(r/2)|^2
                    >=(1-2^(-1/2))^2 P^r.

This pays the whole left side. These two cases give one constant
uniform in r. In particular the density mismatch occurs only on
the SMALL first leg.

Translate the main-leg base from z to y for each fixed w and use
stable homogeneity in w. PEA4.1 yields

    M_D0^r(p,B)
       <=C[A^sigma M_D1^r(p,B)
             +epsilon^sigma M_D2^r(p,B)
             +B0^2 epsilon^sigma H_D2^r(p)].       (PEA4.2)

There is no sum-weight substitution. Such a substitution would lose
the finite-jump control in PEA2.3 when density ratios are large.

Choose epsilon>0 sufficiently small in terms of lambda,sigma,R_H,
independently of r in (1,3/2], so that PEA2.1 absorbs the last term
of PEA4.2, after multiplication by the coefficient in PEA3.3,
into (lambda/8)D_D2^r. The factor r-1 occurs on both sides of this
absorption and cancels. The slope is then fixed once and for all.

After integrating in physical time and comparing the remaining
positive oblique coefficients with a_i, one obtains a finite
constant C_* depending on the fixed parameters and slope, but
NOT on r or h, such that

    int_0^T sum_i a_i D_Di^r(p_h)dt
       <=C_* (r-1) C0^2
                         int_0^T sum_i a_i M_Di^r(p_h,B_h)dt
                      +2 F_r(p_h(0)).              (PEA4.3)

The nonnegative final physical power edge was discarded. Unlike
Shannon entropy, it needs no lower bound from a positive moment.

## PEA5. Absorb the posterior boundary and pay the initial edge

Integrate PEA4.3 over h0<h<1 and use PEA2.4. Nonnegativity of Q_r
at h=1 gives

    int_0^T [F_r(p_h0)-F_r(p_1)]dt
       <=C_* (r-1) C0^2/c_r int_0^T Q_r(p_h0,q_h0)dt
                           +2 int_h0^1 F_r(p_h(0))dh
       <=C_** (r-1) R_H^2 int_0^T F_r(p_h0)dt
                           +2 int_h0^1 F_r(p_h(0))dh. (PEA5.1)

Here C_** is uniform for 1<r<=3/2. Choose delta=r-1>0 sufficiently
small that C_** delta R_H^2<=1/2.

FRA's probability-kernel Fourier estimate gives, with
Q_dim=d(1+2/sigma),

    ||P_h||_(L1->Linfinity)<=C h^(-Q_dim).

Since rho_0 is a probability, even if singular,

    F_r(p_h(0))<=||p_h(0)||_infinity^(r-1)
                           <=C^delta h^(-Q_dim delta). (PEA5.2)

Decrease delta further so Q_dim delta<=1/2. This initial edge is
uniformly integrable over 0<h<1. Also F_r(p_1(t))<=C^delta at every
physical time. Absorption in PEA5.1 therefore gives

    sup_(0<h0<1) int_0^T F_r(p_h0)dt<=C.             (PEA5.3)

The actual occupation is the weak limit of these probability
convolutions. Weak compactness in L^r, r>1, identifies its density
and gives PEA1.2 by lower semicontinuity.

The exponent is fixed by the coefficient bound and kinetic dimension
before any initial probability, smoothing limit, or failure sequence.
It is not asserted to remain positive if R_H diverges.

## PEA6. Weak laws, time traces and absence of an initial-moment premise

Here are the points needed beyond a formal power calculation.

First fix h0>0. FRA6.1a--c at unweighted exponent zero give bounded
spatial derivative kernels, their L1 norms, and L1 norms for the
fixed-increment and combined transport-commutator kernels, uniformly
for h0<=h<=1. These unweighted estimates use no positive moment of
the actual law. Convolution against a probability and its bounded
Hilbert labels therefore makes the right side of PEA3.2 globally
L1, and p_h is globally bounded. Its Galilean pullback has an L1
physical-time derivative. This pays the integrated power chain rule:
r p_h^(r-1) is bounded at fixed h0, including where p_h is small.

For a direct positive regularization, take a smooth strictly positive
probability g with rapid decay, set

    p_h^zeta=p_h+zeta g,
    q_h^zeta=q_h+zeta b_ref(t)g,
    b_ref(t)=int b(t,z)rho_t(dz).

Then ||b_ref||<=B0 and <b_ref,c(t,w)> is the actual average
elliptic multiplier. The regularized posterior has the same bounds.
Its physical and auxiliary equations have explicit O(zeta) errors
in L1, uniformly on h0<=h<=1. They involve Tg, constant-in-base
stable operators applied to g, and the bounded vector b_ref;
no time derivative of b_ref is used, since only p has a physical
equation and b_ref is frozen in each auxiliary equation.

On the cone ||q||<=B0 p and with p bounded, the derivatives

    grad_q Phi_r=2 p^(r-1)B,
    partial_p Phi_r=(r-2)p^(r-1)||B||^2

are uniformly bounded. All regularization errors in both chain
rules are consequently O_h0(zeta), with no logarithmic weight.
Remove zeta before h0 tends to zero. Convex nonnegative pair
dissipations pass by Fatou.

Endpoint traces of p_h at fixed h>0 are strong in L1: actual
phase laws are weakly continuous at deterministic times, and
convolution by a fixed bounded L1 probability kernel maps weak
probability convergence to strong L1. To verify the latter, restrict
the tight source probabilities to a compact set and approximate
the translated kernels by a finite L1 net; source tails have small
mass. Uniform boundedness of p_h then gives continuity of F_r.
No initial or future moment is needed for this argument.

Kinetic phase cutoffs also pay the transport integration without
requiring E|V|<infinity: a cutoff at velocity size N and position
size N^(1+sigma) has transport derivative O(N^-sigma).
At fixed h0, p_h^r is integrable, so the resulting error vanishes.
The combined commutator is used as in FRA; an unbounded separate
first-velocity-moment term is never inserted.

For infinite-dimensional H, use finite orthogonal projections only
in Q_r and its auxiliary identity. Their squared norms and pair
lower bounds increase to the full ones; the uniform bound
Q_r<=B0^2 F_r permits monotone convergence. The FULL physical
multiplier retains ellipticity throughout; it is not replaced by
a potentially nonelliptic projected factorization. This completes
the weak-law justification of PEA5.3.

## PEA7. Spatial consequences

For a bounded velocity set S, Holder in velocity gives

    (int_S rho dv)^r <= |S|^(r-1) int_S rho^r dv.

Thus its time-retaining spatial projection is in L^r, with the
stated uniform bound.

If the initial beta moment is finite, the actual stable upper bound
gives int_0^T int |v|^beta rho dzdt<=M_beta. Set

    A(t,x)=(int rho(t,x,v)^r dv)^(1/r),
    B(t,x)=int |v|^beta rho(t,x,v)dv,
    a=d(r-1)/r.

For any R>0, splitting velocity at R gives
rho_x<=C A R^a+B R^-beta. Optimizing R, with the zero cases
interpreted by limits, gives

    rho_x<=C A^(beta/(a+beta)) B^(a/(a+beta)).

The zero case B=0 implies rho=0 at that base almost everywhere
in velocity. Apply Holder in (t,x), using A in L^r and B in L1.
The dual exponent identity gives

    q=(a+beta)/(beta/r+a)
      =(r beta+d(r-1))/(beta+d(r-1))
      =1+delta beta/(beta+d delta).

This proves PEA1.3. Only this spatial step uses the moment. The
bounds apply to stopped occupations by domination by the original
conservative law.

## PEA8. Relation to the unrestricted problem

The original factorization obstruction HFA4 is unchanged: a uniformly
elliptic family may have R_H tending to infinity. PEA's choice of delta
then need not remain positive. Nor does this proof control a general
mark-dependent remainder merely because it is small under the finite
Levy weight (1 wedge |w|^2)nu. The exact diagonal coefficient-information
problem remains.

This result improves the analytic output for scalar, finite-rank and
bounded-Hilbert-factor laws, including arbitrary physical-time dependence.
It is an actual-law integrability theorem, not an assertion that every
Borel backward semigroup function is classical. The exact full-kernel
Holder target and its sharp-family positive-age communication obligation
remain unresolved.
