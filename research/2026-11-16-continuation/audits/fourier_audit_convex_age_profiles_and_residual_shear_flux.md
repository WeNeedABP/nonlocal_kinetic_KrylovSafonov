# Audit of convex age profiles and the residual shear flux

Date: 2026-11-16 UTC. Reviewer: `/root/fourier_extension`.

CANDIDATE_VERSION: CAP v1,
`research/2026-11-16-continuation/notes/native_convex_age_profiles_and_residual_shear_flux.md`,
Git blob `3cc6a19cd1c4e4781da03a492b925853fb9af1dd`.

VERDICT: **CHECKED / NO_GAP_FOUND in the stated auxiliary-family and
finite-rate identity scope.** No terminal-prior or reference-current
gate is closed by this result.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker written mathematical
reconstruction, not blinded external review or formal verification.
I previously audited OAH, HEB and LBE and authored EOF. The candidate
author and I had discussed the exponential-offset prior distinction
and the author told me the proposed convex-family extension before
this frozen version was supplied. I did not author CAP's convexity
calculation or its clock/exit identity. I read the complete frozen
candidate and reread the precise OAH profile, mass and tail statements.

## 1. Positive hinge superposition

A finite convex function on the whole real line which vanishes on
the negative half-line and is nonnegative has finite nonnegative
right slope a0 at zero. Its distributional second derivative on
(0,infinity) is a positive locally finite measure, and integration
of that derivative gives exactly

    psi(e)=a0 e_+ + int_(l>0) (e-l)_+ mu(dl).

An atom at zero may equivalently be absorbed into a0. This is the
representation used in CAP1. OAH8's lower-bound constant is uniform
in the hinge location l. At a positive physical cutoff, write the
generator as its nonnegative receiving integral minus its finite
outgoing rate times the present value. The assumed finite receiving
tail allows the positive integrals to be evaluated by Tonelli, and
the outgoing term is finite because the displayed representation
equals the finite value psi(e). Integration of OAH8 therefore gives
CAP1 with no derivative norm of psi in the constant. The same ground
conjugation identity as OAH10 applies after this integration.

## 2. The transformed age profile

At fixed live time r, put L=B-r>0. The change of variables
xi=(T-r)e has dT=dxi/e and B-T=(Le-xi)/e. Consequently

    pi(e)(B-T)w(T-r)dT
      =chi(e)(Le-xi)w(xi/e) de dxi

on e>xi/L. This checks both the factor L and the argument of w in
CAP3. For e>l=xi/L, direct differentiation of
(e-l)w(xi/e) gives

    psi''(e)=-2 xi l e^(-3)w'(xi/e)
                +xi^2(e-l)e^(-4)w''(xi/e).

Both terms are nonnegative under CAP2. The value is zero at the
hinge and the right derivative there is w(L)>0, so extension by
zero is convex, including its nonnegative derivative jump. Only
arguments xi/e in (0,L) occur. At xi=0 the limiting expression is
w(0)e_+. Thus no values of w outside its stated interval are needed.

Since 0<w(xi/e)<=w(0), this profile grows at most linearly. The
original OAH receiving-tail condition remains sufficient at each
fixed w. A=chi C_r/g(v) has the same relative derivative bounds as
before. CAP5 consequently retains OAH's constant even when w(0),
the derivatives of w, or their ratios are large. This uniform
collision constant is not a uniform bound on the total live or
terminal masses.

The power profile (tau+epsilon)^(-p), p>0, has the stated signs of
its first two derivatives and is finite at zero for each epsilon>0.
All source-to-anchor paths remain the original true intervals. On
the old compact late-anchor interval w has a positive minimum, so
the common source floor survives with a w-dependent positive factor.
At the true terminal face the factor is exactly w(0). The fine-face
bound and the bounded-shear-then-full-tail limit from OAH therefore
apply for fixed w, with this factor retained.

## 3. Full tails and finite measures

The stronger auxiliary choice p_chi>4+sigma is sufficient for the
extra shear moment: e*pi(e)=e^3 chi(e)1_(e>0) is bounded by a constant
times the same fixed positive stable density used in OAH4. The
stable convolution/ground-ratio estimate therefore gives

    sup_v int e*pi(e)g(v+e)/g(v) de < infinity.

This uses convolution domination, not the cruder supremum of the
pointwise ground ratio. Together with the uniform bounds on C_r(e),
the bounded time interval and finite w,w', this makes all vectors in
CAP8--CAP11 finite at a fixed positive physical cutoff. The stronger
tail is a permissible choice of auxiliary sampling; it is not an
assumption on the physical collision kernel.

## 4. Distributional signs and entropy chain

For a smooth compactly supported test phi(y,z), differentiating
phi(x-tau e,v+e) gives -e partial_y phi. This is precisely the
distributional derivative partial_y n^(tau,1), proving CAP9 with
the displayed sign. With a(tau)=(L-tau)w(tau), integration by parts
gives

    partial_y G^(w,1)
      =[a(tau)n^tau]_0^L-int_0^L a'(tau)n^tau d tau
      =-Lw(0)n^0+K^w+C^w.

The upper anchor contributes zero because a(L)=0; the lower endpoint
is the true exit. Rearrangement is exactly CAP11. The time derivative
of the running weight at fixed T is -w'(T-r), so the positive clock
vector in CAP8 has the same sign as the last term in this identity.

At each finite-rate stage LBE's finite-history source Jacobian gives
the required densities. Its determinant does not change when a
positive scalar weight or an extra factor e is inserted. The
distributional right-hand side in CAP11 is L1; hence G^(w,1) has an
L1 weak derivative in y. Substituting clock minus exit into the live
entropy chain gives precisely

    R'=BirthScore+Collision+F-KScore.

The scores are nonnegative and bounded, so KScore>=0, whereas the
actual-row adjoint gives Collision>=-C R. No sign is available for
F from those statements.

The clipped homogeneous entropy is globally Lipschitz on the
nonnegative cone. Its Sobolev chain rule for the vector G^(w,1),
followed by integration in y, gives

    sum_i int gamma_i(ptilde) partial_y G_i^(w,1)=0.

The composition and its derivative are integrable; a cutoff tending
to one justifies the zero total derivative. Subtraction yields CAP13.
The posterior ptilde is formed from the e-weighted vector, so its
replacement by the posterior of G^w would require an additional
conditional-independence property not supplied by auxiliary source
sampling.

## 5. Scope and remaining obligations

The claimed family is legal at each fixed w and the collision
constant is uniform throughout the convex family. The source floor,
exit entropy payment, total masses and prior trace comparison need
not have a useful common normalization as epsilon decreases. In
particular the power family has true exit multiplier epsilon^(-p).
Fixed-stage convergence of offset densities supplies no estimate
for that multiplier through the native limits. The exact residual
flux F and the nonnegative KScore remain unpaid in CAP12.

The result therefore broadens the available anchor profiles and
records the precise obstruction to using age concentration alone.
It does not prove an unrestricted regularity theorem or close the
live-to-terminal prior comparison.

Supporting proof versions checked in this audit or the reviewer's
earlier version-bound audits: OAH v1
`eb2dc051f52601f84d0b8ad0976a5fc6f3d34f87`; LBE v1
`be9aeab9a924aa015c31f7709c6ef603f539b709`; EOF v1
`a9bcac2906cf4ad89a264219455fe46eadf9b477`.
