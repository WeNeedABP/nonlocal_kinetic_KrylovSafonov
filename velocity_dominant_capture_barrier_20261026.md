# A strictly decreasing original-coupling barrier in the velocity-dominant cone

Date: 2026-10-26. Proposal: `/root`. Independent reconstruction and proof:
`/root/quantitative_coupling`. Status: complete auxiliary candidate,
self-checked; separate audit pending.

This is a scalar local coupling barrier for the full increment-even
stable class. It does not address the position-dominant region and does
not prove successful global coupling or the target Holder estimate.

## VCB1. Actual marginal class and the test

Put sigma in (0,2), m=1+sigma. Consider two original backward kinetic
coordinates with Y=X0-X1, W=V0-V1 and Y'=-W. At each admitted source
state their FULL marginal velocity increment kernels satisfy

    lambda |w|^(-1-sigma)<=K_i(w)<=Lambda |w|^(-1-sigma),
    K_i(w)=K_i(-w),  i=0,1.

The kernels may depend measurably on all their original source variables.
The statement applies to the explicit SCI approximants, retaining exits;
it does not assert existence for the raw measurable full-kernel problem.

For alpha>0 set beta=m alpha and

    F(Y,W)=(|W|^(2m)+Y^2)^(alpha/2).

There are structural epsilon_*>0, alpha_*>0 and c_*>0 such that for
every 0<alpha<=alpha_*, an explicit original-marginal coupling below
has, whenever W!=0 and |Y|<=epsilon_* |W|^m,

    A_c F(Y,W)<=-c_* alpha |W|^(beta-sigma).             (VCB1.1)

Here A_c includes backward spatial transport and all original marginal
jumps. The constants are independent of the source kernel's measurable
variation. Uniformity is asserted only in this displayed cone.

## VCB2. Uniform positive-part bound for independent original jumps

Fix rho=|W| and z=Y/rho^m. By evenness, the independent relative-velocity
generator has the symmetric increment kernel K_0(w)+K_1(-w), bounded
above by 2Lambda |w|^(-1-sigma). After scaling w=rho t and reflecting
if W<0, its test is

    rho^beta h_z(r),   h_z(r)=(|r|^(2m)+z^2)^(alpha/2),

at r=1. Choose once and for all

    beta_0=min(1,sigma)/2,   0<alpha<=beta_0/m,

so beta<=beta_0<sigma. All constants below are uniform for |z|<=1.
On 1/2<=r<=3/2, direct twice differentiation gives

    |h_z''(r)|<=C_sigma alpha.

Consequently the absolute symmetric second difference for |t|<=1/2
is at most C alpha t^2, integrable against |t|^(-1-sigma).

For larger t, only the POSITIVE part is needed. If |r|<=1 then
h_z(r)<=h_z(1). If |r|>1, then

    (|r|^(2m)+z^2)/(1+z^2)<=|r|^(2m),
    [h_z(r)-h_z(1)]_+
       <=C(|r|^beta-1)<=C beta log|r| |r|^beta.

Use this separately with r=1+t and r=1-t. Since |r|<=1+|t|,

    [h_z(1+t)+h_z(1-t)-2h_z(1)]_+
       <=C alpha log(1+|t|)(1+|t|)^beta,  |t|>1/2.

Its stable integral is bounded uniformly in beta<=beta_0<sigma. It
follows that the complete independent original jump generator obeys

    L_ind F(Y,W)<=C_ind alpha rho^(beta-sigma),          (VCB2.1)

where C_ind depends only on sigma and Lambda. Near a jump landing at
W=0 one must NOT estimate the absolute difference by O(alpha); it can
have size one after scaling. Its negative part is harmless here. This
is why the outer estimate was stated for the positive part only.

## VCB3. An original finite common channel that captures W

For W!=0 define a joint common channel indexed by its first increment w:

    q_W(w)=(lambda/8)(4rho)^(-1-sigma) 1_(2<=w/W<=3).

At this event use increments (w,w+W). Both post-jump velocities equal
V0+w, so the new relative velocity is zero. Its total rate is

    q_* rho^(-sigma),   q_*=(lambda/8)4^(-1-sigma)>0.

On its support, |w| is between 2rho and 3rho, and |w+W| is between
3rho and 4rho. Thus q_W(w)<=K_0(w)/8 and
q_W(w)<=K_1(w+W)/8. Remove these two marginal densities from the
independent single-coordinate channels and add the common channel.
Each complete original marginal kernel remains EXACTLY unchanged.

With the usual coordinate truncations w_i 1_(|w_i|<=1), the linear
compensation terms in this replacement cancel algebraically. The exact
change to the generator is therefore

    integral q_W(w)[F(Y,0)+F(Y,W)
                         -F(Y,W+w)-F(Y,-w)]dw.          (VCB3.1)

No joint increment symmetry or zero drift for a removed channel is
assumed. Zero marginal truncation drifts belong to the full original
even kernels and are preserved by this exact replacement.

For t=w/W in [2,3] and |z|<=epsilon<=1, the bracket divided by rho^beta
is at most

    |z|^alpha+(1+z^2)^(alpha/2)-3^beta-2^beta
       <=epsilon^alpha-1-beta log6+(alpha/2)epsilon^2.   (VCB3.2)

Here alpha<=1, concavity gives (1+z^2)^(alpha/2)<=1+(alpha/2)z^2,
and a^beta>=1+beta log a. Crucially, the coefficient of epsilon^alpha
is exactly ONE. Replacing it by an unspecified C>1 would destroy the
small-alpha conclusion below.

## VCB4. Choice of the fixed cone and absorption of transport

Set epsilon_*=exp(-L), with L>=1 chosen structurally below. Restrict
also alpha L<=1. Then

    1-epsilon_*^alpha=1-exp(-alpha L)>=alpha L/2.

Moreover -beta log6+(alpha/2)epsilon_*^2<=0, since m log6>1/2.
VCB3.1--2 therefore bound the common-channel correction by

    -(q_* L/2) alpha rho^(beta-sigma).                 (VCB4.1)

The transport term has absolute value

    |W F_Y|
      =alpha |z| rho^(beta-sigma)(1+z^2)^(alpha/2-1)
      <=alpha epsilon_* rho^(beta-sigma).              (VCB4.2)

Choose L so large that q_* L/2>=C_ind+2, and put

    alpha_*=min(beta_0/m,1/L).

Combining VCB2.1, VCB4.1 and VCB4.2 proves VCB1.1, for example with
c_*=1 after these choices. A fixed positive alpha<=alpha_* may be used.
The cone can be very narrow when the ellipticity ratio is unfavorable,
but its opening and exponent are fixed structural constants.

## VCB5. Finite-annulus implementation and the stopped inequality

On any stopped annulus 0<r<|W|<R<infinity, the common channel rate is
bounded. It can be implemented by finite interlacing in the same actual
SCI framework as the previous common-original-channel constructions.
In detail, its two removed marginal increment densities lie in a fixed
compact increment annulus bounded away from zero and are bounded above
by one eighth of the stable baseline. Reserve a fixed finite density
dominating them from each additive baseline; the leftover baseline is
nonnegative, the difference between that reserve and the state-dependent
removed density is a nonnegative finite single-coordinate proposal,
and a finite common proposal implements q_W. Adding the original finite
SCI residual proposals restores the exact original marginal approximants.
No limit through W=0 or infinite-rate common-clock construction is used.

The test F is C2 in velocities locally at W!=0, but may be nonsmooth
at the origin. One can apply the actual classical interface first to

    F_a(Y,W)=(|W|^(2m)+Y^2+a^(2m))^(alpha/2),  a>0,

and then let a decrease to zero while the pre-jump state remains in the
annulus. Since 2m>2 this regularization is C2 in W and C1 in Y. Its
local second derivatives converge uniformly away from W=0; the tail
values are dominated by a fixed C(1+|W|^beta+|Y|^alpha). The stable tail
is integrable because beta<sigma. This also justifies retained common
jumps landing at W=0, without deleting their test value.

For a bounded horizon and a stop before leaving the admitted physical
domain, cone and annulus, the regularized Ito formula and this limit
give the optional consequence

    E F(Y_tau,W_tau)
      +c_* alpha E integral_0^tau |W_r|^(beta-sigma)dr
           <=F(Y_0,W_0).                             (VCB5.1)

Exit-triggering jumps are retained. The needed beta moment of their
overshoot follows from the original stable upper bound and beta<sigma;
equivalently one may first localize the source velocities and then use
the standard large-jump/small-martingale maximal tail estimate. Positions
are bounded until the admitted stop and remain continuous at its jump.

This strict local decrease does not establish entrance into or continued
residence in the cone, control an exit into the position-dominant region,
or prove a global Lyapunov inequality. Those are additional mathematical
obligations; no global coupling or target regularity is concluded here.
