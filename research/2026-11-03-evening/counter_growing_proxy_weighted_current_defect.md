# The growing proxy has a small actual weighted transport defect

Date: 2026-11-04. Author: /root/counterexample.
Status: complete source-sensitive combination; no closure of the current gate.
Abbreviation: GMD.

The generic weighted spatial current and its small genuine source are
INHERITED from GWT. This note combines that exact current with GCD's
growing common receiver proxy and GAF's centered-flux calculation.
It keeps the actual current distinct from a Lebesgue receiver moment.
The continuous sharp profile is not assumed differentiable on an
actual singular occupation measure.

## GMD1. Two weights, with the needed velocity factor explicit

Work in dimension one on TSC's OWN law Q, with the same full sharp
field U_alpha and immutable tag I. Put q=1+sigma and choose one fixed

    2m>=2+sigma,
    w_R(v)=(1+v^2/R^2)^(-m),
    a_R(v)=(1+|v|/R)^(-q),       R>=1.                  (GMD1)

There are fixed constants such that, for every v,

    w_R(v)<=C a_R(v),
    |v|w_R(v)<=C R a_R(v),
    |v|^2 w_R(v)<=C R^2.                               (GMD2)

To check the middle inequality, set z=v/R. The ratio of
|z|(1+z^2)^(-m) to (1+|z|)^(-q) is bounded near zero and behaves
as |z|^(1+q-2m) at infinity. The chosen exponent makes it bounded.
The last inequality follows from m>=1.

The faster-decaying smooth weight is used only to pay the ACTUAL
velocity factor in the current. Receiver fidelity remains measured
with GCD's natural weight a_R. No new physical law is introduced.

## GMD2. The exact inherited weighted continuity equation

Define actual spatial measures and signed currents

    mu_(i,R)(dt,dx)=dt E_Q[1_(I=i)w_R(V_t)delta_(X_t)(dx)],
    j_(i,R)(dt,dx)=dt E_Q[1_(I=i)V_t w_R(V_t)delta_(X_t)(dx)].

GWT5's original Dynkin calculation applies to Q with its own fixed
even stable bounds and gives

    partial_t mu_(i,R)+partial_x j_(i,R)=s_(i,R),
    s_(i,R)(dt,dx)
       =dt E_Q[1_(I=i)(L_(k^Q)w_R)(V_t)delta_(X_t)(dx)],
    sum_i ||s_(i,R)||<=C_T R^(-sigma).                   (GMD3)

Indeed |delta_z^2 w_R(v)|<=C min(|z|^2/R^2,1) uniformly in v,
and its stable integral is C R^(-sigma). This is an ABSOLUTE
source bound. A bound |Lw_R|<=C R^(-sigma)w_R is not assumed.
For these heavier exponents it can fail at large v.

The second moments in (GMD2), the positive moment tensor, and its
finite-divergence interpretation are the existing GWT/WPD interface.
They are not new regularity conclusions here. The compact initial
velocities also permit GWT13's near-identity mass estimate
E_Q[1-w_R(V_t)]<=C_T R^(-sigma), but no deletion of the true source
in (GMD3) is made.

## GMD3. A continuous proxy and the exact error-current estimate

Use GAF's fixed even smooth receiver shape psi and define

    F_R(t,x)=integral psi_R(v)U_alpha(t,x,v)dv,
    m_R(t,x)=integral psi_R(v)clip_[0,1]U_alpha(t,x,v)dv.

These are continuous. On a fixed compact time-space rectangle Q_0,
the true range estimate gives

    |F_R-m_R|<=omega_(alpha,R),
    omega_(alpha,R)
       =C_(Q_0) alpha[1+log(2+R)](2+R)^alpha.           (GMD4)

UCT/GCD gives the original-Q natural-weight fidelity

    E_Q integral 1_((t,X_t) in Q_0)a_R(V_t)
                         |m_R(t,X_t)-I|dt<=C alpha R^sigma.

For each i form the well-defined finite error measures on Q_0,

    E_(i,R)=(F_R-i)mu_(i,R),
    K_(i,R)=(F_R-i)j_(i,R).

The second product is a signed-current product, not a new posterior.
The elementary domination (GMD2) proves

    sum_i ||E_(i,R)||
             <=C[alpha R^sigma+omega_(alpha,R)],
    sum_i ||K_(i,R)||
             <=C R[alpha R^sigma+omega_(alpha,R)].      (GMD5)

The extra velocity factor is fully paid. Cauchy--Schwarz and only a
second moment would instead lose a square root; that loss is avoided
by comparing the heavier current weight to the NATURAL receiving
weight as in (GMD2).

For continuous F_R define its weighted transport distribution by

    D_(i,R)F_R
       :=partial_t(F_R mu_(i,R))
           +partial_x(F_R j_(i,R))-F_R s_(i,R).        (GMD6)

Every product in this definition is a continuous function times a
finite measure on compact subsets. It requires no pointwise
derivative of F_R on actual occupation. Subtracting the immutable
constant i and using (GMD3) gives the EXACT identity

    D_(i,R)F_R
       =partial_t E_(i,R)+partial_x K_(i,R)
                                      -(F_R-i)s_(i,R). (GMD7)

For phi in C_c^1(Q_0), (GMD3)--(GMD5) therefore yield

    sum_i |<D_(i,R)F_R,phi>|
       <=C[alpha R^sigma+omega_(alpha,R)]||phi_t||_infinity
         +C R[alpha R^sigma+omega_(alpha,R)]||phi_x||_infinity
         +C R^(-sigma)[1+omega_(alpha,R)]||phi||_infinity.
                                                               (GMD8)

There are no omitted time faces because phi is compactly supported
inside the time interval. For noncompact tests the true faces must
be restored.

At R=R_alpha=alpha^(-1/(1+2sigma)), one has

    alpha R^sigma=R^(-1-sigma),
    R omega_(alpha,R)=O(R^(-2sigma)log(2+R))=o(R^(-sigma)).

Thus

    sum_i |<D_(i,R_alpha)F_(R_alpha),phi>|
                          <=C_(Q_0) R_alpha^(-sigma)||phi||_(C^1).
                                                               (GMD9)

This is a quantitative distributional statement on the SAME verified
actual population. It is not an estimate for a Lebesgue time derivative
or for total variation of F_R.

## GMD4. Why this does not identify the two fluxes

GAF's centered LEBESGUE receiver flux is the continuous function

    J_R(t,x)=integral v psi_R(v)U_alpha(t,x,v)dv.

It is distinct from the signed ACTUAL current j_(i,R) in GMD2.
The same fidelity and centered-mean argument gives

    sum_i ||J_R mu_(i,R)||_(Q_0)
                       <=C alpha R^(1+sigma)+C R omega_(alpha,R),

which is O(R_alpha^(-sigma)) at the optimized radius. This is a
small sampled receiver moment. It does not say j_(i,R)=J_R mu_(i,R),
or even that their difference is small. Actual conditional velocities
were not replaced by the independent broad receiver distribution.

If F_R is C^1, the ordinary product rule identifies (GMD6) with

    (partial_t F_R)mu_(i,R)+(partial_x F_R)j_(i,R).

For the continuous MRP profile this derivative identification is
not made. Smoothing F_R first would require controlling its new
trace error on the same measures; Lebesgue differentiation alone
does not suffice.

Even in a classical situation where a moment equation
partial_t F_R+partial_x J_R=A_R is genuinely valid at the ACTUAL
sources, substitution into (GMD6) leaves

    A_R mu_(i,R) -(partial_x J_R)mu_(i,R)
                                  +(partial_x F_R)j_(i,R). (GMD10)

Smallness of J_R mu_(i,R) does not control the middle term:
moving the derivative creates a derivative of the rough source
measure. The averaged collision action and the remaining mixed
current are not paid by (GMD9). If the moment equation is only
Lebesgue almost everywhere, its evaluation on a singular actual
source is itself an additional trace premise.

This returns to the existing rank/covariance and source-current gate.
It supplies an explicit vanishing error-current remainder, without
identifying populations or proving a new zero-copy density theorem.

## Exact provenance and scope

- GWT, ../2026-11-03-window/alternative_global_weighted_near_endpoint_spatial_trace.md,
  71c5ee4c20b245b733a50c9ddab46e461b3755ba, read completely:
  source (GMD3), admissible smooth weights, actual moment/current
  interface, and near-identity mass comparison are inherited.
- WPD, ../2026-11-03-window/alternative_weighted_pointwise_decoder_all_dimensions.md,
  c465ab198d25b3592c4e65e8d1080c038608efbc, read completely:
  actual positive moment tensor and copy-dependent covariance floor.
- GCD, counter_growing_receiver_complete_crossing_debt.md,
  2867182933f15fa13f006ba6c7fcb4619baad6a6: the natural-weight
  deficit and the optimized growing radius.
- GAF, counter_growing_average_flux_upper_test.md,
  3466fd6ec7bfd6b8edc0c3101dd79c8c32038a23: centered Lebesgue flux
  sampled on Q and explicit classical-versus-continuous scope.

The generic continuity equation is not new. The present contribution
is its quantitative combination with the growing faithful proxy,
using a heavier weight to pay the actual error flux and defining the
transport defect without an unjustified chain rule on singular
occupation. No coarse-crossing upper bound or unrestricted Holder
resolution is claimed.
