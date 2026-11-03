# Linear source-age entropy CDFs have a quantitative physical limit

Date: 2026-11-03. Author: /root/communication.
Status: new actual-law weak/CDF comparison and an owned-cohort consequence.
Independent audit requested. The population is LINEAR age. No nonlinear
posterior-entropy substitution or fixed positive activation displacement
is asserted.

## LCF1. Original law, source, and quantities

Let one original scalar kinetic law satisfy X'=V, with cadlag pure-jump V,
zero symmetric-truncation drift and an adapted even row bounded above by
Lambda |w|^(-1-sigma), 0<sigma<2. Retain its actual finite source of
constant rate lambda and even bounded mark law Gamma. All source futures
below are the unchanged actual futures.

Assume bounded initial velocity and, on a fixed positive-time buffer
[t_*,T], the original spatial concentration estimate

    sup_x P(|X_t-x|<=r)<=C r^beta,      0<r<=1,       (LCF1)

for some beta in (0,1). PTC supplies this for the full stable lower floor;
FTC supplies it for the inherited globally lower-bounded small-mark
bounded-jump law. No original phase density is assumed.

Use the zero-initial-age population

    T_h(t)=h^-1 sum_(source s<=t) exp[-(t-s)/h],
    a_h(t,z)=E[T_h(t)|Z_t=z],
    n_h(t,dz)=a_h(t,z)mu_t(dz)=E[T_h(t)delta_(Z_t)].

A deterministic equilibrium seed lambda exp(-t/h) may also be included;
on the fixed positive-time buffer it changes the estimates only by the
displayed exponentially small error.

Fix a bounded smooth physical cutoff zeta(t,x) and a compact smooth
velocity function f(v). In the owned-chart application,
f=chi_R eta, with eta zero at the cemetery velocities. Define

    C_f,h(t,x)
       =E[zeta(t,X_t) f(V_t)(1+T_h(t))1_(X_t<=x)].     (LCF2)

This is the ORIGINAL active linear-age entropy CDF. It is not a
conditional receiving value or an evaluation of a Borel graph off its
ordinary law.

Let

    Q_Gamma f(v)=integral f(v+w)Gamma(dw),
    bar f(v)=f(v)+lambda Q_Gamma f(v),
    C_f,0(t,x)=E[zeta(t,X_t)bar f(V_t)1_(X_t<=x)].     (LCF3)

The symbol 0 denotes the comparison function in this note, not an
unproved zero-age posterior value.

## LCF2. A genuine source cohort versus an ordinary future with one velocity shift

Choose 0<p<min(1,sigma). After any actual starting history, the upper-row
maximal inequality gives, for 0<u<=1,

    E sup_(s<=r<=s+u)|V_r-V_s|^p <=C u^(p/sigma),
    E |X_(s+u)-X_s-uV_s|^p <=C u^(p+p/sigma).        (LCF4)

These are conditional uniform bounds; the incoming velocity cancels.
They retain every original residual jump. The same statements hold
after the actual POSThistory of a distinguished source.

For fixed terminal t and source lag u=t-s, disintegrate the ACTUAL
source by its PREhistory and mark w. Its PREhistory marginal is
lambda ds times the original past law and its mark law is Gamma.
Couple, conditionally on that past and w, two independent conditional
futures:

- the genuine event-conditioned future starting from (X_s,V_(s-)+w);
- an ordinary original future from the same PREhistory.

The second is a comparison future only; the first has not been
replaced. At their terminal states write Z^src=(X^src,V^src) and
Z^ord=(X^ord,V^ord). The estimates in LCF4 give

    E|V^src-(V^ord+w)|^p <=C u^(p/sigma),
    E|X^src-X^ord|^p
                    <=C[u^p E_Gamma|w|^p+u^(p+p/sigma)]. (LCF5)

Both estimates are uniform in the starting history. Integration over
the true source disintegration is therefore legitimate even if its
future row reads the entire actual past. No differentiability of a
flow with respect to the source mark is used.

## LCF3. Uniform CDF comparison, including its discontinuous spatial test

For r in (0,1), compare the two bounded tests

    zeta(t,X^src) f(V^src)1_(X^src<=x),
    zeta(t,X^ord) f(V^ord+w)1_(X^ord<=x).

Their smooth-factor difference is bounded using LCF5 and the p-Holder
bounds implied by bounded Lipschitz functions. If the two spatial
indicators differ, either |X^ord-x|<=r or |X^src-X^ord|>r.
The ordinary comparison's spatial marginal is precisely mu_t.
Hence LCF1 and Markov's inequality give, uniformly in x and t in
the positive-time buffer,

    |source-cohort CDF-ordinary shifted CDF|
       <=C_f[u^(p/sigma)+r^beta+(u/r)^p],  0<u<=1.  (LCF6)

The additional u^(p+p/sigma) position error is absorbed for u<=1.
The source has bounded marks; a finite p moment would suffice for
this particular estimate.

Choose r=u^(p/(beta+p)), and put

    kappa=min(p/sigma, beta p/(beta+p))>0.             (LCF7)

Then LCF6 is bounded by C_f u^kappa. For longer lags use the trivial
bounded-test estimate. Integrating against the actual exponential
source-lag weight lambda h^-1 exp(-u/h)du gives

    sup_(t in [t_*,T], x in R)
       |C_f,h(t,x)-C_f,0(t,x)|
                  <=C_f[h^kappa+exp(-t_*/h)].        (LCF8)

For zero initial age, the exponential term is the missing total lag
mass. For the seeded age it accounts for replacing its ordinary seed
velocity test by the source-shifted one. The unweighted "1" term in
LCF2 agrees exactly with the first term in LCF3.

This is uniform convergence of CDFs for FIXED smooth velocity tests.
It is not total-variation convergence of phase laws, not uniform
convergence for arbitrary Borel velocity tests, and not a comparison
of the nonlinear population psi(a_h)mu.

## LCF4. The comparison function has a uniform physical modulus

The bounded smooth function bar f has the same fixed regularity as f,
since Gamma is a finite probability measure. Spatial increments of
C_f,0 are bounded by C_f |x-y|^beta from LCF1.

For time increments delta<=1, the original upper-row maximal bound and
bounded initial velocity give

    E|V_(t+delta)-V_t|^p<=C delta^(p/sigma),
    E|X_(t+delta)-X_t|^p<=C delta^p.                  (LCF9)

Apply the same indicator split used in LCF6, now with the original
two times, and retain the smooth change in zeta. Choosing
r=delta^(p/(beta+p)) proves

    |C_f,0(t,x)-C_f,0(s,y)|
       <=C_f[|t-s|^kappa+|x-y|^beta]                 (LCF10)

on a slightly smaller fixed positive-time buffer. Since kappa<beta,
one may replace both powers by kappa on bounded physical sets.

The constants depend on the fixed source, cutoff, test, horizon,
original moment bound and concentration data. They are independent
of h and use no ordinary Borel velocity-graph modulus.

## LCF5. The exact physical representative of the LINEAR owned potential

At each fixed h, the linear weighted law n_h is an actual history
weight. Its phase law is weakly continuous at every deterministic
time: the original process and finite source have no fixed-time
jumps, and (lambda+N_source(T)/h) dominates the bounded tested weights.
Its spatial marginal has no atoms because n_h,t<<mu_t and LCF1
excludes atoms. Therefore C_f,h is jointly continuous in physical
(t,x) on the buffered region.

In the linear-age OCC construction, eta vanishes at the cemeteries,
so its total compact entropy CDF is exactly this active C_f,h.
Synchronized positive observations converge locally uniformly to
that continuous physical function at fixed h. Since the inverse
maps converge locally uniformly,

    c_eta,h(y)=C_f,h(G_h(y))                         (LCF11)

for the actual completed linear chart. Thus every collapsed fiber
has this SAME continuous physical value. No arbitrary endpoint
representative is chosen.

This statement is specific to the linear population. For the
nonlinear entropy population the genuine reverse source may have
singular time terms, and the argument does not supply LCF11 or LCF8
for psi(a_h)mu.

## LCF6. Small entire potential oscillation along linear birth cohorts

Now impose the whole-graph premise only to use OIW/OMB's actual
projection identities in the LINEAR owned chart. Let Pi_h be any
already mass-additive, acyclic positive normal source cohort there,
with its physical projection staying in the fixed buffered region.
Assume its start mass is at most C/h, as for MBC's downward births.
OMB gives the stronger linear-age bound

    integral [Var(t_gamma)+Var(x_gamma)]dPi_h<=C.    (LCF12)

For each represented arc, LCF8--11 imply

    osc_gamma c_eta,h
       <=C_f[h^kappa+exp(-t_*/h)
                    +(Var(t_gamma)+Var(x_gamma))^kappa]. (LCF13)

Apply Holder/Jensen to the finite arc measure of mass at most C/h.
Multiplication by h gives

    h integral osc_gamma c_eta,h dPi_h
                         <=C_f h^kappa+o(1).        (LCF14)

The same holds for any fixed finite family of compact smooth velocity
entropies. It controls the SUPREMUM of the potential displacement
between any two points of an arc, not just its signed endpoint
increment. It does not control the total variation of a potential
that oscillates many times along that arc.

If the chosen cohort may leave the physical buffer, stop each arc at
its first exit. The stopped arcs retain their actual new boundary,
and LCF14 applies to that initial segment. OMB pays the h-scaled mass
of arcs which reach a physically separated exit face. No arbitrary
history restriction of the original stochastic law is introduced.

## LCF7. Consequence for the activation investigation

MBC's linear downward births can have positive h-scaled mass while
OMB makes their physical motion small and LCF14 makes every FIXED
smooth entropy-CDF potential's entire displacement small. These are
compatible statements; a fixed incoming velocity gap is not itself
a fixed displacement of a cumulative entropy potential.

A new positive lower bound for such a displacement would therefore
be a substantive contradiction-producing theorem using additional
actual source/graph structure. It is not furnished automatically by
the compact entropy potential, normality, or the birth mark.
Possible remaining mechanisms include a derivative/source trace,
a controlled h-dependent family of tests, or a genuinely different
activation functional. Their costs have not been paid here.

The result adds an exact physical linear-age interface, but supplies
no nonlinear receiving-log bound, no actual same-field macroscopic
overlap, and no resolution of the authoritative Holder target.

## Exact supporting versions

CST: alternative_centered_source_age_spatial_current_transfer.md,
884c5052649665bcac71244547ff76267aeabbb1, and its independent audit
communication_audit_centered_source_age_transfer.md,
f55e1ba3ce07289bf98b757c2aef3d25f254d69c, for actual PREhistory
disintegration; the p-moment/CDF estimate here is a separate derivation.

PTC: ../2026-10-28-continuation/source_power_terminal_projection_concentration.md,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca;
the precise concentration input used here is LCF1.
FTC: ../2026-11-02-window/current_small_mark_completion_concentration.md,
d15b87dee21c3c77af26452736516fc0854db66d.
APT: pairing_posterior_age_total_pressure_decay.md,
165ecd18b4a1dbc8e3698e4281919e4dd3ea7ebf, for the already established
original concentration and actual sub-stable maximal-moment scopes.

OCC: ../2026-11-02-evening/entropy_owned_chart_compact_entropy_calculus.md,
5697a2620905ca513212dd908f0ba104edf18ed5.
OIW: ../2026-11-02-evening/trace_owned_chart_inactive_entropy_work.md,
bdd85471c4300dd2c8ba67adf9dfc1a0182111c6.
MBC: ../2026-11-02-evening/trace_marked_boundary_source_cohorts.md,
0325d2704a3f9c2f89f6586777a972517c3617e2.
OMB: communication_owned_cohort_physical_motion_budget.md,
8ed9f0bf2ccd79ffd62e209a9a79692d24e679c2.

