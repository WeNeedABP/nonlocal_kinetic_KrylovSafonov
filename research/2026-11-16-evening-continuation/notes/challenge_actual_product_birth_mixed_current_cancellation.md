# Actual product births can cancel the complete mixed pressure current

Date: 16 November 2026. Author: `/root/challenge_geometry`.
Abbreviation: **APC**, version 1.
Status: proved actual-law calibration; author checked; independent audit
requested. This is not a target counterexample or a native limiting sequence.

BWT proves uniform weak transfer of the COMPLETE mixed current

    Ccal = J_I partial_x b + J_beta partial_x u.

It does not transfer its two summands separately. This note tests whether
scalar convexity or literal fresh product velocities give the missing
one-sided separation. In an actual full stable kinetic law, with native
Student product births and the original endpoint ground, the two summands
have opposite signs and can cancel exactly. The calibration can use a
smooth birth-time density and a fixed positive observation blur. It retains
the literal repeated product subchannel of the original physical row.

The result rules out an automatic sign inference or an inference from one
signed weak pairing. It does not rule out a quantitative estimate using
the additional native vanishing-work, same-field or same-decoder premises.

## APC1. The unchanged original row and its literal product channel

Fix 0<sigma<2 and a positive constant lambda_0. Let L be the symmetric
one-dimensional sigma-stable Levy process with Levy density

    lambda_0 |w|^(-1-sigma) dw.

For each genuine birth, independently draw its initial velocity V_0 from

    r(v)=c_r <v>^(-1-sigma),

and evolve the ORIGINAL process

    V_t=V_0+L_t,
    X_t=X_0+tV_0+integral_0^t L_s ds.                    (APC1)

The same construction after a birth time b uses the age t-b. Every
physical jump is retained. The row is increment-even and satisfies the
full target stable bounds with lambda=Lambda=lambda_0. No process on
a cutoff row or a replacement posterior is used.

Set the native ground g(v)=epsilon_0 r(v), with epsilon_0>0 small enough
that

    g(v)r(z) <= lambda_0 |z-v|^(-1-sigma)                (APC2)

for all z!=v. Indeed |z-v|/(<z><v>)<=2 gives APC2 whenever
epsilon_0 c_r^2 2^(1+sigma)<=lambda_0. One may therefore mark a literal
subchannel of the unchanged stable jumps whose original receiving rate
is

    g(v) r(z) dz.

Its original total rate is g(v), and its receiver is the genuine Student
law r, independently of the immutable color. The complementary original
row is retained. Algebraically, in the conservative ground generator this
channel is the constant-rate reset

    R F = a_* [integral eta(z)F(z)dz - F(v)],
    a_*=integral g(z)r(z)dz,
    eta(z)=g(z)r(z)/a_*.

As in BWT7, the ORIGINAL endpoint-weighted channel also has its potential
a_*-g(v). It is not discarded, and no assertion that this raw weighted
channel preserves mass is made. All calculations below use directly
the original process APC1 and the single endpoint weight g(V_t).

The probability density eta is even, smooth, strictly decreasing on
(0,infinity), and has finite first absolute moment for every sigma>0.
Moreover eta'(0)=0 and eta''(0)<0. Explicitly it is a normalized multiple
of <v>^(-2-2sigma).

## APC2. Product-born two colors and the observed current

Choose an even C-infinity probability density P, supported in [-K,K],
positive near zero, with P(0)>0 and P'(z)<0 whenever 0<z<K. For a>0 set

    P_a(z)=a^(-1/2)P(z/sqrt(a)).

For a small scale h>0, a birth draws Z with density P_a and sets

    X_0=hZ,       I=1_{Z>0},       V_0 independent with law r.

Thus each color is a literal spatial-times-velocity product birth, has
mass one half, and is supported in a compact spatial set. The color
boundary is Borel; no differentiability of its indicator is assumed.
For a in a fixed compact interval all these birth positions share one
compact set. Their velocities retain the full Student tails.

At physical time t>0 observe Y=X_t+epsilon G with an independent standard
Gaussian G and one fixed epsilon>0. All posterior quantities use the
original weighted measure E[g(V_t) . ]. Write

    p(y)=density of E[g(V_t) 1_{Y in dy}],
    u(y)=E_mu[I | Y=y],             b(y)=E_mu[beta(V_t) | Y=y],
    beta(v)=arctan(v),
    J_I=p Cov_mu(V_t,I | Y=y),
    J_beta=p Cov_mu(V_t,beta(V_t) | Y=y).                (APC3)

The physical covariance fluxes are finite without an original velocity
first moment: |v|g(v) is bounded. For the displayed smooth example all
spatial derivatives exist, and p is strictly positive. We prove that
there are FIXED h>0, epsilon>0 and a such that at time t=h, output y=0,

    J_beta partial_y u >0,
    J_I partial_y b <0,
    J_I partial_y b + J_beta partial_y u =0.             (APC4)

We also prove a version with a smooth positive-time birth strip and
an exact vanishing weak pairing on a fixed spacetime rectangle.

## APC3. Free normalized model and the sign change

First calculate the zero-noise normalized model

    q=Z+V_0,

with the same original initial law and endpoint weight g(V_0). Its
normalized weighted receiver is eta. The common positive factor a_*
does not affect posterior ratios or any signs.

At q=0 the posterior velocity density is

    f_a(v)=P_a(v)eta(v)/p_a,
    p_a=integral P_a(v)eta(v)dv>0.

Here I=1_{V_0<0}. Symmetry gives u(0)=1/2, b(0)=0 and E[V_0|q=0]=0.
Set

    M_a=integral |v| f_a(v)dv>0,
    c_a=integral v beta(v) f_a(v)dv>0.

Then J_I/p=-M_a/2 and J_beta/p=c_a. Direct differentiation gives

    B_a := partial_q b(0)
        = -[integral beta(v)P_a'(v)eta(v)dv]/p_a >0,

    U_a := partial_q u(0)
        = -[integral_0^infinity P_a(z)eta'(z)dz]/p_a >0. (APC5)

For the color derivative, use the expression
integral_0^infinity P_a(z)eta(q-z)dz. Its derivative acts on eta,
not on the discontinuous color indicator. For b, the change of variable
v=q-z gives the expression in APC5. Evenness makes p'(0)=0.

The sign of the complete mixed current, divided by its positive mass,
is consequently the sign of

    G(a) = -(M_a/2) B_a + c_a U_a.                      (APC6)

For small a, writing v=sqrt(a)z gives

    p_a -> eta(0),
    M_a/sqrt(a) -> integral |z|P(z)dz >0,
    c_a/a -> integral z^2P(z)dz >0,
    B_a -> 1,
    U_a = O(sqrt(a)).                                  (APC7)

The identity for B_a uses -integral zP'(z)dz=1 and beta'(0)=1.
The last bound follows from eta'(0)=0 and smoothness. Thus G(a)<0
for all sufficiently small positive a: its negative term has order
sqrt(a), while its positive term has order a^(3/2).

For large a, bounded convergence and the finite first moment of eta give

    sqrt(a) p_a -> P(0),
    M_a -> integral |v|eta(v)dv,
    c_a -> c_infinity=integral v beta(v)eta(v)dv>0,
    U_a -> eta(0),
    0<B_a<=C/sqrt(a) ->0.                              (APC8)

For U_a, use the integrable nonnegative function -eta' on (0,infinity)
and integral_0^infinity(-eta')=eta(0). For B_a use
||P_a'||_infinity<=C/a and boundedness of beta. Therefore
G(a)->c_infinity eta(0)>0. All quantities are continuous for a>0.

Choose finite 0<a_-<a_+ with G(a_-)<0<G(a_+). On the compact interval
[a_-,a_+] the four factors M_a,c_a,B_a,U_a are strictly positive and
have positive minima. In the free model continuity gives an a between
them with exact cancellation and both summands nonzero.

## APC4. Passage to one fixed positive age in the full stable law

The free model only determines robust endpoint signs. We now transfer
those strict signs, and then use continuity in a to obtain an EXACT
identity in the actual full-row law.

Stable scaling gives the joint equality in distribution

    (h^(-1)integral_0^h L_s ds, L_h)
                = h^(1/sigma) (A,B),                     (APC9)

where (A,B)=(integral_0^1 L_s ds,L_1) has its actual joint law. No
independence between A and B is assumed. At t=h, q=Y/h is therefore

    q=Z+V_0+N_h+eG,
    V_h=V_0+M_h,
    (N_h,M_h)=h^(1/sigma)(A,B),       e=epsilon/h.       (APC10)

Let F be any of 1, beta, v, or v beta, and define

    H_F(v;M)=r(v)g(v+M)F(v+M).

For total and color moments, the normalized observed density is

    E_noise integral_E P_a(z)
                 H_F(q-z-N_h-eG;M_h) dz,                 (APC11)

where E is R or (0,infinity). Differentiate in q by differentiating
H_F in its first argument. For all four F, the functions gF and their
first two derivatives are bounded. The same is true for r and its first
two derivatives. Consequently H_F, its first v derivative, and their
first derivatives in the shifts v and M are bounded uniformly in v,M.

As h->0 and e->0, (N_h,M_h,eG)->0 in probability. Bounded convergence,
or the bound by C min(1,|N_h|+|M_h|+|eG|), therefore proves that all the
moments APC11 and their FIRST q derivatives converge to the free moments,
uniformly in q and uniformly in a in [a_-,a_+]. This argument needs no
moment of the stable pair and differentiates no Borel color boundary.

The total free density has a positive lower bound on a neighborhood of
q=0, uniformly on that parameter interval. Quotient formation therefore
preserves local uniform C1 convergence. The normalized covariance
fluxes and the two normalized spatial derivatives in APC5 converge too.

Reflection symmetry of the actual joint stable noise and Gaussian noise
retains u(0)=1/2, b(0)=0, and E_mu[V_h|Y=0]=0. For sufficiently small
FIXED h>0 and then sufficiently small FIXED e>0, all four component signs
in APC4 hold uniformly over the parameter interval. At a_- the complete
current is strictly negative; at a_+ it is strictly positive. The actual
moments are continuous in a. The intermediate value theorem now gives
a fixed a=a_(h,e) for which APC4 holds EXACTLY in the original full stable
law, with the fixed positive physical blur epsilon=he.

Converting back from q to physical y does not change signs or cancellation:
p(y)=h^(-1) pbar(q), J(y)=h^(-1) Jbar(q), and each mean derivative gains
another factor h^(-1). Both current summands gain the same factor h^(-2).

## APC5. Smooth birth-time density and a weak-pairing version

The argument is not dependent on an atomic initial-time face. Start a
genuine source with a smooth probability birth-time density supported
in (-kappa h,0). At each such time use exactly the same product law

    X_birth=hZ,      V_birth distributed as r,
    I=1_{Z>0},

and fresh independent original stable increments. Evaluate at time h.
All birth ages lie in [h,(1+kappa)h]. In the normalized formula APC11,
if c=(h-birth_time)/h, replace v=q-z-N-eG by

    v=(q-z-N-eG)/c,

include the Jacobian 1/c, and use the actual age-scaled stable pair.
For the q derivative there is the additional factor 1/c. The same
bounded-derivative argument proves continuity of all required moments
as kappa->0, uniformly in a on the compact interval. Hence sufficiently
small fixed kappa>0 preserves every strict endpoint and component sign.
Another application of continuity in a gives APC4 for this smooth
birth-time source as well. A time translation places the source inside
any desired positive time interval. All observations are after its end.

There is also an exact distributional-pairing calibration. Fix one of the
small positive h,e,kappa choices. By continuity in time and space there
is a common spacetime rectangle around (h,0), after all births, on which

    J_beta partial_y u >0,       J_I partial_y b <0

for every a in [a_-,a_+]. Shrink the rectangle if necessary so that the
complete current is negative throughout it at a_- and positive throughout
it at a_+. Choose one nonzero nonnegative smooth compactly supported test
psi on this fixed rectangle. Its normalization can satisfy the BWT weak
test class. The function

    a -> integral psi [J_I partial_y b+J_beta partial_y u]

is continuous and has opposite strict signs at the endpoints. Therefore
for some parameter (possibly different from the pointwise root),

    integral psi [J_I partial_y b+J_beta partial_y u] =0,
    integral psi J_beta partial_y u >0,
    integral psi J_I partial_y b <0.                       (APC12)

This uses one fixed positive test and actual source dynamics, not a
posterior-dependent multiplier. APC12 does not say the entire weak norm
of the complete current is zero, nor does it realize a native sequence
with that weak norm tending to zero.

## APC6. What scalar convexity can and cannot extract

For the two posterior means m=(u,b), the transport term in a smooth
scalar entropy identity has the Hessian contraction

    eta_uu(m) J_I partial_x u
      +eta_ub(m)[J_I partial_x b+J_beta partial_x u]
      +eta_bb(m) J_beta partial_x b.                      (APC13)

The symmetry eta_ub=eta_bu forces the two mixed terms to have the same
coefficient. Convexity alone cannot keep the second and delete the first.
The APC4 law makes the mixed bracket zero while its second summand is
strictly positive. At that same point the symmetric transport matrix is

    S = (J tensor partial_x m + partial_x m tensor J)/2
      = diag(J_I partial_x u, J_beta partial_x b),

whose first diagonal entry is strictly negative and whose second is
strictly positive. Thus contraction with a positive semidefinite Hessian
does not have a universal sign either. In general

    det(S) = -(J_I partial_x b-J_beta partial_x u)^2/4.

Positive jump Bregman sources for convex functions remain positive.
They do not turn a signed polarization or APC13 into a positive bound
on J_beta partial_x u alone. The literal conservative product reset also
has zero instantaneous action on every functional of the two spatial
color masses, as BWT7 computes exactly; its genuine fresh beta variance
belongs to the separate beta-pressure equation.

The remaining native possibility must consequently use an additional
estimate: for example absolute control of the companion carrier term,
a compensated compactness estimate with its exact multiplier cost, or a
coupled functional retaining the diagonal currents and the positive
velocity source. APC does not exclude any such argument.

## APC7. Scope and remaining obligation

The calibration has a full admissible original row, full tails, genuine
product birth laws, both colors, the same original endpoint weight, a
literal repeated product subchannel, positive age, and positive spatial
blur. All spatial birth supports fit a fixed compact set after fixing
the finite parameter interval and small h. No arbitrary snapshot is
substituted for the current law.

It does NOT give exact spatial bit readability at positive age. It does
NOT supply a same-native harmonic U with fidelity and full-mark work
tending to zero on a fixed prereward strip. It does NOT defeat any
Holder exponent for a classical solution. Its conclusion is precisely
that scalar convexity/reset positivity and a complete signed mixed
current, without another native estimate, do not separate the desired
positive carrier term from its actual transport companion.

## Sources and provenance

- BWT v1, `challenge_two_color_pressure_and_uniform_native_weak_current_transfer.md`,
  blob `3c8efae762f1364800c55472b0080414348be039`: complete-current identities,
  exact original weighted source terms, fixed weak-test class, and literal
  reset/potential accounting.
- BPA v2, `challenge_full_tail_bounded_coordinate_pressure_anomaly.md`,
  blob `ab4a901b59b43e2b6a51d6d3433ecdd8a5466f4a`: bounded-coordinate full-tail
  pressure identities and boundedness of the grounded physical flux.

The cancellation calculation and its fixed positive-age realization are
derived here from the explicit stable original law. They require no
unverified external kernel estimate, no regularity theorem for arbitrary
measurable coefficients, and no conditional independence of the stable
position and velocity increments.
