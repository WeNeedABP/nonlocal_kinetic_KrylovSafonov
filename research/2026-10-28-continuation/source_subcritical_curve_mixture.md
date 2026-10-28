# Subcritical actual phase occupation is a measurable mixture of curve densities

Date: 2026-10-28. Author: `/root/l1_countertest`.
Status: complete auxiliary representation candidate; independent audit
requested. It concerns time-erased phase occupation for `0<sigma<1`.
It does not transfer free crossing rigidity to actual curved paths.

## SCM1. Precise actual-law conclusion

Assume the one-dimensional actual-law hypotheses of PCD1 in
`source_subcritical_phase_length_diffuseness.md`: continuous AC position
X with X'=V, finite cadlag velocity, no continuous velocity martingale
part, zero symmetric-truncation drift, and predictable increment-even
compensator between lambda |w|^(-1-sigma) and Lambda |w|^(-1-sigma),
where 0<sigma<1. Work on a compact time interval [0,T], T>0, and put

    m = E integral_0^T delta_(X_t,V_t) dt.

Then m has the following explicit measurable representation. There is
a standard Borel probability space (Omega,pi), a jointly measurable
family of Lipschitz curves gamma_omega:[0,1]->R^2, each with finite
curve-dependent Lipschitz constant, and measurable h>=0 such that

    m = integral_Omega gamma_omega#(h(omega,u)du) pi(domega),
    integral_0^1 h(omega,u)du = T,
    |gamma'_omega(u)|>0 for h(omega,u)du pi(domega)-almost every point.

This is exactly the nonzero-speed representation in FCM1.1--FCM1.2,
apart from FCM's additional bounded-velocity condition on the measure.
Every restriction of m to a bounded velocity region satisfies that
condition and retains the representation by restricting h. Neither
fixed-time phase marginals nor the original future kinetic laws are
replaced by this time-erased representation.

More generally, the construction represents any finite weighted
occupation E integral_0^T W(omega,t) delta_(X_t,V_t)dt, where W>=0 is
jointly measurable and its expected integral is finite. The weight
may depend on the entire path. This assertion is a pathwise change of
parameters; it makes no assertion about semimartingale characteristics
under future weighting.

## SCM2. The two actual-source inputs

The stable upper bound gives

    E sum_(t<=T, |Delta V_t|<=1) |Delta V_t| < infinity

because integral_0^1 r^(-sigma)dr is finite. Jumps larger than one are
finite in number almost surely and individually finite. Increment
symmetry makes the absolutely integrable small-jump compensation zero.
With no continuous part and zero symmetric drift, V consequently has
finite total variation almost surely. This is the PCD3 argument; it
does not assume a finite expectation of the total large-jump size.

MFC1, `source_moving_frame_coarea.md`, gives P(V_t=0)=0 for every
deterministic t>0. Hence, almost surely,

    integral_0^T 1_{V_t=0}dt = 0.                     (SCM2.1)

Only the occupation consequence is used below. Every cadlag path on
[0,T] is bounded, so X also has finite total variation. Pass to the
canonical law of (X,V) on C([0,T]) times D([0,T]); this is a standard
Borel space. The preceding properties define a measurable set of
full canonical-law measure. Use arbitrary fixed defaults outside it.
If a proposed weight W also uses randomness beyond this canonical
path, first replace it by its conditional expectation under dt times
the original probability given (t,whole canonical path). The measurable
Radon--Nikodym version of this projection preserves the weighted
occupation and its finite total mass. Thus the weighted construction
below may always use a jointly measurable canonical path functional.

## SCM3. A measurable Lipschitz completion of each BV phase path

For a path in that full-measure set, write Y_t=(X_t,V_t) and define

    A(t)=t+integral_0^t |V_r|dr+TV(V;[0,t]),
    L=A(T).

A is increasing, strictly increasing by at least elapsed time, and
cadlag. Also T<=L<infinity. Its jump at t is |Delta V_t|, since X is
continuous. Define its continuous generalized inverse on [0,L] by

    tau(s)=inf{t in [0,T]: A(t)>=s}.

At s=0 use tau(0)=0. This inverse is nondecreasing, onto [0,T], and
1-Lipschitz. On a jump interval [A(t-),A(t)] it is identically t.

Define the completed phase curve Gamma on [0,L] as follows. Across
each nontrivial jump interval [A(t-),A(t)], interpolate linearly from
Y_(t-) to Y_t. At all remaining parameters take Y_(tau(s)), using the
consistent left endpoint value at the beginning of a jump interval.
The formulas agree at endpoints. Variation of Y between two physical
times is bounded by the integral of |V| plus the variation of V;
the same bound includes any partial inserted jump segment. Therefore

    |Gamma(s_2)-Gamma(s_1)| <= s_2-s_1.

Thus Gamma is a continuous 1-Lipschitz curve containing the actual
phase path together with its jump segments. Its spatial component is
exactly

    Gamma_x(s)=X_(tau(s)).                            (SCM3.1)

These constructions are jointly measurable in the canonical path and
parameter. For completeness, the variation on [0,t] is the supremum
of sums over partitions with rational interior points and endpoint t;
cadlag right approximation proves that these countably many sums
recover the variation. Canonical evaluation is jointly measurable.
The inverse can be computed by rational threshold tests, and left
limits by rational one-sided approximations. These give measurable
formulas for the interpolation, including its zero-denominator
default. No nonmeasurable selection of individual rectifiable curves
is required.

## SCM4. Occupation has a density in the completion parameter

Because tau is nondecreasing, absolutely continuous, and onto [0,T],
the one-dimensional change-of-variables formula gives

    tau#(tau'(s)ds)=dt.

The plateau intervals corresponding to jumps have tau'=0 almost
everywhere. Outside them Gamma(s)=Y_(tau(s)) except at the harmless
countable jump endpoints. Consequently, for every nonnegative Borel f,

    integral_0^T f(Y_t)dt
        = integral_0^L f(Gamma(s)) tau'(s)ds.           (SCM4.1)

The chain rule in (SCM3.1) gives

    Gamma_x'(s)=V_(tau(s)) tau'(s)

at almost every s at which tau'(s)>0. One way to verify the possible
exceptional-set issue is to use the preceding change of variables:
the physical-time null set on which X'=V fails has zero preimage
mass for tau'(s)ds. The ordinary derivative chain rule then applies
at the remaining differentiability points. Both Gamma_x and tau are
Lipschitz, so their own derivative-exceptional sets are null.

By (SCM2.1) and (SCM4.1), V_(tau(s)) is nonzero for tau'(s)ds-almost
every s. Hence Gamma has nonzero derivative at almost every parameter
carrying positive occupation density. The inserted vertical jump
segments carry zero occupation density and cause no exception to this
claim.

Rescale to the common interval by

    gamma_omega(u)=Gamma_omega(L_omega u),
    h(omega,u)=L_omega tau'_omega(L_omega u).

Difference quotients provide a jointly measurable derivative version,
with zero as a default at nonexistence points. The curves have finite
Lipschitz constants at most L_omega, their density has total mass T,
and their derivative is nonzero h du-almost everywhere. Integrating
(SCM4.1) proves SCM1. The weighted version replaces h by

    h(omega,u) W(omega,tau_omega(L_omega u)).

Its total integral is finite by the stated hypothesis, and the same
nonzero-speed property persists.

## SCM5. Compatibility with diffuseness and exact remaining gap

PCD proves that the averaged m assigns zero mass to every fixed Borel
set of sigma-finite H^1 measure, even though each realized BV phase
path has a finite-length completion. SCM is consistent with that
result: it integrates over an uncountable measurable family of curves;
it does not place m on one countable family of such curves. The
horizontal-mixture example in FCM5 already illustrates this distinction.

Thus the actual subcritical time-erased occupation satisfies the
explicit curve-density premise that FCM uses for a FREE initial phase
measure. If this occupation is deliberately used as the initial law
for new straight free paths, FCM applies subject to its remaining
spatial L1, segregation, atomlessness, and bounded-velocity hypotheses.
That observation is not a statement about the original actual paths:
their crossing-time map remains curved and their time coordinate has
been erased. Deriving a useful time-retaining or actual-crossing
consequence is an unresolved transfer obligation.

For sigma>1, PPE's almost-sure energy above dimension one shows why
this particular pathwise finite-length construction cannot persist:
a nonzero finite-energy occupation with energy exponent above one
cannot be carried by a finite-length completed curve. SCM therefore
asserts only the subcritical range for which its BV input is proved.
