# A normal moment tensor with arbitrarily rough singular conditional velocity

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **LSR35**.
Status: **proved moment-level diagnostic; independent audit requested.
No original kinetic jump law or native source is asserted.**

LSH35, source **109690374d06b72fa106cd243cb0c08d3e275c64**, gives a
positive divergence-free moment tensor whose singular conditional
velocity has no positive-mass Holder piece of exponent greater than
one half. Here a many-branch version removes EVERY positive Holder
exponent. This also excludes inferring a kinetic modulus that would,
at equal times, impose any positive spatial Holder exponent.

The total tensor is normal and divergence free. Its singular summand
is not separately assumed normal. That distinction is exactly why a
restriction of a normal-current equation to its singular carrier cannot
be made without an additional argument.

## 1. Recursive parameters

For n>=2 choose a frequency

    k_n=2 pi 2^(M_n),               M_n an integer,

with disjoint three-digit binary blocks: M_(n+1)>=M_n+4. Let

    a_n=k_n^(-1/n),
    e_n=a_n/k_n=k_n^(-1-1/n),
    c_n=a_n k_n=k_n^(1-1/n).                            (R1)

Starting with N_1=1, choose the even integer

    m_n=2 ceil(2^n c_n/N_(n-1)),
    N_n=N_(n-1)m_n.                                    (R2)

Then c_n/N_n<=2^(-n-1). Frequencies can recursively be chosen so large
that, in addition,

    k_n>=2^(n^2),
    a_n<=2^(-n-10)a_(n-1),
    m_n e_n<=2^(-n-10)e_(n-1),
    N_n e_n<=2^(-n),                                  (R3)

where a_1=e_1=1 are only bookkeeping values. These choices are possible:
as k_n tends to infinity with earlier parameters fixed,

    a_n ->0,
    m_n e_n <= (2^(n+1)/N_(n-1))k_n^(-2/n)+2e_n ->0,
    N_n e_n <=2^(n+1)k_n^(-2/n)+2N_(n-1)e_n ->0.

In particular the position and velocity tails after level n are smaller
than a fixed small multiple of e_n and a_n, respectively.

## 2. Singular noncrossing paths and their continuous velocity

Let d_n be independent uniform digits in {0,...,m_n-1}, and put
s_n=(-1)^(d_n). Write P for their product probability. Define

    x(t,d)=sum_(n>=2) e_n[4d_n+1+s_n sin(k_n t)],
    v(t,d)=sum_(n>=2) a_n s_n cos(k_n t).               (R4)

Both series converge uniformly. Every path x is C^1 and x'=v. The
velocity is uniformly bounded by sum a_n<1, and the positions lie in
a fixed compact interval inside (-1,1), by R3.

The position order of any two digit strings is their lexicographic
order at every t. Indeed, at the first different digit n a one-digit
gap contributes at least 4e_n-2e_n, and all subsequent position tails
together are less than e_n/4. If the first different digits are adjacent,
their positions satisfy

    0<|x(t,d)-x(t,d')|<=7e_n.                          (R5)

Let K be the compact image of [0,1] times the product digit space under
(t,d)->(t,x(t,d)), and let m_s be the pushforward of dt P. At fixed t,
the section is covered by N_n intervals whose total length is bounded
by C N_n sum_(j>n)m_j e_j. By R3 this tends to zero. Consequently K has
zero spacetime Lebesgue measure, and m_s is a singular probability
measure. The compact injective parametrization shows that the uniquely
defined conditional velocity v(t,x) is continuous on K.

## 3. Failure of every positive Holder exponent on every positive piece

For almost every t, cos(k_n t)>=1/2 for infinitely many n. As in LSH35,
the event that the three binary digits just after M_n are zero is
independent across n and has probability 1/8. It implies the displayed
cosine inequality.

Suppose E subset K has positive m_s mass and v has some Holder exponent
kappa>0 on E with a finite constant. Choose a time t with a positive
digit-measure fiber E_t and infinitely many good cosines. Conditional
probabilities of E_t given its first n-1 digits converge to its
indicator. Thus, for every sufficiently large n, one prefix has
conditional E_t probability greater than 3/4.

More than 3m_n/4 children of that prefix must meet E_t. In particular
two adjacent children both meet E_t, since an adjacent-pair-free subset
of an even chain of length m_n has at most m_n/2 members. Select points
of E_t in those adjacent children. Their signs s_n are opposite. On a
good cosine level, their velocity difference, including the tails, is
at least a_n/2; their position difference is at most 7e_n by R5.

Their same-time Holder quotient is therefore at least

    C_kappa a_n/e_n^kappa
      =C_kappa k_n^[kappa(1+1/n)-1/n].                 (R6)

For every fixed kappa>0 this tends to infinity. This contradicts any
finite Holder constant along the infinitely many good levels.

Thus there is NO subset of positive m_s mass on which v is Holder of
ANY positive exponent. The statement concerns the actual continuous
representative on K and arbitrary measurable subsets of it.

## 4. A uniformly bounded pressure cancels the complete distributional force

For each n define the signed cumulative distribution

    W_n(t,x)=int s_n(d) 1_(x(t,d)<=x) P(dd).            (R7)

Lexicographic order is independent of t. All complete prefixes of
length n-1 contribute zero to R7, because m_n is even and its child
signs alternate. Inside the one remaining prefix, complete alternating
children contribute at most 1/N_n in absolute value, and the last
partial child contributes at most another 1/N_n. Hence

    |W_n(t,x)|<=2/N_n,
    D_x W_n=s_n m_s.                                  (R8)

The last equality is a spacetime distributional identity; the notation
on the right means the signed pushforward of s_n dt P.

Let

    B=2 sum_(n>=2)c_n/N_n<infinity,
    Q(t,x)=B+sum_(n>=2)c_n sin(k_n t)W_n(t,x).          (R9)

The series converges uniformly by R2 and R8, and 0<=Q<=2B. No derivative
of the infinitely oscillatory velocity is asserted to be a function
or a measure.

Set

    M_s=[[1,v],[v,v^2]]m_s.                           (R10)

The first row has zero interior divergence because x'=v. For the second
row use the finite sum v_N in R4. Its time derivative is

    A_N(t,d)=-sum_(2<=n<=N)c_n s_n sin(k_n t).

Along the ACTUAL path x(t,d), integration by parts gives

    int v_N[partial_t phi+v partial_x phi]dm_s
       =-int A_N phi dm_s                             (R11)

for compactly supported interior tests. This formula uses v_N times
the actual velocity v in the flux; no false finite-level path identity
is introduced. Uniform convergence v_N->v passes the left side to the
second row of M_s. On the other hand, the partial pressure Q_N satisfies

    D_x Q_N=-A_N m_s.                                 (R12)

Uniform convergence Q_N->Q therefore proves, in distributions,

    Div M_s+(0,D_x Q)=0.                              (R13)

This does not claim that either term on the left is separately a finite
measure. Their exact cancellation is the point of the construction.

## 5. Positive normal tensor and bounded-velocity moment realization

On D=(0,1) x (-1,1) set, for any fixed epsilon>0,

    M=M_s+[[epsilon,0],[0,Q]]dt dx.                    (R14)

Then M is a finite symmetric positive semidefinite matrix measure and

    Div M=0 in D.                                    (R15)

Its ac part is the moment tensor of mass epsilon at the equal mixture
of velocities +sqrt(Q/epsilon) and -sqrt(Q/epsilon). Thus M has a
positive phase-measure representation with all velocities bounded by
max(1,sqrt(2B/epsilon)). Its base measure is m_s+epsilon dt dx, and on
the singular part its conditional velocity is exactly R4.

If a globally finite normal tensor is desired, restrict to the closed
strip and extend by zero. The spatial boundary flux is bounded by 2B,
and the time boundary mass/momentum traces are finite because the
paths and v are continuous and bounded. This only creates finite
boundary measures and preserves zero interior divergence.

## 6. Consequence and limitation

Neither positive semidefiniteness in the measure sense, finite total
row-divergence, zero interior row-divergence, bounded velocity moments,
nor continuity of the singular conditional velocity implies a useful
power modulus on a positive portion of the singular base measure.
In particular a kinetic modulus that imposes positive spatial Holder
regularity at equal times cannot follow from these moment conditions.

The full original kinetic source/martingale equation is absent here.
There is no prescribed stable jump row and no native complementary
field or contact law. The example therefore does not exclude a native
source-specific modulus or the target Holder theorem. It precisely
blocks replacing that missing input by a theorem about the TOTAL
positive normal moment tensor alone.
