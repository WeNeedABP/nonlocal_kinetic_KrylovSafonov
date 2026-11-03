# Audit of the cemetery lift's physical sources and time atoms

Date: 2026-11-03. Auditor: `/root/entropy_gate`.
Reviewed source: `trace_cemetery_convex_binary_lift.md`,
Git blob `92d2fb7fc3559c6b4246029dff1fe1f99e8a7f24`.
Result: **NO_GAP_FOUND** in the assigned CBL2--4 and CBL6, including
the bounded-test readout in CBL1 on which they depend. The root auditor
is separately checking the complete chart and pushback arguments.

## The genuine stopped source and receiving marks

The bounded smooth psi_R has first derivative O(1), second derivative
O(1/R), and size O(R). The full even-row centered integral therefore
has size O(R^(1-sigma)); its carré-du-champ is O(R^(2-sigma)).
These bounds include all large marks and do not presume an actual
first velocity moment. Before death psi_R(V)=V. At death the stopped
readout psi_R(V_kappa) is then transferred to the fixed cemetery
velocity. Thus CBL2 is an exact semimartingale identity, with the
original exit jump followed by its explicit bounded transfer at
the same physical time.

The resulting momentum source is exactly CBL4: original L_K psi_R
on the before-stop population and the signed atom
v_*-psi_R(V_kappa) at the genuine post-stop position. Replacing this
atom by v_*-V_(kappa-) would double-count or omit part of an exit
jump. The displayed beta dominates the time projection of the full
signed source, and its total mass has the stated O(R+TR^(1-sigma))
bound. Immediate and terminal transfers have to be retained as the
corresponding faces, as the source explicitly requires.

The same reasoning for eta(A) gives CBL6 with the exact full original
generator L_K(eta composed with psi_R), plus the signed transfer
eta(v_*)-eta(psi_R(V_kappa)). The amended source specifies a smooth
bounded extension of eta to the full compact image of psi_R and the
cemetery value. This pays every receiving evaluation. No artificially
truncated row is substituted. The formula does not claim that the
cemetery continuation solves the original process problem.

## Hinge correction and convexity

For H(t,x)=E(x-Y_t)_+, the continuity equation gives H_tx=-j and
H_xx=rho. The momentum equation gives H_tt=P-B, with B the spatial
cumulative of the signed source b. Disintegrating b with respect to
its dominating time measure beta makes the cumulative B have absolute
value at most one beta-almost everywhere. Therefore

    E=beta(dt)dx-B(dt,x)dx

is a positive measure between zero and 2beta(dt)dx. Adding the stated
time-only potential C with C''=beta gives the positive semidefinite
Hessian in CBL8. The moment matrix is positive because it is the
moment matrix of (A,-1). This proves convexity of the corrected
potential without claiming convexity of the uncorrected stopped
hinge. Bounded auxiliary velocities and finite beta pay its local
gradient bound and the allowed finite extensions.

## Threshold source and normal physical current

For each hinge eta_a, its full receiving generator decomposes into
eta_a'(V)L_K psi_R plus its nonnegative Bregman remainder in the
bounded readout. The integral over all thresholds of this remainder
is exactly |psi_R(V+w)-V|^2/2. Integrating the signed drift and
transfer terms in a uses their Lipschitz bound and beta. This proves
CBL9 with all signs and large-mark contributions retained.

The exact colored hinge balance is

    partial_t E[I eta_a(A)delta_Y]
       +partial_x E[I A eta_a(A)delta_Y]=Q_(eta_a).

Distributional differentiation in a gives
partial_t rho_I^(<a)+partial_x j_I^(<a)=partial_a Q_(eta_a).
Consequently the third component of CBL10 has the correct sign,
-Q_(eta_a). Finite horizontal mass, the integrated vertical estimate,
and the actual initial/terminal threshold faces prove local normality
of this physical current. No derivative of an arbitrary spatial color
representative was introduced.

## Time atoms and the order of smoothing

The time-diagonal correction after smoothing obeys
E_(e,d)(t,x)<=2(beta*chi_d)(t). At every t and a the x integral of the
positive horizontal density rho_(I,e,d)^(<a) is at most one, up to the
stated fixed extension factor. Integrating first in x, then a over
[-L,L], and finally t gives exactly 4L beta([0,T]) with that factor.
This argument includes atoms of beta without evaluating an ordinary
posterior at a singular time.

For fixed spatial noise e, all moment and horizontal fields have
uniform bounds depending on e and R and finite local spacetime mass.
Their time convolutions converge in L1. The elementary bounded-product
estimate therefore passes their products in L1 before e decreases.
Choosing d separately for each e and alpha yields the stated bounded
or vanishing product error. This is a legal sequential diagonal, not
a same-time gap estimate applied to different physical times. The
correction estimate remains uniform in d independently of that choice.

The audited statements pay this specific auxiliary stopped binary
current. They do not pay an unprojected large exit velocity at
sigma<=1, make the corrected current tangent to a Hamiltonian level,
or replace EMD's varying source-age weight by the immutable binary I.
