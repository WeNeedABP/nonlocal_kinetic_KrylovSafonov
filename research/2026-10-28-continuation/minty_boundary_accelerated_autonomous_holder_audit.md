# Independent audit of the full accelerated-autonomous Holder theorem

Date: 2026-10-28. Auditor: /root/minty_boundary.
Primary source: quadratic_phase_uniform_exact_holder.md,
Git blob 76854a5661090e143c4a901cb9b3ad00353703fb.
Large-parameter source: general_closure_quadratic_large_parameter.md,
Git blob 070947f2f05ae0ad31bc03352fecae659b41448b.
All-order maximal source: coupling_smooth_velocity_coordinate_maximal.md,
Git blob d91c37969d43f25783619f4f6938589e48ad5c6c.
Outcome: NO GAP FOUND for the exact class
 kappa(x1+a t+q t²/2, v+q t e1, w),
all d>=1 and all 0<sigma<2, uniformly over a,q. The unrestricted
coefficient class remains outside the conclusion.

The complete updated QPU and QLP sources were read after the broader
class was inserted. The full DMT source was independently audited in
minty_boundary_smooth_coordinate_maximal_audit.md. The original
subcritical QLP reconstruction is preserved separately in
minty_boundary_quadratic_large_parameter_audit.md; the present audit
checks the all-order and full-accelerated-velocity additions and their
original-classical interface.

## QAA1. Exact class invariance and extension

Under the kinetic change t=t0+r^sigma t', v=v0+r v', and the usual
Galilean spatial change, the two displayed arguments become

 Y=Y0+r^(1+sigma)[x1'+a_r t'+q_r t'²/2],
 v+qt e1=(v0+q t0 e1)+r[v'+q_r t'e1],
 q_r=q r^(sigma-1), a_r=(a+q t0+v0,1)/r.

The same q_r occurs in both places, so one measurable kappa absorbs
both constant shifts and scalar dilations. Backward elapsed time plus
velocity reflection also preserves the class: the old accelerated
velocity is a fixed vector minus the new accelerated velocity, while
the phase has another allowed affine slope and quadratic coefficient.
A deterministic restart additionally shifts the accelerated-velocity
argument by q t0 e1; this is absorbed into kappa together with the
phase offset. No regularity of kappa is used.

At each fixed physical time, the map (x1,v)->(Y,v+qt e1) is affine and
invertible. Thus the represented kernel can be extended in precisely
its displayed argument space, and stable-bound/evenness exceptions
can be repaired there without introducing an independent time or x
argument. The equation/source null sets themselves are paid by the
finite-interlacing phase-density mechanism, not by an arbitrary
state-dependent repair. Small-increment replacement and subtraction
of the one fixed even J(w) preserve this same form. The marked-count
passage from XIH/ASC is therefore unchanged. Cutoffs of the original
classical functions and their residual estimates need no derivative
of kappa or structural bound on a,q.

## QAA2. Literal raw Markov closure, including all receiver marks

Set W=V1+a+qt. The raw state (Y,W,V_perp) has deterministic transport
Y'=W, drift q in W, and jump density
 kappa(Y,W-a,V_perp,w).
It is autonomous by the actual additive-baseline and accepted finite
proposal construction. This is more than a formally closed projected
generator. A positive Y-clock and the globally invertible velocity
map h therefore give the required consistent killed Markov families.

For bounded parameters, a fixed (y,E) recovers
 W=h^{-1}(E1+qy), V_perp=E_perp,
and hence the entire accelerated velocity (W-a,E_perp). For unbounded
parameters it recovers s from the signed branch and W=L_n s. Every
original coefficient argument is known from (y,E), including the
longitudinal accelerated velocity. Global h invertibility determines
all receiver marks, including those causing exit. An independent
original-V1 argument would require the unknown physical arrival time;
that argument is correctly excluded.

## QAA3. All stable orders retain the true transformed drift

In the bounded clock, the original W drift is q/W and Phi_y(W)=h(W)-qy
has partial_y Phi+h'(W)q/W=0 on the retained branch. DMT gives the
actual transformed r-truncation drift and maximal bound at every order.
The vector arrival transport (1/W,E_perp/W) has determinant
-W^{-(d+2)}, with uniform local derivative and inverse bounds along a
bounded convergent parameter subsequence.

In the large-parameter clock, the correct velocity coordinate for DMT
is W, and the clock drift is L_n d_n epsilon/s. The transform is
 L_n h(W/L_n)-L_n c_n²/2-d_n L_n epsilon y.
Its ordinary time/drift terms cancel exactly; its second velocity
derivative is O(1/L_n). DMT therefore gives the uniform actual
truncation drift O(L_n^{-1}r^{2-sigma}), including the critical order
sigma=1. It is not legitimate to discard this drift merely because
the transformed jump kernel is stable-comparable; the source does not
do so. The previously checked transport, confinement, generic-radius
passage and support arguments do not depend on sigma<1 once this
maximal estimate is supplied.

## QAA4. Exact limiting measures and structural conclusion

Both parameter alternatives use known-time phase-box restrictions,
possibly variable initial clock values, and uniform positive elapsed
clock intervals. Their Fourier estimates apply before limits to the
literal raw Markov family. Generic-radius confinement and endpoint
continuity identify the specific killed marginals of the designated
actual Q. No Markov property of Q or newly selected weak solution is
inserted. Actual velocity tubes give common open arrival/spatial
support. Pathwise clock changes preserve the dt-a.e. label, and
continuous tagged densities with common open support contradict its
segregation.

Every alleged failure sequence of parameter pairs has a bounded or
normalized divergent subsequence. Dependence of intermediate constants
on one finite subsequential limit does not defeat the qualitative
structural contradiction. Thus the stated uniformity in a,q follows
from the same audited sharp-failure bridge, with the broader class
preserved throughout. No extra independent physical-time variable,
transverse position dependence, or independent original longitudinal
velocity is supplied by this argument.
