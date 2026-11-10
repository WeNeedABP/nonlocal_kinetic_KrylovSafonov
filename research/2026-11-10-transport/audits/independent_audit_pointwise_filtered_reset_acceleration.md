# Independent audit of literal filtered-reset acceleration

Date: 2026-11-10 UTC. Auditor: /root/old_prior_current.
Abbreviation: **PFA-A**.
Result: **NO_GAP_FOUND** in the corrected v2 scope.

## 1. Exact object and correction during review

This audit binds the complete source

- notes/pointwise_filtered_reset_acceleration_and_receiver_collapse.md,
  36da1038718b26d65ff5dad1977973196bf6fbf5.

I read the complete v1 e6d2ed1a8291a0a5a17bfdfb7e84ebc80396e726,
reconstructed its main theorem and calibration, and requested the
explicit nonexplosion qualification now included in v2 Section 6.
The constant-M construction was unaffected. The preserved v1
path is identified in the source.

The optional time-dependent extension cannot be inferred merely
from finite integral delta(t)M(t): that permits an infinite
accumulation of nonvanishing resets. Version 2 correctly requires
an actual nonexplosive finite-rate interlacing, for example with
integral M(t)dt finite almost surely and its construction supplied.
I checked the exact v2 qualification.

The complete load-bearing predecessors were read and reconstructed:
CPB 9c264371414cff9e6206dfe9c9abb6c36147c00d;
RRP v2 af4902ae2fb3a7182a5275638cf8fa503bb8298c and my matching
audit 2bc2ff726f8528f99720c5a74737627548100c76.
CWF 41e902b8db9f8a77f6255e2abbb16c97e4156c9e supplies the same
receiving convention. No new occupation-density premise is used.

## 2. The raw-fold algebra includes both cusp cases and overshoots

Suppose first that W_v and W_y lie on the same open fold branch.
There H is affine with slope +1 or -1, so

    |W_y-W_v|=|H_y-H_v|.

Therefore

    (H_y-H_v)+|W_y-W_v|=2(H_y-H_v)_+.

This remains true for raw values outside [0,1], because the two
affine branches of min(W,1-W) extend to those values.

If W_v=1/2, the product branch condition permits both receiver
branches. Then H_v=1/2, H_y<=H_v and

    |W_y-W_v|=H_v-H_y,

so the left-hand side is zero. If instead W_y=1/2, the same
affine-branch equality applies and the height constraint is
exactly what bounds its positive increase by delta.

Thus the closed-branch convention in PFA2 is correct. In
particular, it is not the weaker condition of merely decreasing
the fold. The latter would permit a 0-to-1 raw field jump at
zero folded cost; the same-branch restriction excludes that
example.

Integrating the exact identity on the accepted receiver set
gives

    JH + J|Delta W| <= 2 delta rate(J) <= 2 delta M.

This is the full actual receiving kernel, whether unnormalized
or normalized. No velocity symmetry of J is needed.

## 3. Measurability, positivity, and actual finite interlacing

The acceptance set is Borel at every fixed classical j. Its
rho_R mass p_delta is Borel, and the normalized kernel is a
Borel probability kernel where p_delta>0, with zero kernel on
its complement.

If the incoming velocity lies in the interior of the receiver
ball and W_v differs from 1/2, continuity supplies a neighborhood
remaining on its branch with |H_y-H_v|<delta. The strictly
positive receiver density gives that neighborhood positive mass.
At the cusp every receiver passes the height and branch tests.
Thus the claimed pointwise positivity of p_delta is valid.

This does not yield a uniform lower acceptance probability.
Nor does normalizing a small set preserve a broad product
submeasure. Both distinctions are explicitly retained.

For every fixed finite M, an independent proposal clock has
finitely many events on the finite strip. At each event the
Borel reset kernel can be sampled, and the common base Hunt
family restarted from the true receiver. This is standard
finite interlacing within the actual families supplied by
RRP. The state and field determine the reset; the immutable
initial tag is not an input.

For the normalized version, no density bound of the kernel
by M rho_R is needed for this finite construction. Only its
total event rate at most M is used.

## 4. Uniform maximal moments: the base driver is the right object

Let B collect the actual EVEN BASE jumps along the new path,
with their zero symmetric-truncation drift. It excludes the
filtered reset jumps. Its predictable compensator remains
bounded by the same structural stable upper row, even though
the phase seen by that row depends on all earlier resets.

Split B at unit mark size. Its compensated small-jump part
has uniformly bounded quadratic-variation rate. Its large
part has a bounded rate and finite beta jump moment for
beta<min(1,sigma). The usual maximal beta estimate is
therefore uniform over the reset rate and feedback filter.
This argument does not require the full driver to have an
integrable first moment or to be an integrable martingale.

Between accepted resets, V changes exactly by the increments
of B. If S is the last accepted reset before t,

    V_t=Y_S+B_t-B_S,    |Y_S|<=R.

If there has been none, V_t=V_0+B_t. Hence

    sup_(t<=T)|V_t|
      <=max(|V_0|,R)+2 sup_(t<=T)|B_t|.

This proves PFA7. The point is that each added event replaces
the velocity by a bounded receiver; summing its possible
increments would give an unnecessarily rate-dependent bound.

Position is the time integral of V. Its maximal beta moment
is consequently uniform too. Applying the pointwise sharp
range envelope before exit, and the original global cutoff
bound times the actual exit probability, gives the displayed
overshoot first and second moments. The strict inequalities
between alpha and beta leave the required vanishing cutoff
powers. No filtered or base exiting receiver is removed.

Thus the uniformity in M of PFA8 is justified. Constants may
depend on the fixed receiving radius R and physical horizon.

## 5. The new clock pays the literal raw jumps

The complete new folded formula has the base folded loss
and the literal additional drift JH. Replace that latter
drift by the deterministic upper forcing 2 delta M, and add

    (2 delta M-JH)dt

to the increasing clock. The filter identity shows this
increment is nonnegative and dominates J|Delta W|dt.

The base pointwise loss still dominates c_lambda A_W dt.
It follows that the single clock satisfies exactly PFA9.
The finite reset's complete fold action has already been
included through JH; no cusp jump term is being dropped.

The terminal negative fold is bounded by the actual overshoot,
and its initial height by the initial binary deficit. Taking
expectations gives

    E K_T <=C_(T,R)(alpha+delta M T)+o_j(1).

The two nonnegative terms dominated by K are separately paid.
There is no Radon--Nikodym likelihood and no rate-dependent
maximal-moment constant hidden in this inequality.

The original pointwise equation pays |T W| by A_W and h_j.
The bounded even base row pays |L_(q^b)W| similarly. Finally,

    |JW|<=J|Delta W|.

Thus the complete raw drift variation on the actual new law
is controlled by the same clock. This verifies the step that
would fail if only a favorable folded drift had been checked.

## 6. Clipping and the full actual bracket

For each convex clipping function p_k, conditional or ordinary
Tanaka expectation gives

    E C_k(T) <= E p_k(W_T)+E TV(B^W),

after subtracting its nonnegative initial value. The actual
overshoot and raw variation therefore pay both clipping
compensators by C D+o_j(1), where D=alpha+delta M T.

These compensators contain the genuine reset remainders.
Their nonnegative base portions still dominate the paired
remainders needed to bound the centered clipped curvature,
because the EVEN base retains its structural lower bound.
Adding the nonsymmetric finite J does not subtract from
that domination.

The clipped drift variation follows from
dB^F=clip'(W)dB^W+dC_0-dC_1. Binary affinity gives the actual
near-bit error on the same law. To verify the full bracket,
use G=|F-I|, which is affine in F and bounded by one. Its
bounded-square identity yields

    E[M^F]_T
      <=E G_T+2E TV(B^F),

after dropping the favorable initial square. This pays the
entire actual bracket; it does not just pay its base part.
For the filtered jumps separately,

    (Delta f)^2<=|Delta f|<=|Delta W|,

which is also consistent with the direct clock payment.

The actual exit jump is included in the stopped process and
its optional square. First localizing the fixed-j, fixed-M
formulas is legitimate; the nonnegative clock bounds and
overshoot bounds then remove those localizations. No uniform
classical derivative norm is used.

## 7. The surviving unfiltered source and the spatial estimate

A single small even Student channel can be reserved beneath
the common base lower bound. At a live state with the same bit,

    K_even G_receiver
      =2 g_0(V)G+(1-2I)L_(K_even)f.

The last generator is bounded by a fixed multiple of A_f.
The new native estimates therefore prove PFA12 on the new
law, with no comparison to an old occupation.

For its product part,

    J_0 G_receiver
       =g_0(V)|theta_r(t,X)-I|,

by binary affinity. On |V|<=L, g_0(V)>=c L^(-m).
On the complement, the uniform beta moment gives occupation
at most C L^(-beta). This proves the displayed bound

    C[L^m D+L^(-beta)]+o_j(1).

The optimizer L=D^(-1/(m+beta)) gives the exponent
beta/(m+beta) in PFA13. The bounded postexit phase correction
vanishes in the original fixed-alpha classical limit.

This is a sublinear spatial fidelity rate. The note does not
silently substitute the earlier linear natural-Doob rate,
nor assert that the fast filtered receiver is a product source.

## 8. Finite concatenation and its exact boundary

A finite stopping-time policy among common RRP families can
be retained in the record and pasted using their strong
Markov continuations. At each instant it must stay within
the SAME original perturbation ball around q_fold and must
not use an unobserved initial tag.

The pointwise folded inequality then holds along the single
pasted path. Its integrated proof has one initial height,
one true terminal overshoot, and one accumulated clock.
There is no factor equal to the number of switches.

This assertion does not add the perturbation radius after
each switch. The cumulative-radius issue remains exactly
the one recorded in RRP-A. Nor is an infinite switching
limit being supplied.

For varying reset caps, v2 expressly retains an actual
nonexplosive interlacing premise. With that premise and a
deterministic bound for integral delta(t)M(t)dt, the same
localized clock calculation applies. A finite weighted
forcing integral alone is correctly declared insufficient.

## 9. Exact-PDE receiver-collapse calibration

With L_1 cos v=-kappa cos v and

    W_alpha(t,v)
       =2alpha^2-alpha^2 exp(kappa(t-T)) cos v,

direct differentiation gives

    partial_t W=-kappa alpha^2 exp(kappa(t-T)) cos v,
    L_1 W=+kappa alpha^2 exp(kappa(t-T)) cos v.

The full original equation holds exactly on the fixed
interval. Its range is between alpha^2 and 3alpha^2,
and its full velocity absolute curvature is O(alpha^2).
For sufficiently small alpha the raw fold is W everywhere.

At v=0 the filter is exactly

    1-cos y <= delta/[alpha^2 exp(kappa(t-T))].

Within the fixed receiver support [-1,1], quadratic comparison
of 1-cos y and y^2 shows that the accepted radius is at most

    C_T sqrt(delta/alpha^2).

Positivity and smoothness of the reference density at zero
give the matching order of its unnormalized acceptance mass.
The normalized second moment, and therefore its variance,
is at most C_T delta/alpha^2.

For M=alpha^(-2) and delta=alpha^3, the forcing cost is
delta M T=T alpha while this variance is O(alpha).
Thus a fast normalized accepted clock need not have a fixed
broad receiver or positive variance lower bound. This is a
pointwise calibration at the specified incoming state; it
does not claim that every actual state has that same receiver.

Cutting the bounded field off outside growing phase boxes
changes the interior equation only through the full velocity
tail, by O(alpha^2 R_j^(-sigma)). The local filter calculation
is unchanged. The example has a single near-zero bit and no
nontrivial two-anchor oscillation, as explicitly stated. It
is not a counterexample to the mathematical target.

## 10. Audit conclusion

The filtered finite-rate construction pays its literal raw
field jumps and full native work directly from the original
pointwise equation. The uniform-rate moment argument is
valid precisely because reset receivers stay in a fixed
bounded set. The receiver-collapse example is an exact
original-PDE calibration and establishes the claimed limit
of a broad-source inference.

After the explicit nonexplosion qualification incorporated
in v2, no remaining gap was found in this auxiliary scope.
No successful controlled coupling, product minorization,
same-prior copied current bound, or target resolution follows
from the theorem.

This audit was written and preserved through the functioning
GitHub connector during the local executor outage. No local
numerical execution is claimed.
