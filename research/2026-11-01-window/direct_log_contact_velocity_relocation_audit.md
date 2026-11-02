# Independent audit of logarithmic contact relocation

Date: 2026-11-02. Auditor: `/root/direct_route/audit_ock`.
Candidate: `direct_log_contact_velocity_relocation.md`, frozen blob
`189a606cb73911d069b11f178256b3e97b2f7b34`.
Verdict: PASS for the conditional local relocation lemma, including
its explicit source and boundary qualifications. No oscillation
reduction or meeting-face argument is thereby established.

## LVA1. Nonlinear log operator and its positive part

For U=u+delta and F=-log U, differentiation gives

    TF=-(Lu+h)/U
       =integral [1-U(v+w)/U(v)]K(dw)-h/U.

Evenness pairs the receiving ratios into the displayed A(w), so
LVR1 has the correct sign. The operator is nonlinear in F and is
not LF. At a separate-velocity contact,
`Delta_w^2 F_i<=Delta_w^2 P_i<=2 kappa |w|^2`.
Arithmetic-geometric mean gives

    A_i(w)>=sqrt[U_i(v_i+w)U_i(v_i-w)]/U_i(v_i)
           =exp(-Delta_w^2 F_i/2)>=exp(-kappa |w|^2).

Thus its positive part integrates to at most
`C Lambda kappa^(sigma/2)`. The power follows by splitting at
`|w|=kappa^(-1/2)` and is strictly sublinear in kappa because sigma<2.
No omitted mark range or logarithmic cap appears in this step.

Write each nonlinear integral as P_i-N_i, its positive minus
negative part. If the legitimate contact transport lower bound is
`TF0+TF1>=-J`, then

    sum N_i<=sum P_i+J+H(1/U0+1/U1).

This proves LVR3 with its stated source sign and without bounding
the individual time derivatives. Classical local regularity controls
the paired small-mark integral. Its finite positive part plus the
assumed finite classical equation controls the remaining negative
part; in the target application the receiving U is also bounded.

## LVA2. Receiving balls and the logarithmic loss

When `|v_i-c_i|>2 zeta a`, the proposed receiving ball has increments
between zeta a and (C_0+1)a. Its lower row density is a fixed multiple
of `lambda a^(-d-sigma)`. Every unpaired ratio is at most 2A_i(w).
Integrating A_i<=1+(A_i-1)_+ and dividing by the receiving volume
therefore gives exactly

    average U_i(receiver)/U_i(source)<=C_*[1+a^sigma E].

A receiver with no more than this average exists. Taking minus logs
gives LVR5. The original solution is used at the same source time and
position, and no future-path or trace conditioning is introduced.

For the quadratic velocity penalty, the unchanged already-close
coordinates have squared displacement at most 4 zeta^2 a^2 each;
the moved coordinates have at most zeta^2 a^2. Their sum is bounded
by 8 zeta^2 a^2 in all cases. The global maximum comparison and at
most two logarithmic losses give precisely LVR6, including its factor
2/B. At H=0 and polynomial a^sigma J, the loss is O(log B/B).

The constants retain the initial premise `|v_i-c_i|<=C_0 a` with
structural C_0. If C_0 depends on delta, the source, or an unbounded
localization parameter, the displayed constants inherit that
dependence. Likewise the contact must admit the full receiving
velocity comparison. A constrained velocity-domain maximum does not
automatically have this property.

## LVA3. The meeting-face normal term and its exact sign

Consider the scalar constraint `Y=x0-x1>=0`, and let
`Q=F0+F1-P`. At a boundary maximum Y=0, tangential spatial derivatives
vanish and the inward derivative satisfies `partial_Y Q<=0`. Put
`q=-partial_Y Q>=0`. With `X=(x0+x1)/2`,

    partial_(x0)Q=-q,   partial_(x1)Q=q,
    v0 partial_(x0)Q+v1 partial_(x1)Q=-(v0-v1)q.

Including the nonnegative terminal-time derivative therefore gives

    TF0+TF1>=T_pair P-(v0-v1)q.                      (LVA1)

If `v0-v1<=0`, the pair transport points outward through this face
and the normal term is favorable. If `v0-v1>0`, it is an uncontrolled
negative term, since q is not bounded by the derivative of P.

It would be circular to first omit this term to obtain LVR3, use
LVR6 to prove an outward velocity ordering, and then justify its
omission retrospectively. The outward sign must already be proved,
or the normal derivative must be paid by another argument. Imposing
a velocity-order constraint in the maximum instead disrupts the
independent full receiving comparisons used by LVR2, unless that new
boundary is separately handled.

## LVA4. Source, initial face, and scope

The source amplification H/U_i is exact. A homogeneous equation avoids
it; with source one must retain a condition such as
`H<=C delta a^(-sigma)` or otherwise pay the displayed quantity.
No unconditional small-delta limit follows from bounded H alone.

A maximum on the initial time face does not supply the backward-time
derivative inequality. The current source explicitly leaves this
interface open and does not identify two infima in a past spatial
ball with a common point. Its local lemma and log B/B gain survive
these qualifications; a whole oscillation proof still needs the
stated contact-placement and meeting-face bridge.
