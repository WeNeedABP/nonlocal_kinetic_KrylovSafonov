# Last genuine sources: exact phase ledger and a birth-score obstruction

Date: 2026-11-09. Author: `/root/cohort_decoder`. Abbreviation: LSR.
Status: auxiliary identities, a paid component selection term, and an
actual-law obstruction to one proposed propagation shortcut. Independent
audit requested. No target conclusion is asserted.

This follows LHP's concrete remaining estimate LHP26. It retains the
old/no-source population, the real last-source survival event, the
age-zero and maximal-age faces, and the information gained by revealing
source ancestry. The source's smooth receiving density is genuine;
preservation of its relative scores through the intervening dynamics
is false in the general structural class.

## 1. Actual last-source populations and their survival normalization

Use one conservative actual kinetic law, with immutable binary I and
predictable increment-even stable bounds. Fix an additive even source
of constant rate kappa and increment density Gamma, with kappa Gamma
below a fixed fraction of the full lower floor. All source events are
marked original physical jumps. The source does not depend on the
independent copy. Compact Gamma is allowed; LHP4 also pays the fixed
stable-tail choice used for the birth derivative bounds.

Let N be its count. Define the tagged no-source population

    o_t^i=E[1_(I=i,N_t=0)delta_(Z_t)],

and the true last-source age density n^i(t,u), 0<u<t, by

    int_J n^i(t,u)du
      =E sum_(source s<=t)1_(t-s in J)
                    1_(N_t-N_s=0)1_(I=i)delta_(Z_t).    (LSR1)

Thus no future flag has been put directly inside a predictable
compensator. LSR1 is an ACTUAL event-measure disintegration, including
the real posthistory and the event of no later marked source.
The elementary count chronology gives exactly

    mu_t=o_t+int_0^t n(t,u)du,
    |o_t^i|=pi_i e^(-kappa t),
    |n^i(t,u)|=pi_i kappa e^(-kappa u).                (LSR2)

The source count has deterministic intensity even after the initial
tag is revealed. Its conditional no-event probability over length u
is e^(-kappa u). This is why the normalizations in LSR2 are exact.

Between selected sources, the killed actual law has residual row

    K^res=K-kappa Gamma,                              (LSR3)

evaluated on its ACTUAL retained history, and killing rate kappa.
It remains even and has the reduced full lower stable bound. Multiplying
by e^(kappa u) removes the killing for a fixed last-source cohort; it
does not turn its future into an additive process or remove its hidden
history. The normalized no-later-source law is precisely the actual
conditional residual law. Its density relative to the corresponding
unconditioned Palm future is e^(kappa u)1_(no later source). This factor
is retained whenever an unconditioned source budget is used.

All equations below can first be proved with a finite physical horizon,
positive copy floor, compact test, and bounded source counts. The fixed
constant rate and the actual moment bounds permit the stated passages.
There is no assertion of a single state-only Markov generator shared
by every revealed population.

## 2. Exact age equation and every age face

In phase space, the actual measure equations are

    (partial_t+partial_u)n
        =KineticRes^* n-kappa n,
    n(t,0)=kappa A_t^Gamma,
    partial_t o=KineticRes^* o-kappa o,
    o(0)=mu_0.                                       (LSR4)

The notation KineticRes^* means the genuine residual jump/transport
functional with the retained conditional control, not a fabricated
common coefficient. The boundary A_t^Gamma is the true receiving
prior. Since Gamma is additive, A_t^Gamma=C_Gamma mu_t in velocity.

On the age triangle 0<u<t, differentiating int_0^t n(t,u)du produces
the upper face +n(t,t). Integrating -partial_u n produces
n(t,0)-n(t,t). These two maximal-age faces CANCEL. They must both
be included before the cancellation. At a fixed cutoff age U<t,
the actual outflow n(t,U) instead remains. The no-source old
population o is separate; deleting it would lose e^(-kappa t)
of each tag and its actual initial-time face.

Summing LSR4 restores the unchanged full row: the killed residual
loss -kappa mu and birth kappa C_Gamma mu are exactly the finite
Gamma part of the original generator. This is a check of the sign
and postvelocity convention.

## 3. Copied phase current after revealing last-source age

Use the SAME reflected joint stable copy as SFC, with fixed amplitude
A smaller than the residual lower floor if CBR's positive-current
majorant is to be used. Write p for the ordinary copied phase law,
O for the copied no-source law, and P(t,u,tau) for copied n.
Convolution commutes with C_Gamma, so the age-zero copied boundary is

    P(t,0,tau)=kappa g(t,tau),  g=C_Gamma p.          (LSR5)

For a colored subpopulation F define its homogeneous information
and risk by

    E(F)=int F_1^2/F,  r(F)=|F_1|-E(F).

Let D=partial_t-partial_tau. Applying SFC to LSR4 gives

    (D+partial_u)E(P)=T_res(P)-kappa E(P),
    D E(O)=T_res(O)-kappa E(O).                     (LSR6)

T_res uses the actual residual row minus the reference copy row.
The kinetic transport cancels in the same directed joint-copy
identity as SFC. The killing contributes -kappa E by homogeneity.

Set

    E_dagger=E(O)+int_0^t E(P(t,u))du,
    T_res^dagger=T_res(O)+int_0^t T_res(P(t,u))du,
    G=E_dagger-E(p)>=0.                             (LSR7)

G is the information gained by revealing whether there has been a
source and, if so, its exact last-source age. It has the precise
mixture-square expression

    G=int O(b_O-b_p)^2
          +int_0^t int P(t,u)(b_(t,u)-b_p)^2 du.     (LSR8)

In particular 0<=G<=r(p). The source ages are NOT treated as
unobserved ordinary phase coordinates in this equation.

The two maximal-age faces in LSR6 cancel as in LSR4. Its boundary
is E(kappa g)=kappa E(g), so

    D E_dagger=T_res^dagger-kappa E_dagger+kappa E(g).

Since D E(p)=T_K for the full original row, and
Delta_Gamma=E(p)-E(g)>=0 by CBA, the exact useful identity is

    T_K=T_res^dagger-kappa Delta_Gamma-kappa G-D G.  (LSR9)

This exposes two genuinely nonnegative debits, but the revealed
RESIDUAL current remains. A source reset is not identified with
that current or with its age-zero boundary.

For w(t,tau)=exp[-a(t-t_*+tau)] on a positive-copy rectangle,
integrating LSR9 gives

    int w T_K=int w T_res^dagger
                -kappa int w(Delta_Gamma+G)-B_w(G). (LSR10)

B_w is the complete FOUR-face functional of CAP. At t_*=0 its
initial face is zero because only O is present. At t_*>0 that
initial face is retained. With t_*=0, the terminal and lower-copy
contributions to -B_w(G) are nonpositive. The upper-copy contribution
is nonnegative and is at most e^(-aH)/(4a). This is a valid signed
disposition of the full faces, not their deletion. The bound G<=1/4
uses balanced total mass one; for other initial tag proportions use
their actual variance bound.

## 4. The CAP extension has one additional, paid selection term

For the SAME fixed source use CAP's nonnegative f and floor theta.
Fixing t+tau=L0, its path weight is the actual compensated-count
martingale

    W_t^(L0)=1+kappa^(-1)int_0^t
                    f(L0-s)[dN_s-kappa ds]>=theta.

Reveal last-source age in this weighted population. Let O_f,P_f
be its no-source and age densities, while O,P remain the ordinary
ones above. Along the directed derivative, the continuous weight
drift is -f(tau). At a source its jump is f(tau)/kappa. Therefore
the EXACT extra terms are

    (D+partial_u)P_f
      =CopiedKineticRes(P_f)-kappa P_f-f(tau)P,
    D O_f=CopiedKineticRes(O_f)-kappa O_f-f(tau)O,
    P_f(t,0,tau)=C_Gamma[kappa rho+f(tau)p].         (LSR11)

Here rho=O_f+int P_f du is the full CAP copied phase population.
The newborn boundary retains both the old weighted source mass
and the new weight jump. The negative selection term retains the
ORDINARY last-source population with its own phase posterior.
It is not -f P_f or a scalar killing rate for the weighted law.
Summing the triangle and old equations recovers exactly CAP's
full-phase source f(tau)(C_Gamma p-p).

All components satisfy P_f>=theta P and O_f>=theta O as colored
measures, since this is the pathwise floor W>=theta. For any such
pair define

    Q(P;b_(P_f))=E_P[(I-b_(P_f))^2]
                =r(P)+int P(b_(P_f)-b_P)^2.

The risk form of LSR11 is

    (D+partial_u)r(P_f)
       =-T_res(P_f)-kappa r(P_f)-f(tau)Q(P;b_(P_f)). (LSR12)

The corresponding formula holds for O_f without partial_u.
The sign of the selection term is NEGATIVE in this D+partial_u
risk equation. The ordinary floor proves

    theta Q(P;b_(P_f))<=r(P_f).                     (LSR13)

This bounds its contribution in the OPPOSITE copy direction.
Specifically, fix a true birth time s and total age-plus-copy h0.
On t=s+h0-tau, u=h0-tau put

    rbar(tau)=e^(kappa u)r(P_f(t,u,tau))/kappa.

The survival normalization removes the kappa killing exactly.
For positive rbar, LSR12--13 give

    d/dtau log rbar
       =T_res(P_f)/r(P_f)
            +f(tau)Q(P;b_(P_f))/r(P_f),
    0<=f(tau)Q(P;b_(P_f))/r(P_f)<=f(tau)/theta.       (LSR14)

The age-zero endpoint is the TRUE newborn boundary in LSR11 at
physical time s and copy horizon h0. The other endpoint is the
actual survived current cohort. No survival factor has disappeared
from rbar. Consequently each source-to-current segment obeys a
finite positive log-selection allowance at most int f/theta.
This is a positive lemma about the actual selected cohorts; it
does not bound their residual T_res/r.

For completeness, the tag masses can be checked directly from the
Poisson count chronology:

    |P_f^i(t,u,tau)|
       =pi_i kappa e^(-kappa u)
          [1-int_tau^(tau+u)f(r)dr+f(tau+u)/kappa],
    |O_f^i(t,tau)|=pi_i e^(-kappa t)b(t,tau).         (LSR15)

These identities do NOT identify P_f with that scalar bracket
times P as a phase measure. Past counts and the current phase can
remain correlated.

The revealed weighted risk r_f^dagger=r(O_f)+int r(P_f)du obeys
the exact collapsed equation

    D r_f^dagger
      =-T_res,f^dagger-kappa r_f^dagger
        -f(tau)Q^dagger
        +r(C_Gamma[kappa rho+f(tau)p]),              (LSR16)

where Q^dagger is the sum/integral of the ordinary-component
quadratic errors in LSR12. Its full risk is
r(rho)=r_f^dagger+G_f, with the nonnegative actual mixture square
G_f. Thus any use of LSR16 for the unobserved current must ALSO
retain D G_f and its four faces. In particular the source boundary
is a mixture before the perspective is applied; linearizing its
risk without its mixture square would change this identity.

## 5. A genuine no-source future need not preserve birth scores

Here is an explicit structural diagnostic. It does not satisfy the
native common sharp-field premises and is not a counterexample to
LHP26 or to the target. It rules out obtaining birth relative-score
propagation merely from a smooth Gamma, a stable even residual row,
and the real no-later-source event.

Take d=1 and a fixed smooth positive nonconstant periodic function
a on the unit torus, with 1-delta<=a<=1+delta, 0<delta<1/4.
For epsilon>0 use the actual full velocity row on the line

    K_epsilon(v,w)=a(v/epsilon)nu_sigma(w)+kappa Gamma(w).
                                                               (LSR17)

The stable comparability constants are independent of epsilon.
Select the displayed additive Gamma source. Initialize V with
the fixed smooth Gamma density, and X=0. This is one allowed
smooth receiving prior, and X'=V defines the actual kinetic law.
The residual Markov process is a bounded positive time change of
the symmetric stable process; alternatively its smooth periodic
generator gives the usual same process. No rough-row density
theorem is used for the conclusion below.

Condition on no Gamma source during a FIXED age u>0. The event
has probability e^(-kappa u), independent of epsilon. Its normalized
actual future has residual generator a(v/epsilon)L_sigma. Thus
Z=V/epsilon modulo one has generator

    epsilon^(-sigma)a(z)L_T,sigma.                  (LSR18)

Its invariant probability density is q(z)=c/a(z), where c makes
the integral one. To verify convergence without an imported kernel
estimate, write the torus forward density p=q g. Then

    partial_u g=epsilon^(-sigma)a L_T,sigma g,
    d/du int q(g-1)^2
       =-2c epsilon^(-sigma) E_T,sigma(g,g).

The elementary torus fractional Poincare inequality and boundedness
of q give exponential decay C exp(-c u epsilon^(-sigma)). The
initial torus density is

    gamma_epsilon(z)=epsilon sum_(n in Z)
                                  Gamma(epsilon(n+z)).

For the fixed smooth stable-tail Gamma, its Riemann sums are uniformly
bounded and tend uniformly to one (the error is at most a constant
times epsilon ||Gamma'||_1). Hence, at every fixed u>0,

    Law(V_u/epsilon mod one | no source)->q(z)dz.     (LSR19)

The elementary energy proof can first be performed on the smooth
torus density and then by its positive semigroup approximation.
The invariant density and the decay constants depend on a and sigma,
not on epsilon.

Now observe the genuine joint phase at positive copy time
tau_epsilon=o(epsilon^sigma). Its velocity marginal modulo epsilon
is the torus density in LSR19 convolved with an independent torus
stable time A tau_epsilon/epsilon^sigma; it therefore still converges
to the SAME nonconstant q. If the copied phase density retained a
uniform birth-scale bound

    |partial_v p_(u,tau_epsilon)|<=C_ell p_(u,tau_epsilon),
                                                               (LSR20)

integration in the copied position would give that bound for its
velocity marginal m_epsilon. Periodizing the marginal then gives

    h_epsilon(z)=epsilon sum_n m_epsilon(epsilon(n+z)),
    |h_epsilon'(z)|<=C_ell epsilon h_epsilon(z).

Its total variation on the torus tends to zero, and its integral is
one, so h_epsilon tends to the constant one. This contradicts LSR19.
Thus LSR20 is FALSE uniformly over the actual structural rows,
even at a fixed positive physical age, fixed nonvanishing survival
probability, and a common smooth state-dependent coefficient with
no hidden tag. A fixed initial convolution cannot simply be
carried through the residual dynamics as a relative score.

## 6. Retained history also prevents an unqualified phase data-processing step

A second version makes the information issue explicit. Let I be
balanced and independent of the SAME smooth receiving phase prior.
In LSR17 use the retained admissible rates

    a_0(z)=1+delta cos(2pi z),
    a_1(z)=1-delta cos(2pi z).

The full physical row remains actual, even, and uniformly stable;
it is allowed to retain the initial tag. The source Gamma has the
same constant rate and law under both colors. Conditional on no
later source for fixed age u, the two fast-velocity laws converge
to q_i=c/a_i with the SAME normalizing constant c. Their limiting
posterior is exactly

    b_*(z)=q_1/(q_0+q_1)=[1+delta cos(2pi z)]/2.     (LSR21)

Thus observing the fast velocity gains a strictly positive amount
of binary information, of order delta^2, from a birth phase that
contained NONE. The same conclusion holds after the positive fine
copy above. The kinetic position is merely an additional observation
and cannot erase this velocity information gain.

There is no violation of ordinary Markov data processing: the full
retained state includes I, and the receiving phase alone does not.
An actual Palm birth randomizes its velocity but does not erase the
history driving the future row. This example does not have a native
approximately immutable common field, and it does not refute a bound
which uses LHP's raw field action. Its strict conclusion is that
source convolution and survival alone do not supply such a bound.

## 7. What the last-source calculation adds to LHP26

LSR9--10 provide a complete signed ancestry identity with two
nonnegative debits. LSR11--16 retain and pay the additional CAP
selection in the correct log direction. LHP's many-source coverage
and raw action therefore coexist with an exact true-segment ledger;
no law or survival normalization is missing at that interface.

The known age-zero CBR bound cannot be propagated by preserving
relative scores: LSR17--20 disprove that proposed structural lemma.
Nor may one assume the actual conditioned future is a tag-independent
channel of the receiving phase: LSR21 gives an actual countertest.
A useful next estimate must be weaker than score propagation and
must use the near-immutable common field, or exploit the signed
terms -kappa Delta_Gamma, -kappa G and their CAP counterparts before
taking a positive part. Establishing that estimate remains open.

## Exact source ledger

- CAP, `copy_aligned_positive_age_kernel_clock_and_transfer.md`,
  `8d7628339d889c1fb8b759d78be4474338b9de7e`.
- CBA, `commuting_velocity_source_copy_debit_and_log_age_balance.md`,
  `433611e7f5e6f5e249fb05c0f00d851a6d5d6f1a`.
- LHP, `long_history_aligned_cohort_budget_and_log_pressure.md`,
  `dccb2993af8d7b11044a9082357c4e4ec7ac2c76`.
- SFC, `../../legacy-root/notes/2026-10-27a/standard_unrevealed_future_copy_balance_20261027a.md`,
  `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`.
- CBR, `../../2026-10-29-window/binary_curvature_budget_and_fresh_receiver.md`,
  `5dd3b3572b229db29b7b87e036d95964a0d24507`.

The renewal, mixture, and periodic forward-energy calculations are
derived here. No historical source or navigation file was changed.
