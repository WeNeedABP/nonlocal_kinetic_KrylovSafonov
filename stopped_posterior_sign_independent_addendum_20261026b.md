# Independent correction review of the stopped-posterior transport seam

Date: 2026-10-26. Reviewer: `/root/alternative_analysis/flatness_independent`.
Verdict: **NO_GAP_FOUND in the explicitly corrected reflection/sign seam**.

Frozen correction source:
`stopped_posterior_transport_sign_addendum_20261026b.md` (TSA), Git
`8c221f34e9966de92996d75345ce2c49b79e15c5`.
Corrected SPE: `stopped_record_posterior_energy_20261026b.md`, Git
`03f50b45ce5de6a6be074350a89886d2a6ce2d36`.
The complete TSA and the corrected SPE application section were read.
This is a targeted sign/application review, not a repeated audit of
the unchanged probability argument.

## Acknowledge the earlier missed error

The reviewer previously issued a NO_GAP_FOUND report for SPE at
`42e8cdb0b4034dbeb510aa53923073a3a79aae5b` in
`stopped_posterior_and_positive_fibers_independent_audit_20261026b.md`.
That review missed the literal PDE-application sign mismatch now found
by `/root`. Its unconditional approval of that application was too broad.
The old report is retained as a record, not silently rewritten.

The mathematical posterior-energy theorem CONDITIONAL on the displayed
small-deficit hypothesis was and remains valid. What was incorrect
as written was the assertion that the original PDE supplied that
hypothesis for unreflected f while the process used Y'=+V.

## Direct reconstruction of the repair

The authoritative physical equation is

    f_t+v dot grad_x f=L_K f+h.

With the literal old evaluation f(t_*-r,Y_r,V_r), Y'=+V, its drift is

    -f_t+v dot grad_x f+L_K f=-h+2v dot grad_x f.

The extra term is not controlled by the source bound. This is a real
application error, not harmless notation.

Set X=-Y and g(t,y,v)=f(t,-y,v). Then

    g_t-v dot grad_y g=L_(Ktilde_0)g+h(t,-y,v),
    Ktilde_0(t,y,v,w)=K(t,-y,v,w).

Use the forward-coordinate process Y'=+V with actual SCI kernel

    Ktilde_epsilon(r,y,v,w)=K_epsilon(t_*-r,-y,v,w).

At the same physical time t=t_*-r the generator identity is exactly

    -g_t+v dot grad_y g+L_(Ktilde_epsilon)g
      =-h(t,-y,v)+(L_(Ktilde_epsilon)-L_(Ktilde_0))g.

Thus the drift is the original source with the original individual
SCI consistency error, and no spatial derivative remains. The
corrected SPE now uses g at both live and retained exit predictors.

Reflection preserves the kernel bounds, increment evenness, every
velocity derivative in the consistency estimate, source/solution norms,
spatial distances and margins, and the velocity exit time. The map of
exit records reflects only the pre/post positions; physical time,
velocities, overshoot, canonical mark and nonjump marker are unchanged.
It is a bijection independent of I. Therefore the conditional posterior,
information loss and interior velocity energy are unchanged, and the
forward KPF positive-fiber/determinant arguments remain applicable.

The equivalent direct physical convention X'=-V also checks: its
intermediate two-jump velocity is

    (y_i-y-a v_i-(r-b)v)/(b-a),

with the same absolute endpoint determinant and support balls. TSA
properly chooses the reflected forward convention instead of mixing
these two descriptions.

With this explicit repair, the original stopped deficit and no-exit-
floor energy application are restored. This addendum does not erase
the prior missed seam and asserts no stronger regularity conclusion.
