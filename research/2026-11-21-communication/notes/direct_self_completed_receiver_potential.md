# SRP36 — Self-completed actual receiving-height potentials

21 November 2026. Author: `/root/direct_proof`.
**New auxiliary actual-law construction, version 2; independent audit requested.**
Version 2 explicitly keeps every potential in the original filtration;
the exact first version is preserved under `../versions/` with suffix
`0638f593`.
This strengthens TRP36 on one fixed legal slab. The completed source pays
the TRUE augmented receiving height, including its own future potential.
The logarithmic version still adds only logarithmic growth to the original
height. Its scale/entrance faces remain part of the ledger, and no complete
communication or unrestricted Hölder theorem is claimed.

## 1. Fixed actual channel and its optional potential operator

Use the actual HSP law and the legal conservative slab `[a,b]` of TRP36.
The original height is `H>=0`, finite and càdlàg, with upper source `A`.
The original physical row, all receivers and all future trajectories are
unchanged. Choose a genuine finite base channel

    j_t(V_-)rho_t(u)du <= original physical receiving row,
    0<=j_t<=c0.                                            (S1)

Mark it with a fixed predictable SENDER weight `w(H_-) in (0,1]`. This
weight always uses the ORIGINAL H, including after the construction below.
Let N be the resulting actual simple marked counting process. Its
predictable total intensity is `a_t=j_t(V_-)w(H_-)<=c0`. Independent thinning
enlarges the filtration in the usual way; it does not alter any physical
jump or future law. Write F for the ORIGINAL filtration and G for this
enlargement, and take the auxiliary thinning variables independent of the
complete original path. The selected count on this finite slab is finite a.s.

For a nonnegative ORIGINAL-F-adapted càdlàg process Y with the indicated integrability,
define the optional potential

    (K Y)_t=E[sum_(t<s<=b, s in N) Y_s | G_t].               (S2)

The actual POST-jump value Y_s appears in S2. Its compensator is obtained
from the actual joint receiving mark. The martingale regularization gives
the càdlàg version of S2, with terminal value zero. This is an operator on
processes on the SAME probability space, not an operator on a newly chosen
Markov continuation. In fact K Y is ORIGINAL-F-adapted: first average the
independent thinning variables conditional on the full original path.
The future selected sum becomes the sum over original physical jumps of
their original acceptance probability times Y_s. Its original optional
compensator is an F-predictable integral. Conditioning that integral on
F_t gives S2; the already revealed independent thinning variables add no
information about the original future once F_t is given. Thus K maps
original-adapted processes to original-adapted processes.

This induction starts from the original H, so every Q_n, P and Hbar below
is F-adapted. At an actual physical jump their post values are unaffected
by the newly revealed auxiliary thinning bit. Consequently the receiving
conditional expectation in S12 needs no additional conditioning on
acceptance. For a general G-adapted Y_s depending on that current bit this
would be false; such processes are not the domain used here. Conditional
formulas below can be read in G, or in F for the original-adapted values.

For bounded Y_s obeying a deterministic nonnegative bound f(s),

    0<=(K Y)_t<=c0 int_t^b f(s)ds.                         (S3)

This follows by taking the conditional compensator of the actual selected
sum. In particular K preserves positivity and is a Volterra operator.
Potential integrals use `(t,b]`, so a mark already observed at t is never
counted again.

## 2. A bounded reservoir gives a bounded first potential

Take any bounded reservoir `phi` from GRC36: `phi(0)=0`, increasing and
concave, `w=phi' in (0,1]`, and `phi<=L`. The actual concavity debit gives

    Q0_t:=(K H)_t<=phi(H_t)+(A+c0 L)(b-t)
                       <=C0:=L+(A+c0 L)(b-a).             (S4)

The entire selected receiving-height sum is integrable, even without an
entrance moment of H. Formula S4 is the conditional bound of TRP36 T3--6.
Set recursively

    Q_(n+1)=K Q_n,      n>=0.                              (S5)

By S3 and induction, simultaneously at all times,

    0<=Q_n(t)<=C0 [c0(b-t)]^n/n!.                         (S6)

The conditional bound first holds at deterministic times and extends by
the càdlàg versions. It also holds directly at honest stopping times.

## 3. Exact positive Volterra completion

Fix any finite `eta>=0` and set

    P_t=sum_(n>=0) eta^n Q_n(t),
    Hbar_t=H_t+eta P_t.                                   (S7)

There is no smallness restriction on `eta c0(b-a)`: S6 is factorial, not
geometric. The series converges uniformly on the whole slab, and

    0<=P_t<=C0 exp[eta c0(b-t)].                           (S8)

Thus P is càdlàg and nonnegative. Monotone conditional expectation and S5
give the exact fixed-point identity

    P=K H+eta K P=K Hbar.                                 (S9)

This is the unique bounded adapted solution of `P=K H+eta K P`: the
difference of two solutions equals `eta^n K^n` of their difference, whose
supremum is at most `C[eta c0(b-a)]^n/n!`, tending to zero. The construction
never changes the thinning weight to `w(Hbar)` and hence never changes N.

One can also express the series entirely through the actual selected
history. Iterated optional conditioning at its successive stopping times
gives

    Q_n(t)=E[sum_(t<s1<...<s_(n+1)<=b, sj in N)
                                          H_(s_(n+1)) | F_t]. (S10)

Consequently

    P_t=E[sum_(t<s<=b, s in N)
                  (1+eta)^(N((t,s))) H_s | F_t].           (S11)

Here `N((t,s))` counts selected marks strictly before s. Each ordered tuple
is counted once. The factorial bound justifies the finite expectation in
S11; the sum is finite pathwise since N is finite. This representation
makes the use of the original future explicit.

## 4. The completed source pays the true completed receiver

Let

    Bbar_t = j_t(V_-)w(H_-)
               int rho_t(u) E[Hbar_t | F_(t-), receiver u]du. (S12)

This is the predictable compensator density of the sum of the TRUE
augmented post-jump height over N. In particular both the original height
and the actual post-potential `P_t` are inside its conditional mark.
Identity S9 says

    P_t=E[int_t^b Bbar_s ds | F_t].                         (S13)

The integral is in L1, since `E int_a^b Bbar=E P_a<=C0 exp(eta c0(b-a))`.
Therefore

    dP_t=dM_t-Bbar_t dt,
    dHbar_t <= (A-eta Bbar_t)dt+d(local martingale).        (S14)

The original decreasing height compensator and every actual vertical
component remain. For finite-mean original initial components this is
the ordinary supermartingale identity; the standard original localization
handles the remaining components. The physical phase and row are exactly
the original ones.

The completed height is nonnegative, finite at all times, and satisfies

    Hbar_t>=H_t,       Hbar_b=H_b.                         (S15)

It thus retains the native own-height trace. Any native all-receiver lower
bound `H0'+H1'>=L_native(x0,x1)` automatically gives the same bound for the
TRUE augmented receivers. For a decreasing convex feature g, the source
in the product current is

    A g'(Hbar)K + eta[-g'(Hbar)]K Bbar.                    (S16)

The full original receiving remainder is still evaluated at Hbar'. It
includes the true potential jump, and no receiving height is replaced by
a minimizer. TRP36's full-L source coupling applies now with the actual
augmented receiving heights themselves and the unchanged sender factor
`w(H)`. The coupling mass and every ordinary/singular current face remain
the ones specified there.

## 5. A bounded reservoir pays logarithmic receivers under a larger sender

There is a useful separate inequality for the logarithmic sender

    w_log(h)=1/(1+h),       ell(h)=log(1+h).                (S17)

It is not the derivative of a bounded reservoir. Nevertheless its
LOGARITHMIC receiving values are paid by the bounded rational reservoir
`phi_1(h)=h/(1+h)`. Its exact debit is

    D1(h,h')=(h'-h)^2/[(1+h)^2(1+h')].                     (S18)

For every `h,h'>=0`,

    w_log(h) ell(h') <=D1(h,h')+1.                        (S19)

To prove this, put `a=1+h>=1`, `y=1+h'>=1` and use
`log(y/a)<=y/a-1`:

    log y/a <=y/a^2+(log a-1)/a
             =D1(h,h')+(1+log a)/a-1/y
             <=D1(h,h')+1.

The last inequality uses `(1+log a)/a<=1` for `a>=1`. This includes every
receiving overshoot; no truncation or moment of H is needed.

Now let K be the operator S2 for the channel thinned by THIS logarithmic
sender, and retain the same base rate bound c0. Multiplying S19 by the
base-channel acceptance at actual physical jumps, then using the complete
rational concavity debit, gives for every honest t

    (K ell(H))_t<=phi_1(H_t)+(A+c0)(b-t)
                           <=1+(A+c0)(b-t).                (S20)

All D1 debits are on the original actual path. The logarithmic sender does
not entitle one to a second independent copy of that debit in an eventual
current estimate. Here S20 is used solely to establish finiteness of the
new optional potential; its source S14 must then be retained exactly.

## 6. Self-completion still costs only logarithmic entrance growth

Assume `E log(1+H_a)<infinity` for this cohort. The conditional logarithmic
receiver estimate from TRP36 is

    Q0_t=(K H)_t<=2ell(H_t)+2C(b-t),       C=A+c0.          (S21)

It gives integrability and a càdlàg version of Q0, although Q0 need not be
bounded. Applying K once more, S20 and the deterministic count bound S3
give, with `l=b-t`,

    Q1_t=(K Q0)_t
       <=2(K ell(H))_t+2C K[(b-s)]_t
       <=2phi_1(H_t)+2C l+C c0 l^2
       <=D0:=2+2C(b-a)+C c0(b-a)^2.                       (S22)

Thus the SECOND potential is uniformly bounded. For `n>=1`,

    0<=Q_n(t)<=D0[c0(b-t)]^(n-1)/(n-1)!.                  (S23)

The same Volterra series converges, with Q0 kept separately:

    P_t=Q0_t+sum_(n>=1) eta^n Q_n(t),
    0<=P_t<=2ell(H_t)+2C(b-t)
                           +eta D0 exp[eta c0(b-t)].       (S24)

The tail series is uniformly convergent, so P is càdlàg. The initial
logarithmic moment makes P_a integrable. Monotone conditional expectation
again proves S9 and S13, and the true completed source S14 follows exactly
as before. No source-receiver symmetry, Markovness, independence of height
and velocity, or original first-height entrance moment has been used to
construct P. Optional statements for Hbar itself retain the original
finite-mean component/localization convention.

The solution is unique among solutions with a deterministic bound of the
form `|P_t|<=C1+C2 ell(H_t)` on the strip. Indeed S20 and S3 make K of a
difference in that class bounded; the fixed-point equation then makes the
difference bounded, and the factorial uniqueness argument applies.

## 7. Natural scale, actual cost, and the remaining gate

For a fixed bounded receiving bump at scale r, use the full stable channel
of TRP36 with `c0=C_ch r^(-sigma)` and a slab of length
`b-a<=C_time r^sigma`. The constants in S8 and S24 are then independent of
r (apart from the harmless `A r^sigma` terms). In the logarithmic case,

    Hbar_t<=H_t+2eta log(1+H_t)+C_(eta,C_ch,C_time,A r^sigma). (S25)

The constant has genuine exponential dependence on eta through the
selected-count resolvent. No arbitrary gain in eta is asserted at fixed
entrance cost. The channel centre, its scale and the slab are fixed.

At a change of slab, P vanishes at the old terminal face and a new positive
potential begins. The exact adverse weighted reset is again
`g(H+eta P_new)-g(H)`. If the channel or parameter changes continuously,
its corresponding actual current/parameter derivative is also required.
An exponentially discounted version has the additional positive height
source `eta P/ell`, exactly as TRP36 T23--24. Self-completion does not erase
that term.

The gain here is precise: the negative height source now pays augmented
receivers, so a later argument may compare it directly with adverse
receiving-height activity for the SAME completed feature. It still must
use the actual selected mark rate. A rare far-score packet cannot be
replaced by a full `1/h` channel, and no normalized posterior estimate
follows merely from the unweighted bounds above.

## Exact inputs

- TRP36 v2, `direct_terminal_receiver_potential_and_full_native_source.md`,
  blob `19d876c7db0a17efe92ba46e5e345efd0ce9a63a`.
- BRR36, `particle_bounded_resolvent_receiver_and_inverse_rate.md`, blob
  `ccdb94ff0fec0979e51eb7a9b05972db879b187a`; independent audit
  `a8b6d886e2d317a744e27f431bd7a1772331534a`.
- The actual HSP35 v2 source and all-time native trace are the exact
  inputs listed in TRP36. S19 is proved here independently of any new
  literature input.

Fixed authorized window: 2026-11-21 07:31:32--17:31:32 UTC.
