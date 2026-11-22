# Bounded tangent phase controls keep the full reference-contact budget

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **TPC35**.
Status: **written finite-law auxiliary lemma; independent audit requested**.

This is a different controlled-law extension from CGA35. A bounded phase
control tangent to the original smooth feature at each contact has only
a fixed-stage mesh error in its feature action. It therefore preserves
RSC's vanishing normalized budget at EVERY order 0<sigma<2. The spatial
component is an actual additional drift and is always recorded. No
communication or fine-field identification is asserted.

Exact inputs are RSC35, `contact_reference_split_full_curvature.md`,
`5b30322cc0c29f2ae901409793bec59a200ff585`, and CGA35,
`communication_contact_gradient_and_paid_acceleration.md`,
`f5d7476a4eaffe760601f826a8ef57947b5ecd3d`, independently audited at
`2eb1fbc0c14d6cad23499efb632ebac0c9381aac`. Use their full original
source, true exit and finite-stage tail conventions.

## 1. Literal control and density legality

Work at a fixed alpha and classical stage, with a fixed compact source
box and the original field 0<G<=1. At deterministic mesh time t_j,
perform the same genuine VELOCITY contact reset as RSC. If its true
receiver is live, denote the resulting phase by z_j=(x_j,v_j). Choose
a bounded post-reset-history-measurable vector

    b_j=(b^x_j,b^v_j),       |b_j|<=B,
    b^x_j dot grad_x G(t_j,z_j)
       +b^v_j dot grad_v G(t_j,z_j)=0.               (TP1)

Hold this vector constant until the next deterministic mesh time.
Between resets run the literal process

    dV=b^v_j dt+dJ^c_t,
    dX=epsilon V dt+b^x_j dt,        c=lambda/2.    (TP2)

The sign epsilon is the chosen physical material orientation. Conditional
on the post-reset history, this segment is the usual kinetic stable
process plus a deterministic polynomial translation. Its positive-age
phase law has the ordinary smooth density, so the original a.e. source
may be used exactly as in RSC/CGA. No existence or density theorem for
an arbitrary Borel feedback drift is assumed.

Stop at the first true source/time/feature exit. Every physical jump
receiver and every reset receiver is retained. A control is never used
as a source after this stop.

## 2. Tangency at the contact is enough at the finite mesh stage

Let grad G denote the phase gradient on the fixed compact source box.
It is continuous and bounded there. At time t in the next live segment,

    |b_j dot grad G(t,Z_t)|
      <=B |grad G(t,Z_t)-grad G(t_j,z_j)|.           (TP3)

The live displacement is bounded by the stable maximal displacement,
the source velocity bound times the mesh size, and B times that size.
Split into a small-displacement event and its complement, exactly as in
CGA Section 3. On the first use the fixed-stage modulus of grad G; on
the second use its fixed-stage supremum and the stable maximal estimate.
For every further honest stopping horizon rho this gives

    E int_0^rho |b_j dot grad G| dt
                                  <=e_tan(Delta)->0. (TP4)

The bound is uniform over choices satisfying TP1 and |b_j|<=B at this
fixed stage. Its onset may depend on the field, alpha, B and source box.
It is not a structural derivative estimate. The mesh is selected after
all these data, so e_tan/q_0 can be made as small as required.

The near-contact positive-curvature estimate of RSC remains valid for
TP2 by the same bounded-displacement argument. Thus the controlled
generator satisfies the SAME RSC lower source inequality with only the
additional integrated error TP4. No term B|grad_v G| is paid crudely;
TP1 is what removes that term.

## 3. Full budgets on the actual tangent-controlled law

Use the RSC logarithmic schedule

    q_f=alpha^r,      q_0=alpha^(r+c_log),
    l=c_log log(1/alpha),       r>=0,
    c_log>0,                    r+c_log<1.

Assume the inherited initial native deficit D0=O(alpha). Retain half
the normalized damping, as in CGA10. Let E_0(alpha) be a deterministic
mesh-independent upper budget consisting of the original RSC initial,
source, Young-inequality and planned tail/error terms, enlarged by a
chosen target for e_tan/q_0. It can be chosen to tend to zero. Choose
the receiving radius, legal classical stage and final finite mesh in
the original order, also meeting TP4. Then

    E [(1-G(terminal))/q(terminal)]
      +E int (B_G+c_1 N)/q
      +c_2(l/T) E int (1-G)/q
      +E sum [W/q+|Delta V|^2/2]
                                          <=E_0(alpha)->0. (TP5)

Here c_1,c_2 are fixed positive structural constants. All integrals are
on actual live physical segments; all reset sums include true exit
receivers. The full original birth/energy, full P+N, and absolute
original material action have the same vanishing normalized bounds
as RSC. In particular subtract the actual tangent work TP4, rather
than suppressing it, when obtaining |YG| from the controlled generator.

The squared-field calculation also survives: its extra term is
`2G b_j dot grad G`, bounded by twice TP4. It pays the complete
reference energy and the original-feature squares of every reset.
The inherited `Gamma_k(G)<=4B_G` pays the full original receiving
energy. Maximal own-feature loss is at most `q_f E_0/zeta` at each
fixed zeta>0. These are statements about this controlled law, not a
transfer of budgets from the uncontrolled law.

The contact-gradient argument CGA3 does not need a special acceleration
bound when used only as a pointwise estimate. Applying it on the present
law and retaining TP5's damping gives

    E int |grad_v G|/q
       <=C[E_0/(ell l/T)+ell T+ell^(sigma-1)E_0]+o(1). (TP6)

Choose ell slowly tending to zero from a deterministic upper budget
before selecting the final mesh, exactly as in CGA Section 7. TP6 then
tends to zero for every 0<sigma<2. This is an actual source-law gradient
bound, not a uniform bound on the field elsewhere.

## 4. A bounded Hamiltonian direction with a vanishing spatial debit

At each live post-reset contact one concrete Borel choice is

    b^x_j=a_j grad_v G/sqrt(1+|grad_x G|^2+|grad_v G|^2),
    b^v_j=-a_j grad_x G/sqrt(1+|grad_x G|^2+|grad_v G|^2),
    |a_j|<=B.                                        (TP7)

All gradients in TP7 are evaluated at (t_j,z_j). This is exactly tangent
and bounded; it is a normalized Hamiltonian direction at that point.
It is held fixed on the segment, so no continuous-feedback existence
claim and no divergence-free-flow claim is hidden in the notation.

For this choice |b^x_j|<=B|grad_v G(t_j,z_j)|. By fixed-stage continuity,
the latter differs from B|grad_v G(t,Z_t)| by an integrated error tending
to zero with the mesh. Choose this error at the same final stage. TP6
and q<=q_f then show

    E int_0^tau |b^x_j| dt ->0.                     (TP8)

The velocity force remains bounded by B, while the added position drift
has vanishing expected total variation. Hence, on every actual live
path, the kinetic integral defect is exactly

    X_t-X_0-epsilon int_0^t V_s ds=int_0^t b^x_j ds,

and the expected supremum of its absolute value tends to zero. The
formula ends at the true stop. This does not identify G on the nearby
path obtained by removing that position drift.

TP7 only supplies velocity forces aligned with the feature's spatial
gradient (with either sign through a_j). It does not provide an arbitrary
independent prescribed velocity acceleration at zero cost. In particular
when grad_x G vanishes, the displayed velocity force vanishes too.

## 5. Precise additional resource and remaining step

The previous Hamiltonian notes PCD/HHE concern rough planar moment
currents and a chain-rule defect, not these finite classical controlled
laws. TPC's cancellation is the elementary exact scalar product TP1,
and all resulting errors are paid before any native limit.

TPC enlarges the family of source-paid native experiments at every
order, including subcritical orders where arbitrary fixed velocity
forces in CGA/SFA carry a nonzero normalized variance price. It may be
useful for testing whether the global source excludes an apparently
stable spatial code. The remaining task is a strong, source-specific
communication or rigidity argument using this family. Vanishing
position debit, weakly close paths, and the formal Hamiltonian name
do not themselves supply that argument.

