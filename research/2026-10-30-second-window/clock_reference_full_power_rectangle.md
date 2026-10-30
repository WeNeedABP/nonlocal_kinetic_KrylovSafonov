# The actual Gaussian reference rectangle at powers above one

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete auxiliary theorem, subject to independent audit. It extends
GPR from the quadratic posterior norm at p=1 to the complete absolute-power
coefficient potential at one fixed p>1. The underlying evolving law is the
constant-row kinetic stable reference law, not an arbitrary nonlinear law.

Use `alpha=sigma/2 in (0,1)` for the clock exponent. Gaussian covariances
are actual covariances. Keep fixed amplitudes `0<theta_0<theta_1` and a
bounded scalar current/history label `|B|<=1`, independent of terminal
physical lag h and the future clock. Labels may vary with current physical
time s, clock size q, and current bridge fraction. Matrix labels cost a
finite sum. The initial phase point is arbitrary deterministic, or a
conditionally fixed restart point of the same constant-row reference law.

## FPR1. Statement and notation

Use GPR's strict-past clock moments at s>0:

    P=sum_(r<s)q_r(s-r)^2,
    R=sum_(r<s)q_r(s-r),
    S=sum_(r<s)q_r.

At a current atom q let a in `(0,q)` be its remaining operational length.
The current projected variance and future projected clock are

    W_h=P+2Rh+(S+q-a)h^2,
    R_h^+=sum_(s<r<=s+h) q_r(1-(r-s)/h)^2.

(The superscript only distinguishes this future variable from the past
cross moment R.) Set

    C_h=h^2(a+R_h^+),
    T_theta=W_h+theta C_h.

Conditional on the complete past clock, the current phase is Gaussian,
and the extra terminal observation is a centered independent Gaussian
with variance theta C_h. Its density m_theta is exactly Gaussian with
covariance `T_theta I_d`, up to its irrelevant deterministic mean.
Let Q_theta be the same observed density weighted by B, and define

    V_p(theta)=integral Q_theta^2/m_theta^(2-p).

Choose `p=1+delta` with `0<delta<1`, and put

    z=d delta/2,
    gamma=(2+1/alpha)z=d delta(1+1/sigma).

If gamma<1, then

    integral_0^T ds integral nu(dq) integral_0^q da
      integral_0^(T-s) dh
        E[(V_p(theta_0)-V_p(theta_1))/(a+R_h^+)]
             <=C_(p,structure) T^(1-gamma).               (FPR1)

The constant is uniform in the allowed labels, the deterministic starting
point and the total horizon after the displayed scaling. On a compact
range `0<=gamma<=gamma_*<1`, the estimates below can be taken uniform in
p near one. At p=1 this reduces to GPR.

## FPR2. Reduce the power loss to the quadratic loss and one Gaussian term

Write `b_theta=Q_theta/m_theta`. It is bounded by one. Both numerator
and denominator solve the theta heat equation with covariance derivative
`C_h I_d`, so the exact formula is

    -partial_theta V_p
      =(C_h/2) integral m_theta^p [
          2|grad b_theta|^2
        +4delta b_theta grad b_theta.grad log m_theta
        +p delta b_theta^2|grad log m_theta|^2].            (FPR2)

The factor 1/2 corresponds to actual Gaussian covariance. Convexity of
`Q^2/m^(2-p)` makes the loss nonnegative. Young's inequality gives an
UPPER bound for its displayed bracket by

    C |grad b_theta|^2+C delta |grad log m_theta|^2.

Here delta^2<=delta and p stays below two. Since

    sup m_theta^delta <=C T_theta^(-z),
    integral m_theta |grad log m_theta|^2=d/T_theta,
    -partial_theta V_1=C_h integral m_theta|grad b_theta|^2,

integration in theta proves

    V_p(theta_0)-V_p(theta_1)
      <=C P^(-z)[V_1(theta_0)-V_1(theta_1)]
           +C delta C_h T_theta0^(-1-z).                  (FPR3)

This inequality uses the Gaussian marginal of the actual reference law;
it is not a comparison of arbitrary density powers. The first term keeps
an actual potential difference, rather than a pointwise bound for it.

The heat differentiation is valid first for bounded smooth labels and
then for bounded B by Gaussian regularization, conditional expectation
approximation and the integrated inequalities. At every positive current
s the strict-past phase covariance is positive definite almost surely.
All final bounds are nonnegative and allow monotone truncations in the
clock variables and physical time.

## FPR3. GPR's rotation bound tolerates the inverse spatial covariance factor

Let M be the minimum of the total clock masses in the past windows
`[0,s/4]` and `[3s/4,s]`, as in GPR4. Besides GPR's conditional velocity
variance bounds, one has

    P>=(9/16)s^2 M,
    E M^(-r)<=C_r s^(-r/alpha), r>0.                      (FPR4)

For a dyadic terminal-lag band `h in [H,2H]`, GPR3--5 bound the
quadratic loss after current-clock integration by

    C H E I_alpha(R_H^+, M/[C^2(1+H/s)^2]),

where

    I_alpha(R,D)=integral_0^infinity a^(-alpha)
          min((a+R)^(-1),D^(-1/2)(a+R)^(-1/2))da.

With the factor P^(-z) in FPR3, use FPR4 before expectation. The same
negative-moment calculation gives

    integral nu(dq) integral_0^q da integral_H^(2H) dh
       E[P^(-z)(V_1(theta_0)-V_1(theta_1))/(a+R_h^+)]
          <=C s^(-gamma) Phi_alpha(H/s),                 (FPR5)

where, for r<=1,

    Phi_alpha(r)=r                         if alpha<1/2,
    Phi_(1/2)(r)=r(1+log(1/r)),
    Phi_alpha(r)=r^(1/(2alpha))            if alpha>1/2,

and Phi is bounded by a constant for r>=1.

For completeness, when alpha>1/2 use
`I_alpha(R,D)<=C D^(-1/2)R^(1/2-alpha)`; the past expectation now
contains `M^(-z-1/2)`, whose scaling adds exactly `s^(-z/alpha)`.
When alpha<1/2 use `I_alpha(R,D)<=C D^(-alpha)` and the past moment
`M^(-z-alpha)`. At alpha=1/2 the logarithmic calculation is unchanged:
write `M=s^2 M_1`, `R_H^+=H^2 R_1`; the additional negative power of
M_1 has all needed moments, including its logarithmic factor. For H>=s
use the mass-only bound `I_alpha<=C R^(-alpha)` and independence of
past and future clocks. The factor `s^(-2z)` from FPR4 combines with
`s^(-z/alpha)` to produce exactly `s^(-gamma)` in every case.

Summing the dyadic bands gives

    C s^(-gamma)[1+log_+(T/s)].                           (FPR6)

This is integrable from zero to T precisely under gamma<1, with integral
bounded by a constant times `T^(1-gamma)`.

## FPR4. The extra Gaussian density term is explicitly integrable

Divide the second term of FPR3 by `a+R_h^+`. Its numerator C_h cancels
that denominator. Write

    W_h^past=P+2Rh+S h^2.

With `c_0=min(1,theta_0)>0`,

    T_theta0>=W_h^past+c_0 h^2(q+R_h^+).

Thus integration over a, then q, bounds this part by

    C delta h^2 integral_0^infinity
        q^(-alpha)[W_h^past+c_0h^2 R_h^++c_0h^2q]^(-1-z)dq
       =C delta h^(2alpha)
          [W_h^past+c_0h^2R_h^+]^(-alpha-z).              (FPR7)

The finite beta integral here is
`integral_0^infinity t^(-alpha)(1+t)^(-1-z)dt`; both of its endpoints
are integrable because `0<alpha<1` and `alpha+z>0`. All current clock
sizes and every current bridge fraction have been included.

For `0<h<=s`, use `W_h^past>=P` and the stable negative-moment scaling

    E P^(-alpha-z)<=C s^(-(2+1/alpha)(alpha+z)).

Since `(2+1/alpha)alpha=2alpha+1`, integration of FPR7 over h<=s gives
at most

    C delta s^(-gamma).                                  (FPR8)

For h>=s, retain the future clock instead. Its negative moments obey
`E (R_h^+)^(-r)=C_r h^(-r/alpha)`. Hence the expected integrand in
FPR7 is at most

    C delta h^(-1-gamma).

Integrating from s to T gives at most
`C(delta/gamma)s^(-gamma)`. The ratio delta/gamma is the fixed structural
number `1/[d(1+1/sigma)]`; this bound is also uniform as p decreases
to one. Integrating s now costs `T^(1-gamma)/(1-gamma)`. Together with
FPR6 this proves FPR1.

## FPR5. Exact scope

FPR1 is a full absolute-power reference estimate. It no longer requires
interpreting the potential solely as the quadratic term of a perturbation
expansion, and the label B may be any bounded history-dependent scalar
available at the current operational point. Both the small terminal lag
and the initial physical-time edge have been paid.

What remains Gaussian is the actual reference PRIOR law conditional on
the past clock. An unrestricted row changes that law; global endpoint
nonconcentration and a fixed-coarse observation do not restore the
Gaussian rotation frame. FPR does not justify replacing an unrestricted
law by this reference law, nor does it control the nonlinear change of
prior. The actual incoming-velocity current in UFS and the terminal-start
edge in WCE remain unresolved for that extension.
