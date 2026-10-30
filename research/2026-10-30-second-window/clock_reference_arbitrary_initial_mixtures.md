# Reference rectangles survive arbitrary initial mixtures

Date: 2026-10-30. Author: `/root/operational_clock_rectangle`.
Status: complete auxiliary extension, subject to independent audit.
Inputs: the audited GPR quadratic frame and FPR full-power calculation.
The law after the initial time is still the constant-row kinetic stable
reference process. No Gaussian-mixture representation of an unrestricted
nonlinear law is asserted.

## FPM1. The extension

FPR1 remains valid when the reference process starts from ANY probability
law on phase space, with no density or moment assumption. The label B may
depend on that initial point and the full current own history, subject to
FPR's boundedness and terminal-parameter independence conditions.

It is not sufficient merely to apply Jensen to each endpoint potential:
a bound on a difference of convex potentials does not follow from separate
upper bounds on those potentials. The derivative argument below supplies
the missing comparison.

## FPM2. A mixture-gradient bound with one common Gaussian covariance

At fixed past/future clocks, current parameters and terminal lag, condition
on the initial phase point l. The projected observation has density

    m_l(y)=g_(T_theta I)(y-a_l(h)),

where the mean a_l(h) depends on the initial point and h but T_theta is
COMMON to all components. Let `b_l(y)=E[B|l,observation=y]`, so |b_l|<=1.
Write

    m=integral m_l dpi(l),
    b=(integral m_l b_l dpi(l))/m,
    s_l=grad log m_l.

Differentiating the posterior mixture gives

    grad b=E[grad b_l+(b_l-b)s_l | observation].            (FPM1)

This can first be proved for finite mixtures and smooth labels; the
Gaussian derivative bounds and the following finite energies justify
its general version. Conditional Jensen and |b_l-b|<=2 give

    integral m |grad b|^2
       <=2 integral dpi(l) integral m_l |grad b_l|^2
                         +8d/T_theta.                    (FPM2)

The component score integral is exactly d/T_theta, independently of its
mean. Thus no initial moment enters this estimate. Also

    sup m <=(2pi T_theta)^(-d/2),
    integral m |grad log m|^2<=d/T_theta.                  (FPM3)

The second inequality is Fisher convexity, obtained by applying Jensen
to `grad log m=E[s_l|observation]`.

## FPM3. The complete power loss

Use the exact heat derivative FPR2 for this mixture, and bound its bracket
above by `C|grad b|^2+C delta|grad log m|^2`. Equations FPM2--3 then yield

    -partial_theta V_p
       <=C T_theta^(-z)
            [integral dpi(l)(-partial_theta V_(1,l))
                                      +C_h/T_theta].     (FPM4)

Here `V_(1,l)=integral m_l b_l^2` and `z=d(p-1)/2` as before. Integrating
amplitude gives the valid DIFFERENCE comparison

    V_p(theta_0)-V_p(theta_1)
      <=C P^(-z) integral dpi(l)
                    [V_(1,l)(theta_0)-V_(1,l)(theta_1)]
                +C C_h T_theta0^(-1-z).                  (FPM5)

The last term no longer has FPR3's factor delta: it also pays the loss of
information about the latent initial point. This term is still integrable.
The initial-point mean varies with h, but each conditional GPR calculation
is translation invariant and its label remains independent of h. Thus
FPR3's weighted frame bound applies to the first term of FPM5, uniformly
in l, and then may be averaged.

For the second term, FPR4's exact q,a integration is unchanged:

    C h^(2alpha)[W_h^past+c_0 h^2 R_h^+]^(-alpha-z).

Its integral over h<=s is at most C s^(-gamma). For h>=s it is at most
C h^(-1-gamma), whose integral is bounded by

    C s^(-gamma) log_+(T/s).

This last bound avoids an unnecessary 1/gamma singularity at p=1.
The integral in s is finite for `gamma=d(p-1)(1+1/sigma)<1`. Combining
both terms proves FPM1 with

    C_(p,structure) T^(1-gamma).

It also gives the quadratic p=1 extension, with bound C T. Common
Gaussian smoothing, nonnegative dissipation, and truncation first away
from s=0 and zero covariance justify all approximations; the displayed
integrable bounds then remove the truncations.

## FPM4. Scope of the new comparison

The initial law can be singular and can have infinite moments. The
reference noise after the restart supplies the common Gaussian component
covariance conditional on the clock; that is what pays FPM2. Mixture
convexity by itself would not suffice.

This does not apply to arbitrary actual pre-jump laws merely because they
have a Frostman bound or a fixed-coarse velocity observation. For those
laws the same positive full-phase Gaussian component covariance has not
been established and can fail. The unrestricted actual-current and
ordered spatial-trace obligations remain unchanged.
