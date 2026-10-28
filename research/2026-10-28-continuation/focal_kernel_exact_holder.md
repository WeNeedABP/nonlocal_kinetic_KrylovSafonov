# Exact Holder estimate for kernels depending on a free focal coordinate

Date: 2026-10-28. Author: `/root`.
Status: complete proper-class candidate; independent audit requested.
This uses the separately audited NDF/XIH and original sharp-failure
reduction. It does not settle arbitrary spacetime/velocity dependence.

## FPH1. Precise statement

Retain the complete authoritative target in `../../launch_message.txt`,
including the original classical convention, exterior data, bounded
source, domains and Euclidean Holder conclusion. Add this hypothesis:
for some scalar focal time tau in R and a Borel increment kernel kappa,

    K(t,x,v,v+w)=kappa(t, x+(tau-t)v, w)                 (FPH1.1)

almost everywhere at equation bases and increments. The same stable
bounds and increment evenness hold. Then the exact target estimate
holds, with positive exponent and constant depending only on
d,s,lambda,Lambda, uniformly in tau and kappa.

Both arguments of kappa, time and the d-dimensional focal coordinate,
may be arbitrary measurable. There is no separate additional dependence
on v outside that coordinate. The scalar tau is shared by all spatial
directions. All d>=1 and sigma=2s in (0,2) are allowed. The conclusion
is qualitative and does not provide a numerical exponent.

This concerns the COEFFICIENT class. It is distinct from an earlier
theorem for solutions factoring through an affine phase. A possible
singular forward marginal at the particular focal time is not excluded
by the proof below and is not a contradiction to this backward estimate.

## FPH2. Preserve the original class before taking limits

Under the kinetic/Galilean substitution

    t=t0+r^sigma t',
    x=x0+r^(1+sigma)x'+r^sigma t'v0,   v=v0+r v',

the focal argument becomes

    x0+(tau-t0)v0
       +r^(1+sigma)[x'+((tau-t0)/r^sigma-t')v'].

Thus the class is invariant, with new focal parameter
`tau'=(tau-t0)/r^sigma`. The original Borel kappa absorbs the constant
translation and scalar dilation. A hypothetical structural failure can
therefore be passed through STF, STE, DSC and ROR while retaining the
original focal-class coefficients at each raw classical stage.

Extend the coefficient only as a function of (t,z,w), where
z=x+(tau-t)v, using the fixed even baseline outside the image of the
needed stopped equation region. Repair stable/evenness exceptions in
these variables. Do not repair a joint equation/source exceptional set
by a separately x-dependent coefficient change. TBI's finite-stage
phase absolute continuity pays the latter exceptional sets. ROR's
function cutoff and small-increment baseline replacement are unchanged;
choose the latter cutoff after the individual compact velocity Hessian
norm. Both operations on the coefficient preserve (FPH1.1).

Split the ONE original finite even channel J before the ROR limit,
retain its count, and remove it by XIH4's exact no-count likelihood.
The raw residual density `K^delta-J(w)` still has the focal form and
the same uniform residual stable lower bound. The marked-channel
argument gives Q_(alpha,j) converging to the designated Q_alpha, and
the LSP passage gives the final actual law Q with nontrivial initial
tag I satisfying

    I=chi(t,X_t),                 dt times Q almost everywhere.

Choose a raw diagonal Q_n converging to this SAME final Q on a fixed
positive time horizon. Only these raw laws are asserted to have the
focal coefficient class and literal finite-interlacing Markov dynamics.
Denote their focal parameters by tau_n. Passing to a subsequence,
tau_n converges to a finite tau_*, or |tau_n| tends to infinity.

The backward realization X'=-V is reduced to X'=V by Vbar=-V.
Its elapsed-time focal argument is X+(tau+t)V, hence becomes
X+(-tau-t)Vbar. The transformed coefficient still has (FPH1.1), now
with focal parameter -tau and the harmless increment sign change.
We use X'=V henceforth.

## FPH3. Exact projective straightening on a safe time interval

Fix t0<t1 inside the final law's time horizon. If tau_* is finite,
choose the closed interval [t0,t1] at positive distance from tau_*.
If |tau_n| tends to infinity, any fixed interior interval suffices.
For all sufficiently large n put

    a_n(t)=(tau_n-t)/(tau_n-t0),
    beta_n(t)=integral_(t0)^t a_n(r)^(-2) dr,
    Y_n(t)=X_n(t)/a_n(t),
    W_n(t)=a_n(t)V_n(t)+X_n(t)/(tau_n-t0).

The a_n are positive and bounded above and below on this interval,
uniformly in n. Their derivatives are bounded there. For finite tau_*
they converge smoothly to the analogous a_*,beta_*; in the divergent
case a_n tends smoothly to 1 and beta_n(t) to t-t0.

The identities are pathwise, including actual velocity jumps:

    dW_n=a_n(t)dV_n,
    dY_n/dt=a_n(t)^(-2) W_n,
    dY_n/d beta_n=W_n.                                (FPH3.1)

In particular the velocity has no new drift. The cancellation in the
first identity uses a_n'=-1/(tau_n-t0) and X'=V. Its jump is
Delta W_n=a_n(t)Delta V_n. Deterministic time substitution gives the
transformed residual kernel, with z the W increment,

    ell_n(beta,W,z)
      =a_n(t)^(2-d)
          [kappa_n(t,(tau_n-t0)W,z/a_n(t))-J(z/a_n(t))],
          t=beta_n^(-1)(beta),                         (FPH3.2)

where kappa_n includes the small-increment replacement. Equation
FPH3.2 depends on beta, W and z, and is independent of Y. It is even
in z, and its stable comparison constants are the original residual
constants multiplied by a_n(t)^(2+sigma). They are uniform on the
chosen interval. There is no source-receiver symmetry requirement.

The symmetric truncation drift remains zero: every deterministic
linear image here is a scalar multiplication, and the difference of
two centered truncation conventions integrates an odd increment
against an even density. No continuous martingale part is created.

## FPH4. The Markov assertion needed by NDF is literal before the limit

This assertion does not follow merely from a formal generator identity
for an arbitrary weak realization. Use the original finite-interlacing
construction. On the selected interval its additive small-jump driver
becomes a deterministic-time-dependent additive driver under W and
beta. Its cutoff radius is a_n(t)delta_n. Its finite proposal rate
stays finite for each n, uniformly on that time interval. At a proposal,
the transformed acceptance is a Borel function of beta,W,z alone,
because the original focal coordinate equals `(tau_n-t0)W`.

Thus the recursive transformed W is a consistent strong Markov velocity
family independent of Y, with exactly the kernel (FPH3.2). The same
family is used for both tags and every initial position. There is no
claim that the transformed limiting law must remain Markov.

Choose any fixed t in (t0,t1). Conditional on the full raw state and
initial tag at t0, NDF applies over the deterministic positive elapsed
clock length beta_n(t). An arbitrary initial W and Y cause no loss,
because NDF's bound is uniform over starting velocities and the initial
position contributes only a unit Fourier factor. Hence

    |E_Qn[1_(I=i) exp(i xi dot Y_n(t))]|
        <=C exp(-c beta_n(t)|xi|^(sigma/(1+sigma)))     (FPH4.1)

for either tag i, with constants uniform in n. No conditioning on a
future event, phase-density bound, or stopping at a velocity boundary
is needed in this particular projective argument.

## FPH5. Pass to the exact tagged spatial laws and contradict visibility

The limiting X has continuous paths, so X_n(t) converges in law to X(t)
at every deterministic time. Since a_n(t) tends to a positive a_*(t),
the tagged Y_n(t) converge to X(t)/a_*(t); in the divergent case this
is just X(t). The elapsed clock lengths have a positive lower bound
on compact time subintervals of (t0,t1]. The integrable Fourier
majorant in FPH4.1 consequently passes to these actual limiting tagged
laws. Fourier inversion gives smooth spatial densities for both tags
at every t in (t0,t1]. Multiplication by the nonzero scalar a_*(t)
preserves this conclusion for X(t) itself.

At almost every such time LSP makes the two tagged spatial measures
mutually singular. TFS, applied under either positive initial tag of
the conservative actual law Q, gives full spatial support at every
positive deterministic time. Two continuous nonnegative densities of
positive mass and full support cannot be mutually singular: a ball
where one is positive has positive mass for the other, hence a smaller
open ball where both are positive. This is the required contradiction.

Both finite and divergent focal-parameter subsequences are impossible.
The sharp-failure and temporal bridge therefore return the structural
estimate in FPH1, uniformly in the original tau. The choice of a safe
interval may depend on the finite limiting focal time; qualitative
compactness only needs a contradiction on one such interval. Nothing
requires regularity of the forward law AT that focal time.

## FPH6. Dependencies and remaining scope

The full reduction sources and hashes are recorded in XIH7. The new
analytic input is NDF, source
`0f184cb691962419934f90accfa723bed27e1a36`, with its independent and
root audits. The marked residual-law interface is XIH4, source
`94d5aba1342b871016686e06c4137afea11b685e`, independently audited in
`position_independent_exact_holder_counter_audit.md`,
`c7f67091f5850bac927673bf26b7548d2c4cdea8`.

The unrestricted target allows kernel dependence separately on every
t,x,v and is not covered by FPH1. Matrix-valued focal times, additional
independent velocity arguments, or arbitrary nonlinear moving phases
are not asserted here. The new class includes the free-focal singular
forward constructions only when their coefficients have precisely
the form (FPH1.1); it does not turn those constructions into regularity
counterexamples.
