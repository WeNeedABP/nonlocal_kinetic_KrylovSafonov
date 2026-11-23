# Operational Poisson decisions pay actual phase observables at returns

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **OPR35-contact**.
Status: finite-stage constructive theorem; independent audit requested.

PRR35 makes physical observations Poisson while its auxiliary returns are
continuous stopping times. Its base classifier transfers through an
auxiliary return because t and X are frozen, but an arbitrary velocity-
dependent observable does not. Here EVERY decision is made at a fresh
operational Poisson observation. A residual action is held for one such
interval instead of continuously stopping at its generator threshold.
Fixed-stage errors are bounded by a small constant times the expected
operational duration and absorbed into its negative height drift.

The resulting law retains all PRR unscaled and native resources and has
an exact Campbell payment for PHASE observables at its actual returns.
It also retains PFC's literal constant-reference physical intervals.
The final graph corollary states the still necessary width/mesh relation;
no native graph premise or communication theorem is asserted.

## 1. Exact inputs and the finite action algebra

Use PRR35,
`communication_poisson_ranked_residual_full_native_resources.md`, exact
**9861e7669b6f83a68d63b72edd59544cdb42fd6e**, independently audited at
**2c69182d9c825701cdba7f02ef31634770038f03**. Use its COMPLETE original
height F, full receiving regularity and sub-sigma growth, bounded live
phase box, true height guard F<H, and terminal calendar T>0. All true
exits terminate the whole law at their actual, possibly unbounded-height
receivers. Assume the initial state is live and put H0=E F_initial.

Retain PRR's constants and functions

    0<c<lambda,  0<eta0<lambda-c,
    M=Lambda-c,  eta1=lambda-c-eta0>0,  q>0,
    P=(1/2)int(delta_w^2 F)_+ nu(dw),
    N=(1/2)int(delta_w^2 F)_- nu(dw),
    K=(Y+L_c)F,       R=eta0 P-M N,
    D_I=-L_(a_I)F,   D_max=max_I D_I,
    0<=-D_max-R<=e,   0<e<=1.                         (O1)

The finite rows a_I have the exact full eta0 stable floor and finite
symmetric excess, with eta0<=a_I<=M. The original source gives the
pointwise continuous extremal inequality

    K+eta1 P+R<=C,       C>=0.                        (O2)

As in PRR, an original almost-everywhere source suffices because its
continuous extremal consequence extends pointwise. No exceptional value
of a measurable original row is evaluated on a paused source.

At every decision state select PHYSICAL mode if

    D_max<=q+K_-;                                    (O3)

otherwise select the first residual maximizer I. The physical action is
the exact constant-c stable kinetic generator Y+L_c. A residual action
is L_(a_I) with calendar time and X frozen. The selector does not use
future observation times or future driving noise.

At a physical birth, set r0=q+e and C_p=C+r0. Exactly as in PRR,

    K_+<=C_p,
    P<=(C_p+2K_-)/eta1,
    N<=(eta0 P+r0+K_-)/M.                            (O4)

Thus W=P+N+|YF|<=A0+A1 K_- there, for the explicit PRR constants with
this r0. At a residual birth, D_I=D_max>q+K_-, so

    D_I>q,       K_-<=D_I,       R>=-D_I-e,
    P<=(C+2D_I+e)/eta1,
    N<=(eta0 P+D_I+e)/M,
    |YF|<=C+2D_I+e+c(P+N).                          (O5)

Hence W<=B0+B1 D_I at residual births with positive structural B0,B1.
These are birth inequalities only. No continuously monitored threshold
is imposed during a held interval.

## 2. The actual two-clock realization and its operational observations

Hold the selected constant action for a fresh independent exponential
duration of mean h, or until an earlier TRUE termination. At the next
observation, if still live, use O3 again. All modes use the same mean h.
There is no other nonterminal switching time. Take 0<h<=T.

One precise realization uses two independent streams of exponential
variables of mean h, all independent of future Lévy drivers. One stream
provides consecutive physical lengths, and one provides consecutive
residual lengths. At each mode birth use only the next unused variable
from its stream. Future variables are unavailable to the policy. Since
the mode is chosen from the present and past, each next operational
waiting time is conditionally fresh exponential of rate 1/h.

Equivalently the combined observation counting process has predictable
operational compensator du/h. The physical stream itself forms an
independent rate-1/h Poisson calendar: residual intervals consume no
calendar time. This realization preserves both useful filtrations rather
than revealing a future physical length to an auxiliary controller.

The actual velocities have predictable full even rows between

    lambda_*=min(c,eta0)>0,
    Lambda_*=max(c,M).                               (O6)

All held pieces are explicit constant Lévy processes, with either
kinetic flight or frozen t,X. There can be no accumulation of observation
times in finite operational duration: the consecutive fresh exponential
waits give the ordinary rate-1/h Poisson count. A true exit within a held
piece records its full receiver and ends the whole law.

Let U be the eventual operational termination time, provisionally
allowing infinity, and U_a the accumulated residual duration. Exactly

    U=t_terminal+U_a<=T+U_a                           (O7)

whenever the experiment has terminated. The localized version holds
before termination as well. The next section proves E U<infinity without
assuming that conclusion in the construction.

## 3. Defect estimates proportional to the actual operational duration

Define the nonnegative continuous mode-specific defects

    d_phys=(K_+-C_p)_+ +(W-A0-A1 K_-)_+,
    d_I=(q-D_I)_+ +(W-B0-B1 D_I)_+.                  (O8)

The corresponding defect is zero at the birth of every selected mode.
This finite family has a common finite bound D0 and a common modulus
omega on the live compact. These quantities may depend arbitrarily on
the classical stage and action library. They do not enter the final
resource constants.

For any bounded stopping localization S of the operational experiment,
there are fixed structural constants in the estimate

    E int_0^S d_mode du
      <= E S omega(r+(1+V0)a)
         +C D0(E S+h)h r^(-sigma)
         +D0(E S+h)exp(-a/h),                         (O9)

where V0 is the live velocity bound and r,a>0 are arbitrary fixed-stage
displacement and age tolerances. The same estimate holds when a bounded
number of observations is first imposed, then removed.

Indeed, before a true exit and at a held age s<=a, a velocity displacement
at most r implies phase displacement at most r+(1+V0)a. The full-row
maximal estimate bounds the complementary probability by C s r^(-sigma),
uniformly over the finite action library. The fresh waiting time has
survival exp(-s/h). There are at most `1+N_S` live mode births, and
optional compensation gives `E N_S<=E S/h`. Summing the bad short-age
integral `int_0^a s exp(-s/h)ds<=h^2` and the long-age integral
`int_a^infinity exp(-s/h)ds=h exp(-a/h)` proves O9. The good term uses
the actual total duration S, not its number of intervals.

Virtual continuations after a true exit are used only for maximal
probabilities. No defect or original source is evaluated outside the
legal live compact. The bound applies to residual pieces too, since
their t,X displacement is zero.

Given any epsilon>0, first choose r,a small at the fixed stage and then
decrease h so that O9 implies

    E int_0^S d_mode du <=epsilon(E S+h)              (O10)

for every such localization S. The point is that the unknown duration
appears linearly with a coefficient that can be made smaller than q.

## 4. Noncircular absorption and the full true-height ledger

Use stopped Dynkin for the ORIGINAL F at a bounded operational
localization S, including its actual terminal record if already killed.
The signed identity is

    E F_S+E int_phys K_-+E int_aux D_I
                               =H0+E int_phys K_+.

Writing `D_I=q+(D_I-q)_+-(q-D_I)_+` and using O8--O10 gives

    E F_S+E int_phys K_-+q E U_a(S)
                       +E int_aux(D_I-q)_+
       <=H0+C_p T+epsilon(E S+h).                    (O11)

Since `S<=T+U_a(S)`, for 0<epsilon<q,

    (q-epsilon) E U_a(S)
                 <=H0+(C_p+epsilon)T+epsilon h.       (O12)

This is uniform in the operational localization and observation cap.
There is no circular use of an a priori finite auxiliary clock. Choosing
epsilon<=q/2, removing the caps, and using monotone convergence proves

    E U <= C_clock
       :=T+[H0+(C_p+epsilon)T+epsilon h]/(q-epsilon). (O13)

Thus the actual law terminates almost surely at calendar T or a declared
true exit. Infinite operational duration has probability zero, and finite
operational accumulation of decisions was already excluded.

Set

    E_h=epsilon(C_clock+h),
    K_h=H0+C_p T+E_h.                                (O14)

The total integrated sum of O8's defects is at most E_h. The terminal
passage in O11 retains every nonnegative true receiving height: surviving
live F values are bounded by H and vanish in expectation as the survival
probability tends to zero, while terminated records increase to the
actual terminal reward. Consequently

    E F_terminal+E int_phys K_-+q E U_a
                           +E int_aux(D_I-q)_+<=K_h. (O15)

The total positive ORIGINAL height drift over all modes is at most
`C_p T+E_h`, since its residual part `(D_I)_-` is bounded by `(q-D_I)_+`.
Also `E int_aux |D_I|<=K_h+E_h`. The arbitrary-stage source defects
therefore have a genuinely small final expectation as epsilon decreases.

The physical and residual W inequalities in O8 now imply

    E int_0^U [P+N+|YF|]du
       <= A0 T+A1 K_h+B0 K_h/q+B1 K_h+E_h.           (O16)

For fixed structural q and e<=1, this has the same structural bound as
PRR, with an arbitrarily small fixed-stage error. Full original receiving
actions obey `|L_kF|<=Lambda(P+N)` on this SAME occupation.

## 5. Native features, full receiving energy and the common policy

For G=exp(-aF), a>0, the exact chain formula in every actual mode is

    A G=-aG A F+B_mode,
    B_mode=int[G'-G+aG(F'-F)]a_mode nu>=0.

O15 and the just-paid positive height drift give

    E int B_mode<=a K_h,
    E int Gamma_mode(G)<=4a K_h.                     (O17)

The full lower bound O6 compares these nonnegative receiving integrands
with any original row in [lambda,Lambda]. Even pairing and the original
height resource give

    P_G+N_G<=a(P+N)+B_1,       |YG|<=a|YF|.

Thus the full all-mark PRR feature ledger, including absolute original
material action on paused sources, survives. For `phi(F)=(1+F)^r`,
0<r<1, its nonnegative concave tangent deficit likewise has total actual
compensator at most r K_h. No squared-jump moment of unbounded F is
asserted. Every exit reward and every receiving mark remains unchanged.

For the two complementary native heights, use one common finite library
and the current minimizing index as in PRR/CHK. While the own height is
below H and `F0+F1>D_alpha>2H`, this index is unique. A receiver that would
change it already exits the old own height guard; retain that old own
terminal height. The observation status and held action are ordinary
common control states. No immutable initial color enters the policy.

Native parameters and guards are chosen in the same finite-stage order
as PRR. After fixing the complete native stage and finite library, make
epsilon small and h small enough for O10. Additional upper bounds on h
may be imposed. There is no requirement alpha/h->0.

## 6. Exact phase-observable payment at actual returns

Let e(t,x,v)>=0 be a fixed Borel observable, or more generally use a
nonnegative predictable mark evaluated at the actual pre-observation
state. The observation clock is independent of the continuous Lévy
driving increments; its times almost surely do not coincide with a
velocity jump. Operational Campbell therefore gives

    h E sum_(tau_j<U) e(t_(tau_j),X_(tau_j),V_(tau_j))
                           =E int_0^U e(t_u,X_u,V_u)du. (O18)

The convention at a terminal observation is immaterial when termination
has already occurred; to avoid assigning any observation status to a true
exit, the displayed sum uses only strictly live observations. If a general
stopping localization includes its terminal observation, the corresponding
predictable stopped version has the usual included actual mark.

Every noninitial physical birth, including a return after arbitrarily
many residual intervals, is a SUBSET of the live observation times.
Consequently

    h E sum_(noninitial physical births) e(t,X,V)
                              <=E int_0^U e(t,X,V)du. (O19)

There is no restriction that e depend only on t,X. In particular the
receiver velocity is the actual new velocity, and no pre-return value
has been substituted for it. Including an initially physical birth adds
exactly the separate term `h E e(initial)` to the upper bound.

The consecutive physical lengths are still fresh independent Exp(h)
calendar lengths, with no nonterminal interruption within a physical
piece. Auxiliaries freeze t,X and inspect no future physical length.
Hence every literal law hypothesis of PFC35 also holds for this same
experiment. TAR/OLC follow from its own O15--O17 budgets. O19 is an
additional phase-endpoint consequence of the operational observation
construction, not a transfer of a pre-existing occupation to a new law.

## 7. A conditional graph corollary with its exact width requirement

Use d=1 and the point-well exponent p and constants from GRC35,
`challenge_arbitrary_velocity_graph_returns_require_natural_clock.md`,
**c56ef78f530b83fc46c6ff0e57475fa60139713b**, audited at
**0052a43da680709c51b63d2578f39c96c1581e1f**. Fix a Borel graph b(t,x)
before the experiment. Define its actual operational violation mass

    E_graph(eta)=E int_0^U 1_(|V-b(t,X)|>eta)du.       (O20)

Put `ell=max(1000eta,A h^(1/sigma))` and assume `ell<=R/1000`, with
A enlarged to cover physical lengths in [h,2h]. The proof of GRC, applied
only to such full physical intervals, together with O19 gives

    E U_a >=c T(R/ell)^(sigma-p)
                      [P(completion)-C exp(-cT/h)]
                 -C(R^sigma/h)E_graph(eta)
                 -C R^sigma P(true failure).          (O21)

Here the last calendar-clipped physical interval is omitted from the
physical credit but its actual terminal height is retained. To justify
the count, use the first floor(T/(8h)) physical exponential lengths.
Except on an event of probability C exp(-cT/h), their total length is
below T and a fixed positive fraction lie in [h,2h]. On completion all
these starts are live. For the conditional rectangle calculation expose
only the current independent physical length s; the graph at its endpoint
is the already fixed function x->b(t+s,x), known before that interval's
noise under this conditioning. The actual policy still does not inspect s.

After that physical interval, all residual pieces freeze this endpoint
calendar and X. The single bounded point-well test is therefore legal
through their entire auxiliary excursion. At its next physical birth,
the return potential is at most `C R^sigma` times the graph-violation
indicator. O19 pays the sum of these TRUE endpoint potentials by
`C(R^sigma/h) E_graph`. The sole physical/auxiliary first-failure debit is
the same one as GRC; no failed receiver is discarded.

If `eta<=c h^(1/sigma)` and `R=Q h^(1/sigma)`, O21 becomes

    E U_a >=c T Q^(sigma-p)
                      [P(completion)-C exp(-cT/h)]
              -C Q^sigma E_graph(eta)-C Q^sigma h P(failure), (O22)

with Q sufficiently large. Thus a genuine operational graph bound at
THIS width with error tending to zero would be incompatible with a
bounded clock and positive completion probability, by choosing Q slowly.
There is no alpha/h loss if that actual graph error is O(alpha).

Nothing here proves the required width-dependent graph bound. If the
only known graph concentration has width eta much larger than h^(1/sigma),
the exact error factor in O21 remains. Weak graph concentration with no
rate cannot be inserted at the narrower physical width. OPR removes a
return-observation bookkeeping obstacle, not this native scale-order
obligation or the remaining spatial communication problem.
