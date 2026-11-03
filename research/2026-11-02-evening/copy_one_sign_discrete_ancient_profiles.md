# One-sign discrete ancient profiles vanish in every active dimension

Date: 2026-11-03. Author: /root/copy_current.
Status: auxiliary classical theorem; independent audit requested.
This extends AHO7's one-sign argument to a periodic logarithmic-time
variable and to all active position dimensions. It does NOT prove a
degree floor for sign-changing discrete profiles or the unrestricted
ancient viscosity Liouville premise in GPO.

## SDP1. The periodic OU supersolution theorem

Fix d>=1, 0<sigma<2, k=1+sigma and 0<lambda<=Lambda. Both y and z
belong to R^d. Let M^-,M^+ be the usual increment-even velocity
extremals in z, and set

    B=((k/sigma)y+z) dot grad_y+(1/sigma)z dot grad_z.

Let P>0 and c>0 be arbitrary. Suppose F(r,y,z)>=0 is P-periodic in r,
globally classical C1 in (r,y), C2 in z, with continuous displayed
derivatives, and satisfies

    partial_r F+M^-F-BF+cF<=0.                       (SDP1)

Assume uniform sub-stable receiving tails: on every compact y,z base
set, uniformly over one time period, the original nonlocal receiving
integrals exist and their far tails tend to zero. It suffices, for
example, that for some beta_0<sigma

    |F(r,y,z)|<=C max(1,|y|^(1/k),|z|)^beta_0        (SDP2)

uniformly in r. Then F is identically zero.

The theorem concerns a one-sided NONNEGATIVE supersolution. It does
not require a uniform time period or a small c, and its conclusion
has no quantitative sign-changing oscillation estimate hidden in it.
Classical inequalities holding almost everywhere give the same result
when the displayed derivatives and receiving-tail continuity promote
them to pointwise inequalities; that interface must be retained.

## SDP2. A spatial Lyapunov function makes the periodic minimum compact

The AHO Lyapunov calculation extends componentwise to vector position.
Put q=y+z, and let rho>=1 solve

    rho^2=1+|z|^2+|q|^2 rho^(-2sigma).

It is smooth and comparable to max(1,|y|^(1/k),|z|). The drift satisfies
Bq=(k/sigma)q and Bz=z/sigma. With

    A=|q|^2 rho^(-2sigma),       D=rho^2+sigma A,

implicit differentiation gives

    B rho^p=(p/sigma)rho^p(1-1/D).                    (SDP3)

A physical velocity mark changes (q,z) to (q+w,z+w). Along this
direction the same implicit rescaling proof as AHO2 gives

    |D_w rho|<=2|w|,
    |D_w^2 rho|<=C|w|^2/rho.

Indeed rescale q=rho_0^k Q and z=rho_0 Z at rho=rho_0. The implicit
denominator at the rescaled point is at least two, and (Q,Z) belongs
to a fixed compact set in R^(2d). This proves the same uniform first
and second derivative bounds in every d, not only for scalar q.

Choose 0<beta<min(1,sigma). The small/large mark split in AHO6 gives

    M^+rho^beta<=C beta rho^(beta-sigma).

Consequently, outside one fixed compact C_R={rho<=R},

    M^+rho^beta-B rho^beta<=-b rho^beta<0             (SDP4)

for some b>0. The period P, reaction c, and growth exponent beta_0
do not occur in this Lyapunov inequality.

For delta>0 minimize F+delta rho^beta over the time circle R/PZ
and the full phase space. This function is proper in phase because
F>=0, even if beta_0>beta. Hence it attains a minimum. At such a
point, its time derivative vanishes and its global receiving minimum
gives

    M^-F-BF >=-delta(M^+rho^beta-B rho^beta).

If its minimizer were outside C_R, SDP4 and cF>=0 would contradict
SDP1. Thus every such minimizer lies in the SAME compact time-phase
set (R/PZ) x C_R. Let delta decrease to zero. It follows that F
attains its GLOBAL minimum m>=0 in that compact set.

At a global minimum, partial_r F=0, BF=0 and M^-F>=0. If m>0,
SDP1 would give 0>=cm>0. Therefore F has an actual global zero

                       F(r_0,y_0,z_0)=0.             (SDP5)

Time periodicity is used precisely to attain a minimum in time.
This is not an assertion for a general ancient function whose
infimum might escape along its time axis.

## SDP3. The needed support statement concerns a fixed OPEN set

For a fixed duration t_*>0, any initial phase p_0 and any nonempty
open phase ball A, there is a bounded open box D and p_*>0 such that
every literal cutoff OU process with generator

    L_(k_zeta(r,phase,w))-B,

started at p_0, has probability at least p_* of staying in D through
t_* and ending in A. Here its row is lambda for |w|<=zeta and lies
between lambda and Lambda elsewhere; p_* is uniform for sufficiently
small zeta. It may depend on the fixed initial point, open ball and
duration. No moving-Borel-set hitting or transition-density estimate
is asserted.

For completeness, the deterministic drift is

    Y'=-(k/sigma)Y-Z,        Z'=-Z/sigma.

An impulse w at time u contributes at t_*

    Delta Z=e^(-(t_*-u)/sigma)w,
    Delta Y=-[e^(-(t_*-u)/sigma)-e^(-k(t_*-u)/sigma)]w.

For two distinct times u_1,u_2 in (0,t_*), the ratio of the Y and Z
coefficients is -[1-e^(-(t_*-u))], which takes distinct values.
The two-impulse linear map is therefore invertible componentwise
from (w_1,w_2) in R^(2d) to the full terminal phase. Choose impulses
landing strictly inside A. Any zero impulse can simply be omitted.
Small neighborhoods of the remaining nonzero marks and times preserve
the terminal margin and remain in some bounded D.

Require exactly those large driving proposals, each with acceptance
mark in the universal lower-floor interval, and no other proposals
above a fixed small threshold r. This event has positive probability.
Conditional on that large-proposal configuration, the independent
small driving measures still supply a martingale of bracket at most
C Lambda t_* r^(2-sigma). The linear drift propagates its maximum
by a fixed finite factor. Taking r sufficiently small makes the
probability of preserving all margins at least one half, uniformly
for zeta<r. This proves the assertion.

The literal cutoff process exists by interlacing the additive
lambda-stable noise with finitely many residual proposals above zeta,
with their actual predictable acceptance rule. This construction
works for arbitrary Borel time/phase feedback rows. Fixing the large
driving configuration for the support estimate does not replace its
actual compensator or condition on a selected future accepted path.

## SDP4. A nonnegative cutoff and the correct Dynkin orientation

Suppose F is positive at some point (r_1,p_1). By periodicity choose
an integer n so that

    t_*=r_1+nP-r_0>0.

At the fixed terminal phase-time, continuity gives a small closed
ball A and a_*>0 with F(r_0+t_*,p)>=a_* on A. Use SDP3's D, enlarged
if necessary, and a smooth compact phase cutoff chi between zero and
one, equal to one near D and A. Set G=chi F. It is nonnegative and
G(r_0,p_0)=0. At bases in D, all transport cutoff derivatives vanish
and every modified receiving value is at most the original value.
Thus the full receiving correction has the FAVORABLE sign:

    partial_r G+M^-G-BG+cG<=0  on D.                 (SDP6)

Choose the minimizing even row of G, and put its marks below zeta
equal to lambda. Uniform C2 regularity of this fixed G on the compact
time-phase strip yields an error e_zeta<=C zeta^(2-sigma) tending to
zero, so its actual literal generator obeys

    (partial_r+L_(k_zeta)-B+c)G<=e_zeta on D.         (SDP7)

Stop that actual process at theta=t_* wedge exit(D). The discounted
test has the positive integrating factor e^(ct), and Dynkin gives

    E[e^(c theta)G(r_0+theta,Y_theta,Z_theta)]
       <=G(r_0,p_0)+e_zeta int_0^(t_*)e^(ct)dt
       =e_zeta(e^(c t_*)-1)/c.                      (SDP8)

The TRUE post-exit value is nonnegative and is retained. On SDP3's
event there is no exit and the left side is at least
e^(c t_*) a_* p_*>0, independent of zeta. Let zeta decrease to zero
to contradict SDP8. This proves SDP1--2 imply F=0.

Only fixed open-set support was used after the zero minimum was
attained. AHO4's quantitative fixed-set volume hitting estimate is
unnecessary here. In particular, adding the periodic time coordinate
does not require a moving measurable-set crossing lemma for this
ONE-SIGN result.

## SDP5. Ancient discrete homogeneity and its exact period

Let a>1 and 0<gamma<sigma. Suppose U is continuous on

    {t<=0, x,v in R^d} minus {(0,0,0)},

classical for t<0, of one sign, and satisfies the full extremal sandwich

    M^-_v U <= partial_t U+v dot grad_x U <= M^+_v U,
    U(a^sigma t,a^k x,a v)=a^gamma U(t,x,v).          (SDP9)

Define r=log(-t) and

    U(-e^r,x,v)=e^(gamma r/sigma)
           F(r,e^(-kr/sigma)x,e^(-r/sigma)v).

The EXACT period is P=sigma log a. Differentiation gives

    M^-F<=BF-partial_rF-(gamma/sigma)F<=M^+F.

For U>=0 this implies SDP1 with c=gamma/sigma. Continuity on a compact
parabolic annulus and discrete scaling give uniformly over one period

    |F(r,y,z)|<=C max(1,|y|^(1/k),|z|)^gamma.

Its receiving tails are integrable because gamma<sigma. SDP1--4
therefore gives U=0 for t<0, and continuity gives the zero terminal
trace at every nonzero phase point. For U<=0 apply the same argument
to -U using the other extremal inequality. No equation or smooth test
at the kinetic origin is imposed or used.

Thus EVERY nonzero classical ancient discretely homogeneous profile
of degree 0<gamma<sigma must change sign, in every active dimension.
This holds for every fixed scale factor a>1; no uniform lower bound
on log a is needed. Continuous homogeneity is a special case.

The case gamma=0 is deliberately excluded: positive constants solve
the zero-reaction equation. Profiles with nonintegrable receiving
growth are also outside the statement. No quantitative degree floor
for sign-changing discrete ancient profiles has been proved here.

## SDP6. Provenance and the remaining target obligation

AHO7, `copy_ancient_homogeneous_ornstein_uhlenbeck_gap.md`, frozen
deac493c48f58a4eedffa7ce84dcab077b2ead56, already proves the nonnegative
stationary OU supersolution exclusion in one active position coordinate.
SDP preserves its Lyapunov minimum and favorable cutoff argument.
The new scopes are the periodic logarithmic-time variable, vector
position, and the resulting discrete ancient one-sign theorem.

The following older sources were read completely for this comparison:

- FVO `fixed_order_viscosity_liouville_openness_20261027.md`,
  3d79af22f49d055ee66e6a83bee95404edfe07cb;
- GPO `good_parameter_openness_liouville_equivalence_20261027a.md`,
  71809348f85f612e0ac976abf217aff3200f60c5;
- HDE `../2026-10-30-window/cutoff_all_dimensional_homogeneous_adjoint_gap.md`,
  8457bfc28e351506ce26332735520b76936ec851.

FVO/GPO require a Liouville theorem for arbitrary continuous ancient
viscosity sandwiches with small growth, with no sign or homogeneity
restriction. HDE concerns jointly homogeneous positive ADJOINT
controlled measures, not the function supersolutions treated here.
None of these distinctions is bridged by SDP. The unrestricted target
and extraction of any discrete homogeneous tangent remain open.
