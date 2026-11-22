# Conditional hyperplane regularity excludes stable kinetic occupation

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **HGE35**.
Status: **proved conditional original-law criterion; independent audit
requested. The required modulus is not established for the native singular
base carrier.**

The projected positive-current argument PWI, source
**1d762b3b0f152ea96e8d4ef8a0125599f144223c**, places conditional velocity
on a hyperplane at singular spacetime base points. This note gives an
original-process criterion which excludes such a carrier when that
hyperplane has sufficient continuity on the carrier itself. The proof
uses genuine jumps at all small scales and disjoint ensuing time
intervals. It neither differentiates the hyperplane nor assumes a trace
at a jump endpoint.

## 1. Actual kinetic law and a deterministic carrier

Let (X_t,V_t) be an actual kinetic jump process, with dX_t=V_t dt,
up to a stopping time tau<=T. Its predictable velocity jump compensator
while live is

    q_t(w)|w|^(-d-sigma)dw dt,
    lambda<=q_t(w)<=Lambda,       q_t(w)=q_t(-w),    0<sigma<2. (H1)

The source dependence may be arbitrary and adapted. Use the original
even-row zero-drift convention: the small marks are compensated and the
annular odd drift is zero. In particular, no independently imposed
bounded velocity drift is hidden in H1. Suppose |V_t|<=R before tau.
The process is frozen after its true exit, retaining the true endpoint;
an exiting jump is never replaced by an interior receiver.

Let K be a deterministic compact subset of [0,T] x R^d. On K let n(z)
be a Borel unit vector and b(z) a Borel scalar, satisfying

    |b(z)-b(z')|+R|n(z)-n(z')| <= omega(|z-z'|),    z,z' in K, (H2)

where omega is nondecreasing and tends to zero at zero. Assume the
actual occupation on K is carried by the corresponding hyperplanes:

    n(t,X_t).V_t=b(t,X_t)
    for dt x P-a.e. (t,path) with t<tau and (t,X_t) in K.     (H3)

The Euclidean norm is used in H2. Changing it only changes constants.
For 0<T_0<T define

    m_K=E int_0^(T_0 wedge tau) 1_K(t,X_t)dt.

In dimension one H3 is simply a conditional graph V=b(t,X), after a
choice n=1. More generally, H2 concerns a chosen continuous orientation
of the conditional hyperplane on K. No orientation regularity follows
merely from its measurable existence.

## 2. Quantitative dyadic criterion

Fix r_0>0 small and r_j=2^(-j)r_0. Choose deterministic h_j>0 with

    h_j<=c_0 r_j^sigma,
    omega((1+R)h_j)<=r_j/8,
    h_j<=T-T_0,                                            (H4)

where c_0>0 depends only on d,sigma,Lambda and is sufficiently small.
There is c_1=c_1(d,sigma)>0 such that

    lambda c_1 m_K sum_(j>=0) h_j r_j^(-sigma) <= 2T.        (H5)

The sum can first be restricted to any finite set of scales. Therefore

    sum_j h_j r_j^(-sigma)=infinity  ==>  m_K=0.             (H6)

This criterion uses the actual calendar-time kinetic law H1. It cannot
be applied without change to a pooled operational occupation whose
auxiliary velocity pieces freeze calendar time and position.

## 3. Uniform conditional maximal estimate after a genuine jump

For any stopping time s at which the process remains live, the even
upper row bound gives

    P(sup_(0<=u<=h) |V_((s+u) wedge tau)-V_s|>rho
      | F_s) <= C Lambda h rho^(-sigma),                    (H7)

with a harmless change in C, for rho bounded above and h>0. The estimate
also holds conditionally after a prescribed genuine jump and its
revealed mark. It does not require a Markov property or a fresh row.

For completeness, split the subsequent jumps at rho/4. The probability
of any larger mark is bounded by C Lambda h rho^(-sigma). The smaller
compensated martingale has conditional quadratic variation at most
C Lambda h rho^(2-sigma), and its maximal second-moment estimate has
the same h rho^(-sigma) bound. All truncated annular drift terms vanish
by H1. This proves H7; stopped exiting jumps are included. If the jump
at s already exits, there are no further counted live sources below.

Choose c_0 in H4 so H7 with rho=r_j/8 is at most 1/2.

## 4. Count a transverse jump from the carrier

At scale j count every genuine jump time s<=T_0 with s<=tau and a live
pre-jump source (thus including the one jump which causes true exit),
with source
(s,X_s) in K, exact pre-jump equality n(s,X_s).V_(s-)=b(s,X_s), and mark

    r_j<|w|<=2r_j,
    |n(s,X_s).w|>=|w|/2.                                  (H8)

Use the predictable pre-exit indicator 1_(s<=tau). These are predictable
source restrictions. Equality in H3 suffices for
their compensation: the exceptional source set has zero dt x P mass,
and hence zero compensator mass on each finite mark annulus.

Call a counted jump successful if it immediately exits, or if its
subsequent stopped velocity stays within r_j/8 of the post-jump value
for h_j units of calendar time. H7 gives conditional success probability
at least 1/2 after each counted source and mark.

A successful jump at s leaves a normal discrepancy at least r_j/2.
At a later counted source s'<s+h_j, both base points would belong to K,
and, while live,

    |(s',X_(s'))-(s,X_s)| <= (1+R)h_j.

Writing n_s=n(s,X_s) and similarly for b, the exact decomposition is

    n_(s').V_(s'-)-b_(s')
      = n_s.V_s-b_s
        + n_s.(V_(s'-)-V_s)
        + (n_(s')-n_s).V_(s'-) - (b_(s')-b_s).             (H9)

The first term has absolute value at least r_j/2, the second at most
r_j/8, and the last two together at most r_j/8 by H2--4. Thus the
left side cannot vanish. This contradicts the definition of a counted
source. If the first jump exits, the same conclusion is immediate.

Consequently every successful interval (s,s+h_j) contains no later
counted source at ANY scale. All successful intervals, across all
counted scales, are pairwise disjoint, apart from their endpoints.
They lie in [0,T] by H4. Hence, pathwise,

    sum_(successful counted jumps) h_j <= T.              (H10)

This step uses no assertion that H3 holds at every random time. It only
compares two counted sources where equality was explicitly required.

## 5. Compensation and exhaustion

For any finite set J of scales, conditional success gives

    (1/2) E sum_(counted jumps, j in J) h_j <= T.           (H11)

The dyadic annuli are disjoint up to null boundaries. The transverse
cone in H8 has a stable mass c_1 r_j^(-sigma), uniformly in its unit
normal. The compensator and lower row bound therefore give

    E sum_(counted jumps, j in J) h_j
      >=lambda c_1 m_K sum_(j in J) h_j r_j^(-sigma).       (H12)

Combine H11--12 and exhaust the scales monotonically. This proves H5.
There is no independent-event or statistical independence assertion
between successful intervals; their conditional probability and their
pathwise disjointness are the only inputs.

## 6. Consequences and the exact missing native hypothesis

If omega(h)<=L h^kappa with kappa>=1/sigma, a fixed small multiple
of h_j=r_j^sigma satisfies H4 for all sufficiently small scales. Each
term of H5 is then bounded below by a positive constant, so m_K=0.
In particular:

* Lipschitz conditional hyperplanes are excluded for sigma>=1.
* A fixed hyperplane is excluded for every 0<sigma<2.
* More general moduli are covered exactly when an admissible dyadic
  sequence in H4 has the divergent sum in H6.

Ordinary Lusin continuity is insufficient for this argument. For
example omega(h)=1/log(e/h) has an inverse on small arguments comparable
with exp(-1/r); the admissible h_j may then give a convergent sum.
Nor does a theorem asserting Lipschitz behavior almost everywhere for
Lebesgue measure automatically give it on a singular base measure.

If a bounded extra velocity drift B is present, H7 acquires the
restriction B h_j<=c r_j. That condition is automatic at sufficiently
small scales for sigma>1, and can be enforced with a constant reduction
at sigma=1. It can change the below-one criterion. No such drift is
present in the original target's even-row convention.

PWI supplies H3 on the singular projected base, in dimension one as a
monokinetic graph and in general as some hyperplane. It has not supplied
H2 with a modulus meeting H6 on a positive portion of that singular
measure. Establishing such a modulus from the ACTUAL native/current
structure, or obtaining a different exclusion that does not need it,
is the remaining obligation. HGE35 alone is not projected absolute
continuity, communication, or a proof of the target theorem.
