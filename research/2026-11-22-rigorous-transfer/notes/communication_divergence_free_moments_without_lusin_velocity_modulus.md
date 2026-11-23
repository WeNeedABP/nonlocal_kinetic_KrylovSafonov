# Positive divergence-free moments need not give a Lusin velocity modulus

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **LSH35**.
Status: **proved moment-current counterdiagnostic; independent audit
requested. Not a kinetic jump law or native PDE counterexample.**

HGE35, source **53547db5854a4af732eb031d70bcc29604930c60**, excludes
singular conditional hyperplanes when their modulus on a positive base
carrier is sufficiently strong; Holder exponent at least 1/sigma is
sufficient. This note shows that the positive normal-current information
used by PWI does not alone supply such a modulus. The example has bounded
velocities, a positive symmetric moment tensor, and ZERO interior
row-divergence. Nevertheless its singular conditional velocity has no
Holder exponent kappa>1/2 on any subset of positive singular mass.

The construction is one dimensional in velocity and position. All
trajectories used to construct its singular part are uniformly C^2 and
never intersect. The missing structure is therefore the original full
kinetic martingale/source equation, not merely continuity of trajectories
or finiteness of their acceleration.

## 1. A uniformly smooth Cantor lamination

Let a=(a_n)_(n>=1) be independent Bernoulli bits with probabilities 1/2,
and let P be their product probability. Put

    k_n=2 pi 2^(10n^2),
    c_n=2^(-n),
    e_n=c_n/k_n^2.                                         (L1)

For every real t define

    x(t,a)=sum_n e_n a_n [2+sin(k_n t)],
    v(t,a)=sum_n (c_n/k_n)a_n cos(k_n t),
    A(t,a)=-sum_n c_n a_n sin(k_n t).                       (L2)

The three displayed series converge uniformly. Hence every path is C^2,
with x'=v, v'=A, and uniform bounds

    0<=x<=3 sum e_n<1,
    |v|<=R_0:=sum c_n/k_n<1,
    |A|<=B:=sum c_n=1.                                    (L3)

The very lacunary choices in L1 give, for every n,

    3 sum_(m>n)e_m <=e_n/4,
    sum_(m>n)c_m/k_m <=c_n/(8k_n).                         (L4)

These inequalities follow directly from successive ratios; for example
k_(n+1)/k_n=2^(20n+10), while c_(n+1)/c_n=1/2.

If a and a' first differ at digit n, the sign of x(t,a)-x(t,a') is the
sign of a_n-a'_n for every t, and

    (3/4)e_n<=|x(t,a)-x(t,a')|<=4e_n.                      (L5)

Thus the paths never meet, and a is uniquely recoverable from (t,x).
Let

    K={(t,x(t,a)):0<=t<=1, a in {0,1}^N},
    m_s=pushforward_(t,a)->(t,x(t,a)) [dt P(da)].           (L6)

K is compact. At each fixed t its x-section is covered by 2^N intervals
of total length at most 3*2^N sum_(n>N)e_n, which tends to zero. Fubini
therefore gives Lebesgue^2(K)=0. The measure m_s has total mass one and
is singular with respect to spacetime Lebesgue measure.

By the continuous injective compact parametrization in L6, both v and A
are continuous functions on K. In particular the example does not rely
on a badly chosen measurable representative.

## 2. No positive-mass Holder piece above exponent one half

For almost every t in [0,1], there are infinitely many n such that

    cos(k_n t)>=1/2.                                     (L7)

Here is an elementary proof. In the binary expansion of uniform t,
the event that the three digits immediately after location 10n^2 are
all zero has probability 1/8. These digit blocks are disjoint, so the
events are independent and occur infinitely often almost surely. On
such an event the fractional part of 2^(10n^2)t is in [0,1/8], and L7
holds. Binary-expansion ambiguities form a null set.

Fix any kappa>1/2. Suppose E is a measurable subset of K with m_s(E)>0
and v is Holder of exponent kappa on E with some finite constant L:

    |v(z)-v(z')|<=L|z-z'|^kappa,          z,z' in E.        (L8)

For a positive set of times t, the fiber

    E_t={a:(t,x(t,a)) in E}

has positive Bernoulli measure. Choose such a t also satisfying L7
infinitely often. Conditional probabilities of E_t given the first
n-1 digits converge to its indicator almost surely. Thus, for every
sufficiently large n, some prefix of length n-1 has conditional
probability of E_t greater than 3/4. Both children of that prefix
must meet E_t in positive measure.

Choose a^0,a^1 in those two children and in E_t. Their first differing
digit is n. If L7 holds, L2 and L4 give

    |v(t,a^1)-v(t,a^0)|>=3c_n/(8k_n),
    |x(t,a^1)-x(t,a^0)|<=4e_n.                            (L9)

Consequently the Holder quotient on E is at least

    C_kappa c_n^(1-kappa) k_n^(2kappa-1),                 (L10)

which tends to infinity because k_n grows superexponentially and
2kappa-1>0. This contradicts L8 along the infinitely many good n.

Therefore v is not Holder of exponent kappa>1/2 on ANY subset of
positive m_s mass. In particular, there is no Lusin-Lipschitz piece of
positive mass. The proof allows arbitrary measurable pieces, not merely
intervals, graphs chosen in advance, or pieces of a specified shape.

## 3. The singular positive moment tensor has bounded divergence

Associate to the singular lamination the matrix measure

    M_s = [[1,v],[v,v^2]] m_s.                            (L11)

It is symmetric positive semidefinite, and its singular polar has rank
one with direction (1,v). On the open strip (0,1) x R, integration along
the actual C^2 paths gives

    Div M_s=(0,A)m_s.                                    (L12)

To check signs, for a compactly supported vector test (phi_0,phi_1),
the first row pairs with d phi_0(t,x(t,a))/dt. The second pairs with
v d phi_1/dt. Its integration by parts leaves -A phi_1, so distributional
row-divergence is +A m_s in the second component. Endpoint measures
appear only if the closed time interval is retained. They are finite.

Thus already |Div M_s|<=B m_s in the interior. Smooth individual paths
and a bounded divergence density do not imply the modulus needed by
HGE35 on their singular mixture.

## 4. A bounded positive pressure makes the total tensor divergence free

For each t let m_(s,t) be the probability distribution of x(t,a), and
regard A(t,x) as the uniquely defined continuous value on that section.
Set

    Q(t,x)=B-int_(-infinity,x] A(t,y)m_(s,t)(dy).           (L13)

Because |A|<=B and m_(s,t) is a probability,

    0<=Q<=2B,
    D_x Q=-A m_s                                        (L14)

as a spacetime distribution. The integral in L13 is Borel; nonatomicity
of m_(s,t) also makes it continuous in x, though no such continuity is
needed for L14.

On the finite strip D=(0,1) x (-1,1), choose any fixed epsilon>0 and set

    M=M_s + [[epsilon,0],[0,Q]] dt dx.                    (L15)

Both summands are positive semidefinite. The constant epsilon has zero
time derivative, the added mass flux is zero, and L12--14 cancel exactly:

    Div M=0 in D.                                       (L16)

Restricting to the closed strip and extending by zero only adds finite
boundary measures. For example the spatial boundary fluxes are bounded
by 2B, while the time boundary mass and momentum are finite. Thus this
also gives a finite positive normal tensor on a bounded box.

The ac summand is itself a bounded-velocity moment tensor. At each
(t,x) give mass epsilon to the equal mixture of the two velocities

    +sqrt(Q(t,x)/epsilon),       -sqrt(Q(t,x)/epsilon).    (L17)

Its first moment is zero and second moment Q. Combined with the
singular cohort at velocity v, this is a positive phase measure with
velocities bounded by max(R_0,sqrt(2B/epsilon)). Its base measure is

    m=m_s+epsilon dt dx.

On the singular part m_s its conditional velocity remains exactly the
graph v from L2. Hence the complete positive, divergence-free,
bounded-velocity moment tensor still has the failure in Section 2.

## 5. Exact scope for the kinetic research problem

This diagnostic satisfies stronger FIRST-MOMENT/current information
than the finite-divergence input to PWI, whose source is
**1d762b3b0f152ea96e8d4ef8a0125599f144223c**. It rules out deriving a
positive singular-mass Holder piece of exponent greater than 1/2 from
that information alone. Since 1/sigma>1/2 for every sigma<2, it does
not supply HGE35's critical modulus in any part of the target range.

The ac pressure in L15 is precisely allowed to balance the acceleration
of the singular lamination. Its full phase kinetic equation has not
been specified, and no uniformly stable jump compensator, original
martingale problem, native complementary field, contact realization,
or global source estimate is asserted. In particular this is NOT a
counterexample to projected absolute continuity for the original target
process, nor to the target Holder theorem. A successful application of
HGE35 must use additional original-law or native contact/source
information that excludes this moment-level pressure mechanism.
