# Time-dependent forecast metrics: the exact charge and its normalization

Date: 2026-11-19. Author: `/root/kinetic_mollification`.
Status: auxiliary source ledger and a precise limitation of its generic
height estimate. No impossibility theorem for adaptive metrics is claimed.

Use the audited actual-velocity centered own-envelope construction,
`mollification_actual_velocity_centered_own_envelopes.md`, blob
`e3d6739e9df49ca7627dc86da13137b719e9e7fb`. Keep c(t)=T_*-t and replace
its fixed Q,B by positive C1 functions Q(t),B(t), fixed at the classical
stage on a compact time interval. Their derivatives are not omitted.

## 1. Exact material derivative at a contact

At a contact for

    U_i(t,Y,V)=inf_(a,v) [g_i(t,a-cv,v)
                     +Q(t)|Y-a|^2+B(t)|V-v|^2],          (A1)

write

    P_Y=Q|Y-a|^2,       P_V=B|V-v|^2.

Differentiation at fixed forecast output gives

    partial_t U_i=T g_i+(Q'/Q)P_Y+(B'/B)P_V.             (A2)

The original source, full receivers and receiving-gap sign are unchanged.
A physical jump still preserves both penalties by shifting input and
output together. Only the extra deterministic term in (A2) is new.
The exact source inequality therefore retains

    D_metric=(Q'/Q)P_Y+(B'/B)P_V                         (A3)

with its sign, before any bound. Decreasing either coefficient is
favorable for the corresponding displacement. Increasing Q is not
free merely because the velocity-jump coefficient Q c^2 becomes small
near a focus.

If a fixed forecast-chart mollifier is used, (A2) is convolved with
that fixed kernel. A time-dependent mollifier has an additional
derivative and is outside this display unless that derivative is paid.
One may use a fixed kernel small enough for all metrics on the compact
interval, then take its size to zero at that fixed stage.

## 2. What the generic height bound actually gives

Let

    a(t)=max(0,Q'/Q,B'/B),
    E(t)=exp(-integral_0^t a(s)ds),
    K(t)=Q(t)c(t)^2+B(t).                              (A4)

Because `P_Y+P_V<=U_i`, (A3) implies `D_metric<=a(t)U_i`.
Consequently the source ledger for true stopped height y, full paid
reserves, and all sign/core/tail/smoothing errors has the form

    y+paid reserves
       <=birth+integral[s+a(t)y+errors]dt
                     +C integral K(t)^(sigma/2)y^(1-sigma/2)dt.
                                                               (A5)

For a stopped path the time-dependent rescaling is evaluated at its
TRUE stopped time, including an exit jump. Equivalently apply Dynkin
directly to `E(t)U_i` before stopping. One must not multiply a frozen
stopped endpoint by E at a later time without its own deterministic
term. The exact weighted version of (A5) is

    z(t)+E_actual integral_0^(t wedge tau) E(s) Res_I(s)ds
       <=birth+integral_0^t E(s)[s_original+errors]ds
             +C integral_0^t [E(s)K(s)]^(sigma/2)
                                             z(s)^(1-sigma/2)ds,
                                                               (A6)

where

    z(t)=E_actual[E(t wedge tau)
                          U_I(t wedge tau,Y_(t wedge tau),V_(t wedge tau))].

The live rescaled height is at most this nonnegative complete stopped
quantity. The conditional row uses the same signs under multiplication
by E(t)>0; at finite sign regularization its smoothing parameter must
be scaled consistently. All full source and stopping conventions of
the fixed-metric note remain in force.

Bihari comparison now yields the exact generic bound

    sup z+total weighted reserves
       <=C [birth+integral_0^T E(s)(s_original+errors)ds
                    +(integral_0^T [E(s)K(s)]^(sigma/2)ds)^(2/sigma)].
                                                               (A7)

Here `s_original` denotes the original rate, to distinguish it from
the integration variable. In particular the normalized native rate
C0, or C0/H after a declared cap normalization, remains present.

## 3. Effective penalties are decreasing after this normalization

Define `Q_tilde=E Q` and `B_tilde=E B`. By construction,

    Q_tilde'<=0,              B_tilde'<=0.               (A8)

The rescaled envelope is exactly the envelope with input E g and
these effective penalties. A height requirement U<=H is equivalent
to `E U<=E H`, and its contact geometry is unchanged:

    H/Q=(E H)/Q_tilde,       H/B=(E H)/B_tilde.           (A9)

Thus the generic estimate `D_metric<=aU` cannot improve contact
precision simply by making Q grow: the permitted rescaled height
shrinks in the same proportion. Any genuine gain from an adaptive
metric must use the signed separate terms in (A3), a relation between
P_Y and P_V at the actual contacts, or an additional paid reserve.
The integrating-factor calculation is only a limitation of that
particular generic estimate, not a claim that every such gain is
impossible.

For example, on `0<=t<T`, take `c=T-t`, `Q=c^(-2)` and constant B.
Then `a=2/c`, `E=(c/T)^2`, and `Q_tilde=T^(-2)` is constant. The
apparently bounded physical curvature factor Q c^2 does not make a
fixed original height H easier to retain: its rescaled threshold is
`H(c/T)^2`, tending to zero. Any source contribution accumulated at
earlier times remains in (A7). The endpoint t=T is not included in
this singular metric; all estimates first stop at T-epsilon.

## 4. Matrix form and exact remaining opportunity

The same calculation applies to a positive C1 matrix metric H(t) in
the fixed forecast-chart displacement. Set

    a_H(t)=max(0,lambda_max(H^(-1/2)H'H^(-1/2))).

Then `H'<=a_H H` and the integrating-factor matrix
`exp(-integral a_H)H` is nonincreasing in the Loewner order. This is
the exact matrix analogue of (A8), with the same threshold caveat.

The signed receiving reserve already retained in the fixed-metric
source involves original velocity receivers and their true contact
gaps. An estimate relating that reserve to a positive Q' spatial
displacement charge would be new information. Neither semiconcavity,
nonnegativity, nor the generic bound P_Y+P_V<=U supplies it. That
relation, rather than an uncharged change of Q or B, is the concrete
adaptive-metric obligation left by this note.
