# A common outgoing row smooths the transverse terminal coordinate

Date: 2026-11-15. Author: `/root/independent_route`.
Status: complete auxiliary theorem; independent audit requested.
The theorem below closes a proposed common-row counterexample test. It is
not a proof of the unrestricted target or of the BFT native occupation-tail
premise. The inherited focal-class Holder theorem is recovered precisely
in Section 6.

## OCT1. The exact counterexample gate

Let sigma in (0,2), d>=1, and let the original physical jump row have the
outgoing form

    q(t,x,v,w)=kappa(t,x+(T-t)v,w),       lambda<=kappa<=Lambda,     (OCT1)

with increment evenness and the full stable measure |w|^(-d-sigma)dw.
There is NO separate current-velocity argument in kappa. Assume the
induced outgoing process Y below is one consistent strong Markov family
with the same continuation from every starting value, as verified for
the specified smooth finite-interlacing drivers used in the repository.
Strong Markovness of (X,V) alone would not prove this under weak
nonuniqueness of Y. No Markov property of an arbitrarily selected weak
limit is assumed.

Fix s<T, H=T-s, an outgoing starting value y, and an initial velocity a.
The initial physical point is (x,v)=(y-Ha,a). Put h(t)=T-t and

    Y_t=X_t+h(t)V_t,
    C_t=V_t-a=integral_s^t h(r)^(-1)dY_r.                         (OCT2)

On every buffered interval t<T, Y is a literal autonomous Markov
velocity family: its jump density is

    h(t)^sigma kappa(t,Y_(t-),z/h(t)) |z|^(-d-sigma)dz.

Its symmetric-truncation drift is zero. The deterministic transformation
of the actual finite-interlacing driver proves the common continuation
assertion; a formal generator identity for an arbitrary weak law would
not prove it.

Changing a to a+delta while keeping y fixed leaves the Y law unchanged.
It translates C+a by delta, and changes the initial physical position
by -H delta. At the focal endpoint,

    (X_T,V_T)=(Y_T,a+C_T).                                       (OCT3)

The integrals and endpoint are those of the complete physical process.
For the smooth original rows they exist because its physical velocity
has bounded stable characteristics on the finite time interval.

The proposed direct counterexample gate was a uniform positive total
variation separation between (Y_T,C_T) and (Y_T,C_T+delta_n) as
delta_n tends to zero, under ONE smooth row for each n. The following
uniform estimate excludes that gate, including joint terminal payoffs.

## OCT2. Uniform transverse translation bound

Use the total variation norm of signed measures, so the distance of two
probability measures is at most two. There are C<infinity and

    gamma=sigma/(d+sigma)>0

depending only on d,sigma,lambda,Lambda such that, for every realization
in OCT1 with the literal common Markov property above,

    ||Law(Y_T,C_T)-Law(Y_T,C_T+delta)||_TV
      <= C min(1,(|delta|/H^(1/sigma))^gamma).                   (OCT4)

The harmless constant C can be enlarged to pay the trivial bound for
large delta. The assertion also holds with any intermediate endpoint
t in [s+H/2,T] for which the integral exists. It is uniform in y,a and
all smooth-row derivative bounds.

If nu is the Y_T marginal and kappa_y is a regular conditional law of
C_T given Y_T=y, then equivalently

    integral ||kappa_y - (translation_delta)#kappa_y||_TV nu(dy)
      <= C min(1,(|delta|/H^(1/sigma))^gamma).                   (OCT5)

This is an averaged conditional translation estimate. It does not
assert that the Y_T marginal has a Lebesgue density.

## OCT3. Normalize the first half of the actual path

For 0<=r<=1/2 set

    Z_r=(Y_(s+Hr)-y)/H^(1+1/sigma),
    A_r=integral_0^r (1-u)^(-2) Z_u du.

The normalized Z family has zero symmetric-truncation drift and even
stable jump multiplier between 2^(-sigma)lambda and Lambda. Indeed
physical time contributes H, h^sigma contributes H^sigma(1-r)^sigma,
and the spatial scaling contributes H^(-1-sigma).

Integration by parts, including the actual jumps, gives

    C_(s+Hr)/H^(1/sigma) = Z_r/(1-r)-A_r.                       (OCT6)

The constant initial y cancels exactly. There is no moment assumption
on y or on the untruncated stable velocity.

Apply LTF to the Markov family Z and the deterministic transport matrix

    M(r)=(1-r)^(-2) I_d,       0<=r<=1/2.

M is uniformly invertible with uniformly bounded derivative. LTF
therefore gives, for the complex terminal-Z measure

    Q^xi(B)=E[exp(i xi.A_(1/2)) 1_(Z_(1/2) in B)],

the estimate

    ||Q^xi||_TV <= C exp(-c |xi|^(sigma/(1+sigma)))              (OCT7)

at high frequencies; at all lower frequencies its norm is at most one.
Constants are structural. The NDF/LTF argument retains terminal
velocity as a measure, so (OCT7) is stronger than a scalar
characteristic-function estimate for A alone.

The original-law stable maximal estimate gives

    P(|A_(1/2)|>R)
      <= P(sup_(0<=r<=1/2)|Z_r|>R)
      <= C min(1,R^(-sigma)).                                 (OCT8)

Here integral_0^(1/2)(1-u)^(-2)du=1. Thus no conditional residual
independence or endpoint density is being introduced.

## OCT4. Measure-valued Fourier inversion and the full-tail TV estimate

Let mu be the joint law of (A_(1/2),Z_(1/2)). The map xi->Q^xi is
continuous in total variation: its norm difference is at most

    E|exp(i xi.A)-exp(i xi'.A)|,

which tends to zero by bounded convergence. Its range is therefore
separable in the Banach space of finite complex measures. OCT7 makes
Q and |xi|Q Bochner integrable. Define

    F(b,dz)=(2pi)^(-d) integral exp(-i xi.b) Q^xi(dz) dxi.

Fourier inversion on rectangles yields mu(db,dz)=db F(b,dz). More
explicitly, multiply Q^xi by a Gaussian cutoff and invert: the result
is the positive measure-valued density of the Gaussian convolution of
mu in its A coordinate. OCT7 makes these densities converge uniformly
in total variation to F, so F(b,.) is positive for every b. Scalar
Fourier uniqueness then identifies the limit with mu. In particular

    integral ||F(b,.)||_TV db=1,
    sup_b ||partial_e F(b,.)||_TV <= C                         (OCT9)

for every unit direction e. Differentiation under the Bochner integral
is justified by the integrable |xi|Q majorant.

For |eta|<=1 and R>=2, split the translation difference into the ball
|b|<=R and its complement. OCT9 bounds the first part by C|eta|R^d.
Positivity and OCT8 bound the complement by

    P(|A|>R)+P(|A|>R-|eta|) <= C R^(-sigma).

The total variation of the translated joint measure is consequently

    ||mu-(translation_(eta,0))#mu||_TV
      <= C[|eta|R^d+R^(-sigma)]
      <= C |eta|^(sigma/(d+sigma)),                            (OCT10)

choosing R=max(2,|eta|^(-1/(d+sigma))) and adjusting C. This proves a
full-tail estimate, not merely local smoothness in the additive
coordinate. The triangular transformation (OCT6) preserves total
variation and turns translation of A into the opposite translation
of C/H^(1/sigma), while retaining the terminal Z coordinate.
Thus OCT4 holds at s+H/2.

## OCT5. Actual continuation to the focal endpoint

After s+H/2 the transition of (Y,C) has the form

    (y,c) -> (Y_t, c+integral h^(-1)dY),

using the SAME Markov Y family. The kernel commutes with translations
of c because its Y driver is independent of c. Markov contraction of
total variation therefore carries the midpoint estimate to every
t<T. This is a statement about the actual future row, not a frozen
residual path and not conditioning on the terminal Y.

If the physical law has the finite endpoint (Y_T,C_T), weak convergence
as t tends to T and lower semicontinuity of total variation pass the
bound to T. For the original smooth even rows the complete physical
velocity has this endpoint; all its small and large jumps are retained.
No estimate on the exploding transformed factor h^(-1) is needed after
the safe midpoint.

The conditional identity OCT5 is the total-variation disintegration
formula for two measures with the same first marginal. It also follows
by measurable Hahn decompositions on this standard Borel product space.

For any bounded measurable terminal payoff psi, OCT4 gives

    |E_(s,y-Ha,a) psi(X_T,V_T)
      -E_(s,y-H(a+delta),a+delta) psi(X_T,V_T)|
      <= ||psi||_infinity C (|delta|/H^(1/sigma))^gamma.

Hence the proposed fixed-gap sequence of smooth joint payoffs cannot
occur for this outgoing common-row class.

## OCT6. Exact historical reconciliation and the broader classical class

The repository already proves the stronger exact classical proper-class
conclusion in FPH and NFH:

- FPH, `research/2026-10-28-continuation/focal_kernel_exact_holder.md`,
  blob `b76783d4bd6fa256cbd3e6757b4735d948f180ff`, proves the exact
  target for kappa(t,x+(tau-t)v,w), uniformly in scalar tau.
- NFH, `research/2026-10-28-continuation/normal_focal_kernel_exact_holder.md`,
  blob `9e7210dadbf55a100d7afb4a9daf27231bc290d5`, extends it to
  kappa(t,x+(S-tI)v,w), uniformly over real normal S. Its independent
  audit is `normal_focal_holder_coupling_audit.md`,
  blob `b158ddb7da749edd66f2c6afebbb530456cafe5b`.
  The audit retains the separately audited reduction/LTF/SFH inputs.

These statements preserve the complete original classical target and
full tails. Neither allows a separate velocity argument outside the
focal coordinate. FPH/NFH use exact projective changes of the RAW
finite-interlacing laws on a time interval away from the limiting
focus, before the sharp-failure limit. They do not infer a Markov
property from a limiting Borel generator. Their contradiction uses
an immutable spatial tag over a positive time strip; a singular
forward X marginal at the exceptional focus is compatible with them.

Accordingly NFH already excludes an arbitrary nearby-initial-state
classical counterexample under OCT1, not just the equal-Y pair treated
directly in OCT4. OCT4 supplies a separate quantitative law-level
explanation for the specific conditional-C coding gate, using only
NDF/LTF rather than re-auditing the full sharp-failure bridge.

The inherited real-line examples have a different interface:

- RLO, `research/2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md`,
  blob `26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`, first constructs
  distinct singular carrier laws and only THEN glues their rows on
  disjoint Borel carrier sets. It asserts no common Markov selection.
- STO, `research/2026-11-09-signed-current/notes/smooth_rows_do_not_give_uniform_terminal_overlap.md`,
  blob `6477dda19c893a9588353ae1c56801d02188d3b2`, uses TWO
  different smooth rows, one translated in the carrier variable.
  It is not a contraction counterexample for one common row.
- FTS, `research/2026-11-03-evening/comm_focal_terminal_spatial_singularity.md`,
  blob `cfc07cc3f7c3f9502dc48a2ccc82f1123bc5bc0a`, produces two
  compatible common-Borel-row laws with the SAME smooth compact initial
  density and mutually singular terminal spatial laws.
- FTA, `research/2026-11-03-evening/comm_focal_terminal_two_anchor_variant.md`,
  blob `e06423689cfd62957a611f9708dca55c7cb13c87`, disintegrates
  compatible point-start laws but does not construct one common
  classical semigroup.

The earliest failed inference is therefore the passage from these
compatible weak laws, or from two different smooth rows, to one
classically realizable common smooth-row sequence. Singular Y alone
also gives no lower bound for the conditional C translation in OCT5.

There is a simple precise realizability check for FTS. Since its two
laws share the same initial density and have different terminal X
laws, choose a smooth bounded compactly supported payoff psi(X) with
different terminal expectations. A single bounded global classical
backward solution for their common Borel row with terminal value psi
would, by localized Dynkin under BOTH compatible martingale laws, give
the same initial expectation, a contradiction. Localization uses
compact derivatives, bounded solution values and the finite cadlag
paths; stopping radii tend to infinity before the terminal trace limit.
Thus at least one such smooth payoff has no simultaneous bounded
global classical backward realization for that glued row. This is
fully compatible with an a priori estimate restricted to classical
solutions.

## OCT7. Analytic inputs, new content and remaining scope

The NDF input is

    research/2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md
    0f184cb691962419934f90accfa723bed27e1a36.

The time-dependent transport extension is

    research/2026-10-28-continuation/coupling_time_dependent_linear_transport_fourier.md
    967f32cd70df5c97f3097277d9c38ce60f505ead,

with independent audit

    coupling_time_dependent_linear_transport_coupling_audit.md
    f1370f1ec3659db817b98c12ecdbbd9431db16eb.

All three sources, FPH/NFH, the NFH audit, and RLO/STO/FTS/FTA were read
in full for this recovery. NDF's nonlocal finite-reset minorant and
actual opposite-phase paths are proved in the repository; no local
Doblin theorem is imported as a nonlocal result. Parent independently
suggested the gauge/additive-functional test before this recovery.
The new auxiliary content here is the measure-valued inversion,
full-tail interpolation and translation-equivariant future propagation
in OCT4--OCT5.

General rows with essential separate dependence on v are outside OCT1
and NFH. Arbitrary weak selections of a common Borel outgoing row need
not satisfy the literal common Markov continuation required by OCT7.
No such selection is quietly included. The complete native population
in the unrestricted investigation has general t,x,v dependence, so
OCT4 does not prove the BFT averaged bad-fiber tail or pay the BSL
same-field spatial increment.

