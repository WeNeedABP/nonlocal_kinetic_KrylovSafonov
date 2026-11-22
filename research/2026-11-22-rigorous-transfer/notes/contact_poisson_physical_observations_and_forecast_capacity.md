# Poisson physical observations pay predictable forecast posteriors

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **PFC35-contact**.
Status: **proved actual-law observation and capacity interface;
independent audit requested**.

A physical observation clock, independent of the reference noise, turns
TAR's ordinary occupation error into an endpoint error with its exact
calendar weight. The following reference interval then gives an explicit
forecast posterior. Its high-posterior set is predictable before the
preceding physical interval after exposing two independent clock lengths
for analysis. This supplies a genuine soft endpoint budget for the
porosity clock test. No arbitrary deterministic endpoint trace is used.

The geometric conclusion is a bound on multiscale holes near actual
ballistic forecasts. It does not prove that opposite populations create
enough such holes. Broad moving color regions, and a selected spatial
crossing, are not excluded merely by this estimate.

## 1. Exact law, observation, and stopping premises

Let 0<T<infinity and h>0. Let

    0=t_0<t_1<t_2<...,
    Delta_j=t_j-t_(j-1),

be an independent Poisson clock on CALENDAR time with rate 1/h. Thus
the Delta_j are independent exponentials of mean h. Extend this clock
past T for calculations, but the actual experiment stops at T or its
earlier true termination.

Between calendar observation times, the physical law is exactly

    dX=V dt,       dV=dJ,

where J is the constant isotropic symmetric sigma-stable reference.
At a live observation t_j one may run an arbitrary velocity-only
auxiliary excursion; throughout it calendar time and X are frozen.
It either returns or terminates the entire law at its actual receiver.
Its full row is increment-even, bounded above and below by positive
structural multiples of the stable measure, and has no extra drift.
An initial auxiliary excursion at t=0 is also allowed.

The auxiliary policy may use the current phase and past observations,
but does not inspect FUTURE physical Poisson increments or future
physical noise. The constant reference segment is not interrupted by
another state-triggered switch: its only earlier interruption is a
TRUE termination of the whole experiment. This distinction is needed
for the exact forecast formula below.

Assume the actual expected auxiliary clock is finite. Denote by C the
event of calendar completion T, by F its complement, and by F_phys
the event of a true termination during a physical interval. The full
operational occupation includes physical and paused auxiliary time.

Let e(t,x) be a deterministic Borel function in [0,1]. It is the own
classification error in the native application. Extend it arbitrarily
within [0,1] outside the actual source box, so every virtual reference
endpoint below has a bounded value. No source equation is evaluated at
that extension. Put

    R_phys=E int_(physical, before termination) e(t,X_t) dt,
    R_op=E int_(all operational, before termination) e(t_u,X_u) du.
                                                               (F1)

Plainly R_phys<=R_op. All estimates below use this actual law.

## 2. Campbell's formula and actual auxiliary returns

At a physical observation there is no simultaneous reference jump
almost surely. The pre-auxiliary and post-auxiliary base coordinates
are the SAME (t_j,X_(t_j)). Consequently, if B_j denotes an actual
nonterminal auxiliary return at t_j, then

    h E sum_(j>=1, t_j<T) 1_(B_j) e(t_j,X_(t_j))
          <= R_phys.                                      (F2)

Indeed, count every physical Poisson observation from a live source,
including one that subsequently causes a true auxiliary termination.
This only enlarges the sum. Its predictable compensator is 1/h times
calendar occupation. The deterministic Borel function of (t,X_t) is
predictable because X is continuous. The preterminal stochastic
interval includes the observation causing termination, in the usual
counting-process convention.

One can equivalently collapse each completed auxiliary excursion into
its calendar-time velocity kernel. Future Poisson increments are still
independent of the past because the policy has not inspected them.
The resulting calendar filtration therefore gives exactly the same
compensator. Paused operational durations do not advance this clock.

The optional initial return j=0 contributes at most h if it is included
in F2. No claim is made about its unweighted classifier value.

Only the PHYSICAL observation clock is needed. An auxiliary contact
may be attained at an arbitrary stopping time: freezing t and X makes
its spatial classifier value equal to that at the preceding physical
observation. In particular no Poisson endpoint assertion about the
auxiliary velocity is involved.

## 3. The next physical interval gives an explicit forecast posterior

For s>0 and t+s<T define

    q(t,s,y)=E e(t+s, s y+I_s),
    I_s=int_0^s (s-r)dJ_r.                               (F3)

The vector I_s/s is symmetric stable, with characteristic function

    E exp(i xi.(I_s/s))
        =exp[-c_ref |xi|^sigma s/(1+sigma)],              (F4)

where c_ref is the fixed characteristic-exponent constant of J.
Thus q is a known stable convolution of the deterministic spatial
classifier at time t+s. It is continuous in y, even if e is merely
Borel. For a return state (x,v), the argument is exactly

    y=(x+s v)/s.                                         (F5)

After a return at t_j, take s=Delta_(j+1). Conditional on that return
state and on s, the uninterrupted next physical reference interval
has error expectation q(t_j,s,y). On survival to its observation this
is the actual next observation error. On a true physical termination,
the virtual uninterrupted error is at most one. Since the entire law
terminates, there is at most ONE such failed physical interval.

It follows that

    h E sum_(j>=0, B_j, t_(j+1)<T)
          q(t_j,Delta_(j+1),
                 [X_(t_j)+Delta_(j+1)V_out,j]/Delta_(j+1))
       <= R_phys+h P(F_phys).                           (F6)

The return at j=0 is allowed here: its next observation is one of the
observations counted by Campbell. Each subsequent physical observation
is the endpoint of at most one summand. This proves F6 without an
additional initial classifier charge.

The last physical interval clipped by T is OMITTED from this sum.
Its endpoint is not a Poisson observation, and no observation estimate
is assigned to it. Its actual original terminal reward remains in the
separate source/height ledger of the law.

Fix 0<epsilon<1 and define the closed set

    E_(t,s)={y:q(t,s,y)<=epsilon}.                        (F7)

Markov's inequality applied to F6 gives the literal soft endpoint bound

    h E sum_(j>=0, B_j, t_(j+1)<T)
        1_([X_(t_j)+Delta_(j+1)V_out,j]/Delta_(j+1)
                                                 notin E_(t_j,Delta_(j+1)))
       <= [R_phys+h P(F_phys)]/epsilon.                 (F8)

It is an expectation under the original experiment. It is not a
refitted row, an observed-field source inequality, or an old-law budget
assigned to a new process.

## 4. Why the forecast target is predictable for the preceding interval

Consider the return at t_j, and its preceding physical interval of
length Delta_j. At the beginning t_(j-1), expose Delta_j and
Delta_(j+1) FOR THE CONDITIONAL CALCULATION. The next target

    E_j=E_(t_j,Delta_(j+1))                               (F9)

is then determined by the past calendar time, these two independent
lengths, and the fixed classifier. It uses no new physical noise.
The actual policy still does not inspect future clock increments.

Conditioning on these independent lengths for a reference-increment
calculation does not replace the natural filtration used in Campbell's
formula. The two identities are expectations under the same law. The
nonanticipation premise ensures that the preceding return state has
not already encoded a future physical clock length.

Write s=Delta_(j+1), Delta=Delta_j. Before the auxiliary excursion at
t_j, the forecast for that NEXT interval is

    (X_end+s V_end)/s
       =X_start/s+(1+Delta/s)V_start
                    +int_0^Delta[1+(Delta-r)/s]dJ_r.      (F10)

If both Delta and s lie in [h,2h], the last term is symmetric stable
with Levy intensity between positive structural multiples of h.
All weights in the integral lie between 1 and 3. Thus POR's physical
credit applies at scale h^(1/sigma), even though the forecast lag s
need not equal the preceding physical duration Delta.

During the following auxiliary excursion, X and t stay fixed and a
velocity mark w shifts this forecast by exactly w. The same POR gap
potential is therefore a valid full-generator test throughout that
actual excursion.

## 5. An actual local hole-count budget in one spatial dimension

This section uses d=1. Fix 0<kappa<1/64, set theta=kappa/4, and take
Q>A, where A is a sufficiently large structural stable-tail constant.
Set

    R=Q h^(1/sigma),
    r_n=R theta^n,       r_n>=A h^(1/sigma).               (F11)

For a closed set E and a center b, let N_E(b) count those scales r_n
for which (b-r_n,b+r_n) contains an interval of radius 2 kappa r_n
disjoint from E. Each such hole has the separated middle interval
used in POR. A hole is counted only once at its scale.

At a live physical start t_(j-1), for an ODD j whose two lengths lie
in [h,2h] and whose t_(j+1)<T, define the known ballistic center

    b_j=X_start/s+(1+Delta/s)V_start,
    E_j=E_(t_j,s),       s=Delta_(j+1).                  (F12)

Then

    E sum_(selected live starts j) h N_(E_j)(b_j)
       <=C E U_aux
          +C Q^sigma [R_phys/epsilon
                      +h P(F_phys)/epsilon+h P(F)].     (F13)

There is no global porosity hypothesis in F13. It counts the holes
that actually exist around these conditional ballistic centers.

To prove it, use POR's gap potential g_(E_j,R). Its generator is at
least -C for every permitted auxiliary row, independently of the gap
geometry. For each counted scale, F10 and POR's one-jump argument
give at least c h expected physical payoff. The distance annuli are
disjoint. Their contributions therefore sum to c h N_(E_j)(b_j).
The target is known before the physical noise by Section 4.

On a nonterminal auxiliary return, g is zero on E_j and at most
C R^sigma outside it. The sum of these return potentials is bounded
by `C R^sigma/h` times F8, namely
`C Q^sigma[R_phys+h P(F_phys)]/epsilon`.
At a true physical or auxiliary failure the potential is at most
C R^sigma, and that failure is counted only once. This is the last
term in F13. The exact smooth-test and first-failure arguments are
POR/SPC; no additional terminal contribution is discarded.

If E_j is empty, take g identically R^sigma. Every return is then a
violation and the same bound holds. Its physical payoff dominates
the asserted h times the finite scale count, after a structural
constant adjustment, since `h log Q<=C Q^sigma h`.

There are almost surely finitely many physical observations before
T, with finite mean T/h. Applying the argument first to their first
n cycles and then increasing n justifies the random count. The
nonnegative return debit is integrable by F8, the potentials are
bounded by C R^sigma, and the actual expected auxiliary clock is
finite. No new count-cap exit is introduced into the law.

## 6. Uniform-hole consequence and what it does not prove

Suppose, additionally, every selected live center in Section 5 has
a hole at every scale in F11. Let

    n(Q)=1+floor(log(Q/A)/log(4/kappa)).                  (F14)

There are constants c,C such that, for T/h sufficiently large,

    E U_aux >= c T n(Q)[P(C)-C exp(-cT/h)]
       -C Q^sigma [R_phys/epsilon
                   +h P(F_phys)/epsilon+h P(F)].        (F15)

Here is an explicit count justification that does not condition the
Poisson clock on completion. Take the first 2m independent calendar
lengths, with m=floor(T/(16h)). Their sum is at most T/2 except on an
event of probability exp(-cT/h). Among the m disjoint pairs, the
events that both lengths lie in [h,2h] are independent with fixed
positive probability `(exp(-1)-exp(-2))^2`. Except on another event
of exponentially small probability, a fixed positive fraction of
the pairs is good. Thus at least cT/h selected odd starts occur
before T on that clock event. On completion all of them are live.
Intersecting with C loses at most the unconditional exceptional
clock probability, proving F15 from F13.

For native HSC/TAR laws, R_phys<=R_op<=C alpha at the declared fixed
radii and height/clock budgets. A family with completion probability
bounded below and bounded auxiliary clock therefore cannot satisfy
the uniform-hole premise if Q tends to infinity slowly enough that

    alpha Q^sigma->0,       h Q^sigma->0.                 (F16)

No relation alpha/h is required. More generally F13 is the available
bound when the high-posterior sets have only some of those holes.

Nothing here establishes the uniform-hole premise for native fields.
High-posterior sets can contain broad intervals. A spatial crossing
of opposite paths does not automatically create holes for a positive
calendar fraction of the selected starts. The single-next-interval
forecast also cannot be replaced by a macroscopic forecast through
many intervening auxiliary excursions without a new argument.

## 7. Compatibility with the fixed-stage HSC source construction

HSC35,
`contact_full_height_stable_obstacle_and_natural_clock.md`,
`0e8249ad3d1424af7cec8284c31d0acd452aa368`, uses pure velocity
auxiliary excursions, so its current (t,X) is frozen during them.
Its auxiliary observation length can remain deterministic. Replace
only its deterministic PHYSICAL mesh by the independent rate-1/h
calendar clock above. The original frozen obstacle and its selectors
do not inspect future physical clock lengths.

At a fixed classical stage, the original contact source inequality
transfers over these short physical segments just as it did over a
deterministic mesh. To make the order explicit, let D be the bounded
continuous source-defect function on the live compact, zero up to
the fixed auxiliary contact error at every allowed physical birth.
Choose a displacement tolerance delta, then an age a_0 so small that
the kinetic drift is small and the upper-row maximal estimate
`C a_0 delta^(-sigma)` is small. The defect on ages at most a_0 and
small displacement is bounded by its fixed-stage modulus. The
remaining short-age contribution has the displayed maximal bound.

For the long-age contribution, the physical Poisson calendar gives

    E int_(physical) 1_(age>a_0) dt<=T exp(-a_0/h).

The same estimate follows by summing the exponential residual lengths.
The physical increment and the new clock are independent conditional
on each physical birth. Thus first taking the fixed-stage modulus
and a_0 errors small, then h small, makes the integrated defect
arbitrarily small. True early exits only shorten the intervals. The
last calendar interval is kept with its actual terminal reward.

Consequently the HSC unscaled terminal-height, natural-clock and
source estimates retain their original bounds with an arbitrarily
small fixed-stage error. TAR35,
`communication_full_exit_height_operational_receivers.md`,
`2f43706812ae8805c856dad27914eac436af7321`, and OLC35,
`communication_operational_logscale_classifier_budget.md`,
`a09cff9284b5d4f404f2c8ed5c49ae3aba165d1c`, then provide the SAME
actual classifier and R_op<=C alpha on this new, explicitly
constructed law. No old-law occupation is transferred by fiat.

This compatibility paragraph does not cover kinetic auxiliary actions
that advance calendar time, or a physical mode interrupted at additional
state-dependent switching times. Those variants require a new clock and
forecast bookkeeping calculation. The present theorem retains its exact
constant-reference interval premise.
