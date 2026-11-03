# Quadratic row action: path absolute continuity, entropy and singularity cost

Date: 3 November 2026. Author: /root.
Status: complete auxiliary candidate; independent audit requested.

This is a proper-class result, not a resolution of the unrestricted
Holder target. The new input is a quadratic discrepancy of the ACTUAL
predictable row from one deterministic additive stable row. The target
ellipticity bounds alone do not bound that discrepancy. In particular,
a nonzero scalar change of the coefficient at every arbitrarily small
mark can have infinite action even when its ellipticity contrast is small.

The companion communication note treats quantitative overlap under a
deterministic action bound. Here the emphasis is on localization under
finite action along actual paths and a one-sided entropy estimate under
an expected action bound. No common overlap follows from entropy alone.

## QAC1. Actual-law hypotheses and the action

Let (X,V) be an existing conservative actual kinetic semimartingale on
[0,T], in dimension d>=1, with X'=V, no continuous velocity martingale,
zero drift for the canonical symmetric small-mark truncation, and
predictable velocity jump compensator

    a_t(w) nu(dw) dt,       nu(dw)=|w|^(-d-sigma)dw,
    0<sigma<2,             lambda<=a_t(w)<=Lambda,
    a_t(w)=a_t(-w).

Dependence on the full actual past is permitted. Initial phase may have
any probability law, with no moment or density assumption. An immutable
initial label may also be retained. Fix a constant a0 in [lambda,Lambda]
and define the extended nonnegative action

    A_t = integral_0^t integral
             (a_s(w)-a0)^2/a_s(w) nu(dw) ds.          (QAC1)

It is comparable, with fixed structural constants, to the same integral
without the denominator. Let R be the physical path law with the SAME
initial phase/label distribution and fresh additive a0-stable velocity
increments. All conclusions compare actual physical path laws; no row
conditional on a terminal observation is substituted.

The following statements hold.

1. The submeasure of the physical path law carried by {A_T<infinity}
   is absolutely continuous with respect to R. In particular A_T finite
   almost surely implies absolute continuity of the whole physical path law.
2. If E_P A_T<=M<infinity, then

       H(P_physical | R) <= C(lambda,Lambda) M.        (QAC2)

3. At every t>0, the corresponding finite-action submeasure of the
   phase law is absolutely continuous with respect to 2d-dimensional
   Lebesgue measure. If A_T is finite almost surely, phase occupation
   on every positive-time strip is absolutely continuous as well.
4. Under the expected bound in item 2, positive-time phase laws have
   a uniform logarithmic concentration modulus, stated in QAC5.

These are actual-law statements. They do not assert that a merely
measurable full row admits a chosen strong realization or that its
action is finite.

## QAC2. Stop the actual action and splice an additive continuation

Let tau_R be the first time the accumulated action exceeds R, capped
at T. Use the pre-exit/stopped convention, so the action strictly before
the stop is at most R. Equivalently use a continuous action threshold
and a harmless level R+1. On paths with finite A_T, all sufficiently
large thresholds are never reached before T.

On a product extension, retain the actual (X,V) up to tau_R and then
continue with fresh additive a0-stable velocity increments, integrating
that velocity for the position. Denote this physical law by P^R. Its
actual row is a before the stop and a0 afterward. The splice is adapted;
it does not alter the PREhistory used to determine the stop. Its total
quadratic action is at most R (or R+1 under the harmless convention).
Moreover there is an explicit coupling with the original law under which

    the physical paths coincide whenever A_T<R.       (QAC3)

The physical original process may continue in the background after the
stop; the spliced process ignores that future and uses independent fresh
increments. This is an auxiliary comparison law, not a replacement of the
future in an asserted original source identity.

Write a^R for its predictable row and set theta=a0/a^R. Thus theta=1
after the stop and theta is bounded above and below by positive constants.
For its physical jump measure N, form the stochastic exponential

    Z = Ecal( integral (theta-1)(N-a^R nu dt) ).        (QAC4)

The compensated integral is well defined in L2 after the action stop,
including all small marks. Its predictable quadratic variation is the
stopped action. The logarithm is well defined and finite: log(theta) is
bounded by C|theta-1|, and the compensator correction
log(theta)-theta+1 is bounded by C(theta-1)^2. Hence Z_T>0 almost surely.

Here is a direct true-martingale check. For any fixed r>=1 or r<=0,
the exponential product identity gives, first for finite mark truncations
and then by compensated L2 limits,

    Z_t^r = Ecal( integral (theta^r-1)(N-a^R nu dt) )_t
       times exp( integral_0^t integral
              [theta^r-1-r(theta-1)] a^R nu(dw) ds ).  (QAC5)

On the fixed compact range of theta, the last integrand is nonnegative
and at most C_r (theta-1)^2 a^R. The first factor is a nonnegative
local martingale and therefore a supermartingale. Thus

    E_(P^R) Z_t^r <= exp(C_r R)                      (QAC6)

with R+1 if that threshold convention is used. For r=2 this bounds
the stopped localizations of Z uniformly in L2; consequently Z is a
true uniformly integrable martingale with E[Z_T|F_0]=1. Its initial
phase and label law are therefore preserved by Q^R=Z_T P^R.

## QAC3. The changed physical row is exactly additive

The jump compensator under Q^R is theta a^R nu dt=a0 nu dt.
This can be verified directly by integration by parts of Z with
each compensated bounded-jump test martingale; it is the usual jump
change-of-measure identity. No state regularity is involved.

For completeness the canonical drift correction is well defined
absolutely on small marks. Cauchy--Schwarz in time and mark gives

    integral_0^T integral_(|w|<=1) |w| |a^R-a0| nu(dw)dt
      <= [integral_0^T integral_(|w|<=1) |w|^2 a^R nu(dw)dt]^(1/2)
         times [integral_0^T integral (a^R-a0)^2/a^R nu(dw)dt]^(1/2)
      <= C sqrt(T R).

The integrand w(a0-a^R) is odd, so its vector integral is zero.
There is no continuous martingale correction. Thus under Q^R the
physical velocity has precisely zero canonical drift and deterministic
additive stable characteristics. Conditional exponential Fourier
martingales show that its increments have the stable characteristic
function and are independent of the incoming filtration. Iterating this
conditional identity proves the additive path law without any martingale-
problem uniqueness assumption. Position still satisfies X'=V.

Therefore the PHYSICAL pushforward of Q^R is exactly the fixed reference
R, independent of the action threshold. The augmented reference laws may
retain different unused background variables, which are irrelevant to
this physical pushforward.

Equation QAC6 with r=1-p, p>1, also gives

    E_(Q^R) Z_T^(-p)
       = E_(P^R) Z_T^(1-p) <= exp(C_p R).             (QAC7)

This proves equivalence for the bounded-action comparison law, with
all fixed-order likelihood moments. It does not assert equivalence
of the untruncated original law in the reverse direction.

## QAC4. Localization and expected-action entropy

Let H be any physical-path event with R(H)=0. Bounded-action
equivalence gives P^R(H)=0. By QAC3,

    P(H and A_T<R)=0.

Taking a countable union proves absolute continuity of the original
finite-action submeasure. If A_T is finite almost surely, the entire
original physical law is absolutely continuous. This argument requires
neither an exponential moment of A_T nor a reference-law action bound.

For expected action, the logarithm of QAC4 has an integrable compensated
martingale part. Under P^R its negative mean is exactly

    E_(P^R)[-log Z_T]
      = E_(P^R) integral
            [a^R log(a^R/a0)-a^R+a0] nu dt
      <= C E_P A_(T wedge tau_R) <= C M.             (QAC8)

Stopped actual histories have the same law under the original law and
the spliced comparison. Relative entropy decreases under physical
pushforward (conditional Jensen for z log z). Since that pushforward of
Q^R is R, QAC8 proves H(P^R_physical|R)<=C M.

Under the explicit coupling, the physical total variation distance
between P^R and P is at most P(A_T>=R), which tends to zero. Lower
semicontinuity of entropy now proves QAC2. It can also be read directly
from its variational formula

    H(mu|R)=sup_bounded_phi [integral phi dmu-log integral exp(phi)dR].

Thus no unverified unbounded-action exponential martingale is used to
identify the limiting original law.

## QAC5. Positive-time phase densities and a concentration modulus

For the additive reference, the increment pair

    (X_t-X_0-tV_0, V_t-V_0)

has characteristic function

    exp(-c a0 integral_0^t |eta+(t-u)xi|^sigma du).

Equivalence of homogeneous norms on the finite-dimensional space of
affine functions gives

    integral_0^t |eta+(t-u)xi|^sigma du
       >=c_sigma,d [t |eta|^sigma+t^(1+sigma)|xi|^sigma].

This remains valid below sigma=1: continuity, positivity away from zero
and homogeneity suffice, without convexity of the sigma power. The
characteristic function is integrable, so Fourier inversion gives a
bounded smooth phase density with

    ||q_t||_infinity <= C t^(-d-2d/sigma).            (QAC9)

Mixing over an arbitrary initial phase distribution preserves this bound.
Physical path absolute continuity therefore gives the phase and
occupation conclusions of QAC1. In particular an actual velocity graph
V=b(t,X), or a velocity hyperplane over each X, has zero mass on the
finite-action component: its phase sections are Lebesgue null.

There is also an explicit estimate without assuming finite expected
action. QAC7 and Holder give, for a Borel phase set B and any p>1,

    P((X_t,V_t) in B, A_t<R)
       <= exp(C_p R/p)
          [C t^(-d-2d/sigma) |B|]^(1-1/p).           (QAC10)

The right side may be capped by one. Adding P(A_t>=R) gives a
tail-localized concentration estimate for the entire actual law.

Under E A_T<=M, entropy gives a simpler logarithmic modulus. For any
event with original probability m and reference probability q in (0,1),
binary data processing and binary entropy at most log2 give

    m log(1/q) <= H(P|R)+log2.

Thus, whenever C t^(-d-2d/sigma)|B|<1,

    P((X_t,V_t) in B)
       <= min{1, (C M+log2)
                    /log[1/(C t^(-d-2d/sigma)|B|)]}. (QAC11)

This is uniform on t in [t0,T], t0>0. For occupation, augment the
physical path by an independent uniform time on [t0,T] and apply the
same entropy contraction. The reference time-phase law has a bounded
density, so the same type of modulus holds for spacetime sets.

The estimate is uniform integrability, not a claimed L^(1+epsilon)
bound under a mere first action moment. A deterministic action bound
does give fixed-order Lp endpoint bounds through QAC7 and QAC9.

## QAC6. Consequences and exact limitations

Any phase-singular endpoint component must be carried by paths on which
the quadratic action relative to the chosen additive row is infinite.
An entire positive-time whole-graph law therefore cannot have a positive
finite-action component at almost every time. For families with bounded
expected action, QAC11 prevents concentration of fixed mass on phase
sets of vanishing Lebesgue volume. The known phase-concentrating
cascades must lose this action control; a stable upper/lower bound
does not pay their cost.

One-sided entropy control does not by itself give a common component
of two endpoint laws: two disjoint subsets of one reference probability
can each support a normalized density of finite entropy. Accordingly
this note does not turn the expected-action hypothesis into the
quantitative overlap supplied by a deterministic two-sided likelihood
budget. Nor does it assert that arbitrary target rows have finite action.

The unrestricted original current, same-clock overlap and Holder target
remain unresolved. This note isolates a concrete sufficient condition
for absolute continuity and a necessary action cost for singularity.
