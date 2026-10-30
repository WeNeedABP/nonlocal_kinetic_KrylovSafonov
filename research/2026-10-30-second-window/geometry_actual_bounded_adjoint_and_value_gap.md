# Actual bounded payoff adjoints and the remaining global value gap

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: proved actual-law adjoint construction, nonnegative local response,
and its degeneration on label probes; independent audit requested.
The dynamic programming/value claims listed at the end are obligations,
not established results.

This examines whether GCV's genuine global bounded-payoff minimization
can use SMS neighborhoods and an actual adjoint to remove FME13's
law-response covariance. The bounded Doob adjoint DOES absorb that
covariance. Its even physical-jump energy, however, can vanish while
the scalar residual stays strictly separated from zero. Moreover, a
general GCV minimizer need not possess SMS's signed source margin.

## ABV1. Start with an actual law, not a formal value function

Let P be any actual law with predictable even physical jump multiplier
q in [l,L]. It may be a chosen ACTUAL approximate minimizer of GCV's
global objective; exact attainment is not required. Let F be a bounded
terminal path payoff, |F|<=M, and take its actual Doob martingale

    G_t=E_P[F|F_t].                                    (ABV1)

Here F_t denotes the retained filtration, not the payoff F. The initial
sigma field contains I and the initial phase point. G is bounded and
square integrable. No Markov property, dynamic programming principle,
martingale representation theorem, or differentiability of U_alpha
is required.

There is a predictable physical-jump covariance density xi_t(w) with

    |xi_t(w)|<=2M,
    <G, integral h(N-q nu dt)>_t
                         =integral_0^t integral xi h q nu dr        (ABV2)

for square-integrable predictable physical-mark integrands h.
To construct it, take the dual predictable projection of the signed
physical-jump measure sum Delta G_t delta_(t,Delta V_t). Its variation
is dominated by 2M times N, hence its compensator has the stated
density relative to q nu dt. Conditional Jensen for this projection
and the martingale isometry give

    E integral xi^2 q nu dt
        <=E sum_(physical jumps)(Delta G)^2
        <=E(F-E[F|F_0])^2.                            (ABV3)

The same estimate holds conditionally after every bounded stopping time.
G may also have a continuous or an orthogonal martingale component;
ABV2 only identifies the part relevant to physical jump row changes.

## ABV2. The even actual adjoint gives nonnegative local payoff response

Put

    f_t(w)=[xi_t(w)+xi_t(-w)]/2,
    H_t=integral_0^t integral (f/q)(N-q nu dr),
    B_t=integral_0^t integral f^2/q nu dr.

Evenness of q and nu implies E integral f^2 q<=E integral xi^2 q.
Stop at tau_R=inf{t:B_t>=R}, capped by T, and write f_R=f 1_(t<=tau_R).
The bracket is continuous, so its stopped total is at most R. Also
|f_R|<=2M and integral f_R^2 nu dt<=L R pathwise. Thus FME's actual
full-mark likelihood applies to

    q_epsilon=q+epsilon f_R                           (ABV4)

for sufficiently small epsilon of either sign. Its score at zero is
H_(tau_R), and its density is differentiable in L2 exactly as in FME.
The ACTUAL payoff response is

    d/d epsilon E_(Q_epsilon)F |_(epsilon=0)
      =E_P[F H_(tau_R)]
      =E_P integral xi f_R nu dt
      =E_P integral f_R^2 nu dt >=0.                  (ABV5)

The last equality uses the even projection. This is a genuine local
ascent direction whenever the stopped even energy is positive. It
does not discard FME13's old-drift covariance: that covariance is now
included in the actual Doob covariance density xi itself.

If P is the signed-margin TRC baseline and |epsilon|2M is below SMS's
amplitude allowance, these laws retain full sharp cost by SMS, uniformly
in the payoff's complexity. If P is an arbitrary GCV approximate
minimizer, this SMS conclusion is NOT available: low total source
variation does not imply a decreasing tagged source or dA>=c dK.
Moreover, the full two-sided variation ABV4 may leave that minimizer's
FIXED row interval when q is on its boundary. The following section
keeps that constraint explicitly.

## ABV3. Local adjoint variations within the general enriched class

First preserve GCV's fixed row interval [l,L]. If the reference row has
a verified uniform interior margin, the full f_R direction is admissible
for both sufficiently small signs of epsilon. Without that extra premise,
fix epsilon_0>0 and use the predictable even factor

    a(t,w)=min(1,(L-q)/(epsilon_0 f_R)),       f_R>0,
    a(t,w)=min(1,(q-l)/(epsilon_0 |f_R|)),     f_R<0,
    a(t,w)=0,                               f_R=0,
    h=a f_R.                                         (ABV5a)

Then 0<=a<=1 and q+epsilon h remains in [l,L] for
0<=epsilon<=epsilon_0. Its one-sided payoff derivative is

    d/d epsilon E_(Q_epsilon)F |_(epsilon=0+)
                         =E integral a f_R^2 nu dt>=0. (ABV5b)

An outward direction is removed at a row boundary. Thus this projected
energy can vanish even when the unprojected ABV5 energy is positive.
Enlarging the row interval AFTER selecting a global minimizer would
not preserve its minimizing property and is not used here. In what
follows let h mean either the fully admissible interior direction or
the inward direction ABV5a. Its score bracket is still at most R.

For a general finite-cost GCV law, an unbounded likelihood can make the
new expected cost infinite, even though its density has finite moments.
There is nevertheless an explicit bounded-likelihood version of this
admissible row change q+epsilon h.
Stop its likelihood when it first exits [B_0^(-1),B_0], for one fixed
B_0>1, reverting to q afterwards. Its density is bounded above and
below by fixed multiples of B_0 because the one-jump ratio is bounded.
The actual field source changes by

    S_new=S+(epsilon/2)integral h
                       1_(before likelihood stop) D_w U_alpha nu dt.

The raw K budget makes this full-mark covariation absolutely finite.
Its total variation is at most TV(S)+|epsilon|M K. The bounded density
therefore retains finite enriched cost, bounded by a fixed multiple of
the reference O(alpha) cost; the source/range L2 argument promotes the
new field martingale. This is the full-mark version of GCV's concrete
bounded finite-annulus stability, justified by the same covariation.

The full interior derivative ABV5, or the one-sided projected derivative
ABV5b, survives this extra likelihood stopping. As
epsilon tends to zero, the likelihood converges to one in L2 and
uniformly in probability by Doob's inequality. Its fixed-barrier exit
probability therefore tends to zero. The difference between stopped
and unstopped score martingales has squared expectation at most R
times that exit probability, since their remaining bracket is at most
R pathwise. The density expansion, or the stopped stochastic integral
equation, then gives the same L2 score limit integral h/q (N-q nu dt).

Thus these are actual admissible local competitors at a chosen global
approximate minimizer, with the stated interior or inward-direction
restriction. This by itself gives no stationarity of the
payoff alone: the objective also changes its curvature/source COST.
That cost is a different path functional, including the transformed
source S_new, and its derivative cannot simply be dropped.

## ABV4. The actual adjoint degenerates on the relevant label probes

Use ENS's mismatch source and payoff on a readable baseline limit P:

    F_j=A_j-Phi_j(I,Z0),
    0<=A_j<=L_eta,    a_j=E_P A_j--->0,
    E_P Phi_j(I,Z0)=b_j>=kappa>0.

The initial-potential term is F_0-measurable. Consequently

    E_P(F_j-E[F_j|F_0])^2
       =E_P Var(A_j|F_0)
       <=E_P A_j^2<=L_eta a_j--->0.                   (ABV6)

Apply ABV3 to the actual Doob martingale of F_j. Since q>=l,

    E_P integral |(xi_j)^even|^2 nu dt
                           <=(L_eta/l)a_j--->0.       (ABV7)

Thus the nonnegative derivative in ABV5 tends to zero, while

    E_P F_j=a_j-b_j<=-kappa/2

for all large j. A large negative scalar residual can coexist with
vanishing ACTUAL even-jump adjoint energy. An initial-state-measurable
part of a payoff cannot be altered by any row change preserving the
initial joint distribution. Here the remaining innovation also tends
to zero under the readable reference.

More generally, for ANY physical-jump score martingale H with bracket
at most R and H_0=0,

    |E_P(F_j H_T)|<=sqrt(L_eta a_j R).                  (ABV8)

This follows by subtracting E[F_j|F_0] and applying Cauchy--Schwarz.
It controls all fixed-energy local directions, not only the chosen
adjoint direction. ENS's entropy lower bound is the corresponding
finite-change obstruction: producing a scalar identity must increase
the mismatch expectation from a_j to at least kappa, which requires
diverging entropy or density bounds along this sequence.

There is also a direct quantitative reading of FME13's covariance.
Let phi_j^I be the scalar source potential, f_j^sc=D_w phi_j^I, and

    Gamma_j=E_P integral |f_j^sc|^2 nu dt,
    H_j^sc=integral (f_j^sc/q)(N-q nu dt),
    B_j^sc=(1/2)integral(q-m)f_j^sc nu dt.

FME12--13 and ABV6 give

    |Gamma_j/2+E_P(B_j^sc H_j^sc)|
       =|E_P[(F_j-E[F_j|F_0])H_j^sc]|
       <=sqrt(L_eta a_j Gamma_j/l).                  (ABV9)

BSP bounds Gamma_j uniformly. Hence the total scalar-potential
response tends to zero, and its old-drift covariance equals
-Gamma_j/2 plus an error tending to zero. If the baseline Gamma_j
does not itself vanish, that covariance cancels the apparent positive
Gram term asymptotically. This is actual cancellation under the
readable law, not merely an uncontrolled sign in a formal derivative.

When GCV bounded-payoff minimizers range over one fixed cost class,
ULC supplies matching approximants with a_j tending to zero uniformly
over their LIMIT laws. The same conclusion applies to every such
limit law. No unsupported convergence of prelimit Doob integrands is
being asserted; ABV6--8 are derived anew under each actual limit law.

## ABV5. What a genuine global-value adjoint would still require

The Doob martingale ABV1 is already actual. It is not automatically a
dynamic value process for the GLOBAL GCV infimum. To replace it by such
a process one must establish, on the enriched canonical family:

1. Conditional continuation and measurable pasting of ACTUAL laws,
   retaining U=M+S, the continuous predictable BV source, and the
   true integrability requirements. Given an already specified
   measurable family of valid continuations with paid integrability,
   ordinary pasting of their martingale identities is possible. The
   required measurable near-optimal selections at every relevant
   history have not been constructed here.
2. Dynamic accounting for the cost, including accumulated K and
   V=TV(S). Its terminal form K+K^2+V+V^2 is not additive unless those
   accumulators are retained: the future increment includes the cross
   terms 2K_past Delta K and 2V_past Delta V. Equivalently its running
   form is integral(1+2K)dK+integral(1+2V)dV. The source may have a
   singular-in-time part, so its future variation is not supplied by
   an arbitrary pointwise row-generator formula.
3. A bound for the resulting NORMALIZED value/adjoint strong enough
   to justify the proposed row variations. E cost=O(alpha) only
   bounds its normalized expectation. It does not bound the payoff
   cost/alpha or its conditional value uniformly on paths. A bounded
   Doob corrector for F alone does not absorb the cost gradient.
4. An actual identity or coercivity argument converting the resulting
   optimality conditions into scalar residual zero. Local optimality
   of cost+alpha E F does not imply stationarity of E F, and even
   ABV5's positive payoff direction can degenerate by ABV7. Fixed row
   boundaries also restrict it to ABV5b unless an interior margin is
   separately established.

These are the precise missing interfaces; no dynamic programming or
adjoint cancellation theorem is claimed. SMS cannot be invoked at a
general minimizer merely because its expected GCV cost is small.
Conversely, restricting the optimizer to SMS's uniform sign-preserving
class triggers SMH3's single smooth separating probe. This rules out
that restricted route without making a claim about every broader
sign-changing-source construction.

Dependencies: corrected GCV; FME,
`geometry_full_mark_entropy_variations.md`; SMS,
`geometry_signed_margin_stable_variations.md`; ENS,
`geometry_entropy_budget_source_separator.md`; SMH,
`geometry_signed_margin_homotopy_barrier.md`; ULC,
`geometry_universal_label_and_fixed_cost_approximation.md`.
