# Birth-cell chronology: an exact label tensor and the pressure interpolation threshold

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: auxiliary original-law label-current bound and a limitation of
one proposed cross-cell interpolation. Independent audit requested.
This uses the new killed-cohort relative gap, rather than merely
repeating an unweighted noisy-position concentration bound. It does
not refute a stronger chronological argument or the target theorem.

Inputs read completely:

- `challenge_large_mark_killing_relative_gap_and_affine_pressure.md`,
  blob `53f86b5832e0701e60a8f23cdbc1385388faf3ae`; its source/moment
  part is independently audited at
  `../audits/duality_audit_large_mark_relative_killing.md`, blob
  `b414519d473f8a3444a11af50136d993164fbe8f`, and its affine pressure
  part at `../audits/root_audit_large_mark_affine_pressure.md`, blob
  `e28ae5b36406a2226ad0ba921389c1f458e4b2d0`;
- PTC, `../../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`;
- FPI, `../../2026-11-15-continuation/notes/alternate_affine_compensated_integrability_from_exact_fiber_spread.md`,
  blob `33dc01e04581a0e1cd37b03fe72d82fba0ddb18b`, and its PWI
  external compensated-integrability input.

## 1. Actual past labels and the PTC mass gain

Consider one original law at a positive birth time s. Suppose there
has been a fixed positive amount of original evolution before s, so
PTC supplies, for some structural beta_0>0,

    sup_(|e|=1,a) mu_s{|e.V-a|<=r}<=C M r^beta_0,
                                             0<r<=1.       (C1)

The incoming phase law may otherwise be arbitrary. Restrict, if
necessary, to the PAST event `|V_s|<=R0`, with fixed R0. Keep the
original total mass M on the right of (C1); no division by the mass
of a rare terminal event occurs.

Let `h=epsilon^sigma`, 0<epsilon<=1, partition birth velocities into
Euclidean grid cubes of side epsilon, and retain their centers B=b_j
as immutable labels. Thus `|V_s-B|<=C_d epsilon` and `|B|<=R0+C_d`.
Let M_j be their birth masses. Each cube is contained in a scalar
slab of width C_d epsilon, so

    max_j M_j<=C M epsilon^beta_0,
    sum_j M_j^p<=C M^p epsilon^(beta_0(p-1)), p>=1.   (C2)

This is the genuine chronological gain furnished by PTC. It is
stronger than bounding every cohort by the full incoming mass.

Keep the SAME honest no-large-mark alive record as in the killed
cohort note, with cutoff `R epsilon` and R chosen there. Denote the
positive labeled alive measures by mu_(t,j), and their spatial
Gaussian densities by rho_j(t,y), at one fixed width

    delta=kappa h epsilon,

where kappa is the structural width arising from its h/2 observation.
Let rho=sum_j rho_j. Each labeled law is an original past cohort;
its actual row still reads the original history. The killed-gap and
affine current proof applies separately to each j with the SAME
constants. With `p_*=(d+1)/d` and `I=[s+h/2,s+h]`,

    sum_j int_I int rho_j^p_*
       <=C_R epsilon^(-1)sum_j M_j^p_*
       <=C_R M^p_* epsilon^(-1+beta_0/d).            (C3)

The question is how much of this diagonal gain survives summing the
output densities. A plain triangle inequality loses the mass gain.
The next calculation pays the actual cross-cell pressure explicitly.

## 2. A positive tensor of immutable birth centers

Let `a(B)=(1,B)` and form the time-retaining labeled tensor over
the WHOLE cohort interval [s,s+h], after spatial convolution:

    N_delta(t,y)=sum_j rho_j(t,y) a(b_j) tensor a(b_j).
                                                               (C4)

It is positive and finite. Its covariance is the conditional covariance
of the immutable centers B at the CURRENT noisy output y. It is not
asserted to equal the covariance of the current actual V.

The discrepancy has a precise current identity. Let kappa_t denote
the genuine large-mark killing intensity, and extend (C4) by zero
outside the cohort time interval. For row i,

    (Div N_delta)_i
       =birth_i*G_delta-terminal_i*G_delta
           -[dt E(alive kappa_t a_i(B)delta_(X_t))]*G_delta
           +div_y E_i,

    E_i(t,y)=E[alive a_i(B)(B-V_t)G_delta(y-X_t)].     (C5)

The signs follow by first using the actual transport velocity V:
the fixed label a_i(B) has only its genuine killing source. Replacing
that transport flux by a_i(B)B produces the displayed difference.
No derivative of an original coefficient or of a conditional mean
appears in (C5).

The killed-cohort increment moment gives
`E[alive |V_t-B|]<=C_R M epsilon`. Since B is bounded,

    int_s^(s+h) ||div_y E_i||_TV dt
       <=C delta^(-1)int_s^(s+h)E[alive |a_i(B)||V_t-B|]dt
       <=C_(R,R0) M h epsilon/delta.                (C6)

The birth, true surviving terminal, and killing row measures have
total variation at most C_(R0)M. Thus at the declared width,

    ||(Div N_delta)_i||_TV<=C_(R,R0,kappa)M.         (C7)

This is an exact source-paid immutable-label current. Its error is
of order one at the natural scale; it has not been called zero or
replaced by the current-velocity tensor.

Add the positive ridge only in the lower spatial block:

    N_delta^+=N_delta+diag(0,epsilon^2 rho I_d).

Its additional row divergence is `(0,epsilon^2 grad_y rho)` in
the interior, with NO new time-face column. Its integrated TV is at
most `C epsilon^2 h M/delta<=C M`. FPI's sourced determinant theorem
therefore yields

    B_pressure:=int_s^(s+h) int rho^p_*
                [det(Cov(B|t,y)+epsilon^2 I)]^(1/d)
                                         <=C M^p_*. (C8)

This is the cross-cell pressure budget used below. Every tensor is
positive, and the label/current discrepancy and all endpoints have
been explicitly paid before applying compensated integrability.

## 3. Ellipsoid counting at one output

Fix (t,y) with rho>0. Let the conditional weights of B be rho_j/rho,
let its mean be bbar and covariance C_B, and put

    C_+=C_B+epsilon^2 I.

Since `tr(C_+^(-1)C_B)<=d`, at least half the conditional mass lies
in the ellipsoid

    (B-bbar)^T C_+^(-1)(B-bbar)<=2d.

The number of epsilon-grid centers in this ellipsoid is at most

    N_E<=C_d epsilon^(-d)(det C_+)^(1/2).            (C9)

To verify this, attach disjoint grid cubes to the centers. Since the
smallest eigenvalue of C_+ is at least epsilon squared, their union
lies in a fixed dilation of the ellipsoid; compare its volume with
the cube volume. No direction field regularity is required.

Holder on these centers, with p_*=(d+1)/d, gives the pointwise bound

    sum_j rho_j^p_*
       >=c_d epsilon rho^p_* (det C_+)^(-1/(2d)).    (C10)

Combining (C10) with the positive pressure density and then Holder
in (t,y),

    int_I int rho^p_*
       <=C epsilon^(-2/3)
              [sum_j int_I int rho_j^p_*]^(2/3)
                              B_pressure^(1/3).     (C11)

The determinant exponents cancel exactly: minus 1/(2d) with weight
2/3, plus 1/d with weight 1/3. Thus this is a genuine cross-cell
mixture estimate, not Minkowski applied to the entire mass.

## 4. The resulting exponent and its limitation

Substituting (C3) and (C8) into (C11) yields

    int_I int rho^((d+1)/d)
       <=C M^((d+1)/d)
                       epsilon^(-(4-2beta_0/d)/3).   (C12)

For comparison, Gaussian smoothing alone gives on this h-long cohort

    int_I int rho^p_*<=C M^p_* h/delta
                                  =C M^p_* epsilon^(-1).      (C13)

The new interpolation improves (C13) ONLY if

                         beta_0>d/2.                (C14)

PTC asserts a positive structural exponent; it does not assert (C14).
In particular its scalar projection exponent can be chosen at most
one in a nontrivial finite-mass class, and the written proof supplies
no lower bound above one half even in d=1. Thus (C12) is not an
unrestricted gain. One should use the minimum of (C12) and the trivial
bound when the exponent fails this test.

### Smaller density exponents do not repair this threshold

Let 0<r<=1 and set `p_0=1+r/d`. Interpolating the individual cohort
mass `int_I rho_j<=h M_j` with its p_* bound gives

    sum_j int_I rho_j^p_0
       <=C h^(1-r)epsilon^(-r+beta_0 r/d)M^p_0.      (C15)

Ellipsoid counting now contributes
`epsilon^r rho^p_0(det C_+)^(-r/(2d))`. Combine with (C8) using
weights `2/(2+r)` and `r/(2+r)`. The resulting exponent is

    p_out=1+3r/[d(2+r)],
    int_I rho^p_out
       <=C M^p_out h^[2(1-r)/(2+r)]
                     epsilon^[-2r(2-beta_0/d)/(2+r)]. (C16)

The elementary Gaussian bound has the SAME h power and epsilon
power `-3r/(2+r)`. The improvement condition is again exactly (C14).
Thus selecting a smaller density exponent within this interpolation
does not turn an arbitrary positive PTC exponent into a gain.

## 5. Scope of this test and the next chronological obligation

The genuine advances used here are the relative killed-gap source
bound, the diagonal birth-mass factor in (C3), and the exact immutable
label/current correction (C5). The pressure interpolation retains
cross-cell dispersion rather than dropping it. Nevertheless its exact
exponent has the threshold (C14).

This is a limitation of these particular inputs and this interpolation,
not an actual-law counterexample to a stronger estimate. It does not
show that original birth history has no additional structure. PTC
also controls all deterministic linear kinetic projections, while
the calculation above used only its velocity-cell mass consequence.
A potentially stronger next step would exploit that joint positional
history, or the SIGN of the current error in (C5), instead of paying
its total variation. Neither an arbitrary output-dependent hyperplane
nor a rare output cohort is controlled by (C1) for free.

Likewise, smoothing the time coordinate over a width comparable to h
does not change the natural cohort Jacobian or remove its true birth
faces. A much wider virtual free-flight time smoothing would change
the observed law and would need its own transfer back to the original
physical history. No such transfer is included here.
