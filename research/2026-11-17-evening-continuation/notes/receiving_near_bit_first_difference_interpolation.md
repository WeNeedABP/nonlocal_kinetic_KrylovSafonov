# Near-bit interpolation improves the all-mark live-label source

Date: 2026-11-17 UTC. Author: /root/receiving_exit.
Identifier: **NFI28**, version 1.
Status: written auxiliary theorem; independent audit requested.
The unrestricted target and the signed interior-current obligations remain open.

## 1. The additional native input

Use the SAME actual full CPB law and stopped clipped live label F
as in LLS28. Keep its original immutable bit I. For a proposed
actual velocity mark w, write F'_w for the label at its TRUE
receiver and

    D(w)=F'_w-F,
    D2(w)=F'_w+F'_-w-2F.

Before the original box stop, F'_w is clip(W_j) at that actual
receiver, including a box overshoot. After the original stop it
is the frozen F for every proposed mark, so D=D2=0. This is a
one-step description on the actual predictable history; it does
not replace a history-dependent stopped label by a current
phase function.

In addition to LLS1, CPB implies

    E int_0^H int |D2_t(w)| q_t(w)nu(dw)dt <=C Delta,     (NFI1)

where all native errors are at most Delta=C alpha+o_j(1) on a
fixed strip. Section 2 gives a direct proof from raw curvature
and the two clipping compensators.

The general interpolation lemma below assumes, with one common
Delta in (0,1], that

    sup_t E|F_t-I| <=Delta,
    E int int |D_t(w)|^2 q_t(w)nu(dw)dt <=Delta,
    E int int |D2_t(w)| q_t(w)nu(dw)dt <=Delta.           (NFI2)

A structural factor in NFI1 is absorbed by enlarging Delta.
The row is increment-even with upper bound Lambda_0. The actual
label and every hypothetical one-mark receiver lie in [0,1].

## 2. Why clipped absolute paired curvature is paid

Let g_-(r)=(-r)_+ and g_+(r)=(r-1)_+. Then

    f=clip(W)=W+g_-(W)-g_+(W).

Choose convex subgradients g'_-,g'_+ at the two kinks. Define the
nonnegative actual one-jump convexity remainders

    R_±(w)=g_±(W'_w)-g_±(W)-g'_±(W)(W'_w-W).

Pairing w and -w gives

    delta_w^2 f
      =a(W) delta_w^2 W
         +R_-(w)+R_-(-w)-R_+(w)-R_+(-w),

where a(W)=1+g'_-(W)-g'_+(W) can be chosen in [0,1].
Consequently,

    |delta_w^2 f|
      <=|delta_w^2 W|
            +R_-(w)+R_-(-w)+R_+(w)+R_+(-w).             (NFI3)

The raw term is paid by CPB2 and the row upper bound. For each
convex g_±, the actual stopped Tanaka formula retains the true
overshooting W value. Its nonnegative jump remainder compensator
has expectation bounded by

    E g_±(W_(H wedge tau))
       +E TV(A^W;[0,H wedge tau]),

after dropping the nonnegative initial value and, if present,
any additional nonnegative continuous Tanaka term. The first
term is at most E O_j, the actual range overshoot; the second
is paid by CPB2. Both are O(alpha)+o_j(1).
Thus the sum of the two clipping remainder budgets is paid on
the SAME law. Integrate NFI3, use q(w)=q(-w), and freeze the
label after the actual stop. This proves NFI1.

This argument needs no pointwise uniform bound for the clipped
velocity Hessian and no removal of true large receivers.

## 3. A two-sided elementary inequality

Put Y=F for I=0 and Y=1-F for I=1. For every actual pre-jump
history and both candidate receivers, Y,Y'_w,Y'_-w are nonnegative.
For nonnegative a,b,c,

    |a-c|+|b-c| <= |a+b-2c|+2c.                         (NFI4)

If a-c and b-c have the same sign this is immediate. If their
signs differ, the excess over |a+b-2c| is twice the smaller
absolute deviation, which is at most 2c.

Since |D| is unchanged by replacing F with its own-error Y and
|D2| is unchanged as well, increment evenness implies, for every
nonnegative even mark weight g,

    int |D(w)| g(w)q(w)nu(dw)
       <=(1/2)int |D2(w)|g(w)q(w)nu(dw)
                              +Y int g(w)q(w)nu(dw).    (NFI5)

The role of the original bit is only to make the sender Y
nonnegative and to give its small expectation. No cancellation
of a record-selected first difference is asserted.

## 4. Interpolation for a bounded Lipschitz observable

Let kappa_t>0 be deterministic and let a bounded observed test
phi_t satisfy, for every actual sender and mark,

    |phi_t(Z+L_t w)-phi_t(Z)|
                          <=M min(1,kappa_t|w|).        (NFI6)

The Gaussian-smoothed color-gradient differences in LLS28 have
exactly this property. Put

    K=int_0^H kappa_t^sigma dt,       a=Delta K,

and assume 0<a<=1. Define the absolute full-mark cross current

    J=E int_0^H int |D_t(w)|
          |phi_t(Z_(t-)+L_t w)-phi_t(Z_(t-))|
                              q_t(w)nu(dw)dt.           (NFI7)

For 1<sigma<2,

    J <= C M [Delta+a^(1/sigma)].                       (NFI8)

For sigma=1,

    J <= C M [Delta+a log(e/a)].                        (NFI9)

For 0<sigma<1,

    J <= C M Delta(1+K).                               (NFI10)

Constants depend only on d,sigma,Lambda_0. These are actual
absolute cross-current estimates, hence also bound either sign
of the same-prior source.

### Proof for sigma>1

Choose r in (0,1] and split at the time-dependent physical radius
h_t=r/kappa_t. Below this radius, Cauchy--Schwarz and NFI2 give

    J_small/M
       <= sqrt(Delta)
          [C int kappa_t^2 h_t^(2-sigma)dt]^(1/2)
       <= C sqrt(a) r^(1-sigma/2).                     (NFI11)

This uses the native bracket and the genuine small-mark second
moment, not any bound on an individual derivative of W_j.

For the complementary marks apply NFI5 with

    g_t(w)=1_{|w|>h_t} min(1,kappa_t|w|).

The curvature contribution is at most C Delta because g<=1.
For sigma>1, radial integration gives

    int_{|w|>r/kappa} min(1,kappa|w|)nu(dw)
                          <=C kappa^sigma r^(1-sigma).

The sender expectation E Y_t is at most Delta. Consequently

    J_large/M <= C Delta+C a r^(1-sigma).              (NFI12)

Set r=a^(1/sigma). Both r-dependent terms in NFI11--12
are exactly of order a^(1/sigma), proving NFI8.

### The critical and finite-variation cases

For sigma=1 the same tail integral is at most
C kappa[1+log(1/r)], while NFI11 is C sqrt(a) r^(1/2).
Choose r=a. This proves NFI9.

For sigma<1 the full integral
int min(1,kappa|w|)nu(dw) is finite and at most C kappa^sigma.
Apply NFI5 without a lower cutoff; NFI2 then gives NFI10 directly.
The constants are allowed to depend on the fixed sigma, including
their expected deterioration as sigma tends to 1.

## 5. Sharper exact same-prior live-label source

For LLS28's Brier functional take phi_t=U_t, the Gaussian
back-projection of its SAME live-label posterior. Its drift source
has variation at most Delta, and its cross source is -2 times
the signed version of NFI7. Thus NFI8--10 improve LLS10 to

    source <= C[Delta+(Delta K)^(1/sigma)],       1<sigma<2,
    source <= C[Delta+Delta K log(e/(Delta K))], sigma=1,
    source <= C Delta(1+K),                     0<sigma<1, (NFI13)

when Delta K<=1.

The same statement holds with a factor M for any bounded
color-gradient difference covered by LLS14. In particular,
for R_p=int[P^p-P_0^p-P_1^p], M can be taken as
C p sup_t||P_t||_infinity^(p-1). The density inflation must
remain explicit.

For the backward kinetic Gaussian, LLS12 gives K<=C(1+z)
at fine floor r_f=exp(-sigma z), uniformly over a fixed terminal
strip and fixed structural copy amplitude. Since the original
native Delta is O(alpha) after its fixed-alpha classical limit,
the source cost is

    C[alpha+(alpha(1+z))^(1/sigma)]         if sigma>1,
    C[alpha+alpha(1+z)log(e/(alpha(1+z)))]  if sigma=1,
    C alpha(2+z)                           if sigma<1. (NFI14)

This is sharper than the square-root estimate whenever the
product alpha(1+z) tends to zero and sigma<2.

## 6. Larger compatible SFF width windows

Keep SFF's same-prior logarithmic width selection and set

    Z_min=log(1/alpha)^2,    Z_max=alpha^(-b),
    ell=log(Z_max/Z_min),   eta=ell^(-1/2),
    epsilon_z=p_z-1=eta/z.

The normalized scalar live-label source tends uniformly to zero
over this declared family provided

    b<1/(1+sigma)       for 1<sigma<2,
    b<1/2               for 0<sigma<=1.                (NFI15)

For sigma>1, the leading bound after division by epsilon_z is

    C eta^(-1) alpha^(1/sigma) Z_max^(1+1/sigma),

whose alpha exponent is [1-b(1+sigma)]/sigma>0.
For sigma<1 it is C eta^(-1) alpha Z_max^2. At sigma=1
the additional log(e/[alpha(1+z)]) is at most C log(1/alpha)
on this range and is harmless for b<1/2. All native j errors
are removed at fixed alpha over the whole declared finite
positive-floor family before alpha is reduced.

No endpoint theorem changes: SFF's normalized selected fine
faces remain those of its own theorem, and the physical law
is unchanged. NFI15 improves the admissible upper-width
parameter range for the scalar source payment; it does not
supply a covariance boundary sign or remove a kinetic clock.

## 7. What remains unresolved

The refined source payment is useful even without hard gray
killing, and it retains the full actual row. Nevertheless:

- The ordinary polynomial-log Brier fine-face difficulty remains.
- SGC's integrating factor at an exponential floor remains
  exponentially large in z; NFI14 alone does not overcome it.
- A density-power or matrix scheme still needs a complete
  signed interior current and all covariance/source faces.
- NFI5 applies to the FULL even row with an even radial weight.
  A record-selected gray-exit restriction need not be even;
  this lemma does not pay that restriction by assertion.

The next executable action is to use NFI13 in a fully specified
same-prior scalar or matrix-current identity and see whether
its remaining coefficient term has a sign when the colors are
the live field. Any new matrix-label cross terms must be retained.

## Sources and exact scope

- LLS28 v2:
  notes/receiving_live_label_gaussian_source_payment.md,
  blob 12f94bb7bb1c9c144cc4ff0fc75151c92c8faba0.
- CPB v2:
  research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md,
  blob 9c264371414cff9e6206dfe9c9abb6c36147c00d; its raw curvature,
  true range overshoot, drift and clipping arguments are used.
- SFF27 v1:
  research/2026-11-17-morning-continuation/notes/alternative_unkilled_selected_gaussian_power_fine_face.md,
  blob 320742338a112dfbad318460c9729acc6d46aacc.

NFI1 and NFI8--15 are auxiliary written results pending
independent review, not a proof of the original target.
