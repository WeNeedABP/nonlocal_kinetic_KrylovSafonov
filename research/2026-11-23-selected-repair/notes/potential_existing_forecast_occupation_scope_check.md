# Existing scope of the fully elliptic forecast and occupation route

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **FOS37**.
Status: targeted source synthesis; no new theorem or target sector.
The check was requested after considering the terminal forecast as
a possible spatial-overlap shortcut for the current hinge route.

All cited files were retrieved at main
`fb881e69d8a65f99c6d090b5c3767608730d6bb9`. The RLO and STO sources
and their matching audits were read in full. TPD's full argument
was reread. For KPC the statement, scope and final application were
checked; this note does not re-audit its compactness proof.

## 1. The exact forecast reduction is already proved

TPD26, `../../2026-11-16-evening-continuation/notes/root_explicit_actual_terminal_power_and_near_constant_dimension.md`,
exact `6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630`, section 4,
already uses

    Y_s=X_s+(T-s)V_s,
    dY_s=(T-s)dV_s,
    A_T=int_0^T(T-s)^sigma ds=T^(1+sigma)/(1+sigma).

The projected row remains predictable, increment even and uniformly
stable comparable. The deterministic clock removes its scalar
degeneracy. No Markovization is needed for TPD's bounded-test
supermartingale proof. It gives an all-contrast positive ball power
and a stronger near-constant-contrast power:

    sup_a P(|X_T-a|<=r)<=C min(1,(r/A_T^(1/sigma))^beta),
    beta>0.

Its exact audit is `721f8252bd7cdc40aab6b7a7a0fb32ac1fce6b46`.
Both source and audit explicitly distinguish a Frostman upper bound
from a density or common overlap. A power beta below the dimension
allows singular measures, and upper bounds on balls do not force
two measures to share any mass.

## 2. Generic projected Krylov occupation is actually false

RLO, `../../2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md`,
exact `26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`, with audit
`../../2026-11-03-evening/defect_audit_real_line_projected_occupation.md`,
exact `6f1cf3bb35acf7cdc4b44db7360d76c249148915`, is directly on
the proposed route.

Conditional on its explicitly cited finite-shell invariant-measure
input, RLO constructs real cadlag martingale laws with full uniformly
stable-comparable increment-even rows, a compact uniform initial
density, and ordinary-time occupation supported on Lebesgue-null
sets. It preserves an actual marked reset through the path limit
before resetting/recentering the initial source. Thus it is not just
a formal invariant measure on a velocity torus.

RLO then glues two disjoint occupation carriers into ONE Borel row.
It makes no uniqueness or prescribed common Markov-selection claim.
On every buffered kinetic interval t<=T0<T it embeds the laws by

    dV_t=(T-t)^(-1)dY_(A_t),
    X_t=Y_(A_t)-(T-t)V_t,
    k(t,x,v,w)=khat(x+(T-t)v,(T-t)w).

The actual identity X'=V, original row bounds, evenness and every
physical receiving mark remain. The outgoing forecast is exactly
the singular-occupation process. Consequently a generic estimate
`E int 1_E(Y_t)dt<=C |E|^eta`, eta>0, or a generic Lebesgue Lp
Krylov estimate for that forecast cannot follow from these row
bounds, even after retaining one pointwise common kinetic row.

The scope is essential: this is not a singularity assertion for
actual X-time occupation, nor does it provide a common classical
near-binary native profile with opposite initial anchors. It does
not contradict the target. It does refute the shortcut that forgets
that additional native compatibility after projecting.

## 3. Smooth finite rows do not restore uniform across-control overlap

STO, `../../2026-11-09-signed-current/notes/smooth_rows_do_not_give_uniform_terminal_overlap.md`,
exact `6477dda19c893a9588353ae1c56801d02188d3b2`, with audit
`70ea2f1084d0a035ef4af63d5969ba237af25350`, sharpens the relevant
finite-stage issue.

It constructs two sequences of smooth finite-shell stable-comparable
even rows, with the SAME fixed smooth compact initial density and
one fixed positive terminal time, whose terminal overlap tends to
zero. Each finite process is an ordinary finite-interlacing strong
Markov law and individually has a positive-time density. Its
constant deteriorates with the growing finite proposal rate.

The two projected rows may differ. This is precisely what can
happen when separate hidden-state/cohort conditional distributions
are used to Markovize a common kinetic law's forecast. Thus common
projected ellipticity, smooth approximants and separate positive
densities do not supply a uniform common component. STO does not
refute contraction by one genuinely common transition channel.

## 4. What the 20 November compactness result actually supplies

GOC34, `../../2026-11-20-duality-regularisation/notes/mollification_global_occupation_control_and_kinetic_costate.md`,
exact `b6a1c46483001788ec0759b01f75c2ca90599b78`, constructs a
genuine finite-U global occupation optimization and its matched
backward costate. Its finite-stage marginal L1 compactness uses a
constant stable baseline plus a bounded finite-rate annular
perturbation. Those constants may depend on U and the annulus.
The cohorts in that convex program may have different rows;
requiring a common phase row would generally destroy its stated
convexity. It is a new declared variational law, not the current
hinge optimizer.

KPC34, `../../2026-11-20-duality-regularisation/notes/mollification_global_dual_kinetic_potential_compactness.md`,
exact `8389b2011f5979d20aa244dada5a10901b317f41`, supplies strong
local space-time L1 and fractional translation compactness for
the GLOBAL constant-reference costate equation with a paid
positive curvature source. Its autonomous reference kernel is
not an original rough-adjoint heat kernel. Its final paragraph
states the exact residual qualification: strong Lebesgue L1
convergence alone does not justify testing against a concentrating
actual cohort, and the surviving common time function need not
vanish. Native source/contact trace transfer is separate.

The coherent forecast CSF34,
`../../2026-11-20-duality-regularisation/notes/duality_coherent_stable_forecast_full_height_dual.md`,
exact `81ba8d72b1a4331dff7231a3aefae36a21e50bbf`, removes an
age-frame bookkeeping problem by one ordinary CONSTANT kinetic
stable observation semigroup. It still leaves true receiving or
binary-martingale contact-to-transport closure open. It does not
replace that issue by a generic projected-density theorem.

## 5. The later terminal and geometric checks preserve the same boundary

TPT36, `../../2026-11-21-communication/notes/direct_terminal_pucci_trace_obstruction_from_invariant_concentration.md`,
exact `66717cfdedf0e4598f15ee87ee31fd3b5c0481a8`, gives smooth
finite-stage zero-source backward Pucci solutions whose earlier
values are small while terminal spatial L^epsilon traces are
arbitrarily large. It has a literal full-row kinetic forecast lift.
Ordinary weak Harnack therefore cannot simply be cited as the
uniform terminal trace needed here. TPT explicitly leaves native
space-time Gamma-liminf, continuation across the focus and
two-focus arguments open; its terminal example is not a target
counterexample.

CTS35, exact `a64ea57212d09783c5fa0f01cfb97ae128b88042`, and
PFS35-contact, exact `e6e7d7e7ba2016e4ef3cd54a944e960fb71bff12`,
prove real terminal half-space spreading under a finite expected
operational clock with true premature stops charged. In dimension
one, two complete independent laws with reversed terminal order
have a spatial path meeting. They do not supply a common spatial
occupation measure, a density for the meeting time, or a paid
comparison of the two velocities at that singular meeting time.

## 6. Consequence for the present research direction

The forecast reduction remains useful for honest upper occupation
and terminal-power estimates, as used by the potential clocks.
It cannot by itself deliver the common lower overlap needed by
the selected native law. The missing step is not repaired by
conditional Markovization or a generic fully elliptic Krylov
citation: RLO and STO explicitly rule out those generic claims.

A successful use must preserve extra structure absent from these
countertests: one prescribed actual common continuation together
with its same native fields, opposite anchors and paid source
ledger, or the dual costate's genuine contact/trace relation.
The new hinge source alignment and receiving reserves are possible
ways of retaining that structure; this synthesis proves no new
communication estimate for them.
