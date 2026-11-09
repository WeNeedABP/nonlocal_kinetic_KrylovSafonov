# Deterministic first-source ages and paid copy faces

Date: 2026-11-09 UTC. Author: `/root`.
Abbreviation: DCA.
Status: **a reconstructed inherited two-age identity, with the current
first-source native energy and fixed-Student faces; audit requested**.

The deterministic cohort identity is already CAR3.1, not a new result.
CAR kept birth time observed and retained every original future jump.
The present note combines that geometry with FPC's first-event cohort,
its canonical receiving energy, and ASC's all-order signed-kernel
calculus. It gives a count-free, cap-free native fine/coarse criterion.
In this formulation there is no gamma-prior replacement or transport
refit. The positive-age signed current itself is still unbounded by
the required native estimate.

## 1. Fixed common law, first source and observed birth time

Use the same common kinetic Hunt family as FPC/CPB on a strict prefix
of its horizon. Its row q(t,x,v,w) is increment-even and satisfies
lambda <= q <= Lambda against nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2.
Its original immutable bit is I. Assume the native ordinary posterior
risk through physical time T is at most D, with the future buffer
required by OPS. True physical exits retain the allowance already
present in that native construction; no new killing is introduced.

On a fixed strip a<s<b<T mark the first genuine product source

    JF(t,x,v)=kappa(v) int r_b(v')F(t,x,v')dv',
    B_s(dx,dv,di)=m_s(dx,di)r_b(v)dv,
    B(ds,dz,di)=1_(a<s<b)ds B_s(dz,di).                (DCA1)

Here kappa is a fixed smooth compact incoming multiplier, r_b is a
fixed faster Student as in FAS, and first-source survival is included
in m_s. The source is marked on the original jumps. Its total mass
p is at most one. This is the smooth incoming version of FPC's source;
its compensation and first-event posterior arguments are identical.

Assume the fixed per-color mass and phase moment bounds established
in FPC7 or ATF4. In particular both B_(s,i)(1) are bounded below
on the same birth-time strip. An uncolored mass bound alone is not
substituted for this condition.

KEEP s as an observed immutable coordinate. For elapsed age c>=0,
define the actual finite cohort

    M_c(ds,dz,di)=1_(a<s<b)ds (B_(s,i)Q_(s,s+c))(dz),
    0<=c<=A,            b+A<T.                       (DCA2)

Every cohort evolves under the full original common row, including
later marked source events. There is no last-reset selection. Its
current physical time is s+c; observing s and fixing c specifies that
time exactly. In particular observing s does not reveal the bit:
the per-color condition in DCA1 holds separately for almost every s.

Choose a fixed faster Student r_H and reserve a sufficiently small
genuine additive mark channel f_H r_H(w)dw. Both source channels can
be reduced to fit simultaneously under the original lower row. Use

    C_tau: k_tau=g_tau*(D_-tau)_#r_H,
    D_-tau w=(-tau w,w),      0<A_0<lambda,           (DCA3)

with ASC's finite 1+beta observation moment, beta<min(1,sigma).
It changes phase only and retains s. Let

    P(c,tau)=M_c C_tau,
    u(c,tau,s,o)=P_1/P,
    R(c,tau)=Risk(P(c,tau)).                         (DCA4)

All risks are homogeneous finite-measure risks; no division by a
small cohort mass or birth-time fiber is hidden.

## 2. Exact cancellation at deterministic age

The following is CAR's two-age equation with the fixed transported
Student observation. Its proof also records why the gamma correction
is absent here. For c,tau>0, write T_v=v.grad_x acting on phase.
The current physical generator at observed birth coordinate s is
T_v+L_(q(s+c)). The actual cohort equation and the copy equation are

    partial_c(M_c C_tau)=M_c(T_v+L_q)C_tau,
    partial_tau(M_c C_tau)
       =M_c[T_v,C_tau]+A_0 P(c,tau)L_nu.            (DCA5)

Subtracting the first identity from the second gives

    (partial_tau-partial_c)P
       =-P T_v+A_0 P L_nu-M_c L_q C_tau.            (DCA6)

The same actual prior M_c occurs in every term. No resolvent is
differentiated, so no gamma-two prior or prior-difference transport
term is created. The coefficient is evaluated at the actual physical
time s+c and actual source state. No derivative of q is taken.

Here is a finite-floor legality proof for all stable orders. In
observed densities the age equation is

    (partial_c+v_out.grad_x)P_i
         =A_(M_c,i)+M_(c,i)*j_tau,
    j_tau=y_v.grad_x k_tau.                         (DCA7)

ASC makes j_tau an L1 signed kernel without an actual first moment.
The full even collision convolution A is L1. On each compact age
and positive-copy strip, kinetic shear therefore gives the L1-valued
time Sobolev chain rule, now with s as a nondifferentiated parameter.
The perspective derivative is the current squared loss. The common
output transport in DCA6 integrates to zero, using the cutoff
chi(x/R^2)chi(v/R) and its O(1/R) transport error. The collision
cross errors are paid by the full even small/large mark split.
This proves the identity below in distributions and a.e. at positive
parameters. It does not separately require global integrability of
partial_c u and v.grad_x u.

Keep the actual conditional coefficient means

    qbar=E[q(s+c,Z,w)|s,O=o],
    c_q=Cov(I,q(s+c,Z,w)|s,O=o),
    Delta_w u=u(s,o+(0,w))-u(s,o).

Then DCA6 and the binary perspective rule give exactly

    (partial_tau-partial_c)R(c,tau)=T(c,tau),

    T=int P(c,tau)(ds,do) int nu(dw)
        [2 c_q Delta_w u-(qbar-A_0)|Delta_w u|^2].   (DCA8)

The linear term is increment-even paired. The full negative square
has coefficient at least lambda-A_0, and all receiving tails remain.
This is the same signed current as CAR3.1 and the standard copy
balance, not a new favorable sign theorem.

## 3. The pure-velocity fine face is paid after averaging ages

Let b_s(c,z) be the cohort's own ordinary posterior, with the
canonical receiving version supplied by FPC/OPRT. FPC12 and its
terminal-risk proof give

    Risk(M_c)<=4D,              0<=c<=A,

    int_0^A int M_c(ds,dz) int q(s+c,z,w)
         |b_s^tr(c,z+(0,w))-b_s(c,z)|^2 nu(dw)dc
         <=D.                                      (DCA9)

The first estimate uses the maximal bound, because physical time
s+c varies with s. It is not obtained by applying an ordinary-time
bound at one nonexistent common physical time. The second is the
restriction of the exact cohort receiving energy to 0<=c<=A.

Let V_H be convolution with the fixed vertical r_H, preserving s.
Choosing b_s(c,.) at the noisy receiver as a candidate estimator,
and then conditioning at the incoming state, gives

    Risk(M_c V_H)
       <=Risk(M_c)+int M_c(ds,dz)int r_H(w)
                   |b_s^tr(c,z+(0,w))-b_s(c,z)|^2dw.
                                                        (DCA10)

The receiving value is legal because the same r_H is a reserved
actual mark channel. It is not a representative chosen freely on
an off-prior receiver. Orthogonality kills the cross term in the
candidate-estimator expansion.

Fix 0<L_0 with 2L_0<=A. Integrating DCA10 and using DCA9 gives

    int_(L_0)^(2L_0) Risk(M_L V_H)dL
           <=4 L_0 D+D/f_H.                         (DCA11)

Thus, for example, at least half of this age interval has risk
at most 8D+2D/(L_0 f_H). Its location may depend on the native law;
the integrated formulation below does not require a single age to
work simultaneously for different laws.

For each such L consider the exact characteristic

    c=L-tau,           0<tau<L.                     (DCA12)

At its fine end, stochastic continuity of the original continuation
and weak convergence C_tau -> V_H give

    limsup_(tau downarrow0)R(L-tau,tau)
                            <=Risk(M_L V_H).        (DCA13)

For completeness, approximate an optimal clipped estimator for the
right-hand side by bounded continuous functions of (s,o). The actual
state at age L-tau converges in probability to that at age L for
almost every birth coordinate, and the independent noise converges
to the vertical Student channel. Dominated convergence pays each
candidate estimator, and then its approximation error tends to zero.
It suffices that DCA13 holds for almost every L. An equality of Bayes
risks under arbitrary weak convergence is not asserted.

The selection of the FIRST source removes Campbell count
multiplicity from DCA9--11. This is the current strengthening of the
native face, not a claim that CAR's two-age geometry was absent.

## 4. Positive coarse face, with no artificial cap

At the other end, right continuity at the true source receiver and
L1 translation continuity of the positive kernel give

    lim_(tau upward L)R(L-tau,tau)=Risk(B C_L).       (DCA14)

This convergence is in total variation after the positive phase copy:
for each original source path compare k_tau shifted by Z_(s+L-tau)
with k_L shifted by its true POST source state Z_s, then integrate
the L1 difference. It is bounded by two and tends to zero. No birth
time is shifted and no source-time derivative is required.

The fixed per-color source masses and moments give a uniform
positive copied-density floor on one fixed output compact, separately
for both tags and for almost every s. Integrating half their minimum
there proves

    Risk(B C_L)>=c_0>0,
                    L_0<=L<=2L_0,                  (DCA15)

where all choices and c_0 precede the native limit. The constant may
depend on the fixed L_0 and source/observation parameters.

Every physical endpoint satisfies s+c<=b+2L_0<T. Hence this entire
argument lies strictly before the deterministic time cap. It has no
terminal atom or age-death face to discard. This does not suppress
true spatial exits; their original native error remains in D.

## 5. An exact sufficient signed-current criterion

For almost every L in [L_0,2L_0], suppose the SAME current in DCA8
obeys on DCA12 a distributional upper estimate

    d_tau R(L-tau,tau)
        <=A_L(tau)R(L-tau,tau)d_tau+e_(D,L)(d_tau),
    int_0^L A_L^+(tau)d_tau<=K<infinity,

    int_(L_0)^(2L_0) e_(D,L)^+((0,L))dL ->0
                                      as D ->0.    (DCA16)

The fixed K must be uniform in the native law and L. Integrate the
positive-floor Gronwall inequality, use DCA13 and DCA11 at the fine
face, and DCA14--15 at the coarse face. This yields

    L_0 c_0<=exp(K)[4 L_0 D+D/f_H+o_D(1)],           (DCA17)

a contradiction as D tends to zero. Equivalently a uniform bound
on the normalized positive current over the inherited CAR strip
would suffice. No cap amplification condition is needed here.

This is CONDITIONAL. The missing hypothesis is DCA16 for the full
same-prior signed current, retaining its negative square. FAS's
product-birth argument has a deterministic-age analogue with a
remainder C tau^(-N)c^gamma: the actual-motion estimate applies
directly, without age normalization. Along c=L-tau its early-end
upper bound is still nonintegrable. Thus deterministic age removes
auxiliary gamma/refit complications but does not supply the positive-
age propagation that CAR6 already identified as the main obligation.

## 6. Exact inherited and current provenance

Read in full for this reconciliation:

- CAR, `research/2026-10-29-window/binary_campbell_age_rectangle.md`,
  blob `9da361ce0edc205eed5a4e49bb0c1246426fb187`.
- Its audit, `research/2026-10-29-window/root_campbell_age_balance_audit.md`,
  blob `dde3b3d768deea24911408a0e85430c89e5b313e`.
- FPC, `first_product_source_cohort_native_ledger.md`,
  blob `df7c59b45683c4dee3b570780eceb1469e283adc`.
- ASC, `all_order_signed_copy_commutator_and_gamma_two_entropy.md`,
  blob `3507c1c689110942907dffb21754f356616a8fe1`.
- TFV, `transported_fixed_velocity_observation_and_native_fine_face.md`,
  blob `68c81526cb857e6d7cbc8a123e24260e9ea595f0`.
- FAS v2, `fast_student_sources_unify_all_order_current_and_transport.md`,
  blob `655afc4010e7585428f10ff8f6827bedbb64d677`.
- ATF v2, `gamma_two_curvature_and_constant_total_age_faces.md`,
  blob `15015f764542b14e87e0093711fd5a06e06f51d1`.

The exact target remains open. The next action is a native signed
bound on the complementary finite-positive-age/zero-copy region,
under this actual first-source cohort, or a demonstrated reason to
prefer the separately proved hidden-age gamma formulation there.
