# Moving-frame outflow modulus and all-order Riccati Liouville theorem

Date: 2026-10-28. Author: `/root/counterexample_probe`.
Status: written proof; root reconstructed the moving-frame algebra;
independent proof and primary-source audit requested.

Dependencies: RRM actual realization, REX explosion and optional
stopping, ROS all-order overshoot estimate, and the exact primary
parabolic regularity interface recorded below. This is an auxiliary
one-dimensional profile theorem, not the unrestricted kinetic target.

## MFO1. Statement

Fix 0<sigma<2, a>0 and 0<lambda<=Lambda. Every bounded C2 function
F:R->R satisfying the centered stable Pucci sandwich

       M^-F(z)<=-a z^2 F'(z)<=M^+F(z)             for all z          (MFO1.1)

is constant. No endpoint trace, monotonicity, global derivative bound,
or uniform continuity at infinity is assumed.

For sigma<1 this follows from REX8 plus RRM. The new point here is a
uniform polynomial outflow modulus for 1<=sigma<2. It includes the
critical order sigma=1 and makes the escaping-extrema argument EEX
unnecessary for this particular conclusion. EEX remains a valid
independent route for superunit orders.

## MFO2. Following the backward Riccati flow

Assume 1<=sigma<2. Put

       c=min{1,1/(4a)},       T_R=c/R,       h_R=T_R^(1/sigma),
       xi_R(t)=R/(1+a c t),                 -1<=t<=0.

For R>=1, the denominator is at least 3/4. Thus

       R<=xi_R(t)<=4R/3,       xi_R'(t)=-T_R a xi_R(t)^2.

Define a genuinely time-dependent function on the full receiving line:

       u_R(t,y)=F(xi_R(t)+h_R y).

It is bounded by ||F||_infinity globally in y and uniformly in t.
The centered extremals scale exactly as

       M^+/-u_R(t,y)=h_R^sigma M^+/-F(xi_R(t)+h_R y).

Since h_R^sigma=T_R, multiplication of (MFO1.1) by T_R gives

       M^-u_R <= (u_R)_t-d_R(t,y)(u_R)_y <= M^+u_R,             (MFO2.1)

where

       d_R(t,y)=(T_R/h_R)
                  [a(xi_R(t)+h_R y)^2-a xi_R(t)^2]
                =2a T_R xi_R(t)y+a T_R h_R y^2.               (MFO2.2)

This sign uses the BACKWARD flow. Indeed (u_R)_t=-T_R a xi_R^2 F',
and subtracting d_R(u_R)_y leaves -T_R a(xi_R+h_R y)^2 F'.

On [-1,0]x[-1,1], h_R<=1 and

       |d_R| <= (8/3)ac+ac <=11/12<1.                       (MFO2.3)

The drift outside the local cylinder is irrelevant to its local
equation; all nonlocal receivers are paid by the uniform bound on F.
No coefficient regularity is used. Each rescaled increment multiplier
is still even and remains between the same lambda and Lambda.

## MFO3. Exact external regularity interface

Primary source: H. Chang-Lara and G. Davila,
*Holder estimates for non-local parabolic equations with critical drift*,
arXiv:1408.0676v1 (4 August 2014),
https://arxiv.org/pdf/1408.0676 . Definition 2.3 is on PDF page 5;
Corollary 7.1 is on PDF page 37. These sections were inspected directly,
and a separate auditor also fetched the primary source for EEX.

The corollary gives local parabolic Holder bounds for a bounded
function satisfying the two extremal inequalities for its class
L_0^sigma(lambda_*,Lambda_*,beta), for 1<=sigma<2. Its right-hand side
here is zero. The needed time-integrated weighted receiving norm is
bounded uniformly by ||F||_infinity, since its stable weight is
integrable. The corollary does not require increment derivatives or
continuity of the coefficient in its source variable.

Its normalization has a factor 2-sigma in front of the jump integral.
Use lambda_*=lambda/(2-sigma), Lambda_*=Lambda/(2-sigma). Evenness
makes the annular first moment exactly zero. By (MFO2.3), each local
drift is at most 1, and so meets Definition 2.3 with beta=1 because
r^(sigma-1)<=1 for 0<r<1. Enlarging the even subclass to the source's
full class preserves both extremal inequalities:

       (u_R)_t-M^+_(L_0)u_R<=0,
       (u_R)_t-M^-_(L_0)u_R>=0.

Thus the corollary applies on (-1,0]x(-1,1), with constants independent
of R. In particular, for some alpha>0 and C<infinity depending only
on sigma,lambda,Lambda,

       |F(R+eta)-F(R)|
          <= C||F||_infinity (|eta|/h_R)^alpha,
                       |eta|<=h_R/2.                       (MFO3.1)

The value t=0 belongs to the source's closed terminal time interval.
All equations above are classical locally, so there is no additional
viscosity approximation step for u_R.

This is the extra fact missing from a purely stationary rescaling.
It is ordinary parabolic regularity after a moving translation;
it does not assume the sought kinetic estimate.

## MFO4. Insert the modulus into the actual outflow estimate

RRM supplies an actual stable-comparable realization from each finite
starting point z, with F(Z) a bounded local martingale. REX gives
finite explosion only to +infinity, hence the finite level stops
tau_R=inf{t:Z_t>=R} are almost surely finite for R>z. Bounded optional
stopping gives

       F(z)=E_z F(Z_(tau_R)).

For every 0<ell<=R, split this expectation on
{R<=Z_(tau_R)<=R+ell} and its complement:

       |F(z)-F(R)| <=omega_F(R,ell)
          +2||F||_infinity P_z(Z_(tau_R)>R+ell).              (MFO4.1)

Use ell_R=R^(-2). Since 2>1/sigma, ell_R<=h_R/2 eventually, and
(MFO3.1) gives

       omega_F(R,ell_R)
          <= C||F||_infinity R^[-alpha(2-1/sigma)].          (MFO4.2)

For sigma=1, ROS gives

       P_z(Z_(tau_R)>R+ell_R)
          <= C[R^(-1)+R^(-2)(1+log(1+R^3))] ->0.           (MFO4.3)

For 1<sigma<2, the ROS admissibility requirement is eventually met:

       ell_R / R^[-2/(sigma-1)]
            =R^[2/(sigma-1)-2] ->infinity.

The bound becomes

       P_z(Z_(tau_R)>R+ell_R)
          <= C[R^(-sigma)+R^(-2)ell_R^(1-sigma)]
           = C[R^(-sigma)+R^[-2(2-sigma)]] ->0.             (MFO4.4)

The constants and the threshold for R are independent of F's local
derivatives. The condition z<R/2 in ROS holds eventually for every
fixed starting point z.

For any two finite starting points z_1,z_2, apply (MFO4.1)--(MFO4.4)
to both using the SAME deterministic level R. Let R tend to infinity.
Both differences from F(R) vanish, so F(z_1)=F(z_2). This proves
MFO1 for 1<=sigma<2 and, together with REX8/RRM, for all 0<sigma<2.

## Scope and consequences

The theorem excludes every bounded C2 degree-zero stationary front
f(x,v)=F(v/x^(1/(1+sigma))) on x>0 that satisfies the kinetic Pucci
inequalities with a bounded source down to x=0, through MKF's exact
profile reduction a=1/(1+sigma). The result does not require a trace
of F at either end. Its precise profile hypotheses are essential:
it is not a theorem about arbitrary t/x-dependent kinetic solutions.

No fixed-parameter counterexample to the unrestricted target has
been obtained. No novelty claim relative to existing restricted
stationary results is intended. MFO closes this explicit candidate
architecture and records the previously missing critical-order step.
