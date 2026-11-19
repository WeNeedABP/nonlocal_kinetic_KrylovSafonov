# A transverse Maxwell cofactor is paid in mass by actual center local time

Date: 2026-11-18 UTC. Author: `/root/alternative`.
Identifier: **TML31**, version 2.
Status: complete proposed local actual-law identity; independent audit
requested. It does not pay a noncontact receiving height, an arbitrary
response weight, or a center-degenerate Maxwell interface.

This adds a precise positive interface ledger to JMA31. A two-branch
Maxwell kink has a negative height local-time term on the actual
Brownian-center law. On a piece transverse to that center noise, its
singular spatial cofactor is exactly a ratio-weighted version of the
same local-time measure. The identity pays mass, and retains the
specific weight and transversality costs that a native passage needs.

## 1. Exact local setting and existing actual law

Use the full spatial/velocity Moreau problem in SMF31 v2, blob
`9a9f6cdb777bab068a06433387de8bbd9e3ad9cb`, and the two smooth
competing branches of JMA31 v1,
`communication_joint_prox_maxwell_source_alignment.md`, blob
`c498c6c2fa2d7911d3fba414973ed4e188447731`.
The latter source's local branch identities were read completely.
GPU31 v2, blob `080c1f0d5ec3fffe1b4c71dc7f9476ac6eaed0ac`, records
the distinct noncontact receiving defect which is NOT paid below.

On a fixed compact spacetime-center neighborhood suppose the true
envelope is exactly `U=min(U_a,U_b)`, with smooth competing branch
values. Write

    phi=U_a-U_b,
    q_l=partial_x U_l=(x-Y_l)/delta,
    p_l=partial_c U_l=2b(c-V_l),
    H_l=Th(t,Y_l,V_l),       l=a,b.                      (TML1)

Whenever branch l is selected, (Y_l,V_l) is a TRUE global minimizer
of the original h, so its source and receiving comparison apply.
Only the selected branch is used in the source bound. Assume an
existing continuous adapted comparison law satisfies

    dC_t=sqrt(2)a dB_t,       X'_t=V_(selected)(t,X_t,C_t),
    a>0,                                                   (TML2)

up to its honest first exit tau from the local neighborhood and a
bounded deterministic horizon. Branch a is selected when phi<0,
and branch b when phi>0. Any adapted tie convention is allowed.
This note proves no new existence or uniqueness theorem for the
discontinuous selector and changes no law after observing a crossing.

Suppose `|phi_c|=|p_a-p_b|` is bounded below positively on a fixed
neighborhood of the Maxwell interface phi=0. Then its time set has
Lebesgue measure zero on this law, by the occupation formula and

    d[phi(t,X_t,C_t)]_t=2a^2 phi_c(t,X_t,C_t)^2 dt.       (TML3)

Thus tie values do not change any displayed dt or stochastic
integral. All identities are first localized inside this true
two-branch region and retain the literal exit value.

## 2. The favorable native height local time

Let L_t^0(phi) denote the symmetric semimartingale local time of
the scalar process phi(t,X_t,C_t), with Tanaka normalization
`d|phi|=sign(phi)dphi+dL^0(phi)`. The identity
`min(U_a,U_b)=(U_a+U_b-|phi|)/2` gives exactly

    dU=[H_(selected)+a^2 (U_cc)_(selected)]dt
            +sqrt(2)a p_(selected)dB_t-(1/2)dL_t^0(phi).
                                                               (TML4)

Here `(U_cc)_(selected)` is the ordinary branch Hessian. The last
term retains the singular Hessian contribution; it is not included
a second time in that regular branch derivative.

At every selected true minimizer, the original full source gives

    H_(selected)<=A+C_b U^(1-sigma/2)-(lambda/2)P_R,
    (U_cc)_(selected)<=2b,
    p_(selected)^2<=4bU,       U>=0.                     (TML5)

P_R is the prescribed genuine positive receiving integral at the
true selected (Y,V). Thus, with time measured from the live base,

    E U_(T wedge tau)+(lambda/2)E integral_0^(T wedge tau)P_R dt
           +(1/2)E L_(T wedge tau)^0(phi)
       <=E U_0+(A+2ba^2)T+C_b E integral_0^(T wedge tau)
                                               U^(1-sigma/2)dt.
                                                               (TML6)

The usual nonnegative height moment proof uses TML4, the sublinear
upper drift, and the square bound on p. The negative local-time
term is favorable in every increasing power Lyapunov function.
Consequently the right side is bounded by the ordinary source and
entrance moments, with no derivative of the competing branches and
no dependence on an unweighted gap-height maximum. The literal
nonnegative exit height has the sign shown and may be discarded
only in an upper estimate for the two positive works.

This pays actual local time at the interface. It is not a statement
that its distribution in physical time has a Lebesgue density.

## 3. Exact singular-cofactor/local-time conversion

In center distributions, the spatial Hessian of the true minimum is

    U_xx=(U_xx)_(selected)-delta_0(phi) phi_x^2.         (TML7)

The positive singular part of the spatial contact cofactor
`Y_x=1-delta U_xx` is therefore
`delta delta_0(phi) phi_x^2`. This is a distributional interface
measure, not the value of an ordinary branch derivative at the kink.

Let chi be a bounded nonnegative continuous adapted weight. Define
its actual-path singular-cofactor mass by the positive occupation
regularization, with `delta_epsilon(r)=1_(|r|<epsilon)/(2epsilon)`:

    C_gap^chi
      =lim_(epsilon down to0) delta E integral_0^(T wedge tau)
              chi_t phi_x(t,X_t,C_t)^2
                                  delta_epsilon(phi_t)dt.

Then the exact weighted occupation identity is

    C_gap^chi=(delta/(2a^2)) E integral_0^(T wedge tau)
                  chi_t [phi_x/phi_c]^2 dL_t^0(phi).     (TML8)

Indeed substitute TML3 in the regularized integral. The ratio is
continuous and bounded near the interface by transversality and
localization. The weighted local-time occupation limit then gives
TML8. One may prove the passage by continuous time-step approximation
of the weight: on the stopped compact, Tanaka's formula gives
uniform second moments of local times at levels near zero, while
the nondegenerate bracket and bounded drift give their L1 continuity
in level. The positive regularizations are consequently uniformly
integrable. The resulting Stieltjes measure identity extends to
bounded measurable weights once that actual local-time measure has
been defined; no conditioning on the zero set is assigned a generator.

If `|phi_x/phi_c|<=K` on the interface and `0<=chi<=L`, then

    C_gap^chi<=delta K^2 L/(2a^2) E L_(T wedge tau)^0(phi).
                                                               (TML9)

For chi=1, TML6 pays this entire transverse cofactor MASS. In the
branch notation,

    phi_x=-Delta Y/delta,
    phi_c=-2b Delta V.

Thus the cost retains exactly the squared ratio of spatial and
velocity contact separation. It does not remove a small Delta V.

## 4. What an extra response weight would cost

For a nonnegative bounded continuous adapted finite-variation chi,
the same actual product formula retains an explicit weight cost:

    E[chi_(T wedge tau) U_(T wedge tau)]
       +(lambda/2)E integral chi P_R dt
       +(1/2)E integral chi dL^0(phi)
     <=E[chi_0 U_0]
       +E integral chi[A+2ba^2+C_b U^(1-sigma/2)]dt
       +E integral U dchi.                              (TML10)

The integrals stop at the same actual tau. The final Stieltjes term
is signed; bounding it requires its actual positive variation or
another exact identity. A non-FV weight requires its additional
martingale covariation as well. No derivative of an endpoint map
with a parameter-dependent stopping time is used here.

In particular an unbounded fan response W cannot be inserted in
TML9 with L=1. Its weighted local-time work needs its own paid
ledger or a valid response truncation with the true remaining tail.
FRC31 v2 already shows that generic one-field moment and material
work estimates do not supply response-weight uniform integrability.
The present identity does not reverse that conclusion.

## 5. Proper-class example and the exact remaining interface

For JMA's special transported field `h(t,y,v)=h_0(y-tv)` with h_0
independent of velocity, competing branches satisfy
`Delta V=-t Delta Y/(2b delta)`. On a warm transverse piece this
gives `|phi_x/phi_c|=1/t`. Hence the UNWEIGHTED singular-cofactor
mass costs at most

    delta/(2a^2 t_*^2) E L^0(phi),       t>=t_*>0.       (TML11)

For general transported fields, JMA's initial velocity-derivative
remainder prevents that ratio identity. Its focal model also has
Delta V=0 at a warm instant; such center-degenerate pieces are not
covered by TML8.

Even on a uniformly transverse piece, TML8 pays only the measure of
the filled cofactor image. It does NOT replace the true receiving
height at an intermediate noncontact point by the parabolic envelope
value. GPU31's explicit gap defect remains. A native extension of
SMF therefore still needs a controlled response weight and a way to
discard or pay noncontact image mass, including all center-degenerate
pieces, while preserving the common-current floor. This local
actual-source ledger identifies a paid part of that task; it does
not prove the unrestricted Hölder estimate.

Version record: v1, blob `889fbf3c14eae758de7e1bac0e8015cf7807983a`,
is preserved in `../versions/alternative_transverse_maxwell_local_time_current_v1.md`.
Version 2 only adds the exact frozen JMA31 source hash; no mathematical
statement or proof changed.
