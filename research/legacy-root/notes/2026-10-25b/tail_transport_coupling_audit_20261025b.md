# Whole-note audit of tail transport and Gaussian subordination

Date: 2026-10-25. Reviewer: `/root/rank_spread/audit_fractional_rank`.
Verdict: **NO_GAP_FOUND** for TTC1--7 in their explicitly stated scope.
This is an independent LLM mathematical audit, not formal verification
or external expert certification. No projected occupation estimate or
resolution of the original Holder target is certified.

## TTA1. Frozen sources and review provenance

The whole reviewed candidate is `tail_transport_coupling_20261025b.md`,
Git blob `3b6ece9789691c29829dfffcb14e6fb679b1f8b0`. Its scalar velocity,
finite-cutoff, simultaneous-jump, and own-state qualifications are material.

Before reading the candidate I independently reconstructed the proposed
tail-map/subordination mechanism from the author's short task description.
That derivation is `tail_transport_subordination_check_20261025b.md`, blob
`ea56b94fa344e4688c1fb3a08c8bfaac0879e117`. It gives explicit constants,
the soft cutoff density, compensation details, and the distinction between
finite-cutoff construction and infinite-activity identification. I then
read the whole TTC candidate, including its additional high-power angular
storage argument and conditional-iid/Jensen statement.

I previously read the exact original target in checkpoint.md and the FRS
source in full. During this review I reported the soft-cutoff/no-jump-atom
and infinite-activity qualifications, and checked TTC5 independently. The
review is therefore not blind. I did not modify the candidate. A separately
proposed small-q linear-baseline extension is not part of this verdict.

## TTA2. TTC1--2: maps, marginal consistency, and the actual process

The power-tail comparison gives precisely
`lambda^(1/sigma)r<=T_i(r)<=Lambda^(1/sigma)r`. Local absolute continuity
and differentiation of the inverse-tail identity give

    T_i'(r)=r^(-1-sigma)/K_i(T_i(r)),
    lambda^((1+sigma)/sigma)/Lambda <= T_i'(r)
      <= Lambda^((1+sigma)/sigma)/lambda.

Integrating these bounds, and using the odd extension at zero, proves
global bi-Lipschitz continuity. No derivative of K_i is assumed. The tail
definition also provides measurable/predictable versions in state
parameters. It pushes the positive and negative scalar stable Levy
measures exactly to K_i.

The substitution `u=w^2/(2q)` gives the coefficient
`2^(sigma/2)Gamma((1+sigma)/2)/sqrt(pi)` before multiplying by c_sigma,
so TTC1.3 has the correct normalization. The common clock above a has
rate `2c_sigma a^(-sigma/2)/sigma`. Finite event count and finite marks
give an actual nonexplosive recursive kinetic process, even when the
state rule is merely Borel. This construction is not predicated on
unproved convergence of an infinite-jump approximation.

The scalar cutoff formula TTC2.1 is the exact change-of-variables formula.
In particular the resulting K_i^a is a soft cutoff, bounded above by K_i,
and not a hard restriction on physical jump size. Centered Taylor
expansion at fixed q gives the uniform error
`C_sigma L^2 a^(1-sigma/2)||phi''||_infinity`. For a locally C2 test,
restrict to the velocity neighborhood where Taylor applies and bound the
remaining Gaussian tail by the bounded exterior norm; this gives the
claimed vanishing local error as well.

Symmetry gives zero truncated drift. It is unnecessary, and for some
sigma incorrect, to posit a finite large-jump first moment. At finite a
the ordinary bounded-test compound-Poisson generator is well defined.
For the formal uncut generator, bounded smooth tests are defined by the
centered or standard compensated formula; small-q integrability follows
from the O(q) centered increment.

## TTA3. TTC3--4: arbitrary inverse powers

For each frozen map, the heat convolution of
`T_i(sqrt(q)B_i(1))` has gradient equal to sqrt(q) times an average of
T_i'. This gives the stated volatility interval. The processes M_i have
zero cross variation and start at zero because the maps are odd. Passage
to the endpoint s=1 is justified in L2 by Lipschitz growth.

For U=P(V+M), R=(epsilon^2+|U|^2)^(1/2), and D=diag(a_i^2), Ito gives

    drift(R^(-gamma))
      =-(gamma/2)R^(-gamma-2)tr(PDP)
       +(gamma(gamma+2)/2)R^(-gamma-4)U^TDU.

The two bounds `tr(PDP)>=(N-1)l^2q` and
`U^TDU<=L^2q R^2` give TTC3.2 exactly. This calculation remains valid
for maps depending on the full joint pre-jump configuration, because
those maps stay frozen during the auxiliary interpolation.

Under TTC4.1, kappa_beta is at least `l^2(N-1)/2`. Since M is centered,
`E R_s^2<=R_0^2+NL^2qs`. Jensen for the negative power of R_s^2 therefore
gives TTC4.2 with its correct sign. Integrating q only over
`[R_0^2/N,2R_0^2/N]` produces a constant times
`N^(sigma/2)R_0^(-beta-sigma)`. The factor `(N-1)/N>=1/2` makes the
remaining constant independent of N. Contributions at every other q
are nonpositive, so discarding them is legitimate.

The cutoff condition `epsilon^2>=Na` really retains this annulus. Bounded
test Dynkin and Jensen in physical time then yield the scalar differential
inequality and TTC4.4 for arbitrary initial laws. No initial or terminal
velocity moment is used. The candidate correctly keeps the Na
regularization: at fixed a a deterministic equal-velocity initial state
has a positive no-event atom, so an unregularized inverse moment would be
false there.

## TTA4. TTC5: independent check of the new angular estimate

For `h=ell(PV)R^(-beta-1)` with `||ell||<=B`, direct differentiation gives
`||D^2h||<=C_beta B R^(-beta-2)`, uniformly in the centered dimension.
Under TTC5.1 the interpolation also makes `R^(-beta-2)` a nonnegative
supermartingale, since its kappa coefficient is positive.

Put `Q=R_0^2/N`. At q<=Q, Ito's formula for h and the covariance trace
bound give

    |E h(V+J(q))-h(V)|
      <=C_beta B NL^2 q integral_0^1 E R_s^(-beta-2)ds
      <=C_beta B NL^2 q R_0^(-beta-2).

At q>Q, `|h|<=B R^(-beta)` and the inverse-beta supermartingale give

    |E h(V+J(q))-h(V)|<=2B R_0^(-beta).

The small-q integral is proportional to

    N R_0^(-beta-2)Q^(1-sigma/2)
      =N^(sigma/2)R_0^(-beta-sigma),

and the large-q integral has exactly the same scaling. Both converge
because 0<sigma<2. This proves TTC5.2 for the simultaneous generator,
including restriction to q>=a. It does not rely on the single-block
radial-majorant argument and so has no beta<1 restriction.

For the spatial sign numerator, the linear-form norm is bounded by
`B_N=(N-1)sqrt(N)`. Positions do not jump. Thus the angular generator
bound is valid with positions frozen even under the coupled jump.
The stated choice of A makes F nonnegative and absorbs the angular
collision contribution using TTC4.3. Kinetic transport differentiates
only the S_delta factors and gives exactly minus twice the displayed
nonnegative crossing trace. There is no derivative of R under transport.

For fixed a and epsilon=sqrt(Na), F is globally bounded and its velocity
generator is bounded. Spatial derivatives are locally bounded, including
when eta_delta is not globally bounded. Compact localization, the
bounded-test stopped formula, nonnegative terminal storage, and Fatou
justify TTC5.4. The positive-age starting expectation is paid by TTC4.4
at the deterministic t_*. No inverse moment at the terminal stopping time
is inferred or needed. The estimate is for this new coupled law; it is
not a theorem for an unconditionally independent product process.

## TTA5. TTC6--7: product structure, Jensen, and target scope

For a deterministic own-state kernel rule and iid initial states
independent of the clock, conditioning on all finite clock times and
q marks leaves independent Gaussian mark sequences for the coordinates.
Every path is the same measurable recursive functional of its own initial
state and own mark sequence. Conditional iid of the entire paths follows.
It does not follow for full-configuration maps, and the candidate makes
that distinction explicitly.

At each (t,x), conditional independence makes the expected product of
the N spatial mollifiers equal `(m_delta^S(t,x))^N`. Jensen has the stated
orientation `(E m_delta^S)^N<=E[(m_delta^S)^N]`. Tonelli justifies spatial
and temporal integration of these nonnegative quantities. The fixed-set
version has the same direction. Deterministic nonnegative weights and
identical own-path killing rules preserve the stated conclusion; arbitrary
common stopping is correctly excluded from the conditional-iid claim.

The candidate does not promote an estimate averaged over the clock into
a uniform conditional smoothing estimate. It also does not claim that
the soft cutoffs converge to an actual prescribed full process for
arbitrary measurable state coefficients. The consistency estimate alone
does not settle that identification problem, and TTC7 explicitly retains
the obligation.

Finally, pair crossing traces leave the other particle positions
unlocalized. Conditional Jensen relates a suitable all-particle cluster
bound to marginal density, but does not supply that cluster bound. TTC7
correctly states the remaining spatial exponent and localization problem.
The original unrestricted Holder target remains unresolved.
