# A kinetic-action height obstacle has pointwise controlled original contacts

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **KHC35**.
Status: **finite grid theorem and native contact separation;
independent audit requested**.

Add a genuine low-intensity kinetic action to the full-height residual
obstacle. Every action still has a full stable floor. At an attained
contact, the two lower generator tests and the original upper source
bound control BOTH original receiving-curvature signs pointwise, hence
also the original material derivative. Opposite native low-height
contacts have separated spacetime projections. The kinetic auxiliary
action is allowed to continue off contact, however; a spatial crossing
may occur on that part. This remaining point is not suppressed.

The use of separate running costs was suggested by `/root/contact_envelope`:
a large kinetic-action cost makes its calendar duration small without
changing the height/clock budget coming from the residual contact test.
The contact curvature constant grows with that cost, so this observation
alone does not close the crossing argument.

## 1. Complete original data and three literal modes

Use the complete F and explicit receiving/source premises of HSC35,
`contact_full_height_stable_obstacle_and_natural_clock.md`,
`0e8249ad3d1424af7cec8284c31d0acd452aa368`:

    F>=0,    (Y+L_k)F<=C,    lambda<=k(w)=k(-w)<=Lambda.       (K1)

Keep the full actual receiver, fixed-stage classical moduli and sub-sigma
velocity growth. For the pointwise contact conclusion assume K1 pointwise,
as it is for the native ZBU classical inputs. More generally it is enough
that the continuous extremal inequality

    YF+lambda P_F-Lambda N_F<=C

holds pointwise. If K1 only holds almost everywhere, this last conclusion
follows when the full paired extrema are continuous on the source box;
the stated core/annulus/tail modulus premises give precisely that
continuity. No evaluation of a merely measurable row on a singular
contact set is otherwise made.

Fix

    0<c<lambda,   0<eta0<lambda-c,
    M=Lambda-c,   eta1=lambda-c-eta0>0,
    0<epsilon<1,
    q_r>0,        q_t>0.                                  (K2)

The pure velocity auxiliary actions have the exact stable-floor rows
`a_I=eta0+(M-eta0)1_(union of finitely many symmetric mark cells)` from
HSC. Their generators are `L_(a_I)` with calendar and position frozen,
and their running cost is q_r.

The additional auxiliary action has generator

    A_epsilon=Y+epsilon L_c,

so it runs the actual constant epsilon*c-stable kinetic process, advances
calendar time and position by `dt=du`, `dX=V du`, and has running cost q_t.
There is no deterministic velocity drift. Ordinary physical segments use
`A_c=Y+L_c` as before.

All three modes retain full stable jumps, with operational row bounds

    lambda_*=min(eta0,epsilon*c),
    Lambda_*=max(M,c).                                  (K3)

Only original physical segments will use the source equation in the
height ledger. The kinetic auxiliary mode is not silently treated as
an original-source solution.

## 2. A finite common calendar grid avoids a terminal-time gap

Fix a horizon T and a grid length h=T/N. BOTH physical segments and
auxiliary observation intervals use this h. At a live observation or
physical restart the calendar time is a grid point. A surviving pure
velocity action leaves that point unchanged; a surviving kinetic action
advances it by exactly h. A surviving physical segment also advances it
by h. Any earlier source/height exit terminates the whole law at its
actual receiver. At calendar T the receiver is terminal and pays F.

Use outer auxiliary guards

    |x|,|v|<2R,       F<H,       t<T,

and the inner physical guards `|x|,|v|<R`, `F<H/2`. The original source
and all contact tests are used inside a legal larger source box. If a
completed auxiliary contact fails the inner physical guard, terminate
there with its actual F before resuming a physical segment.

For each grid state the action kernel runs its literal process until
`theta=h wedge first outer exit`, with boundary reward the ACTUAL F.
At the last grid point t=T-h, a surviving kinetic action lasts the full h
and then terminates at T. Thus there is no shortened unbuffered calendar
step. Operator moduli apply up to T, but no future source beyond T is
assumed. The spatial/velocity and height buffers are the same ones used
in HSC.

On this finite calendar grid set S_0=F and iterate

    S_(n+1)=min{F,
          min_I [E S_n(next under L_(a_I))+q_r E theta],
          E S_n(next under A_epsilon)+q_t E theta},           (K4)

with S_n=F at every true terminal state. Pure velocity iterations may
repeat at one calendar point; this is the only unbounded observation
count. HSC's monotone convergence applies to each finite action kernel,
dominated by its integrable full F receiver. The limit S is Borel.
Choose the first minimizing action whenever S<F, and stop at S=F.

If U_r and U_t are the total durations of the two auxiliary action types
in a single excursion, the exact attained identity is

    F(sender)-E F(receiver)=W+q_r E U_r+q_t E U_t,
    W=F-S>=0.                                             (K5)

Its proof is HSC's terminal/survivor decomposition. The survivor is bounded
by H and its probability tends to zero; all actual accumulated terminal
rewards are nonnegative. The positive lower cost `min(q_r,q_t)` bounds
mean duration and observation count. All but the final forced-exit
observation last h. Thus the selected excursion is finite almost surely,
attains the value, and pays the actual unbounded terminal height.

The same grid length may be taken arbitrarily small at the fixed stage.
Both the short-observation and physical near-contact errors tend to zero
as h decreases. No argument requires the two lengths to have different
asymptotic orders. Finite mark cells are fixed before this final choice.

## 3. Pointwise original curvature at an attained live contact

At a buffered S=F contact, the two sets of short-step competitors give

    M N_F-eta0 P_F<=q_r+e_r,
    (Y+epsilon L_c)F>=-q_t-e_t.                       (K6)

Here e_r includes finite mark and observation errors, while e_t is the
fixed-stage kinetic-observation error. They can be made uniformly small
on the stated compact buffered contact region. The proof tests ORIGINAL
F with stopped Dynkin, not derivatives of the possibly nonsmooth S.
The calendar-grid observation rule in Section 2 supplies a full interval
up to the terminal grid boundary.

The original extremal source and the first inequality imply

    (Y+L_c)F<=C+q_r+e_r-eta1 P_F.                     (K7)

Put `r=(1-epsilon)c>0` and

    D=eta1+r(1-eta0/M)>0.

Subtracting the second inequality in K6 from K7 gives
`r(P_F-N_F)<=C+q_r+q_t+e_r+e_t-eta1 P_F`.
Use `N_F<=(q_r+e_r+eta0 P_F)/M` to obtain the POINTWISE bound

    P_F <= [C+q_r+q_t+r q_r/M
                       +(1+r/M)e_r+e_t]/D=:P_* ,
    N_F <= (q_r+e_r+eta0 P_*)/M=:N_* .                (K8)

The denominator is positive since eta0<M. Both constants are independent
of alpha and the later classical stage when C,q_r,q_t are fixed and the
finite errors have been chosen small.

Furthermore

    YF>=-q_t-e_t-epsilon*c P_*,
    YF<=C+Lambda N_* .                               (K9)

Thus the original material and full row actions are pointwise bounded
at these contacts. This is stronger than an occupation bound, but it is
ONLY a contact statement. Original F along a continuing kinetic
auxiliary segment is not asserted to satisfy K8--9.

## 4. Full height, natural clock and exceptional calendar duration

Run physical reference segments between the attained excursions, keeping
all actual source/height/terminal receivers. The first contact test in
K6, transferred over the next physical segment by fixed-stage continuity,
gives the same HSC source bound `A_cF<=C+q_r-eta1 P_F+error`.
Let T_p be the total ordinary physical reference duration, and let
`U_r,U_t` now denote the totals over ALL auxiliary excursions. Calendar
time satisfies exactly

    t_terminal=T_p+U_t<=T,
    U_operational=T_p+U_t+U_r=t_terminal+U_r.          (K10)

The source/height telescope gives

    E F(terminal)+eta1 E int_physical P_F dt+E sum W
           +q_r E U_r+q_t E U_t
          <=H0+(C+q_r)E T_p+error
          <=K:=H0+(C+q_r)T+error.                    (K11)

The opposite physical curvature and absolute physical original material
and row actions have the same bounds as HSC with q=q_r. The full actual
terminal value and every auxiliary action cost are retained.

In particular

    E U_operational<=2T+(H0+C T+error)/q_r,
    E U_t<=K/q_t.                                    (K12)

The first bound has NO q_t dependence. The second is the literal
calendar duration of continuing kinetic auxiliary motion, including
any portion ending at a true exit. Neither duration is omitted from
operational receiving compensation.

The full stable bounds K3, the kinetic calendar identity K10, and K12
permit CTS's half-space spreading argument at every `0<sigma<2`.
The actual source-box failure is bounded by the stable maximal estimate,
and a height-guard exit has terminal F at least H/2, so its probability
is at most `2K/H`. In the native zero-birth application choose
`q_r=C0+1`; the resulting clock upper bound is `3T+o(1)`, independent
of q_t, R and H. One may therefore select the CTS constant, R and H
before choosing a large q_t. Exact calendar completion remains T.

## 5. Native separation of opposite contact projections

Use the two complete native ZBU fields and fixed source radius R, height
H and costs. For contacts whose velocities are in the declared compact
box, select one common receiver ball U outside a larger velocity guard.
If u in U and v is a contact velocity, nonnegativity at the opposite
receiver gives

    F(t,x,u)<= [delta_(u-v)^2 F(t,x,v)]_++2F(t,x,v).

Since the relevant mark lengths are uniformly bounded, K8 yields

    average_(u in U) F(t,x,u)<=2H+C_R P_* .            (K13)

This is pointwise at each attained low-height contact, rather than an
estimate integrated against an occupation measure.

At two opposite such contacts, the native asynchronous comparison from
MAP29 and TAR35 gives, after averaging this SAME receiving u,

    (1-D_R((t,x),(s,y))^alpha)_+/alpha
       <=4H+2C_R P_*+C_nat+2delta_j/alpha.            (K14)

Here D_R is the explicit common-receiver spacetime distance in TAR35,
and `delta_j` is the classical approximation error. At fixed costs,
R,H and sufficiently accurate stage, then small alpha, K14 gives a
strict structural positive lower bound on D_R. At equal calendar time
it gives a positive lower bound on the spatial distance. In particular
two opposite low-height contacts cannot have exactly the same (t,x).

The contact separation constant depends on q_t through P_*; its simple
bound behaves like `exp[-C_R(H+q_t+1)]`. There is no claim of a uniform
positive separation as q_t tends to infinity.

## 6. The remaining continuation-region obstruction

The construction gives actual complete bounded-height paths with scalar
spatial crossings, while opposite CONTACT projections are separated.
A crossing may occur during a continuing kinetic auxiliary action, where
calendar and position advance but F need not be a contact. K12 makes
that exceptional calendar duration at most K/q_t in expectation.
The available contact separation, however, can be exponentially smaller
than 1/q_t. It is therefore invalid to subtract that expected duration
from a crossing probability without a new estimate on how the crossing
uses such intervals.

The obstacle value S is lower constrained by both auxiliary generators,
and one chosen generator has its continuation equality. This does not
by itself furnish an ORIGINAL upper source inequality for S off contact.
Likewise the upper source for F does not make K8 hold off contact.
Neither substitution is used in the theorem.

A useful next question is whether the common native two-color structure,
the signed action ledger, or a genuinely geometric lower bound on
continuation intervals can close this exact gap. The present finite
construction proves the pointwise contact resource and its cost tradeoff,
not such a closure and not the full target.
