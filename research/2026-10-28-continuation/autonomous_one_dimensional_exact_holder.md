# Exact Holder estimate for autonomous coefficients in one spatial dimension

Date: 2026-10-28. Author: `/root/counter_new`.
Status: complete proper-class candidate; independent review requested.
Dependencies: the audited STF/STE/DSC/ROR/MRP/LSP reduction, TFS, NDF,
PVC and NMC. The new argument is the original-law killed-clock interface.

## ACH1. Exact statement and scope

Retain the complete authoritative problem in `../../launch_message.txt`,
set d=1, and add the sole coefficient hypothesis

    K(t,x,v,v+w)=k_0(x,v,w)

almost everywhere, for a Borel function with the original stable bounds
and increment evenness. The solution and source may depend on time.
Then the target's interior Euclidean Holder estimate holds with some
positive exponent and constant depending only on s,lambda,Lambda.

No position or velocity regularity of k_0, small contrast, angular
condition, or row-factor budget is assumed. The proof is qualitative;
it gives no numerical exponent. It does not resolve general measurable
time-dependent position-dependent coefficients, or autonomous
coefficients in dimensions above one.

Autonomy is NOT preserved literally by Galilean normalization. The
argument below retains the resulting affine coordinate and treats both
bounded and divergent normalized Galilean speeds.

## ACH2. Preserve the affine class only before the limits

Suppose the stated estimate fails at one fixed structural tuple. Use
the existing STF/STE sharp-failure construction and DSC initial tags.
Retain the original classical approximating sequences for each alpha.
After elapsed-time reversal and reflection of position, their literal
transport is X'=V and their actual coefficients have the form

    a_(alpha,j)(X+c_(alpha,j)t,V,w).                 (ACH2.1)

Here c is the normalized Galilean speed (with the sign absorbed in the
definition of a). Time shifts in ROR only translate the first argument
of a. Velocity translations, increment dilations, and deterministic
normalization preserve increment evenness and the stable bounds.

In ROR extend a outside its needed spatial-coordinate/velocity region
by the fixed even baseline. Do not introduce a separate physical-time
or position cutoff into the coefficient. The classical function still
uses ROR's growing compact cutoff and stopping. The original equation
and source identity are needed only on that stopping region. Exceptional
equation/source bases are paid by finite-interlacing phase absolute
continuity, as in TBI and XIH3; they need not be repaired in the
coefficient. Bad stable/even sections of the autonomous representative
can be repaired in its `(x,v,w)` variables. Thus this extension retains
(ACH2.1) and ROR's vanishing classical generator residual.

Replace only sufficiently small increments by the fixed baseline, after
choosing the individual compact Hessian norm. Construct the resulting
actual law by additive small stable noise and finite measurable
interlacing. At this finite stage the full phase family is strong
Markov; equivalently `(Y,V)`, with Y=X+ct and Y'=c+V, is an autonomous
strong Markov family. No such assertion is made after a weak limit.

As in XIH4, separate the ONE fixed finite even channel
`J(w)=a(1+|w|)^(-1-sigma)` before taking any limit. Retain its count
jointly in ROR's martingale passage. Its fixed augmented generator and
bounded no-count likelihood identify the residual limit Q_alpha as
the weak limit of the corresponding finite-stage residual laws
Q_(alpha,j). Every Q_(alpha,j) still has (ACH2.1), now with stable lower
constant lambda/2. XIH's marked-channel argument does not use position
independence; only its later NDF application does. The same count
argument is therefore available here without alteration.

LSP now gives, along alpha decreasing to zero, an actual conservative
limiting law Q with positive binary initial tag I and a Borel function
chi such that

    I=chi(t,X_t)             for dt times Q almost every point. (ACH2.2)

The limiting velocity is cadlag, has no continuous martingale part,
zero symmetric-truncation drift, and an actual predictable even jump
compensator with fixed positive stable lower and upper bounds. Both
initial tags obey these same bounds. Construct on, for example, the
fixed horizon [0,10].

Here is the needed diagonal, explicitly. In a metric for weak laws on
the tagged path space choose j(alpha) so that

    distance(Q_(alpha,j(alpha)),Q_alpha) ->0.

Then the RAW finite-stage residual laws Q_n:=Q_(alpha,j(alpha)) converge
to the SAME exact-tag law Q. They retain a coefficient `a_n(X+c_n t,V,w)`
and their original Markov family. Pass to a subsequence such that either
`c_n -> c in R` or `|c_n| -> infinity`. All smoothing estimates below
are proved for these raw laws and transferred to Q. Neither a Markov
property nor the affine coefficient form is asserted for Q_alpha or Q.

## ACH3. Common interior starts and the actual tube fact

Fix the deterministic interior time t0=1 and write elapsed future time
as t, so the paths below are `X_(t0+t),V_(t0+t)`. Absorb `c_n t0` into
the first argument of a_n. At a deterministic time the actual velocity
has no jump almost surely, by its compensator with time factor dt.
Hence phase evaluation at t0 passes under tagged Skorokhod convergence.

TFS gives full phase support under EACH positive initial tag at t0.
For any prescribed center `(0,v_*)`, choose an open rectangular phase
box B around it, with both side radii less than 1/100, whose boundary
has zero mass under both tagged limiting marginals. Such radii exist
because there are at most countably many atoms in each coordinate
marginal. Both restricted tagged submeasures

    Q^i=1_(I=i, Z_(t0) in B) Q,       i=0,1,

have positive mass. The corresponding raw submeasures Q_n^i converge
to them. The future raw law, conditional on its state at t0, still uses
the same finite-stage Markov family. The limiting submeasures retain
the actual stable characteristics after t0 and the exact label (ACH2.2).

We will use the following consequence of NDF4 also for these limiting
submeasures. A prescribed Lipschitz velocity center curve, starting
within a sufficiently small initial phase box, has a positive actual
probability of any fixed narrow uniform tube. Its proof uses only the
conditional stable upper maximal estimate and finitely many original
selected receiver jumps. After each selected jump the same conditional
maximal estimate controls the remainder of that block. No Markov
continuation is needed for this tube assertion. It therefore applies
to the possibly non-Markov predictable limiting law. If necessary,
restrict the positive initial submeasure to a still smaller phase box;
one fixed center then works for every state in that box.

In particular, within an open velocity slab, a piecewise linear center
can start at the given velocity, change during a short initial segment,
and then remain almost constant. Its integral can be prescribed at any
value whose average speed lies strictly inside that slab. The initial
segment can be chosen short enough to preserve this strict margin.
Narrow tubes give positive probability to every open neighborhood of
the resulting position or arrival time.

## ACH4. Bounded c: choose continuity levels for the killed arrival law

Suppose c_n -> c. In ACH3 take `v_*=1-c`. Then the limiting initial
clock speed W_0=c+V_0 is within 1/100 of 1, and the same holds with
an error less than 1/50 for W_(n,0)=c_n+V_(n,0), eventually.
Set

    Y_t=X_t+ct,       Y_(n,t)=X_(n,t)+c_n t,
    H=(1,11/10),      J=(3/4,3/2).

Choose slab endpoints from

    m in (1/4,1/3),       M in (2,3).                  (ACH4.1)

We now justify a deterministic choice for which killed arrival measures
converge at almost every y in H. For an unrestricted limiting path let
tau_y be the first time in [0,6] at which Y reaches y, with infinity if
there is no such time. This functional does not depend on m or M.
At finite tau_y take the supremum and infimum of c+V on [0,tau_y].
For each fixed y their distributions have at most countably many atoms.
Fubini in y and the endpoint parameters therefore supplies a pair
(m,M) in (ACH4.1) for which, under BOTH finite tagged submeasures,

    Q^i(tau_y<infinity, sup_(r<=tau_y)(c+V_r)=M)=0,
    Q^i(tau_y<infinity, inf_(r<=tau_y)(c+V_r)=m)=0     (ACH4.2)

for almost every y in H. Also exclude planes y that equal Y_6 or the
value of Y at a velocity jump with positive probability. These planes
are null in Lebesgue measure: pathwise there is one terminal value and
only countably many velocity jumps. All selections concern the finite
sum of the two tagged measures, so one choice serves both.

For the chosen endpoints, kill when c_n+V_n exits (m,M), and retain
arrival at y only before killing. Any retained arrival occurs before
time `(11/10+1/100)/(1/4)<5`, so it lies strictly inside [0,6]. The
same bound holds for the limiting retained law. Thus there is no
extra hard physical-time truncation of its arrival distribution.

Under a Skorokhod representation, X_n converges uniformly to X and
V_n converges in J1 to V; c_n converges to c. Fix a plane satisfying
the preceding exclusions. On a surviving limiting path, (ACH4.2)
gives strict compact margins from the speed endpoints through tau_y.
There is no velocity jump at tau_y. Those margins continue a short
distance afterwards. Matched J1 velocities therefore keep the raw
paths in the slab there, and uniform Y convergence gives convergence
of their strictly increasing inverse arrival times.

For completeness, survival cannot appear only in the approximants.
If a subsequence survives with arrivals tau_n, extract tau_n -> tau
in the compact interval [0,5]. On each prefix before tau_n its clock
has slopes in (m,M). Uniform convergence consequently gives

    m(t-s) <=Y_t-Y_s<=M(t-s),       0<=s<t<tau,
    Y_tau=y.

Thus tau is the unrestricted first hit tau_y, and c+V lies in [m,M]
on its prefix (use cadlag paths after the almost-everywhere derivative
statement). There is no velocity jump at tau_y, so the assertion also
holds at its endpoint. A failure of strict limiting survival would
force one of the equalities in (ACH4.2), already excluded. This proves
convergence of the killed arrival indicator and of its retained arrival
time for Q-almost every path. Notice that no continuity of unrestricted
first hitting on already killed paths was assumed.

Bounded convergence now gives weak convergence of the two killed
arrival-time submeasures for almost every y in H.

## ACH5. Bounded c: Fourier density, label transfer and overlap

Before killing, use y as time in the RAW law. Its velocity W=c_n+V
has increment kernel

    ell_n(y,W,w)=a_n(y,W-c_n,w)/W,

with stable bounds lambda/(2M),Lambda/m. Its physical arrival clock
has derivative 1/W. It is a consistent Markov family in y, since its
coefficient has no dependence on the accumulated physical arrival time.
PVC applies to every initial phase mixture in B. The elapsed spatial
clock before plane y in H is at least `1-1/100`. Hence each raw killed
arrival-time submeasure has a common stretched-exponential Fourier
bound, integrable against every polynomial, independently of n.
The weak convergence in ACH4 gives a smooth nonnegative density
`g_i^y(t)` for the corresponding limiting submeasure, for almost every y.

Transfer the exact label to these planes as follows. For almost every
limiting path its failure times in (ACH2.2) form a Lebesgue-null set.
On an alive prefix the map t -> Y_t is bi-Lipschitz, with slopes
between m and M. It sends that null set to a null set of planes.
Fubini therefore gives, for almost every y in H,

    I=chi(t0+tau_y, y-c tau_y)

under each retained tagged arrival law. Thus their densities are
mutually singular: `g_0^y(t) g_1^y(t)=0` for almost every t.

Both retained arrival-time laws have full support on the SAME interval
J. Indeed, for y in H, initial |X_0|<1/100 and t in J, the required
average clock speed `(y-X_0)/t` lies strictly between m and M, with
uniform margins. Starting speeds are close to 1. ACH3 constructs a
positive tube staying inside the slab whose clock crosses y in any
prescribed neighborhood of t. If necessary use a smaller positive
initial box for each tag. This proves the support assertion without
using a Markov property of the limiting law.

Choose one plane y satisfying all the full-measure assertions. A
continuous nonnegative density with full support on J has an open
dense positivity set in J. The two positivity sets intersect, which
contradicts their almost-everywhere segregation. The bounded-c
alternative is impossible.

## ACH6. Divergent c: passage to exact confined fixed-time marginals

Suppose |c_n| -> infinity. In ACH3 take v_*=0. Choose a radius

    R in (4,5)

such that, under both restricted limiting tagged submeasures,

    Q^i(sup_(0<=r<=t)|V_r|=R)=0                     (ACH6.1)

for almost every t in J=(3/4,3/2). Fubini over R and t gives such a
choice. The actual velocity also has no jump at any fixed deterministic
t, so for almost every t both assertions hold simultaneously.

Kill the raw law on leaving |V|<R. Its scaled spatial clock is

    Z_(n,u)=u+X_(n,u)/c_n,

strictly increasing before killing, since |c_n|>=2R eventually. At a
fixed clock plane z=t in J, let tau_n(t) be the retained inverse and
put `A_(n,t)=c_n tau_n(t)-c_n t=-X_(n,tau_n(t))`.
NMC3 gives a scalar additive functional with derivative

    f_(c_n)(v)=-c_n v/(c_n+v)

and stable kernel factor c_n/(c_n+v). The derivative bounds and stable
constants are uniform in n on |v|<R. Its initial clock is X_(n,0)/c_n,
so elapsed clock time at z=t is bounded below, uniformly in n and
the initial phase box. NMC therefore gives a common smooth-density
Fourier bound for the killed arrival-position submeasure.

Here is a direct limit argument, avoiding any unproved convergence of
first-exit stopping times. Every retained arrival satisfies the inverse
equation and the deterministic NMC4 estimate

    |tau_n(t)-t|<=epsilon_n,       epsilon_n ->0,      (ACH6.2)

uniformly on the initial compact and t in J. The same estimate applies
to the artificial inverse obtained by freezing position at the exit.
Fix t for which (ACH6.1) holds and V is continuous at t. Under the
Skorokhod representation, let `H_t=sup_(r<=t)|V_r|`.

If H_t<R, right continuity gives a short extra interval through
t+delta with a strict velocity margin. J1 convergence keeps the raw
path inside the slab through that interval. Its inverse arrival exists,
is retained, and converges to t by (ACH6.2).

If H_t>R, continuity at t guarantees a time strictly before t with
|V|>R. J1 convergence forces raw exit before t-delta for some positive
delta, eventually. A retained arrival would then contradict (ACH6.2).
It is therefore absent. The equality case has zero measure by (ACH6.1).
Uniform convergence of X_n and continuity of X now show that the raw
killed arrival-position measures converge weakly to EXACTLY

    nu_i(t,dx)
       =E_Q[1_(I=i,Z_(t0) in B)
                    1_(sup_(0<=r<=t)|V_(t0+r)|<R)
                    delta_(X_(t0+t))(dx)].           (ACH6.3)

This identifies the confined marginal of the actual limiting law;
there is no arbitrary limiting stop variable. Passing the uniform
Fourier bound proves that nu_i(t,.) has a smooth nonnegative density
for almost every t in J.

## ACH7. Divergent c: confined overlap contradicts the label

The confined submeasures (ACH6.3) inherit (ACH2.2), so their spatial
densities are mutually singular for almost every t in J. Each has
full support on the COMMON spatial interval (-1,1): from the initial
small box around (0,0), a piecewise linear velocity center staying
strictly inside (-R,R) can have any prescribed integral x-X_0 with
x in (-1,1) at time t in J. The required average magnitude is less
than `(1+1/100)/(3/4)<2<R`. The actual tube fact in ACH3 gives positive
mass in every open target interval while retaining the strict slab
constraint for the entire prefix.

At a time where density, segregation, and (ACH6.1) all hold, two smooth
nonnegative densities therefore have open dense positivity sets in
(-1,1). Their intersection again contradicts segregation. This excludes
the divergent-c alternative, for either sign of c_n.

## ACH8. Conclusion and dependency boundary

Both extended-real subsequence alternatives are impossible. Thus the
autonomous one-dimensional sharp-failure family cannot exist. The
already audited STF/STE same-time-to-temporal bridge returns the exact
target's interior Euclidean Holder estimate with structural constants,
under the extra hypothesis in ACH1.

The only smoothing used after killing is obtained from finite-stage
Markov laws and then passed to their designated actual-law limit.
The limiting support proof uses actual predictable stable production,
not a Markov selection. The argument requires no full phase absolute
continuity, and no regularity of the original autonomous coefficient.
It does require the one-dimensional positive scalar spatial clock in
the bounded-c alternative. General time-dependent position-dependent
kernels and higher-dimensional autonomous kernels remain outside this
theorem.

Principal local sources:

- `position_independent_exact_holder.md`, especially its marked-channel
  and classical-null-set interfaces, audited at
  `94d5aba1342b871016686e06c4137afea11b685e`;
- `coupling_autonomous_positive_velocity_clock.md`, blob
  `dc9eb88acb4c9dba1cd16ea43dfc93d147018c20`;
- `coupling_uniform_monotone_clock_fourier.md`, blob
  `db9175d0ba259229fdaa425545e58a6cedceeec8`;
- their audit `coupling_scalar_clock_counter_audit.md`;
- `coupling_nonlocal_doblin_fourier.md`, NDF2 and NDF4;
- `../../limiting_spatial_label_partition_20261027a.md` and
  `../2026-10-28-window/tagged_full_support_dense_covariance_degeneracy.md`.
