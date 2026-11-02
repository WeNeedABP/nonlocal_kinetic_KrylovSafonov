# A high-contrast scalar row can hit the kinetic phase origin

Date: 2026-11-02. Author: `/root/carrier_packing`, with the actual
time-change existence construction supplied separately by `/root`.
Status: complete candidate; independent audits requested. This is a
calibration of the contrast restriction in the crossing barriers. It
is NOT a counterexample to the requested Holder estimate.

## HPH1. Statement and convention

Normalize L_sigma to have Fourier symbol -|xi|^sigma, so L_2 is the
ordinary second derivative. There exist a smooth function
a:R->[lambda,1], with lambda>0, equal to one outside a compact
negative interval, and 1<sigma_0<2 such that for every
sigma in (sigma_0,2), the state row

    K(D,Y,w)=a(u_sigma(D,Y)) j_sigma(w),
    u_sigma=sgn(D)Y/[(1+sigma)|D|]^(1/(1+sigma)),   D!=0, (HPH1)

with a=1 when D=0, admits an actual kinetic law D'=Y which reaches
(D,Y)=(0,0) from some nonzero phase point with positive probability
in finite time. The row is increment-even and globally stable
comparable, with finite contrast 1/lambda. Its amplitude is smooth
off the joint origin and Borel at that point.

The proof first builds a smooth angular logarithm for the local
operator, with strictly NEGATIVE angular source and equal constants
in its two logarithmic tails. A small positive power then transfers
to orders below two. Only existence of sufficiently large contrast
is claimed; no numerical threshold is used in the proof.

## HPH2. The zero-source local ODE has a negative tail mismatch

Consider

    a(u) h'(u)+u(1-u h(u))=0.                     (HPH2)

For the constant amplitude one, the solution selected by its positive
tail is

    h_1(u)=exp(u^3/3) integral_u^infinity t exp(-t^3/3)dt.

This integral is finite for every finite u. Integration by parts at
both tails gives

    h_1(u)=1/u-1/u^4+O(|u|^-7),   |u|->infinity,

and h_1(0)=c_0=3^(-1/3) Gamma(2/3)>0. In particular its symmetric
principal-value integral Delta_1 is finite.

Temporarily use a piecewise constant amplitude: one for u>0, a
small lambda in a negative interval (u_lambda,0), and one again for
u<u_lambda. On the middle interval put x=-u/lambda^(1/3). The
solution continuous from h_1(0) is

    h_lambda(u)=lambda^(-1/3) exp(-x^3/3)
       [c_0 lambda^(1/3)-integral_0^x t exp(t^3/3)dt]. (HPH3)

Choose the left endpoint by u_lambda h_lambda(u_lambda)=1. Equivalently
u_lambda=-lambda^(1/3)x_lambda, where

    F(x_lambda)=c_0 lambda^(1/3),
    F(x)=integral_0^x t exp(t^3/3)dt-exp(x^3/3)/x.

Direct differentiation gives F'(x)=exp(x^3/3)/x^2>0. Its limits at
zero and infinity are respectively minus and plus infinity; the
latter follows by one further integration by parts. Thus the root
is unique, and x_lambda tends as lambda decreases to zero to a
finite positive root x_0 of F(x_0)=0.

On u<u_lambda the amplitude-one continuation is

    h_lambda(u)=h_1(u)+A_lambda exp(u^3/3),
    A_lambda=exp(-u_lambda^3/3)[1/u_lambda-h_1(u_lambda)]. (HPH4)

Consequently A_lambda is asymptotic to
-lambda^(-1/3)/x_0. Its contribution to the integral over the negative
half-line tends to minus infinity, since
integral_(-infinity)^0 exp(u^3/3)du is finite and positive. The middle
integral is bounded uniformly in small lambda: after the displayed
x rescaling its integration range and integrand stay bounded.
The positive branch is unchanged. Therefore the logarithmic tail
mismatch satisfies

    Delta_lambda=PV integral_R h_lambda(u)du -> -infinity. (HPH5)

Fix a sufficiently small lambda with Delta_lambda<0. Smooth the two
amplitude transitions within sufficiently short neighborhoods, keeping
lambda<=a<=1 and a=1 outside a compact negative interval. The selected
solution and its mismatch depend continuously on this change. Indeed
the integrating factor uses the integral of u^2/a(u); for fixed
lambda, convergence of a and 1/a in L1 on the fixed compact interval
gives uniform convergence of that factor and the solution there.
Outside that interval the difference is an exponentially decaying
multiple on the negative side and zero on the positive side.
The mismatch therefore stays strictly negative. From now on a is
this fixed smooth amplitude, and h_0 denotes its selected zero-source
solution, with Delta_0<0.

## HPH3. Match the tails with a strictly negative source

Let A(u)=integral_0^u t^2/a(t)dt and define

    k(u)=-exp(A(u)) integral_u^infinity exp(-A(t))/a(t)dt.

Then k<0 and a k'-u^2 k=1. Because a=1 in both tails,
k(u)=-1/u^2+O(|u|^-5). Thus I=integral_R k(u)du is finite and
strictly negative. Set

    gamma=-Delta_0/I<0, h=h_0+gamma k,
    g(u)=integral_0^u h(t)dt.                       (HPH6)

The function g is smooth and

    a h'+u(1-u h)=gamma,
    h(u)=1/u-gamma/u^2-1/u^4+O(|u|^-5),
    g(u)=log|u|+C+gamma/u+O(|u|^-3)                (HPH7)

at both infinities, with THE SAME constant C. Equality of the two
constants follows exactly from integral(h_0+gamma k)=Delta_0+gamma I=0.
Higher derivative versions of the asymptotic expansion follow from
the amplitude-one ODE in the tails. In particular h is bounded.

Choose a sufficiently small e>0 that e sup_u a(u)h(u)^2<-gamma/2,
and put F_e=exp(e g). For the local angular operator,

    a F_e''+u(e F_e-u F_e')
       =e F_e[gamma+e a h^2]<=-(e|gamma|/2)F_e.    (HPH8)

Also F_e is comparable to (1+|u|)^e and has equal leading coefficients
in its two tails. Take e smaller if necessary so 2e<1.

## HPH4. Transfer the strict inequality to sigma below two

For sigma sufficiently close to two and greater than 2e,

    a(u)L_sigma F_e(u)+u(e F_e(u)-u F_e'(u))
                              <=-c(1+|u|)^e.       (HPH9)

On each compact u interval, L_sigma F_e converges uniformly to F_e''.
This follows directly by splitting the symmetric increment integral:
Taylor's formula pays the small marks, normalized stable kernels
converge to the second derivative, and e<sigma pays the large marks.
The compact derivatives are uniformly continuous.

For completeness the tails are uniform as well. Splitting marks at
|u|/2 and using F_e''=O(|u|^(e-2)) on the inner part, and scaling the
outer marks, gives

    integral |delta_w^2 F_e(u)|j_sigma(w)dw
                                  <=C(1+|u|)^(e-sigma)

uniformly for sigma in a fixed left neighborhood of two. The factor
c_sigma/(2-sigma) is bounded in the inner integral; the outer
integral is finite because e<sigma. In contrast, HPH7 gives

    u(e F_e-u F_e')=e gamma F_e+O(|u|^(e-2)),

which is strictly negative in both tails and dominates the decaying
fractional term. A fixed tail cutoff and then compact convergence
prove HPH9. This step uses the fixed smooth a; it does not assert a
universal all-row inequality.

## HPH5. The continuous physical Lyapunov function

Put k_sigma=1+sigma, r=(k_sigma|D|)^(1/k_sigma),
u=sgn(D)Y/r, and

    U(D,Y)=r^e F_e(u), D!=0;
    U(0,Y)=exp(e C)|Y|^e.                          (HPH10)

The equal tail constants make U continuous across D=0. It is positive
off the origin, vanishes at the origin, and is comparable to
S^e, where S=|Y|+r. The kinetic scaling and reflection give

    (Y partial_D+a(u)L_sigma)U
       <=-c r^(-sigma)(r+|Y|)^e
       <=-c S^(e-sigma),       D!=0.              (HPH11)

There is NO delta source at D=0, because its two traces agree.
Near D=0 with Y bounded away from zero, HPH7 shows
U=exp(e C)|Y|^e[1+e gamma sgn(D)r/Y+O(r^2)].
Thus its transport derivative has at worst the locally integrable
spatial singularity |D|^(-sigma/(1+sigma)). Its first two velocity
derivatives extend continuously across D=0 away from Y=0. The
absolute jump generator stays bounded on phase annuli: the tail
curvature estimate in HPH4, after scaling, bounds it by
C S^(e-sigma).

## HPH6. Actual existence and the non-smooth Ito passage

Actual existence is supplied by
`root_scalar_kinetic_timechange_existence.md`. Its construction applies
here because Y/a(u_sigma(D,Y)) is jointly continuous after assigning
value zero at Y=0: near the joint origin its absolute value is at
most |Y|/lambda, and near D=0,Y!=0 the amplitude is identically one.
The causal scalar ODE and bounded time change give a full actual
predictable row HPH1, not a frozen or anticipative law.

Here is the additional justification needed for U. The set of times
with D=0 has zero Lebesgue measure. For an AC function D, its
derivative vanishes almost everywhere on a level set; D'=Y then
implies Y=0 almost everywhere on that set. In operational time the
velocity is a nondegenerate stable Levy path, whose zero set has
zero Lebesgue measure by its fixed-time densities. The bounded time
change preserves this property. Ordinary annular compensation
therefore excludes every nonzero velocity jump at D=0.

Stop on a phase annulus delta<=S<=R and a finite time horizon. A zero
of D there has equal nonzero left/right velocity. It is transverse,
and only finitely many such zeros occur on each stopped compact
path interval: an accumulation would give a zero with left or right
velocity zero, or a nonzero jump at D=0, both excluded. Near each
zero, D is locally bi-Lipschitz in time. The transport singularity
in HPH5 is therefore pathwise time-integrable.

For a nonanticipative Ito justification, mollify U in D and apply
ordinary stopped Ito to that smooth test with the ACTUAL current
coefficient unchanged. We have chosen sigma_0>1; consequently
(e-2)/(1+sigma)>-1. The bound |partial_YY U|<=C r^(e-2)
is locally integrable in D, so this whole D convolution is C2 in Y
even at the joint origin. On each compact phase annulus the mollified
function and its first two Y derivatives converge uniformly. The
full jump generators converge by those local derivative bounds and
the e-moment tail domination. Their martingales converge in L2,
using 2e<sigma for large marks. The transport derivatives converge
pathwise in time L1: away from the finitely many zeros this is ordinary
uniform convergence; near each zero the bi-Lipschitz D parametrization
and the integrable |D|^(-sigma/(1+sigma)) bound give uniform
integrability of all spatial translates. This argument uses the
zero neighborhoods only to prove convergence, never as anticipative
Ito stopping intervals. Localize the time integral of the absolute
transport derivative if needed, and then remove that localization.
The limit is the full stopped identity with HPH11. No inequality
for the mollified current row is asserted, no coefficient is
translated, and HPH9 is not treated as a universal all-row statement.

## HPH7. Positive-probability finite-time origin hitting

Let tau_(delta,R) be first entrance into S<=delta or S>=R. Before
that time HPH11 is at most -c R^(e-sigma), since e<sigma.
Stopped Ito and U>=0 yield

    E tau_(delta,R)<=U(initial)/(c R^(e-sigma)),
    P(exit through S>=R)<=U(initial)/(c_1 R^e),     (HPH12)

where c_1 S^e<=U. The first statement follows first with a bounded
time stop and then by monotone convergence. Overshoots at an upper
exit only strengthen the second inequality.

Choose a nonzero initial phase sufficiently small that
U(initial)<c_1 R^e/2. Then for every sufficiently small delta the
probability of reaching S<=delta before the upper exit is at least
one half, and the expected stopped times are uniformly bounded.
As delta decreases to zero these events decrease and the stopped
times increase. On their intersection the limiting time is finite
and the phase left limit is the origin. D is continuous; the absence
of jumps at D=0 makes the actual velocity there zero as well.
Thus the actual phase origin is hit with probability at least one
half from this nonzero source. This proves the candidate HPH1.

The conclusion concerns a single controlled kinetic phase process.
It does not automatically realize that process as the difference of
two independent paths with a common physical kernel. It disproves
an unrestricted single-process phase-polarity principle of the type
used by the near-constant angular proof, if the audit passes. Hitting
a point does not itself contradict Holder regularity, so no target
resolution is asserted.

## HPH8. Numerical diagnostic, not a proof premise

`carrier_packing_local_angular_bellman_probe.py` independently shoots
the local Bellman equation with a in [1/C,1] and matched logarithmic
tails. It finds matched source gamma approximately 0.36451 at C=1,
0.01926 at C=10, -0.08454 at C=30, and -0.15024 at C=100.
Its gamma=0 mismatch changes from 0.13443 at C=10 to -0.78961 at
C=30. Radius 18 versus 24 changes the matching residual by less
than 10^-6 in the displayed runs. These are diagnostics only; HPH2--7
use the analytic large-contrast limit and do not rely on a numerical
root, threshold, or discretized sample path.

## HPH9. A precise obstruction to unrestricted polarity barriers

For the actual high-contrast law just constructed, no legitimate
punctured-neighborhood Lyapunov test P can have ALL of the following
properties: P is bounded below on every possible stopped exit state
(for example globally), tends uniformly to plus
infinity as S decreases to zero, is finite at the chosen nonzero
source, and has generator A P bounded above by a constant, with a
valid stopped Ito formula. Indeed HPH12 bounds the expected annular
exit times uniformly in the inner radius. Stopped Ito would then
bound E P at those exits uniformly. Its lower bound away from the
inner boundary and its divergent value there would force the inner
exit probability to tend to zero, contradicting HPH7's fixed positive
lower bound. The same obstruction holds with an upper bound
C(1+P) after shifting P to be nonnegative, including on jump
overshoots outside the outer radius, and using a bounded-time
stop and Gronwall; HPH7 gives positive hitting probability in some
finite deterministic time interval.

In particular a universal, actually applicable logarithmic or inverse-
power phase-polarity supermartingale cannot hold across all finite
ellipticity contrasts. This blocks that proposed extension of the
near-constant angular strategy. It does NOT show that every possible
crossing estimate fails, does not produce an independent-pair
counterexample, and does not refute the Holder target.

## HPH10. The hitting witness itself has a positive Holder modulus

The constructed U is not a discontinuous or non-Holder witness.
In fact it obeys the global anisotropic estimate

    |U(D,Y)-U(D',Y')|
              <=C[|D-D'|^(e/(1+sigma))+|Y-Y'|^e]. (HPH13)

To see this, the smooth profile F_e is globally e-Holder: its
derivative is bounded on compact sets and is O(|u|^(e-1)) at
infinity, while 0<e<1. Scaling its Y argument gives the second
term uniformly in D, including the trace D=0. Also
e F_e-u F_e' is bounded on the entire line, by HPH7 and e<1.
Thus, away from D=0,

    |partial_D U(D,Y)|<=C |D|^(e/(1+sigma)-1)

uniformly in Y. Integrating on either side of zero, and using the
matching continuous traces across it, gives the first term. On
bounded sets HPH13 gives ordinary Euclidean Holder exponent
e/(1+sigma)>0.

Along Y=0 this spatial exponent is exact:
U(D,0)=F_e(0)[(1+sigma)|D|]^(e/(1+sigma)). On the other hand
U(0,Y)=exp(eC)|Y|^e is not C2 in velocity at the origin, and U is
only a strict Lyapunov supersolution in the punctured domain. It
therefore is not a bounded classical solution violating the launch
problem. Positive-probability phase hitting and a positive Holder
modulus are compatible in this construction.
