# The exact square partition leaves a finite-mark radial receiver cost

Date: 24 November 2026 UTC. Author: /root/current_transfer.
Identifier: **SFR38**.
Status: exact finite-dimensional receiving algebra, self-reconstructed;
independent audit requested. No enhanced stable reserve is asserted.

## 1. Scope and provenance

Use GEL38, transfer_gray_slot_entropy_energy_and_partition_law.md,
exact blob 65997730d16853fb949f4a887fbfaeafab1b2467, for a genuinely
available three-feature square partition on an actual native law.
The algebra here applies to any finite number n of nonnegative
features b=(b_1,...,b_n) with |b|^2=1, not only that construction.

The variational current is QSE37, exact
ffc8eb9089f566b50757e9585d72eb0c371b3139. Scalar independent receiving
relaxations are in QRR37 version 2,
e978ef57c3ccae83717a14998134b4a37c7ddf36.

The author and root independently derived the coupled vector-norm
minimization below. The reserve worker independently supplied the
equivalent spherical projection residual. These are shared algebraic
discoveries, not independent audits of this written version.

All observer outputs, source decisions and receiving marks remain
those of one original prior. In particular a receiving optimized
source is not an independently refitted Gaussian population.

## 2. Exact source and physical completion

Fix p in (0,1/4], m=2/p, k>=1, c=(k+1)/k. At the original source
let the canonical optimized vector be s, with r=b-s>=0. The
stationarity and material price are

    B_j s_j^(m-1)=k(b_j-s_j),  pi_j=2c k(b_j-s_j).

Put C_j=B_j s_j^m and J_sum=sum_j J_j. At one TRUE receiver write
b', s', B'_j, J'_j. Both b and b' have Euclidean norm one, and
0<=s'<=b' componentwise. Set d=b'-b and e=s'-s.

The full oriented native completion, divided by c, is exactly

    P_Q/c=(1-p)(J_sum'-J_sum)
        +p sum_j B'_j (s'_j)^m-p sum_j C_j
        -2k r.(s'-s)+k|d-e|^2.                      (S1)

All source and receiving slots occur in this formula. The literal
deterministic covariance copy has not been changed or used here.

## 3. Exact spherical projection of the native square

Let rho>=0 be a declared native-energy allowance and A=1+rho.
Completing a Euclidean square gives

    k|d-e|^2+rho k|d|^2
      =rho k/A |e|^2+k A|b'-(b+e/A)|^2.              (S2)

The vector

    t=b+e/A=(rho b+r+s')/A

is componentwise nonnegative. Minimization over the whole
nonnegative unit sphere therefore has the exact value

    min_(u>=0,|u|=1) |u-t|^2=(|t|-1)^2.              (S3)

At t=0 any nonnegative unit vector attains the minimum; otherwise
u=t/|t| does. The actual receiver need not attain this relaxed
minimum, and its additional constraint s'<=b' has not been used.

Thus S2 yields the genuine finite-mark lower bound

    k|d-e|^2+rho k|d|^2
      >=rho k/A |e|^2
            +k A(|b+e/A|-1)^2.                     (S4)

For rho=1 the additional term is
2k(|b+e/2|-1)^2, beyond the scalar QRR stiffness k|e|^2/2.
For rho=0 the radial term remains k(|b+e|-1)^2.

This is a finite-shift identity. A local quadratic expansion alone
must not be substituted for it.

## 4. The coupled vector-norm receiving relaxation

Add c rho k|b'-b|^2 to P_Q. In S1 allow a receiving source trial
x>=0 instead of the true s', and minimize over a receiving
nonnegative unit vector u. Expansion, using |b|=|u|=1 and r=b-s,
shows that the minimum over u is

    (1-p)(J_sum'-J_sum)
      +p sum_j B'_j x_j^m-p sum_j C_j
      +k(2+|x|^2-|s|^2)+2rho k
      -2k|x+r+rho b|.                               (S5)

Indeed the u-dependent term is
-2k u.(x+r+rho b), and its maximum scalar product is the displayed
norm. The vector in that norm is nonnegative.

Consequently the COMPLETE current has the lower bound

    P_Q+c rho k|b'-b|^2
      >=c inf_(x>=0) [the expression S5].            (S6)

Equivalently, S4 gives the same infimum by retaining

    (rho k/A)|x-s|^2
      +k A(|b+(x-s)/A|-1)^2

in the power receiving relaxation. The original linear term
-2k r.(x-s), original J_sum' and every B'_j remain. This is not
an independent scalar minimization in each slot: the radial norm
couples the slots.

At the zero mark x=s and u=b give value zero, and the infimum is
zero. To verify the lower assertion rather than only one trial,
the old fixed-source loss is convex in the native vector b.
Its tangent-plane inequality at b, plus rho k|u-b|^2, is nonnegative
before minimizing the auxiliary source. Thus no negative zero-mark
constant has been introduced.

The actual canonical relation also gives |s'|<=1. Restricting the
trial in S6 to x>=0, |x|<=1 is therefore another valid, stronger
lower relaxation. It is not legitimate to assume that the norm
minimizer u=(x+r+rho b)/|x+r+rho b| automatically satisfies x<=u.
Retaining that last constraint gives a further stronger problem.

## 5. What the radial term detects at finite shifts

Write e=tau b+e_perp with b.e_perp=0, and q=|e_perp|^2. The radial
remainder in S4 is exactly

    Rad_rho=k A[
        sqrt((1+tau/A)^2+q/A^2)-1]^2.                (S7)

For a pure parallel response e=tau b, the positivity of b+e/A
ensures 1+tau/A>=0, and

    Rad_rho=(k/A)tau^2.

Adding the first term in S4 gives exactly k tau^2: radial source
adaptation retains the FULL k stiffness, independent of rho.

For tau>=0, adding a perpendicular component only increases the
norm, so Rad_rho>=k tau^2/A.

For tau=-delta<0, assume 0<delta<=A/2 and
q<=A delta. Then

    |b+e/A|^2
       <=1-delta/A+delta^2/A^2<=1-delta/(2A),

and hence 1-|b+e/A|>=delta/(4A). Therefore

    Rad_rho>=k delta^2/(16A).                        (S8)

In particular, almost-parallel shrinking responses in this declared
range cannot remove the radial receiver cost.

Conversely, exact vanishing of the radial term on a shrinking
response requires the precise perpendicular compensation

    q=2A delta-delta^2.                              (S9)

For small delta this is of order delta, not delta^2. Near-vanishing
has the corresponding quantitative consequence obtained by
squaring the two-sided norm bound in S7. This identifies the
complementary source activation that any proposed countertest
must retain.

At a disjoint source b=e_i, the old other source components vanish,
so q=sum_(j!=i)(s'_j)^2. Then S9 explicitly requires other slots
to acquire optimized squared source mass when the active source
shrinks. This is a condition on the literal receiver sources,
not a claim that the cost of that activation has already been paid.

## 6. One cheap canonical-domain refinement

At b=e_i write s=s_i e_i with 0<=s_i<=1. Suppose rho>=1 and
the actual receiving source has x_i=s_i-delta, 0<=delta<=s_i,
and x_perp>=0. Retain the canonical restriction x<=u and |u|=1.

For fixed x, maximizing
u.((1+rho-s_i+x_i)e_i+x_perp)
under these constraints places u_perp=x_perp and
u_i=sqrt(1-|x_perp|^2). This follows from the scalar KKT condition:
the first coefficient is at least rho>=1, whereas the other
coefficients are x_j; all nonzero perpendicular lower bounds bind.
The feasible domain already requires |x|<=1.

Put ell=1-sqrt(1-|x_perp|^2). The exact minimum of the square part
of S1 plus rho k|u-b|^2 is then

    k(delta-ell)^2+2rho k ell >= k delta^2,            (S10)

because 0<=delta<=1<=rho and ell>=0. This shows that in this special
disjoint-source shrinking geometry, using perpendicular components
cannot lower the active radial penalty once canonical source
monotonicity is kept. It does not bound the full power term or
the positive/negative incoming Gaussian contribution.

The argument is stated only in this geometry. For general overlapping
sources, the constrained norm problem has componentwise lower-bound
active sets and needs its own analysis.

## 7. Current allocation and the remaining analytic obligation

On GEL38's new actual law, the extra native energy in S6 has history
cost at most

    c rho k[(1+L_epsilon)/(1+epsilon)](G0+2D).

Its coefficient must be added to, rather than identified with, the
separate material energy already paid in GEL38. The radial term is
a genuine part of the SAME receiving completion, so it is not also
available after a different allocation has already discarded it.

The next executable mathematical action is to analyze S5 at the
finite Gaussian mark scale on the almost-parallel rare-source
families, then on general exact square partitions. Equations
S7-S10 specify which complementary source changes can compensate
a shrinking source and which cannot.

Neither S4 nor S6 implies the desired full stable Fisher reserve.
The local pk-Fisher claim already has a binary partition obstruction
in the reserve worker's PLM38; this note does not contradict that
result. The full stable tails, actual rough row, literal covariance
copy and original source constraints still have to be controlled.

