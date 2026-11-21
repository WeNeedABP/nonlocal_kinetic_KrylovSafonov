# Independent audit of GRC36

21 November 2026. Reviewer: `/root`.

**NO_GAP_FOUND in the stated conditional actual-law auxiliary theorem.**
This is a written mathematical audit, not formal verification and not
resolution of the unrestricted Hölder target.

Reviewed source: `../notes/particle_general_bounded_reservoir_and_near_critical_rate.md`,
Git blob `f71ee2b694cfcf54b79bd6b98f7f640161193829`.
The author identified the exact concavity identity and the near-critical
family independently; the reviewer requested explicit compensator,
singular-source, truncation and exit checks before reading this version.

## 1. Exact receiving payment

For increasing concave phi with phi(0)=0, w=phi'>0 and L=sup phi,
the equality

    w(h)h' = D_phi(h,h')+h w(h)-phi(h)+phi(h')

is exact. The tangent-line inequality at h, evaluated at zero, gives
h w(h)<=phi(h). Thus the coefficient of D_phi is exactly one and the
remaining term is at most L. This improves BRR's valid larger constants.
No comparison of receiving and sending heights, small-increment
assumption or bounded receiving value is needed.

The bounded coordinates H_M=M H/(M+H) are important. Applying concavity
to their actual supermartingale inequalities pays all nonnegative jump
remainders by phi(H_M(S))+A delta. Fatou passes their jump sums to the
actual finite H. The entrance reservoir is bounded, so no mean of H_S
is being silently assumed. Since w decreases, w(H)<=w(H_M), giving a
second valid bounded-coordinate proof of the selected receiver limit.

The selected probability is the product of the genuine physical
subchannel probability p0 and the predictable sender weight w(H_-).
Therefore its receiving-velocity marginal remains rho. Multiplying the
pointwise bound by p0<=1 lets all positive concavity debits be dominated
by the original full-law debit; the residual base-channel count has
expected rate at most c0. This proves G8 on the same actual receivers.
It does not pay overlapping descendant generations repeatedly.

## 2. Joint physical/height source and persistence

With b=-(log w)' and a=K'/K, log-convexity gives the lower ratio
w(h+y)/w(h)>=exp(-b y). The remaining scalar inequality is
exp(z)-1-z>=0 with z=log a-b y. It is valid for either sign of y
and therefore includes downward jumps and actual overshoots.

Subtracting K w'(H_M) times the entire height generator cancels its
linear jump compensators. The physical linear compensator left over
is K w times that of log K, because grad log K=grad K/K. Evenness
cancels its odd small-mark part in precisely the original symmetric
convention. Thus G12 uses the complete row, not a selected or capped
physical dynamics. Since w'<=0, the upper bound A_u H_M<=A produces
the claimed LOWER source bound. Convexity of w supplies favorable
pure vertical continuous and jump terms; no mixed continuous physical
term is admitted by the stated HSP input. The same argument gives
B_u[K w(H_M)]>=0 on the actual singular source carrier. It does not
require replacing that carrier by an unproved pointwise path source.

For K(v)=<v>^(-m), the small paired increments of log K are O(|w|^2).
The two triangle-product inequalities bound the absolute far increment
by C+m log<w>, uniformly in v. The stable row therefore makes the full
logarithmic generator absolutely controlled, and in particular bounds
it below without any velocity moment. This is the correct source of
the constant in G15; a uniform relative generator bound for arbitrary
Gaussian K is neither needed nor asserted.

The integrating-factor submartingale first concerns bounded H_M tests
in the HSP class. Uniform convergence w(H_M)->w(H) on the compactified
height interval follows by the source's compact/tail split. Optional
sampling and bounded convergence then yield G16 for the unchanged law.
Nonnegative singular and continuous convexity terms have favorable
signs throughout. This argument depends on HSP's actual martingale and
cutoff extension, not merely on an abstract formal marginal equation.

## 3. First arrivals and true exits

Integrating the lower expected rate gives G17. The expected number
after the first event is at most c0 delta on that event by the bounded
predictable intensity. Hence E N<=(1+c0 delta)P(N>=1), proving G18.
The positive numerical bound depends on the actual entrance H_S,V_S;
finiteness alone does not make it uniform over all such entrances.

Stopped integrating-factor sampling gives exactly the exiting weighted
term in G19. A live positive birth bound requires this term to be paid
or bounded. The proof properly keeps this obligation instead of using
conservativeness beyond a true exit. The upper reservoir bound may
include an exiting receiver according to the real stopped-law convention.

## 4. Explicit family and limits of the result

Differentiation of phi_epsilon gives the stated w_epsilon. Its
logarithmic slope b is positive, bounded by 2+epsilon and decreasing;
therefore log w is convex. Its total integral is 1/epsilon. The bounds
G22--G23 follow directly with the correct reservoir and rate constants.
The impossibility of w(h)>=c/(1+h) eventually follows from this finite
integral. It limits this specified bounded scalar-reservoir class only.

All conclusions concern genuine selected marks with the original future,
under the stated HSP existence, source, trace, and exterior hypotheses.
They do not furnish a spatial occupation density, a finite normalized
colour clock, a singular endpoint trace or a Hölder estimate. Those
remain mathematical obligations in the repository's exact target.
