# SRJ36 — Exact observer KL retained by one physical receiving height

Date: 2026-11-21 UTC. Author: `/root/contact_current`. Version 2.
Exact v1 `70b389c7976cacac71feaa9b7e6e890488e2eed5` is preserved in
`../versions/current_same_receiver_observer_jensen_gap_v1.md`.
**Auxiliary exact receiving-current identity; independent audit requested.**

The true receiving height at one source and physical mark cannot depend
on an independently added observer output. The scalar minimization may
be performed after integrating that output, but doing so retains a
specific nonnegative Jensen gap. This note identifies that gap exactly
for DHC36, including its true height boundary, every output tail, and
its original source weight. In a declared moderate-ratio region it is
comparable to the KL divergence of two normalized, test-weighted
observer laws. No generic payment of the complete copy clock follows.

## 1. One actual receiver and two observer weights

Fix an original physical source with height H>=0 and one actual
physical mark. Let a(y)>0 and b(y)>0 be its sending and receiving
observer/test weights on a common output measure space. Assume

    A_0=integral a(y)dy in (0,infinity),
    A_1=integral b(y)dy in (0,infinity),
    r(y)=b(y)/a(y),
    P(dy)=a(y)dy/A_0,
    rbar=E_P r=A_1/A_0.                               (J1)

For example, for the SAME frozen Brier classifier,
`a=K_h(y-z) beta_i(y)` and `b=K_h(y-z') beta_i(y)`.
The height Y at the actual receiver z' is the SAME for every y.
It can have a conditional law, but that law is independent of the
artificial observer output given the retained original source and mark.

Use DHC36's exact weight and notation

    g(H)=T(1+epsilon H)/T(1),
    T(u)=integral_u^infinity exp[-exp(v)]dv,
    Q=exp(1+epsilon H)>=e,
    kappa(Q)=exp(-Q)/T(log Q),
    b_H=-g'(H)/g(H)=epsilon kappa(Q).                  (J2)

Define the concave function of the positive RATIO

    Phi_Q(r)=inf_(Y>=0){r g(Y)/g(H)+b_H(Y-H)}
            =1+f_H(log r).                            (J3)

It is finite, increasing, and concave. In particular
`-b_H H<=Phi_Q(r)<=r`, so all expectations below are finite whenever
E_P r is finite. No moment of log r is assumed for the global identity.

Let R_y(Y) be the JRC/SMH actual nonnegative excess above the separate
minimum at output y. Let R_int(Y) be the corresponding excess after
first integrating the output, using sending test A_0 and receiving
test A_1. Then there is the EXACT decomposition

    integral R_y(Y)dy
      =R_int(Y)+g(H) A_0 J_Q(P,r),
    J_Q(P,r)=Phi_Q(rbar)-E_P Phi_Q(r)>=0.              (J4)

To verify it, integrate the identical actual objective
`b(y)g(Y)-g'(H)a(y)Y`. Its integral is
`A_1 g(Y)-g'(H)A_0Y`. Subtracting the two possible scalar minima
gives exactly J4; the common tangent constants cancel.
The formula survives conditional expectation over the true receiving Y.
It is not a new physical coupling or a replacement of Y by either
minimizer.

Consequently the full integrated product remainder is

    integral C_y(Y)dy
       =g(H)A_0 f_H(log rbar)+R_int(Y)
       =g(H)integral a(y) f_H(log r(y))dy
          +g(H)A_0 J_Q(P,r)+R_int(Y).                (J5)

This identifies the part that a separate outputwise minimization loses.
The frozen integrated-test inequality already used in WNC is recovered
by dropping R_int in the first line. The new content here is the exact
gap, its curvature measure, and the quantitative normalized law below.

## 2. Exact scalar curvature, including the boundary branch

Set

    r_0=exp(e-Q).

The constrained minimizing tail parameter is
`Q_*=max(e,Q+log r)`. On r<=r_0 the minimizer is Y=0, so Phi_Q is
linear. On r>r_0 it is interior. Envelope differentiation gives

    Phi_Q'(r)=g(Y_*)/g(H),
    -Phi_Q''(r)
       =kappa(Q)/[r^2(Q+log r)]  for r>r_0,
       =0                         for 0<r<r_0.        (J6)

The first derivatives agree at r_0, so there is no extra curvature
atom there. For the interior derivative, use
`dY_*/dr=1/[epsilon r(Q+log r)]` and
`g'(Y_*)=-epsilon exp[-(Q+log r)]/T(1)`.
This proves J6 directly, without a large-height approximation.

Define the nonnegative call-option Jensen difference

    C_{P,r}(s)=E_P(r-s)_+-(rbar-s)_+ >=0.            (J7)

Then the full gap has the exact nonnegative representation

    J_Q(P,r)
      =integral_(r_0)^infinity
          [kappa(Q)/(s^2(Q+log s))] C_{P,r}(s)ds.     (J8)

Indeed, subtract from Phi_Q its affine continuation from its boundary
branch. The remaining concave function is minus the integral of
`(r-s)_+` against the curvature density in J6. This representation is
valid pointwise; the curvature density is integrable at its positive
lower endpoint and at infinity. The affine parts cancel in Jensen's
difference, and Tonelli applies to J7. One may first truncate r and
the curvature interval and then pass by monotone nonnegative kernels.
The resulting finite value agrees with J4. All very small-ratio and
large-ratio effects are retained in J8; they are not assigned a false
global KL lower bound.

For comparison, when its value is finite, the ordinary log Jensen
difference has the analogous representation

    log rbar-E_P log r
      =integral_0^infinity C_{P,r}(s) ds/s^2.          (J9)

It can be infinite even though J8 is finite. The true receiving-height
boundary is exactly why J8 cannot in general be replaced by J9.

## 3. Moderate-ratio KL with its exact normalization

Suppose Q>=2e and r lies in `[exp(-Q/2),exp(Q/2)]` P-almost surely.
This interval lies on the interior branch except possibly for its lower
endpoint when Q=2e; J6 has no curvature atom there, so the following
curvature comparisons have their ordinary almost-everywhere meaning.
S7 of SMH gives
`Q<=kappa(Q)<=Q+1`, so throughout that interval

    (2/3)/r^2 <= -Phi_Q''(r) <=3/r^2.                (J10)

The mean rbar lies in the same interval. Comparing the concavity of
Phi_Q with that of log on the interval therefore gives

    (2/3)[log rbar-E_P log r]
       <=J_Q(P,r)<=3[log rbar-E_P log r].             (J11)

Equivalently, define the normalized receiving observer law

    P'(dy)=r(y)P(dy)/rbar=b(y)dy/A_1.

Then the bracket in J11 is exactly

    KL(P || P')=integral log(dP/dP')dP.               (J12)

Both laws include the SAME frozen test beta_i in the example of
Section 1. They are not the bare noise laws, and P' is not an actual
changed physical transition law.

For general ratios, let

    E={y: |log r(y)|<=Q/2},       m_E=P(E).

If Q>=2e and m_E>0, let P_E be P conditioned on E, and let
`P'_E=r P_E/E_{P_E}r`, equivalently the receiving observer law
conditioned on the SAME set E. Concavity decomposes the total gap
into the within-E gap, the within-complement gap, and the nonnegative
gap between the two conditional means. Hence

    J_Q(P,r)>=(2/3)m_E KL(P_E || P'_E).               (J13)

This is a legitimate global lower bound with the moderate-output
mass explicitly retained. The complement has not been assumed small;
its exact nonnegative contribution remains in J8. If m_E=0, the
right side is defined to be zero. The condition Q>=2e is retained:
near the height boundary a whole interval has zero scalar curvature,
so an unconditional fixed-constant KL comparison would be false.

## 4. Exact variance and Hellinger consequences

On the bounded moderate interval write A=log r and

    P_t(dy)=exp(tA(y))P_E(dy)/E_(P_E)exp(tA),
    0<=t<=1.

Differentiating the finite logarithmic moment-generating function
twice gives the exact formula

    KL(P_E || P'_E)
      =integral_0^1 (1-t) Var_(P_t)(A)dt.             (J14)

These are comparison distributions on the original observer output.
They do not alter the source, receiver, row, or height filtration.
Formula J14 gives a genuine variance statement without replacing the
ratio by a score at a moved physical point.

Jensen's inequality also gives, with
`Aff(P_E,P'_E)=integral sqrt(dP_E dP'_E)`,

    KL(P_E || P'_E)>=-2 log Aff
       >=2(1-Aff)
       =integral[sqrt(dP_E)-sqrt(dP'_E)]^2.           (J15)

Thus J13 controls that normalized Hellinger distance with its actual
factor m_E. No receiving-height comparability is needed.

There is a local score interpretation when Q>e and a smooth physical
mark parameter w has the required dominated second-order expansion.
If `r_w=1+S(y).w+O(|w|^2)`, then

    J_Q(P,r_w)
      =[kappa(Q)/(2Q)] Var_P(S.w)+o(|w|^2).          (J16)

The first-order terms cancel in Jensen's difference; inserting
`Phi_Q''(1)=-kappa(Q)/Q` proves J16. This statement requires the
displayed integrability/expansion hypotheses and does not assert
such a second-order reduction for the complete stable row. In
particular every remaining physical mark must stay in a nonlocal
application.

## 5. Original source weighting and multiple observation ages

At each actual source and physical mark the current gain is exactly
`g(H) A_0 J_Q(P,r)`. Integrate it against the ORIGINAL source measure
and the ORIGINAL physical mark compensator, retaining any history
labels. The scalar full-row lower estimate is still applied to the
complete even row. The Jensen gain is part of the same nonnegative
excess retained in JRC/SMH; it cannot be counted a second time if
another lower bound has already used that whole excess.

The argument also holds when the output variable is a pair `(a,y)`
consisting of an observation age a and its observed value y. One may
multiply both sending and receiving weights by any fixed nonnegative
age weight for which their total integrals are finite. At a fixed
original source time and physical mark, the same actual receiving
height is used for every such observation age. J4--J15 then give
the full joint-age/output Jensen gap, which splits into conditional
within-age gaps and a nonnegative gap between age means.

An age weight involving a global overlap denominator is allowed as
a frozen scalar comparison if the integrals exist. Differentiating
such a weighted functional in physical time would also differentiate
that denominator or require a separate exact logarithmic-current
identity. This note does not omit those extra terms or identify
observation age with a physical descendant's age.

## 6. Remaining comparison, including the far-output issue

The complementary Brier tests satisfy `0<=B_i<=1` and
`B_0+B_1>=1/2` after convolution. A useful closing inequality would
compare the integrated full original conjugate PLUS J4 to the exact
copy action on these tests, while retaining their source transport in
physical time. J8--J16 by themselves do not provide that inequality.

In particular the gap measures VARIATION of the post/pre log ratio
under the test-weighted observer law. A large almost-constant ratio
can have a small gap. In a rare-output saddle regime the observer's
relative score can be large while its variation under the conditional
output law is small. A raw noise-clock upper bound cannot therefore
be paid merely by substituting its large score magnitude into J14.
No universal same-age clock-payment claim is made here. Consistency
of the same actual Y across multiple ages, and actual physical-time
transport, remain substantive possible inputs.

## Sources and provenance

* SMH36 `current_scalar_minimum_rate_hellinger_excess.md`, blob
  `f4dd134705fffd3a8ce2d75289a15a527539f608`; independent root audit
  `51136084b67939299f4aa34bd57adab54221d4a2`.
* JRC36 `current_joint_receiver_constrained_height_reserve.md`, blob
  `d183fe9f8597e295607b0f0462d148fdab738808`; audit
  `6459b23422e77f45d6a93176d010bc3111619648`.
* DHC36 `particle_double_exponential_height_conjugate_and_noise_cap.md`,
  blob `a2bf61c777c231a1b5c5f92b8d54f568c185e086`; scoped audit
  `df59e3823658458ec4c20679d2920fcecbcc605b`.

Root independently identified the moderate-ratio KL interpretation
while reviewing SMH and emphasized the exact copy-current comparison
and the far-output caution. The scalar curvature, all-tail call-option
representation, conditional normalization, and variance formulas are
the explicit derivation recorded here. An independent mathematical
audit of these written formulas is requested.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
