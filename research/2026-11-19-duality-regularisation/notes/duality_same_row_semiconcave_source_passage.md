# Passing the semiconcave source to the same one-sided actual law

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: detailed auxiliary source-passage theorem candidate; independent
audit requested. This supplies the explicit interface left conditional
in Section 7 of `root_one_sided_semiconcave_selector.md`, blob
`dc05113153b9880f6b186273d927c896046d660e` (OS). The law is selected
ONCE from the unsmoothed field and remains fixed during the proof.
There is no new Pucci Jensen source and no resampling of a row.

The globally guarded semiconcave source is
`mollification_global_height_guard_and_conditional_action.md`, blob
`8640beed086a04e7a13c4191372426f749e8aa2b`, with independent audit
`f1e25fa750647684ec760a00c74062c2bfa4cf96`. Its underlying transformed
source and local BV interpretation were read completely in
`mollification_remaining_time_stable_smoothing.md`, blob
`c4d19502b439f8e5c936203ae15d5316093458c6`, and the matching audit.

## 1. Precise fixed-stage hypotheses

Fix T>0 and a preterminal horizon t_*<T. Use forecast coordinates
z=(Y,V), so the physical drift is zero and a mark w changes z by
J_(T-t)w=((T-t)w,w). Let

    L_u(t)phi=(u/2)int delta_(J_(T-t)w)^2 phi nu(dw),
    nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2.

Assume F is bounded, continuous in (t,z), globally Lipschitz in z
and in t on [0,t_*], and

    0<m_*<=F<=M_*<infinity.                           (D1)

These constants may depend on the fixed classical stage and on t_*.
The guarded capped envelope has these properties: all nonflat contacts
lie in a fixed compact, its preterminal metric is bounded, its positive
floor is fixed, and the original field is classical on that compact.
The plateau outside an enlarged compact gives the global time bound.
No bound uniform in an unpassed native limit is inferred merely from
the word classical.

The one-sided row q of OS satisfies ell<=q<=u and has the deterministic
even envelope

    0<=u-q(t,z,w)<=rho(t,w),
    sup_(0<=t<=t_*)int rho(t,w)nu(dw)=A_*<infinity.   (D2)

For OS, one can choose a COMMON integrable envelope
`rho(t,w)<=C min(|w|^2,1)` on this preterminal interval. The row is
continuous in (t,z) for every fixed w, since F is continuous and its
regularizing denominator is bounded away from zero there.

Define the finite perturbation on bounded continuous functions by

    B_q(t)phi=(1/2)int [u-q(t,z,w)]
                          delta_(J_(T-t)w)^2 phi(z)nu(dw).

Then L_q=L_u-B_q. Assume the fixed-stage source has the distributional
meaning

    partial_t F+L_u F<=a(t)F-R+B_qF,                 (D3)

where a>=0 is integrable, R>=0 belongs to L1_loc in phase-time,
and any separately declared deterministic residual can be added
on the right throughout. In OS, D3 is exactly its U11, written
with the constant upper operator. The positive part of the Pucci
correction is a bounded continuous finite perturbation by upper
semiconcavity, so this rewrite is meaningful without an absolute
pointwise Hessian of F.

The local integrability of the absolute fractional curvature follows
from the semiconcave BV Hessian: on compact phase sets the L1 norm of
a centered second difference is O(|w|^2), while boundedness pays the
full outer mark tail. Integrating r^(1-sigma) at zero is finite.
The explicit nonnegative source terms in the guarded comparison
therefore admit the stated locally integrable interpretation.

## 2. The actual law and its occupation density are already fixed

Construct the unique actual q-law by OS's finite interlacing on
[0,t_*]. Equivalently its likelihood relative to the additive
upper-u law obeys, pathwise,

    L_t=exp[int log(q/u)dN+int(u-q)nu ds]
                   <=exp[int_0^t int rho nu ds].      (D4)

The jump log product is absolutely summable here: on the fixed ratio
interval, |log(q/u)|<=C(u-q), whose compensator has finite integral.
The likelihood is a true positive martingale by the same bounded
finite-variation construction, or by OS's interlacing identification.
Consequently every positive-time actual phase marginal is absolutely
continuous and is bounded above by the corresponding upper-reference
marginal times the deterministic factor in D4.

In particular the occupation measure on (0,t_*] x phase is absolutely
continuous with respect to dt dz. On [delta,t_*], delta>0, its phase
density is uniformly bounded by the additive kinetic stable density
bound. The latter stronger bound is available but not needed for
the nonnegative Fatou passage below. No initial density is required.

## 3. The finite perturbation is uniformly continuous before the focus

The function B_qF is bounded by 2M_*A_* and is uniformly continuous
on phase-time in the fixed-stage setting. Here is a useful explicit
justification, avoiding a derivative of q. On each fixed mark annulus,
the uniform continuity of F and its positive floor make the one-sided
formula for q uniformly continuous. Its dependence on t through J_c
is harmless on that annulus. The omitted small and large mark sets
are bounded uniformly by the integrable envelope in D2. Splitting
these sets first and then taking the phase-time increment to zero
proves the claim. The same argument proves local uniform continuity
under the corresponding local hypotheses, with ordinary cutoff
localization retained.

For OS's global capped/guarded field the uniform version is valid:
F is globally uniformly Lipschitz on the preterminal interval and
the denominator has a uniform positive lower bound. Even when a
large receiving mark crosses the plateau boundary, its contribution
is controlled by the same finite outer intensity.

## 4. Smooth only the constant-row equation

Let P_delta be convolution by a fixed nonnegative compactly supported
smooth probability kernel in the FULL forecast phase. It is not
changed with physical time. Put

    F_delta=P_delta F, R_delta=P_delta R.

At every fixed t, P_delta commutes EXACTLY with L_u(t), since that
operator is translation invariant in the forecast variables. It
also commutes with partial_t. Convolving D3 and then subtracting
the finite perturbation at the SAME q gives

    partial_t F_delta+L_q F_delta
      <=a(t)F_delta-R_delta+C_delta,
    C_delta=P_delta(B_qF)-B_q(P_delta F).            (D5)

This is the entire commutator. There is no averaged contact selector,
no new nonlinear extremal operation, and no kinetic transport
commutator in these coordinates.

Uniform continuity from Section 3 and D2 imply

    ||C_delta||_infinity ->0 on [0,t_*] x phase.     (D6)

Indeed, the first term differs from B_qF by its ordinary convolution
modulus, and
`|B_q(P_delta F-F)|<=2A_*||P_delta F-F||_infinity`.
The latter tends to zero by the global Lipschitz bound. This estimate
does not require q to be differentiable.

The convolved inequality holds for EVERY phase outside one null set
of times. To see this, F is Lipschitz in time, so its distributional
time derivative is bounded; spatial convolution makes that derivative
continuous in phase for almost every time. The other convolved terms
are continuous in phase for almost every time. The distributional
inequality, initially valid almost everywhere, consequently extends
to every phase at those times. There is no inference that a path
avoids an arbitrary spatial exceptional set.

## 5. Dynkin and the nonnegative source limit on the same law

For fixed delta, F_delta is smooth in phase, bounded with bounded
phase derivatives, and absolutely continuous in time. The time-AC
Dynkin formula follows directly by a temporal approximation if
desired: the spatial derivatives of F_delta vary continuously in
time, and approximating its bounded time derivative in L1 on compact
phase sets passes the time integral. A finite phase grid and the
uniform spatial continuity after convolution make this L1 estimate
uniform on each compact; localization and the bounded stable
characteristics remove the compact. Thus no temporal smoothing
error is retained in the actual source inequality.

Let A(t)=int_0^t a and let theta<=t_* be any bounded honest stopping
time. Applying Dynkin to exp(-A)F_delta gives

    E[exp(-A(theta))F_delta(theta,Z_theta)]
     +E int_0^theta exp(-A(t))R_delta(t,Z_t)dt
      <=E F_delta(0,Z_0)
                     +t_*||C_delta||_infinity.       (D7)

All increments use the actual q receiver. In particular an exit
observation in D7 is its literal overshoot.

As delta tends to zero, F_delta converges uniformly to F on the
preterminal interval. The nonnegative R_delta converges to R for
dt dz-almost every point by local integrability and the spatial
approximate-identity theorem. Section 2's actual occupation absolute
continuity therefore gives convergence for dt dQ-almost every
path-time point. Fatou and D6 yield

    E[exp(-A(theta))F(theta,Z_theta)]
      +E int_0^theta exp(-A(t))R(t,Z_t)dt
                         <=E F(0,Z_0).              (D8)

This passage works FROM the original entrance, including a point
entrance. It does not need a uniform density bound as t decreases
to zero: only occupation absolute continuity for t>0 and Fatou for
the nonnegative cost were used. A separately retained nonnegative
source passes by its declared bound in exactly the same manner.

## 6. The logarithmic conditional source requires no unproved Ito formula

The same argument supplies the logarithmic version needed in OS U20.
For the smooth positive F_delta apply the ordinary jump chain rule
to log F_delta. Since F_delta>=m_*, D5 gives

    (partial_t+L_q)log F_delta
      <=a-R_delta/F_delta+C_delta/F_delta-Gamma_delta,
    Gamma_delta=int q[
       F_delta(receiver)/F_delta(sender)-1
       -log(F_delta(receiver)/F_delta(sender))]nu>=0. (D9)

For ANY bounded stopping restart tau<=t_*, conditional Dynkin from
tau to t_* and discarding Gamma_delta gives

    E_tau int_tau^t_* R_delta/F_delta dt
      <=log F_delta(tau,Z_tau)
         -E_tau log F_delta(t_*,Z_t_*)
         +int_tau^t_* a dt
         +(t_*/m_*)||C_delta||_infinity.

Pass to the limit by uniform convergence of the logarithms and
conditional Fatou for R_delta/F_delta. Equivalently test the
conditional inequality against bounded nonnegative F_tau-measurable
variables before taking the limit. This proves

    E_tau int_tau^t_* R/F dt
      <=log F(tau,Z_tau)-E_tau log F(t_*,Z_t_*)
                                      +int_tau^t_* a dt.   (D10)

Bounding the endpoints by M_* and m_* gives OS U20 exactly. The
whole derivation takes place on the fixed q-law. It does not first
assume an exact generalized Ito formula for unsmoothed F or log F.
The nonnegative logarithmic jump dissipation could also be retained
by Fatou if needed.

## 7. Terminal focusing and original limiting order

In the guarded fixed-classical-stage application, A(T)<infinity and
F(t,z) converges locally uniformly as t increases to T to its literal
capped guarded terminal union field. The consistent q-law has a
cadlag terminal extension with no deterministic-time jump. Its
paths have bounded range on the compact time interval. Hence the
bounded endpoint in D8 converges by dominated convergence as
t_* increases to T; the nonnegative cost passes by Fatou or
monotone convergence along the increasing time intervals.

The result is the full focusing source inequality

    E[exp(-A(theta))F(theta,Z_theta)]
      +E int_0^theta exp(-A(t))R(t,Z_t)dt
                         <=E F(0,Z_0),              (D11)

for the declared honest terminal/stopped observation, with all
original receivers and contact reserves retained.

The proof is at fixed original classical stage and fixed native
exponent. Any subsequent original approximation/contact-mark limit
must retain the established compact-contact and full-tail source
arguments in their declared order. Nothing here licenses an
unproved outer-native terminal trace. The actual one-sided law is
never replaced by laws chosen from the mollified F_delta.

This completes the new same-row interface: the auxiliary smoothing
in the proof is removed before use and contributes zero limiting
source. It leaves the native source/retention/common-mass parameter
criterion as a separate mathematical obligation.
