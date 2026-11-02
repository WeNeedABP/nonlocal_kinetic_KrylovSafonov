# Negative-time center completion and its common-center rank defect

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: exact smooth-contact identities and conditional Hamilton--Jacobi
inequality; self-checked. No initial/meeting-face closure is claimed.

Sources inspected before this calculation: QLE in
`../2026-11-01-window/direct_quadratic_log_envelope_exact_constraint.md`,
WCE in `../../weighted_characteristic_pair_envelope_20261027a.md`, VCB in
`../../pair_envelope_viscosity_characteristic_buffer_20261027a.md`, and
`../2026-11-01-window/direct_galilean_krylov_audit.md`.
The calculation below is a joint center/velocity optimization, distinct
from WCE's spatial supremum and from the time-collapsed occupation bounds.

## NCC1. Buffered single-potential envelope

Let F=-log U be bounded and classical on the required equation patch,
with U>0. Let A,B>0 and t<0. Define

    H(t,y)=sup_(c,v) [F(t,y+t c,v)-B|v-c|^2-A|c|^2].        (NCC1.1)

All contacts below are attained and interior in (c,v), and the physical
point x=y+t c lies in the original equation domain. These are real
localization hypotheses. For a globally bounded continuous F, comparison
with c=v=0 bounds the total penalty by osc(F), so the winners lie in
a compact set. A local PDE application must additionally buffer that
whole set inside its physical and velocity equation domains.

Suppose a smooth test psi touches H from above, using the past-time
convention when the contact is at the terminal time. At a winner (c,v),
write p=D_y psi. Joint stationarity and the time-contact sign give

    F_x=p,       F_v=2B(v-c),
    t p+2B(v-c)-2A c=0,
    T_v F >= psi_t+(v-c).p.

Consequently

    T_v F >= psi_t+(A/B)c.p-(t/(2B))|p|^2.                 (NCC1.2)

At an ordinary differentiability point with an interior time contact,
the last relation is an equality with H_t in place of psi_t. For t<0
the quadratic-gradient term has the favorable coercive sign. The sign
comes from varying the SAME center that shifts the physical position.

## NCC2. A conditional first-order inequality with an actually paid row

At the joint maximum, varying v alone while holding c and x fixed gives

    F(t,x,v+w)-F(t,x,v)
         <=2B(v-c).w+B|w|^2                              (NCC2.1)

for every receiving increment for which the full comparison is used.
For an increment-even row K with the upper stable bound, pairing w and
-w yields

    integral [1-exp(F(v)-F(v+w))]K(w)dw
         <= integral [1-exp(-B|w|^2)]K(w)dw
         <= C(d,sigma) Lambda B^(sigma/2).               (NCC2.2)

Indeed the two exponential terms dominate
2 exp(-B|w|^2) cosh(2B(v-c).w), which is at least
2 exp(-B|w|^2). No bound for the linear velocity gradient is needed.
The inequality keeps the actual contact row. If the full comparison is
not available, the missing receiving tail must be paid separately.

Since the exact logarithmic equation is

    T_vF=integral [1-exp(F(v)-F(v+w))]K(w)dw-h/U,

an actual bound |h/U|<=H0 at the contact proves

    psi_t+(A/B)c.Dpsi-(t/(2B))|Dpsi|^2
                <= C Lambda B^(sigma/2)+H0.              (NCC2.3)

For example, if t<=-tau<0 and L=osc(F), then A|c|^2<=L and
Young's inequality gives

    psi_t+(tau/(4B))|Dpsi|^2
                <= C Lambda B^(sigma/2)+H0+A L/(B tau). (NCC2.4)

This is a valid local Hamilton--Jacobi subsolution inequality wherever
the contact/localization hypotheses hold. Its path comparison propagates
large H values backward with the usual quadratic path cost. That
comparison concerns H, not F at a prescribed physical point.

## NCC3. Why independent completions do not identify one receiving point

For complementary potentials F0=-log U0 and F1=-log U1, with
U0+U1=C0 at every original phase point, the two envelopes in NCC1 can
choose distinct centers c0,c1. At a common displayed y their actual
physical positions are

    x0=y+t c0,       x1=y+t c1.

The complementarity identity cannot be applied across x0 and x1.
Making |c0-c1| small is insufficient without an already proved uniform
spatial modulus. The original target is precisely missing that modulus.

This is the same physical-location requirement that appears in QLE,
although the favorable first-order completion in NCC1 is new algebra.
The collapsed Galilean occupation estimates do not supply the missing
current-time spatial comparison.

## NCC4. Exact joint stationarity with one common center

To retain a common physical location when y0=y1, consider instead

    J(t,y0,y1)=sup_(c,v0,v1)
      [F0(t,y0+t c,v0)+F1(t,y1+t c,v1)
                     -B|v0-c|^2-B|v1-c|^2-A|c|^2].      (NCC4.1)

Assume an attained interior joint contact with a smooth upper test psi.
Put p_i=D_(y_i)psi, P=p0+p1, R=p0-p1, and Delta v=v0-v1.
The valid joint stationarity equations are

    (F_i)_x=p_i,       (F_i)_v=2B(v_i-c),
    t P+2B[(v0-c)+(v1-c)]-2A c=0.                       (NCC4.2)

They imply

    sum_i T_(v_i) F_i
       >= psi_t+(A/(2B))c.P-(t/(4B))|P|^2
                                      +(Delta v/2).R.   (NCC4.3)

Proof: write a_i=v_i-c. Then
sum a_i.p_i=(a0+a1).P/2+(a0-a1).R/2 and
a0+a1=(A/B)c-tP/(2B). Substitution proves (NCC4.3).
The time sign is the same one-sided sign as in NCC1. Only the SUM
of the two PDE time derivatives is used; no unsupported assertion
that the joint upper test separately touches each envelope is made.

Varying each velocity separately still gives (NCC2.1), so each actual
even collision row has the bound (NCC2.2). Thus the whole left side
of (NCC4.3) has a paid upper bound if both actual source ratios are paid.

The favorable quadratic form is |p0+p1|^2. It has rank d in the
2d-dimensional pair-position variables. In particular it vanishes
when p0=-p1. The remaining term then is
(v0-v1).p0, with no sign from common-center stationarity alone.

## NCC5. Exact remaining obligation

Independent centers supply separate gradient coercivity but separate
the actual physical locations. One common center preserves the common
physical location at y0=y1 but supplies only common-position coercivity.
The relative-position term in (NCC4.3) must be paid by an additional
argument that retains the shared solution and the actual receiving
rows/residuals. Neither dropping that term nor treating the two
potentials as unrelated viscosity contacts is justified.

These identities do not disprove a more structured joint argument.
They isolate the term such an argument must estimate, and do not claim
a Holder estimate, a complete initial-face repair, or a counterexample.
