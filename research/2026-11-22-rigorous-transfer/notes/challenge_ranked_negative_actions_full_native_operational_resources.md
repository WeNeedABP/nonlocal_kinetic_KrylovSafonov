# Ranked negative actions pay the original field on the entire operational clock

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **RNA35**.
Status: finite-stage constructive theorem; independent audit requested.

This construction replaces optimal obstacle stopping by a local test of the
ORIGINAL height's generators. An auxiliary action is used only while that
height has strictly negative drift. The action with largest excess decrease
is selected, and a hysteresis rule keeps the selected decrease comparable to
every other candidate. The original source inequality then pays both signs
of the full receiving curvature and the original material derivative on
EVERY operational segment. The exponential chain rule pays the full native
jump energy, including arbitrarily small marks, throughout those segments.

There is no auxiliary value function in this theorem. In particular, its
auxiliary energy is that of the original field, not that of a Snell envelope.
No communication or solution of the full target is claimed.

## 1. Antecedents and scope of the change

The full-height data and strict residual-floor algebra come from HSC35,
`contact_full_height_stable_obstacle_and_natural_clock.md`,
**0e8249ad3d1424af7cec8284c31d0acd452aa368**. The kinetic auxiliary action
and pointwise two-action algebra come from KHC35,
`challenge_kinetic_action_height_obstacle_pointwise_contacts.md`,
**ead4a038a004af0d431dc3bf3bbd784ee19cbd1a**, independently audited at
**1177d192fd668876d6c8b385efb9aa1f624b96a6**.

The basic negative-generator hitting construction and its full original
exponential-energy consequence were discussed with `/root/contact_envelope`,
who independently checked that mechanism and suggested the conditional
long-mode argument used below to exclude accumulation of switching times.
The ranking rule and its all-operational curvature/material estimate are
derived here.

Widened Pucci feedback and full native curvature control are not new by
themselves. In particular FPR, `../../2026-11-08-endpoint-communication/notes/
pointwise_folded_pucci_row_native_realization.md`, exact
**7c1ff7b4ed5a69584c75f81e158f04698308def3**, already constructs a common
folded-field row with a full-curvature native ledger. The distinction here
is the literal decomposition into constant-reference calendar motion and
genuine full-stable auxiliary motion, with a bounded natural clock and the
ORIGINAL complete nonnegative height used at every intermediate state.

## 2. Complete data and finite action library

Fix one classical stage on a calendar strip 0<=t<=T. Let F be nonnegative
at every live state and every actual receiving velocity. Assume the
fixed-stage smoothness, sub-sigma velocity growth, and full receiving
operator moduli stated in HSC35. Thus F is C^1 in t,x and C^2 in v on
legal compacts, the full constant-row generators below are continuous
there, and F has integrable actual tail receivers. For example the native
ZBU heights have growth exponent 2 alpha<sigma. No bound on their fixed-
stage derivatives is to enter the final resource constants.

Use

    Y=partial_t+v.grad_x,
    L_a F=(1/2) int delta_w^2 F a(w)|w|^(-d-sigma)dw,
    P=(1/2) int (delta_w^2 F)_+ |w|^(-d-sigma)dw,
    N=(1/2) int (delta_w^2 F)_- |w|^(-d-sigma)dw.

The sole original source inequality required is

    (Y+L_k)F<=C,       lambda<=k(w)=k(-w)<=Lambda,          (R1)

pointwise on the legal source box. It is enough to assume the continuous
extremal consequence

    YF+lambda P-Lambda N<=C.                              (R2)

If R1 is initially only almost everywhere, continuity of YF,P,N makes R2
pointwise. No evaluation of a merely measurable original row on a null
source set is imported. Take C>=0 by increasing it if necessary.

Fix constants

    0<c<lambda,       0<eta0<lambda-c,
    M=Lambda-c,       eta1=lambda-c-eta0>0,
    0<kappa<1,        q_r>0,       q_t>0.                  (R3)

The ordinary physical action is A_c=Y+L_c. It advances calendar time at
unit speed and has X'=V. The auxiliary actions are:

* finitely many velocity-only constant rows a_I, with eta0<=a_I<=M,
  generator A_I=L_(a_I), frozen calendar and X, and cost q_I=q_r;
* one kinetic action A_K=Y+kappa L_c, with calendar speed one, X'=V,
  and cost q_K=q_t.

The rows a_I retain the full eta0 stable floor and have bounded excess
only on finitely many symmetric cells of a fixed finite mark annulus.
Choose their finite library so that, uniformly on the fixed live compact,

    R:=eta0 P-M N,
    R_J:=min_I A_I F,
    0<=R_J-R<=e_J,                                       (R4)

where e_J>0 is as small as desired at this stage. The exact full stable
floor is never removed. One obtains R4 by taking all endpoint choices
on a sufficiently fine symmetric mark partition. The omitted small-mark
debit uses the fixed-stage second derivative. For the omitted negative
outer tail use (delta_w^2 F)_-<=2F at live sources, since every receiver
is nonnegative. Uniform continuity on the remaining receiver annulus
pays its finite partition. These are the finite-library premises already
used in HSC/KHC.

Put

    K:=A_K F=YF+kappa c(P-N),
    b=(Lambda-kappa c)/M,
    D=lambda-kappa c-b eta0
      =eta1+(1-kappa)c(1-eta0/M)>0.                        (R5)

The exact useful algebraic inequality is

    D P <= C-K-bR.                                       (R6)

Indeed R2 gives
`C-K >= (lambda-kappa c)P-(Lambda-kappa c)N`, and substituting
`N=(eta0 P-R)/M` gives R6. This uses the ORIGINAL source, not an equation
under the selected auxiliary action.

## 3. Hysteretic finite-stage switching law

Use one bounded live phase box inside the original source domain, the true
height guard F<H, and the true terminal calendar t=T. Every source, spatial,
velocity, or height exit terminates the whole law at its ACTUAL receiver.
All stored terminal records are absorbing. Bounds R,H below are guards,
not modifications of the complete receiving field.

Fix a hysteresis tolerance delta>0. For each auxiliary action define the
continuous excess decrease

    E_i(t,x,v)=-A_i F(t,x,v)-q_i,
    E=max_i E_i.                                        (R7)

Use the first maximizing action whenever a choice is required. Initialize
in physical mode if E<=2 delta, and otherwise choose an auxiliary action
attaining E. The following rules define all later modes.

**Physical mode.** Run the exact constant-c stable kinetic process until
a true terminal event or the first time E>=3 delta. At a nonterminal
switching state choose an auxiliary maximizer. Until that switch,

    E<=3 delta.                                         (R8)

**Auxiliary mode i.** At its start E_i=E>2 delta. Run the exact constant
action i until a true terminal event or the first of

    E_i<=delta,             E>=E_i+delta.                (R9)

At a nonterminal decision state return to physical mode if E<=2 delta;
otherwise select a new maximizing auxiliary action. Throughout the live
part of a held auxiliary mode,

    E_i>=delta,       E_j<=E_i+delta for every j,          (R10)
    D_i:=-A_i F=q_i+E_i>=q_i+delta>0.

Equalities at switching instants do not affect the time integrals. A jump
that triggers a switch or a true exit always uses its complete receiving
state and complete F value. No observation step is truncated and no
terminal jump is replaced by a contact value.

For an auxiliary kinetic mode, calendar time and X advance. For a pure
velocity mode they are frozen. Thus, in operational time u,

    dt_u=a_u du,       dX_u=a_u V_u du,       a_u in {0,1}.

All modes have zero symmetric-truncation velocity drift and full even
stable row bounds

    lambda_*=min(eta0,kappa c)>0,
    Lambda_*=max(M,c).                                   (R11)

### Construction and absence of accumulation of switches

Each held mode is a constant Lévy velocity process, with either kinetic
flight or frozen t,X, stopped by continuous functions of its current
phase. A constant a_I row is explicitly a full additive eta0-stable
process plus a finite-rate symmetric excess. The kinetic action is the
constant kappa*c-stable kinetic process. Concatenation at the indicated
stopping times constructs the law up to a possible accumulation of modes.
The mode and held finite action are ordinary recorded control states.

On the compact live closure, the FINITE functions E_i have a common
uniform modulus. Every nonterminal switch after a new mode starts requires
one of those values, or a difference of two values, to change by at least
delta. Consequently it requires a phase displacement at least some
r_delta>0 from that mode's starting phase. For a physical mode this uses
its entrance bound E<=2 delta and exit level 3 delta. For an auxiliary
mode it uses its strict maximizing entrance, E_i>2 delta, and R9.

The full-row maximal estimate from R11 and the bounded pre-exit velocity
give a fixed h_delta>0 such that, conditionally on any mode start, with
probability at least 1/2 the mode lasts h_delta or the entire law truly
terminates before its next nonterminal switch. This follows by taking
the calendar/spatial drift displacement below r_delta/2 and bounding the
velocity displacement probability by C h_delta r_delta^(-sigma).

The elementary conditional Borel--Cantelli argument now excludes infinitely
many nonterminal modes in finite operational time: on such an event the
true termination alternative never occurs, so infinitely many of the
successive durations must be at least h_delta. Equivalently one can first
cap the number of switches, apply the conditional long-mode bound, and
let the cap grow. The required h_delta depends on the fixed-stage moduli;
no uniform lower duration across stages is claimed or needed.

This gives an actual càdlàg law on every bounded operational interval.
The height estimate below proves that its eventual operational stopping
time is finite and that it reaches calendar T unless a declared true exit
occurs. The construction introduces no undeclared finite-time truncation.

## 4. Original height and natural-clock ledger

In physical mode R8 and R4 give

    R>=-q_r-3 delta-e_J.

Combining this with R2 yields

    A_c F <= C+q_r+3 delta+e_J-eta1 P.                    (R12)

In auxiliary mode i the exact original height drift is -D_i, by R10.
Let T_p,U_r,U_t be the accumulated physical, pure-velocity auxiliary, and
kinetic auxiliary durations. Set

    C_p=C+q_r+3 delta+e_J,
    H_0=E F(initial),       K_0=H_0+C_p T.                 (R13)

Stopped Dynkin and nonnegativity give, at the actual terminal receiver,

    E F_terminal
      +eta1 E int_physical P du
      +E int_auxiliary D_i du
                    <= H_0+C_p E T_p <=K_0.              (R14)

In particular,

    q_r E U_r+q_t E U_t<=K_0.                            (R15)

The exact duration relation is

    t_terminal=T_p+U_t<=T,
    U_total=T_p+U_r+U_t=t_terminal+U_r.

Hence

    E U_total <= T+K_0/q_r
       =2T+[H_0+(C+3 delta+e_J)T]/q_r.                    (R16)

This bound is independent of q_t. A bound by T+K_0/min(q_r,q_t)
also follows but is less useful.

For precision, first stop at operational duration n and a finite switch
cap. The fixed-stage integrable receivers justify Dynkin there. The
nonnegative terms in R14 control the auxiliary durations uniformly. After
removing the switch cap, a law that never reaches calendar T or a true
exit would have infinite operational duration: it cannot have infinitely
many modes in finite duration by Section 3. R15 therefore gives almost
sure termination. At operational truncation n, any surviving F value is
at most H. Its expectation tends to zero since the termination time is
finite. The already accumulated terminal rewards are nonnegative and
increase to the actual terminal reward. This survivor/terminal split,
or Fatou for the inequality alone, retains every unbounded terminal
height. Uniform integrability of an unstopped unbounded F^2 is not used.

The same supermartingale inequality gives true height-exit probability
at most K_0/H. The full stable maximal bound and R16 give the usual
large-box failure estimate, including its actual exit jump. These are
the HSC guards, now with no Snell value or instantaneous envelope gap.

## 5. Full curvature and original material action on ALL operational time

### Physical mode

R8 gives `K>=-q_t-3 delta`, in addition to the residual lower bound
used above. R6 therefore implies

    P <= [C+q_t+3 delta+b(q_r+3 delta+e_J)]/D=:P_*.

Also

    N <=[eta0 P_*+q_r+3 delta+e_J]/M=:N_*.

R2 bounds YF above by C+Lambda N_*, while the lower bound for K gives
`YF>=-q_t-3 delta-kappa c P_*`. Thus P+N+|YF| is bounded by a
structural constant on every live physical segment, not only at restart
points. Its total physical integral is at most that constant times T.

### Auxiliary modes and the ranking estimate

In a held auxiliary mode i, R10 implies

    K_- <= q_t+D_i+delta,
    (R_J)_- <= q_r+D_i+delta,
    R_- <= q_r+D_i+delta+e_J.                             (R17)

These deliberately loose bounds hold whether i is kinetic or a residual
action. For example `-A_j F=q_j+E_j<=q_j+E_i+delta<=q_j+D_i+delta`.
Taking the maximum over the residual library and using R4 gives R17.

Substitution in R6 gives

    P <= A_0+A_1 D_i,
    A_0=[C+q_t+delta+b(q_r+delta+e_J)]/D,
    A_1=(1+b)/D.                                         (R18)

Since `N=(eta0 P-R)/M`, it follows that

    N <= [eta0 A_0+q_r+delta+e_J]/M
                   +[eta0 A_1+1]D_i/M.                  (R19)

For the material derivative use the two independent bounds

    YF<=C+Lambda N,
    YF=K-kappa c(P-N)
                  >=-q_t-D_i-delta-kappa c P.             (R20)

They prove `|YF|<=A_2+A_3 D_i` with structural finite A_2,A_3.
Only the original UPPER source R2 is needed, even for this absolute
material estimate.

Combining R14, R16 and R18--R20 proves

    E int_0^U_total [P+N+|YF|] du
                    <=C_*(H_0+T),                       (R21)

when delta,e_J<=1 and q_r,q_t are fixed positive structural constants.
The constant C_* depends on C,d,sigma,lambda,Lambda and the declared
c,eta0,kappa,q_r,q_t. It is independent of alpha, the classical stage,
the height guard, the phase-box radius, and the number or fineness of
mark cells. Fixed-stage moduli enter the existence of the switching law
but not R21. A corresponding explicit bound follows directly from
the displayed A_j and K_0 if costs are varied.

For ANY original comparison row k in [lambda,Lambda], including the
measurable PDE row, `|L_k F|<=Lambda(P+N)`. Hence R21 also pays its
full absolute receiving action. This is a same-history statement on
the ACTUAL switching law.

## 6. Full ORIGINAL exponential energy and sources

Let a>0 and put G=exp(-aF), so 0<G<=1 at every actual receiver.
For any of the actual modes, with its calendar activity and velocity row
denoted by A and a_mode respectively, the exact chain identity is

    A G=-a G A F+B_mode,
    B_mode=int [G'-G+aG(F'-F)] a_mode(w)nu(dw)>=0.          (R22)

Here nu(dw)=|w|^(-d-sigma)dw and the one-sided integral is equivalent
to even pairing. The formula retains the calendar/material part only
in modes where the calendar actually advances. Each pointwise bracket
is nonnegative because z-1-log z>=0.

In physical mode use R12 and G<=1. In every auxiliary mode use
AF=-D_i<0. Integrating R22 and retaining actual true receivers gives

    E int_0^U_total B_mode du
                 <= E G_terminal-E G_initial+a C_p T
                 <= a K_0.                              (R23)

Nonnegative localization and boundedness of G justify the full-mark
passage. No step replaces G by an auxiliary envelope. The useful
pointwise inequality is

    G[z-1-log z] >= (sqrt(G')-sqrt(G))^2
                          >= (G'-G)^2/4,
    z=G'/G.

Consequently, for the FULL actual jump energy,

    E int_0^U_total Gamma_(a_mode)(G) du <=4a K_0.          (R24)

In particular this includes all small marks and every actual exit mark.
Since all actual rows are bounded below by lambda_*,

    Gamma_k(G)<= (Lambda/lambda_*) Gamma_(a_mode)(G),
    B_k<= (Lambda/lambda_*) B_mode.                        (R25)

Thus the same O(a K_0) bounds hold for the ORIGINAL PDE row evaluated
on the full actual operational occupation, including frozen-calendar
auxiliary states. This is a coefficient comparison of a nonnegative
integrand, not an original-law occupation transfer.

Finally, even pairing in R22 gives

    P_G+N_G <= a(P+N)+B_1,
    |YG|<=a|YF|,

where B_1 is the bracket for the unit constant stable row. R11 and
R23 bound its integral by a K_0/lambda_*. Therefore R21--R25 give

    E int_0^U_total
      [P_G+N_G+|YG|+|L_kG|+Gamma_k(G)]du
                        <=C_* a(H_0+T).                 (R26)

The absolute original action `|(Y+L_k)G|` is paid as well. In the native
normalization a=alpha/2, all quantities in R26 vanish at order alpha
when H_0 and T stay bounded. There is no auxiliary tiny-mark energy
exception and no energy quadrature hypothesis.

R21 is a linear paired-curvature estimate for the unscaled height. It
does NOT assert a finite full squared-jump energy of unbounded F:
the latter can fail at stable tail receivers.

## 7. Common two-height law and native stage order

For complementary complete heights F_0,F_1 satisfying

    F_0+F_1>=D_alpha>2H,

choose one common finite library satisfying R4 for both fields. The
live height guard F_i<H uniquely identifies i=argmin(F_0,F_1).
Use that current phase selector in R7 and in every mode decision.
The rules then define one common extended-state Markov policy. The
extra state consists of the ordinary held mode/action; an immutable
initial color is not an input to the policy.

At a jump that changes the minimizing index, the old own height at the
receiver is at least D_alpha/2>H. Such a receiver is already the old
law's true height exit. A continuous change of index first encounters
the same height guard. Record the old own terminal height, determined
by the pre-exit phase selector. This is exactly CHK35's source/receiver
killing convention, not a replacement by the new smaller height.
Thus each initially colored law retains its own R14--R26 globally
up to its honest stop. No rare-error expectation transfer is needed.

For native ZBU inputs, fix c,eta0,kappa and positive q_r,q_t using the
structural source bound. The uniform natural clock and full-row bounds
give CTS35's half-space-or-failure estimate at every stable order, with
calendar speed either zero or one. One may then choose large phase and
height guards, using R14 and R16, before taking alpha small and choosing
the classical stage, mark library and hysteresis tolerance. The latter
choices may have arbitrarily fine stage-dependent switching scales;
all displayed resource bounds survive them. Every finite law used in
the argument is actual and has all of its small and large stable marks.

If a future argument needs a limiting common policy or a limiting
martingale law, that passage must be proved separately. The finite-stage
resource assertions do not assume uniform Feller continuity of the
switching kernels or convergence of their thresholds.

## 8. What has changed, and what remains open

HSC/KHC obtain local original generator-contact inequalities through an
attained global obstacle value. The ranked negative-action law reaches
the corresponding local good set directly and uses ORIGINAL F throughout
the journey. It does not claim its stopping receiver attains that Snell
value. Attainment is unnecessary for R12 and R6, which are the contact
inequalities used in the reference-source comparison.

The new full-clock statements are R21 and R26: both receiving-curvature
signs, the original material derivative, and full native exponential
energy are paid on pure velocity and kinetic auxiliary segments as
well as on physical reference segments. This removes the particular
Snell-only auxiliary source/energy limitation.

The two opposite native spacetime occupation measures can still be
mutually singular in a weak limit under the existing TAR argument.
The theorem does not prove that their common feedback, full stable
activity, bounded natural clock and new all-operational action bounds
force positive same-clock overlap. Spatial crossing is still weaker
than phase meeting or an occupation trace at a meeting time. That
communication implication is the next mathematical obligation.
