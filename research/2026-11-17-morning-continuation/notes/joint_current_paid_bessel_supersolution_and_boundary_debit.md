# Paid Bessel-noise supersolution and the surviving zero-noise debit

Date: 2026-11-17 UTC. Author: /root/joint_current.
Identifier: **BND27**, version 1.
Status: complete conditional synthesis of PJD27 and SEE27; independent
audit requested. The named dependencies and original target remain scoped
exactly as stated. No boundary closure is claimed.

This note combines the new original-color projected-pressure payment
with the Student extension equation. Physical transport and feature work
then yield a scalar supersolution in physical time and noise width with
a bounded killing coefficient. Its lower-noise boundary has an explicit
flux debit. Interior positivity and the native logarithmic fine budget
do not, by themselves, remove that debit.

## 1. Exact common hypotheses and notation

Use the SAME full natural law, projected position/velocity observation,
original immutable bit, product birth, compact projected birth position,
strict high-moment condition and positive elapsed-time strip of PJD27 v1.
Let the observed dimension be m, the Student exponent b>m, and its tail
margin nu=b-m. The width epsilon is fixed when differentiating in physical
time. Keep the exact affine risk R(t,epsilon), actual projected pressure
Pcal(t,epsilon), and FULL physical feature work J(t,epsilon).

PJD proves at this same prior

    Pcal<=A_epsilon R+B_epsilon J,
    A_epsilon<=Bbar_epsilon, B_epsilon<=Bbar_epsilon,
    Bbar_epsilon=B_0 epsilon^(-eta), eta=4b/p_*,        (BND1)

after enlarging one fixed B_0, on 0<epsilon<=1. No inverse conditional
covariance factor occurs in BND1. The covariance floor is still retained
for the legality of the fixed-noise predictor and physical ledger.

The Student extension operator is

    L_nu=partial_epsilon^2
                         +(1-nu)epsilon^(-1)partial_epsilon.

SEE27 gives L_nu R=-2 EpsilonEnergy<=0 at each fixed physical time.
PJD's moment hypotheses imply SEE's finite-second-moment assumptions.

## 2. The actual pressure/damping supersolution

The exact projected-pressure Cauchy inequality and SEE imply

    |T|<=sqrt(2 Pcal Q),       Q=-L_nu R>=0.

For any delta>0 this is at most delta Q+Pcal/(2delta).
Choose delta=2Bbar_epsilon. Using BND1 gives

    T<=2Bbar_epsilon Q+R/4+J/4.

The complete immutable physical collision is bounded by
2C_L R-J/2. Therefore, with C_phys=2C_L+1/4 and
a(epsilon)=2Bbar_epsilon, the fixed-width partial derivatives obey

    BOX:
    partial_t R >= a(epsilon) L_nu R-C_phys R+J/4.    (BND2)

Both the covariance payment and the pressure estimate use the SAME
current optimizer. No physical mark, source or observation coordinate
has been changed. The favorable remaining J/4 is retained.

This is a nondivergence-form scalar supersolution in (t,epsilon).
The coefficient a(epsilon)=2B_0 epsilon^(-eta) is positive, and the
killing coefficient C_phys is independent of epsilon. It is not yet
a comparison theorem with specified boundary data at epsilon=0.

## 3. Exact finite-band boundary accounting

On every fixed positive band epsilon_f<=epsilon<=epsilon_c<=1, put

    w(epsilon)=epsilon^(1-nu)/a(epsilon),
    A_band(t)=int_(epsilon_f)^(epsilon_c) w(epsilon)R(t,epsilon)d epsilon,
    q(t,epsilon)=epsilon^(1-nu)partial_epsilon R(t,epsilon).

Since epsilon^(1-nu)L_nu R=partial_epsilon q, multiplying BND2
by w and integrating gives

    BOX:
    dA_band/dt >= q(t,epsilon_c)-q(t,epsilon_f)
                    -C_phys A_band
                    +(1/4)int_(epsilon_f)^(epsilon_c) w J d epsilon. (BND3)

The same statement integrated over any compact physical-time interval
uses the two actual A_band endpoint values. Every term is legal at
positive noise; no zero-width limit is needed for BND3.

SEE's exact extension energy shows

    q(t,epsilon_c)-q(t,epsilon_f)
       =-2 int_(epsilon_f)^(epsilon_c)
                            epsilon^(1-nu)EpsilonEnergy(t,epsilon)d epsilon.
                                                               (BND4)

Thus this boundary difference has a definite adverse sign. The lower
boundary limit is

    q(t,0+)=2 int_0^infinity
                            epsilon^(1-nu)EpsilonEnergy(t,epsilon)d epsilon,
                                                               (BND5)

possibly infinite. The finite SEE square-function budget instead has
weight epsilon. It does not bound or annul BND5.

For example, boundedness of R makes A_band have a finite epsilon_f->0
limit if nu<2+eta. That integrability alone does not control q(t,0+).
A passage in BND3 requires the actual lower flux (and the needed
physical-time integrability) to remain. One may not use the favorable
sign of J to delete the negative boundary difference without proving
the required comparison.

## 4. A precise nonclosure calibration

For any nu>0 the elementary power epsilon^nu satisfies

    L_nu(epsilon^nu)=0.

It vanishes at zero while staying positive at every interior width.
More concretely, take nu=1 and the exact genuine product-birth noise
risk from SEE27:

    R_*(epsilon)=epsilon/[4 sqrt(a_0^2+epsilon^2)], a_0>0.

It is nonnegative, bounded, increasing, has a positive coarse value,
and has R_*(0)=0. It obeys every fixed-prior Student extension identity,
including the positive lower normal flux 1/(4a_0). Regard this scalar
function as independent of physical time and set the calibration J=0.
Then

    partial_t R_*=0
       >=a(epsilon)L_1R_*-C_phys R_*

for EVERY positive a(epsilon) and C_phys>=0, because L_1R_*=R_*''<0.
It also has a finite logarithmic fine budget:

    int_(z_0)^infinity R_*(exp(-z))dz<infinity.

On every polynomial native-noise window its fine risk tends to zero
even faster than PFF's logarithmic averaged upper bound. Hence a
positive fixed-width coarse value, BND2, the full observation-energy
identities, and that kind of fine bound do not logically force a
positive zero-noise risk.

This is a FUNCTIONAL calibration. A frozen spatial product prior is
not asserted to follow the full kinetic evolution on a physical strip.
It does not refute the native theorem, PJD, or the target. Its purpose
is to identify the information that was discarded when reducing the
actual kinetic equations to the scalar inequality BND2.

## 5. A discarded kinetic equation and the next concrete action

The missing chronology can already be seen at a genuine product edge.
For q=1, use the invariant natural velocity receiver eta_D, whose
projected velocity W_v=PV is centered with covariance Sigma_eta, and
any two-color spatial birth. Invariance follows directly from detailed
balance: eta_D(v)Q(v,v') is a constant multiple of
g_D(v)g_D(v')|v'-v|^(-D-sigma), symmetric in v,v'. At the birth,
the smoothed conditional covariance c(y)=Cov(I,W_v|Y=y)
is zero. The FULL kinetic moment equation nevertheless gives

    (partial_t c)_birth = -Sigma_eta grad_y p(y),      (BND6)

where p(y)=P(I=1|Y=y). To verify it, the colored and total velocity
moments initially obey -Sigma_eta grad m_1 and -Sigma_eta grad m,
respectively. Their collision expectations vanish because eta_D is
invariant for q=1. Differentiating m c=moment_(I W_v)-p moment_(W_v) gives
-Sigma_eta(grad m_1-p grad m)=-m Sigma_eta grad p.

Thus the frozen calibration fails an actual cross-moment equation,
even though its scalar observation geometry is exact. For general
rows the corresponding force and conditional pressure terms must
also remain; they cannot be deleted by citing the calibration.

The next executable research action is therefore to retain this
covariance forcing in a joint kinetic/noise functional, or to bound
the actual boundary flux BND5 by physical work and the prescribed
native errors. The noisy covariance input now available from MAL/PPC
is a new ingredient relative to the earlier relative-moment gates,
but it still vanishes as epsilon goes to zero. Neither an unproved
reflecting condition nor an unproved source sign is inserted here.

## Sources and verification provenance

- PJD27 v1, audit_pressure_two_color_damping_and_paid_noise_schedule.md,
  7c4456fac3bac84b92c570fd5897ce467114bdbb: no-inverse-covariance
  original-color projected-pressure payment and actual full damping.
  Its separate audit by this worker is
  joint_current_audit_projected_pressure_paid_schedule.md.
- SEE27 v1, joint_current_student_extension_energy_and_boundary_flux.md,
  bba22b78d98bab5da37db48fb3fcd6a37c871b9a: complete Student
  extension equation, identified endpoints, energy and normal flux.
- ZAF26 v2, d2c5c15fb8a85feff665ae64adb598835bb55ad9:
  exact ordinary immutable affine ledger.
- RCM, relative_colored_moment_hierarchy_and_surviving_common_commutators.md,
  6a58bda45bad44d86055b78a5026950acd5591a7, and NRT26 v2,
  native_current_regression_and_common_moment_transport_gate.md,
  d99aef6957edf3636b80bf65816502af35d1a196: inherited relative
  moment equations and their surviving common commutators, read in full
  before reopening the covariance-forcing interface.

Root and the author independently reconstructed the Young signs and
identified the harmonic zero-boundary obstruction after PJD/SEE. The
finite-band flux identity and the specific product-edge forcing are
written above for review. No formal-verification or novelty claim is made.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
