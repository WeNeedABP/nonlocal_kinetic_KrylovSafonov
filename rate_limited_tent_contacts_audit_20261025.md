# Whole review of the rate-limited tent contact probe

Reviewer: `/root/backward_coupling`. Date: 2026-10-25.

Complete frozen candidate:
`rate_limited_tent_contacts_20261025.md`, Git blob
`47bdcd7a2de7d608fcf5d8e9b4b50af1d1fa76e4`.

**Verdict: NO_GAP_FOUND for RTC1–RTC4 in the stated d1, sigma<1,
actual-controlled-law scope.** This establishes the explicit affine contact
strip and its nonvanishing projected source mass. It is a positive benchmark
for the rate-limited value, not a general obstacle construction, contact-set
coverage theorem, ABP estimate, or solution of the Holder target.

## Provenance and scope

I read and reconstructed the entire candidate, including every branch of the
barrier and the predictable boundary argument. I authored an earlier causal
concave tent obstruction but did not author this rate-limited construction.
The earlier mechanism was visible context; no part of it is used as a theorem
in this review. The present verdict is a separate written mathematical audit,
not formal verification or an external expert certification.

## A1 — Obstacle profiles and nonempty actual-law class

Even convolution of the compact tent preserves its affine pieces exactly
away from the tip and outer corners, because the mollifier has zero first
moment. On `[-4a,-3a]` the unrounded tent lies between3/4 and13/16, and this
fixed interval stays away from all corners for large n. The uniform velocity
Lipschitz bound and bound by one are preserved.

The spatial bump specifications are compatible: its value and derivative
at15/16 are epsilon and -1, so it can continue smoothly decreasing while
remaining at most epsilon to the right; the peak can be rounded before1/8.
On the halfline nx>1/8, the condition phi(nx)>epsilon forces the displayed
linear segment. The time cutoff is nonnegative, at most one, and
nondecreasing. Its possibly large derivative after choosing T_0 has a
favorable sign and does not enter the velocity Lipschitz constant.

Constant stable processes make the controlled actual-law class nonempty.
The pointwise supremum of expected rewards is well-defined and lies between
the obstacle and one by immediate stopping and bounded rewards. No measurable
selection of an optimizer, construction for every Borel coefficient, or
regularity of the resulting value is used in the contact proof.

## A2 — The upper stable bound pays every velocity jump

For a bounded velocity-Lipschitz function taking values in[0,1], the absolute
jump integral is at most
`2Lambda[K/(1-sigma)+1/sigma]`: use K|w| below unit size and one above.
This bound requires sigma<1 and is uniform in the base point, n, and any
symmetric lower jump cutoff. The min and max operations in B_n retain a
common velocity Lipschitz constant.

On a strict obstacle branch below the cap and above the floor, v<-a because
the floor is already at least one for v>=-a. Also u>epsilon, so the spatial
slope is exactly -1. The transport calculation is
`Tu=eta' phi psi_n-nv eta psi_n>=na eta psi_n>=na u>=na epsilon`.
The last inequality uses phi<=1. This dominates the absolute collision
bound for the stated n. The floor branch has transport derivative C>C_0.
The cap is a global velocity maximum, so its collision is nonpositive and
its constant transport derivative is zero.

At a floor/obstacle tie below one, both continuous transport derivatives
satisfy the same lower bound. At a cap tie, collision is nonpositive and
all active continuous derivatives are nonnegative. Thus the min/max chain
rule gives the required inequality on the continuous part of an actual
path even if that path lies on an interface for positive time. It is not
necessary to assert a generic spacetime-a.e. inequality on a singular path.

For sigma<1, the small velocity jumps have finite expected total variation;
the finitely many large jumps have finite pathwise variation on compact
intervals. Zero symmetric drift and evenness leave no extra continuous
velocity drift. Lipschitz composition therefore has its continuous transport
part and the exact sum of jump differences. The latter has finite expected
absolute variation by the preceding min(K|w|,1) bound, even though the full
velocity may have infinite first moment. The active obstacle branch also
has bounded velocity support, so its transport derivative is bounded for
each fixed n. Bounded optional stopping is consequently justified, including
all later actual jumps and without a free-flight replacement.

## A3 — The accessible boundary and optional stopping

Starting strictly to the right of x_L, the first hitting time theta of that
level by the continuous adapted position process is predictable; announce
it by first hits of levels decreasing to x_L. If the incoming velocity limit
were strictly negative, right-continuity of the backward drift near the
left limit would make X strictly increase immediately before theta, which
contradicts a first hit of the lower boundary. Thus `V_(theta-)>=0`.

The velocity compensator is absolutely continuous in time, so it places no
jump at this predictable stopping time. This follows first for jumps larger
than any fixed threshold and then by a countable union. Hence
`V_theta=V_(theta-)>=0` almost surely on a finite hit. At those accessible
boundary velocities the floor is at least one, and the capped B_n equals one.
No boundary value at an inaccessible negative-velocity state is required.

One may apply the supermartingale argument first above x_L+epsilon and pass
to the boundary. The continuous position, the velocity left limit, and the
absence of a jump at theta give the boundary value one in that limit.
For every stopping time tau, the reward is at most B_n at tau on tau<=theta;
on tau>theta it is at most one, exactly the value of B_n at theta. Thus its
expectation is bounded by the initial B_n via optional stopping at
`tau wedge theta`. The argument is uniform over the admissible predictable
controls and does not require a strong Markov property or future-law
selection after boundary exit.

## A4 — Exact contact strip and projected source

After choosing T_0 with `epsilon+C T_0<=1/4`, the stated strip has eta=1,
phi>=1/2, psi_n>=3/4, and F_0=0. Therefore u_n>=3/8 while the floor is at
most1/4, and the upper cap is inactive. The barrier equals the obstacle
there. Immediate stopping supplies the reverse value inequality, proving
exact equality on the whole open strip.

On this strip the time derivative vanishes and the spatial slope is -n,
so `Tu_n=-nv psi_n>= (9a/4)n`. Every admissible original collision, and
also the upper extremal collision, is bounded in absolute value independently
of n by the same uniform velocity-Lipschitz estimate. Hence the positive
original source is at least c n for all sufficiently large n.

A projected bound valid at every genuine contact must therefore be at least
c n on a time interval of fixed positive length and a spatial interval of
width1/(4n). Its essential supremum grows at least linearly in n, and its
integral has a positive n-independent lower bound. All constants may depend
on the fixed structural and profile parameters, as allowed. No reaction
measure of the value function is invoked to reach this conclusion.

The conclusion distinguishes actual finite-rate velocity evolution from
instantaneous velocity concavification. It does not assert a full-class
counterexample or a general maximum estimate for the new envelope.
