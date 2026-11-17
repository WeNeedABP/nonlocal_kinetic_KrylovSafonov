# True receiving debits from conditional copies and a fixed ratio floor

Date: 2026-11-17 UTC. Author: `/root/receiving_exit`.
Identifier: **CPH28**, version 1.
Status: proposed exact receiving lemma and weighted SGC interface;
independent audit requested. The intermediate covariance-age band is
still unpaid. No unrestricted Holder conclusion is claimed.

The new estimate confines the true receiver to one coordinate and
uses the other ordinary coordinates through their Hellinger affinity.
A fixed, explicitly declared mixture of the two original conditional
laws bounds the likelihood ratio globally. Consequently no lower
local mass, density of the phase law, receiver moment, or clipping of
overshoots is needed. This is a new augmented immutable prior, fixed
before any observation; it is not a refit of the posterior of the
original bit. The original rows, their physical marks, and every true
removal remain in the construction.

## 1. One-copy data and the fixed augmented prior

Let the original immutable bit have probabilities pi_0,pi_1>0.
Conditional ONLY on that original initial bit, let nu_i(s) be the
finite alive phase measure of one actual even-row kinetic law. Its
initial mass is one and its later mass is at most one. The path is
stopped by one declared adapted rule; its true receiving measure is
kappa_i(ds,dz). It may include gray, direct-flip, and box exits,
continuous exits, and deterministic-time non-jump removal atoms.
There is no conditioning on future survival. The original physical
row may retain latent history and satisfies the fixed bounds

    lambda <= q_s(w)=q_s(-w) <= Lambda.

Fix epsilon in (0,1), n_epsilon=1+2epsilon, and define

    Q_i(s)=[(1+epsilon)nu_i(s)+epsilon nu_(1-i)(s)]/n_epsilon,
    Xi_i=[(1+epsilon)kappa_i+epsilon kappa_(1-i)]/n_epsilon.
                                                               (CPH1)

These are actual finite measures. To realize Q_i, first fix a new
immutable group bit J=i. With probabilities (1+epsilon)/n_epsilon
and epsilon/n_epsilon choose respectively the original path law
conditional on original bit i or 1-i, and retain its original stop.
Give J its fixed initial probabilities pi_i. Then, conditional ONLY
on J=i, draw k independent copies of that mixture path law.

Every original path still uses its exact original row. The latent
mixture, and its conditional row if a conditional representation is
desired, retain the same evenness and interval [lambda,Lambda]. No
generator approximation or change of the original paths is involved.
The new group bit differs from the original bit with probability of
order epsilon; this declared change is paid at the faces below.

The joint process is killed at the first of its k individual stops.
At a deterministic non-atomic time its joint color measures are

    Pi_i(s)=pi_i Q_i(s)^(tensor k).                         (CPH2)

All factors are UNNORMALIZED finite alive measures. Their product
already includes joint survival. No division by a live mass occurs.
The fixed denominator n_epsilon in CPH1 belongs to the initial
mixture and is not an evolving normalization.

## 2. Gaussian observation and the global ratio bound

At time s<T use one positive definite Gaussian covariance C_(s,T)
in each block, independently across the blocks. Let

    q_i(y)=Q_i(s)*g_C(y),
    A_epsilon(s,T)=integral sqrt(q_0 q_1),
    p_i(y_1,...,y_k)=pi_i product_(ell=1)^k q_i(y_ell).
                                                               (CPH3)

Write u=p_1/(p_0+p_1), and let

    B_k=integral p_0 p_1/(p_0+p_1).                         (CPH4)

If the original alive measure is nonzero, Gaussian convolution is
strictly positive. CPH1 gives the POINTWISE ratio bounds

    epsilon/(1+epsilon) <= q_1/q_0
                           <= (1+epsilon)/epsilon.         (CPH5)

They hold everywhere, independently of C, the phase support, and
the total live mass. The same bounds hold after any common linear
partial deletion of the original two colors. If both original
alive colors vanish, all relevant quantities vanish and the
identities are read by continuity.

The density q_i in CPH3 is a Gaussian convolution; it is not the
physical row q_s(w). The physical row is never replaced by q_i.

## 3. One true receiving coordinate

Consider a removal in block j at a time without a removal atom.
Conditional on group bit i, its exact joint receiving measure is

    Xi_i(ds,dz_j) tensor product_(ell!=j) Q_i(s,dz_ell).
                                                               (CPH6)

The factorization concerns the other ORDINARY alive copies, under
their original fixed conditional product law. The receiving copy
itself is not replaced by an ordinary copy.

Let D_j be its exact Brier debit, using the SAME posterior u of
CPH3 and the Gaussian noise at each true receiver. Then

    dD_j <= sqrt(pi_0 pi_1) M_epsilon A_epsilon^(k-1)
                         [d|Xi_0|+d|Xi_1|],
    M_epsilon=sqrt((1+epsilon)/epsilon).                    (CPH7)

Here |Xi_i| denotes the physical-time mass marginal of the true
receiving measure. The estimate applies to any nonnegative selected
part of that measure, including exactly the SGC small-jump selection
|Delta V|<=b(T-s)^(1/sigma), with its true overshoots, and continuous
removals. The selection is made before applying the bound.

Proof. For the group-zero receiver, set r=p_1/p_0. The elementary
inequality

    [r/(1+r)]^2 <= sqrt(r),    r>=0,

gives, after multiplying by pi_0 and integrating its exact receiving
law,

    D_(j,0) <= sqrt(pi_0 pi_1)
       integral Xi_0(ds,dz) integral g_C(y-z)sqrt(q_1(y)/q_0(y))dy
       times product_(ell!=j) integral sqrt(q_0 q_1).

Every factor other than j is exactly A_epsilon. The receiving
factor is at most M_epsilon |Xi_0| by CPH5. The group-one receiver
has the same bound with the two colors interchanged. This proves
CPH7. No receiving-posterior refit, ordinary/receiver comparison,
or receiver density assertion enters the proof.

For unequal block covariances the identical proof gives the product
of the other block affinities, with the same global M_epsilon. Thus
CPH7 is not restricted to diagonal covariance allocation. Any use
with a changing allocation must also pay its actual copy derivative.

## 4. Time atoms and literal product deletion

At a deterministic non-jump removal atom, write Q_i^- and Q_i^+
for the one-copy pre- and post-removal measures. Then

    (Q_i^-)^(tensor k)-(Q_i^+)^(tensor k)
      =sum_(j=1)^k (Q_i^+)^(tensor(j-1)) tensor
         (Q_i^- - Q_i^+) tensor (Q_i^-)^(tensor(k-j)).       (CPH8)

This is also the literal partition of the jointly removed paths
according to the first coordinate index that is removed at that
time. Each coordinate keeps its actual receiving phase; no receiver
is placed at a sender or at another coordinate's phase.

To compute the exact Brier loss, delete coordinate 1, then 2, and
so on. During the j-th segment use

    Q_i^theta=(1-theta)Q_i^-+theta Q_i^+,   0<=theta<=1,

in coordinate j, with the preceding coordinates at their post
values and the following coordinates at their pre values. The
Brier first variation along this monotone path integrates to the
EXACT difference between the original pre- and post-atom Brier
risks. Brier is differentiable on each positive Gaussian segment;
zero endpoint cases follow by monotone approximation. An arbitrary
straight segment in the full joint density is not needed.

Since the same original two-color deletion is applied in CPH1,
CPH5 holds throughout every segment. Other-coordinate affinities
are either their pre or post values. Both color densities decrease
under deletion, so a post affinity is at most its pre affinity.
Consequently the complete atom satisfies

    D_atom <= k sqrt(pi_0 pi_1) M_epsilon (A_epsilon^-)^(k-1)
                        [|Xi_0|+|Xi_1|]({s}).              (CPH9)

The phase process has no deterministic-time nonzero jump under its
dt Levy compensator. Continuous gray hits, deterministic removal
times, and box hits can nevertheless create the atoms covered here.
The proof does not infer their absence from the lack of a continuous
velocity martingale.

## 5. The exact weighted SGC criterion

Use SGC27's covariance

    C_(s,T)=2theta integral_s^T (T-u)^((2-sigma)/sigma)
                                      L_u L_u^T du,
    R=(T-s)^(1/sigma),       L_s=(-s Id,Id)^T.

The physical k-copy process is a BLOCK-AXIS kinetic jump system.
In each block the original even row and the exact Gaussian small
ball calculation of SGC apply. No isotropic stable row in kd
dimensions is assumed. Summing the k block inequalities gives

    dB_k >= -k Gamma B_k/(T-s) ds-dD_small-dD_cont.          (CPH10)

Large killed jumps are already paid by their sender terms in the
SGC calculation. They are not counted again in D_small or D_cont.
Every remaining true sink is kept, including the padded mixture's
sink inherited from both original colors. Applying CPH7 and CPH9,
with the exact integrating factor, gives

    B_k(0,T)/T^(k Gamma)
       <= r_f^(-k Gamma) B_k(T-r_f,T)
          +k sqrt(pi_0 pi_1) M_epsilon
             integral_(0,T-r_f] (T-s)^(-k Gamma)
                      (A_epsilon^-(s,T))^(k-1) dJ(s),      (CPH11)

where J is the sum of the relevant true SMALL/CONTINUOUS marginals
of Xi_0 and Xi_1. At non-atomic times the minus sign may be omitted.
Equation CPH11 is the promised weighted criterion. Replacing its
weight by r_f^(-k Gamma) loses useful information and is not part
of the statement.

More generally, with different block covariances, each selected
receiver carries the product of the other block affinities. The
copy generators and physical Fisher payments must then be checked
for that actual covariance family. Merely assigning fine covariance
to helper copies does not remove their copy derivative or their
contribution to the coarse face.

## 6. Coarse and fine faces of this declared mixture

For the same compact positive original initial color cores used by
SGC, and coarse C_(0,T) in a fixed compact positive definite set,
the original conditional Gaussian densities have uniform positive
lower bounds on a fixed output ball. CPH1 retains at least one
third of each corresponding original conditional density when
epsilon<=1. Integrating on the product output ball therefore gives

    B_k(0,T) >= c_0^k c_1,                                (CPH12)

with structural c_0,c_1>0 independent of epsilon and k. The fixed
pi_i remain in c_1. The deterioration with k is explicit.

At a genuine gray-stopped fine face where the original one-copy
Brier risk is at most b_f, the normalized mixture changes its two
densities by total L1 norm at most C epsilon. Brier's first
variations are between zero and one, so its two-color Brier risk
is at most b_f+C epsilon. Cauchy--Schwarz gives

    A_epsilon^2 <= (integral(q_0+q_1))
                         integral q_0q_1/(q_0+q_1)
                     <= C(b_f+epsilon).                    (CPH13)

The fixed original pi_i can be moved between the conditional and
unnormalized Brier expressions at costs depending only on their
fixed positive lower bound. Also pointwise ab/(a+b)<=sqrt(ab)/2,
so

    B_k(T-r_f,T) <= sqrt(pi_0 pi_1) A_epsilon^k/2
                      <= C [C(b_f+epsilon)]^(k/2).         (CPH14)

In the SGC native good-set application b_f=C alpha+o_j(1).
The extra epsilon is indispensable: the augmented group bit has a
declared wrong-original-color fraction of that order. No assertion
of an unchanged original posterior is made.

The limits retain the native order. For each fixed alpha, k,
epsilon, and positive observation floor, first remove the classical
j error and true box error. CPH7 is uniform in receiver position,
so a vanishing box mass remains vanishing even for expanding boxes.
Only then may alpha tend to zero with declared k and epsilon.

## 7. What remains unpaid: the intermediate age band

The lemma removes the old local denominator gate for this augmented
conditional product. It does not automatically make CPH11 small.

Write the native gray threshold as delta=alpha u, with u tending
to infinity. The established gray mass bound is C/u, whereas the
guaranteed sharp good-set separation is only

    h >= c exp(-C u).                                      (CPH15)

At ages bounded below by a FIXED positive number, the integrating
weight in CPH11 is bounded by a constant depending on k, so for
fixed k the gray mass C/u tends to zero. At genuinely fine ages
R much smaller than h, the ordinary alive affinity is exponentially
small in (h/R)^2, up to the paid wrong-color mass and epsilon.
CPH7 can make that deep fine-band receiving contribution very small.

The uncontrolled band lies between a structural age and the age
of order h^sigma. Near the latter scale the actual integrating
factor can be of order exp(C Gamma k u). The available mass
estimate C/u has no compensating exponential factor. Assigning
the helper affinity only its bound by one leaves that exact gap.
Even the unfiltered original-law classifier estimate of order
u^(-1/2) for affinity at a nearby sufficiently fine scale produces
a factor u^(-(k-1)/2), whose logarithm has size k log u rather
than k u. Increasing k alone does not repair this comparison.

This is a diagnosis of what the PRESENT estimates fail to prove,
not an example realizing worst-case exit timing or a lower bound
on the true debit. A time-dependent gray threshold may reduce early
exit mass, but its narrowing also removes a true population. Its
receiving debit must be included at the narrowing time; a simultaneous
deletion cannot simply be assigned the final posterior. Section 4
provides the exact deletion formula if that route is pursued.

The next concrete task is an estimate for the ACTUAL weighted
measure in CPH11 in this intermediate band, or a covariance/time
allocation whose full physical and copy current genuinely avoids
that band. A small total exit mass, a fine-only Hellinger bound, or
an endpoint closeness estimate is not that estimate.

## Sources and audit packet

- SGC27 v2, `audit_pressure_gaussian_joint_cutoff_clock_and_small_gray_gate.md`,
  blob `c7d805706ca3e8d5ef6f011b11ea43845c3a13bf`: the same-law
  full physical/true-sink cancellation and Gaussian clock.
- GEC27 v1, `audit_pressure_gaussian_exact_score_clock_and_averaged_gray_exits.md`,
  blob `7adf0764a24d1fc4ee58d9aa92308c91dd8d2b50`: exact native
  true-stop, compact coarse-core, and sharp good-set inputs.
- GRD27 v1, `audit_pressure_gray_receiving_posterior_refit_and_denominator_gate.md`,
  blob `c8bc647796d48f2f3ba0612e2eca07560d3cfd91`: the original
  receiving-posterior denominator obstruction being addressed.
- MAG28 v1, `product_majority_native_budget_and_sharp_modulus_tradeoff.md`,
  blob `5fca5f6b5f4b78c983b47342c5efaa8230b522d4`: fixed common-bit
  conditional products and the distinction from evolving live masses.

The receiving factorization, fixed symmetric color mixture, and
coordinatewise atomic secant proof were derived here. The independent
audit should check the augmented-prior scope, all normalization factors,
literal time-atomic product removal, and the unweakened integrating
weight. The unrestricted target remains open.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
