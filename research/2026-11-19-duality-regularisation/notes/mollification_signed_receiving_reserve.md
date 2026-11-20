# An integrable signed receiving defect for forecast envelopes

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.
Status: auxiliary algebraic/source result and conditional actual-law estimate;
independent audit requested. The native same-history closure remains open.

Inputs: the fractional forecast envelope at
`mollification_fractional_forecast_penalty.md`, frozen blob
`8656e692efbd152d4abcb2d2dcd347924ab1819a`; the SCM32 source mechanism
at `research/2026-11-19-morning-continuation/notes/alternative_semiconcave_uniform_mollification_source.md`,
blob `b4c68977385d1d6a635f03053c869feba41cf9d7`.

## 1. Keep the signed original receiver defect

Use the setting of the fractional-envelope note, including `0<=g_i<=1`,
the full original receiving values, and `(T+L_ki)g_i<=s` at every eligible
contact. One field suffices; a finite union is also allowed:

    U(t,y)=min_i inf_(a,v) {
      g_i(t,a-c(t)v,v)+|y-a|^2/(2delta)+b|v-v_i|^p },
    c(t)=T_*-t,     sigma<p<2.                         (D1)

All contacts in a local source construction must be inside the ORIGINAL
valid source region. Their index i and original coordinate
`z*=(a*-cv*,v*)` are part of the contact selection. At the full-measure
set of time differentiability and Alexandrov spatial differentiability,
write, for each original physical mark w,

    a_w=delta_(cw)^2 U(t,y),
    d_w=delta_w^2 g_i(t,z*),
    e_w=(a_w-d_w)_+,     r_w=(d_w-a_w)_+.              (D2)

The actual receiver competitors give

    a_w=d_w+b delta_w^2 |v*-v_i|^p-G_w,
    G_w>=0,
    0<=e_w<=2 min(b|w|^p,1).                          (D3)

Here G_w is the sum of the two literal envelope receiving gaps, with
the quadratic forecast penalty unchanged under simultaneous shifts
`(a*,v*) -> (a*+cw,v*+w)`. This is an exact identity at a contact.

The raw G_w and the raw fractional penalty increment cannot be
integrated separately over the full tail: `p>sigma` makes their
individual positive large-mark bounds nonintegrable. The signed defect
`d_w-a_w=r_w-e_w` is bounded on that tail because g_i and U are bounded.
At Alexandrov points the small-mark integral of |a_w| is finite, and
the original classical g_i has finite small-mark |d_w| integral.
Thus e_w and r_w are the legal full-mark quantities to retain.

## 2. A widened selector preserves three nonnegative reserves

Let

    ell=lambda/2,    upper=Lambda+lambda/2,
    m=(Lambda+lambda)/2,
    q_*(a)=m-(Lambda/2)sign(a),                         (D4)

with any value in the interval when a=0. For every real a,d and every
`k in [lambda,Lambda]`, set `e=(a-d)_+`, `r=(d-a)_+`. Then

    q_*(a)a-kd
      <=-(lambda/4)(|a|+|d|)-(3lambda/4)r
           +(Lambda+lambda/4)e.                      (D5)

Indeed `d=a+r-e`, `(q_*(a)-k)a<=-(lambda/2)|a|`, and

    -kr+ke<=-lambda r+Lambda e.

The triangle inequality `|d|<=|a|+r+e` then gives (D5). No relation
between sender and receiver coefficients is used.

Combine (D5) with the original source at the active contact and the
envelope time identity `partial_t U=Tg_i(t,z*)`. Defining all integrals
against `nu(dw)=|w|^(-d-sigma)dw`, one obtains

    partial_t U+P^-_wide U
       +(lambda/8)int(|a_w|+|d_w|)nu
       +(3lambda/8)int r_w nu
      <=s+(Lambda/2+lambda/8)int e_w nu.              (D6)

The extremal row in `P^-_wide` is (D4), and (D6) is a full-tail
inequality. Its useful feature is that the right side retains the
ACTUAL positive receiver defect e_w instead of immediately replacing
it by the uniform fractional-penalty integral.

The latter replacement remains available, with the exact constant

    int e_w nu
       <=2|S^(d-1)| b^(sigma/p)
                       [1/(p-sigma)+1/sigma].       (D7)

It is merely an upper certificate; no positive lower bound on the
actual defect e_w is claimed.

## 3. Legal output smoothing and its exact Jensen debit

Choose the same nonnegative compactly supported y-mollifier rho_eta as
in the fractional-envelope note and put `U_eta=U*rho_eta`. For each
shift xi in the mollifier, choose a measurable contact for U(t,y-xi).
Use the preceding a_w,d_w,e_w,r_w at that shifted output, and denote
their rho_eta averages by an overbar. In particular

    bar a_w=delta_(cw)^2 U_eta(t,y).

The semiconcavity/BV argument in the frozen note makes every full-mark
term locally L1 in y and permits this convolution. The exact excess
from choosing the extremal row AFTER convolution is

    J_eta(t,y)=(Lambda/4)int
          [overline{|a_w|}-|bar a_w|]nu(dw)>=0.        (D8)

Indeed the widened extremal integrand is `m a-(Lambda/2)|a|`.
Convolving (D6), then using (D8), gives

    partial_t U_eta+P^-_wide U_eta
       +(lambda/8)int(overline{|a_w|}+overline{|d_w|})nu
       +(3lambda/8)int bar r_w nu
      <=s+(Lambda/2+lambda/8)int bar e_w nu+J_eta.     (D9)

Unlike a formal differentiation of a rough coefficient, this identity
requires only averaging the actual contact sources and their full
receivers. It retains the nonnegative averaged original-curvature and
receiving reserves. It does not replace their contacts by the output
center or by the physical process's hidden velocity.

SCM32 bounds this specific Jensen debit by

    J_eta<=C_(d,sigma) Lambda A_Q(t)^(sigma/2)
                       eta^beta(U_eta+eta^2)^theta,
    A_Q(t)=c(t)^2/(2delta),
    beta=min(sigma,1-sigma/2),
    theta=(2-sigma-beta)/2.                           (D10)

At almost every physical time the convolved inequality holds at every
buffered output y. The original classical stage gives a common local
time-Lipschitz bound, so this is a legitimate source certificate on an
actual path law, as in the frozen note.

For `sigma<kappa<2`, set `s0(w)=min(|w|^kappa,1)` and choose

    q_eta,eps(t,y,w)=m-(Lambda/2) bar a_w /
                            sqrt(bar a_w^2+eps^2 s0(w)^2).

The extra source is at most

    C_eps=(Lambda eps/4)int s0(w)nu(dw).              (D11)

This row depends only on the actual forecast output, time and mark.
It is even and lies in the widened interval in (D4).

## 4. Conditional actual-law ledger

Construct an actual conservative forecast family for this selected
row at the fixed smooth stage, with an honest source-valid stopping
time tau. Its actual physical forecast is `Y=X+c(t)V`. Stop Dynkin at
`theta=T wedge tau`, retaining the literal exit height. Then (D9)--(D11)
give

    E U_eta(theta,Y_theta)
      +(lambda/8) E int_0^theta int
                    (overline{|a_w|}+overline{|d_w|})nu dt
      +(3lambda/8) E int_0^theta int bar r_w nu dt
     <=E U_eta(0,Y_0)+s E theta+C_eps E theta
       +(Lambda/2+lambda/8)
                      E int_0^theta int bar e_w nu dt
       +E int_0^theta J_eta(t,Y_t)dt.                 (D12)

This is explicitly a statement under that selected law and its own
stopping record. It imports no original-law occupation estimate.
The fixed-stage actual-law existence, full inner-mark passage, and
post-stop conservative continuation have precisely the scope stated
in the frozen fractional-envelope note. In particular a communication
comparison cannot silently substitute a tag-dependent post-stop row.

## 5. A paid original-contact receiver discrepancy

There is a useful pointwise interpretation of part of the reserve.
For one shifted output/contact in Section 3 define the single-receiver
defect

    F_w=g_i(t,x*,v*+w)-g_i(t,x*,v*)
                  -[U(t,y+cw)-U(t,y)].             (D13)

Writing P_* for the nonnegative contact penalty, this is exactly

    F_w=g_i(t,x*,v*+w)-U(t,y+cw)+P_*.

Moreover `F_w+F_(-w)=d_w-a_w`. Since g_i and P_* are nonnegative,
`F_(-w)>=-U(t,y-cw)`. Therefore

    F_w<=r_w+U(t,y-cw)
       <=r_w+|a_w|+2U(t,y).                         (D14)

If the pre- and post-output envelope heights are at most h and the
literal original contact receiver has `g_i(t,x*,v*+w)>=gamma`, then

    |a_w|+r_w>=gamma-3h.                            (D15)

For `gamma>3h` the indicator of this event is thus bounded by the
paid full-mark reserve divided by `gamma-3h`. After averaging the
contact/mollifier shift, integrating against the selected row and
the actual occupation up to tau gives the corresponding rate bound
from (D12), with factor at most

    8(Lambda+lambda/2)/[lambda(gamma-3h)].            (D16)

The event in (D15) concerns an ORIGINAL FIELD at its literal selected
contact receiver. At positive eta the shift/contact is sampled by the
specified mollifier kernel; it is not asserted to equal the physical
phase state's hidden velocity. This distinction is part of the
statement, not an error term silently removed.

## 6. The remaining low-receiver case on a reset cohort

Suppose a low-to-low output jump changes the selected label from i to
1-i. Equation (D15) pays the case in which the literal old-label
original contact receiver is high. The remaining case has BOTH

    g_i(t,x*,v*+w)<gamma,
    g_(1-i)(t,x_post*,v_post*)<=h.

These two original points have the same postjump forecast only up to
their displayed quadratic output offsets; they need not have the
same position or velocity. Even with identical anchor velocities,
a common-Y reset moves the new fixed-velocity contact in position,
whereas the literal original velocity receiver keeps x* fixed.
Making the focus coefficient c large reduces the physical mark size
of a fixed Y jump, but does not reduce this spatial discrepancy.

The native sharp modulus excludes opposite low contacts only when
their actual phase distance is sufficiently small. Thus the remaining
case cannot be discarded merely because the two Y laws have a common
component. A source-sensitive bound must control this hidden-fiber
contact mismatch ON THE ACTUAL RESERVED COHORT, or use its original
curvature to force a paid high receiver elsewhere. The integrable
decomposition (D2) and the exact ledger (D12) are available for that
next step; neither (D7) nor a global contact moment supplies it.
