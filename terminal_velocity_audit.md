# Independent audit of the terminal velocity-slab barrier

## CANDIDATE_VERSION

Complete TVB1–TVB4 in `terminal_velocity_barrier.md`, frozen Git blob
`4cebc4e2f9960f0110a8a9d7d3a7a65ba4abbe32`.

The hash was verified before review. The author confirmed that this
version would remain frozen during the audit. A prospective
Burgers-center strengthening was mentioned but is not present in this
version and is expressly outside this verdict. No candidate source was
edited.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate spawned LLM reviewer, not the author of TVB1–TVB4. The reviewer
reloaded SUMMARY and the exact target, read the complete frozen
candidate, and reconstructed its deterministic barrier and every
probabilistic consequence. It read the actual-process/Dynkin
construction in CB7a and SK2 for the stated process interface.

A child reviewer separately read and reconstructed TVB1–TVB4 at this
same frozen version, including the barrier core and tail estimates,
projection and terminal comparison, and reported no material gap.
The reviewers had prior project context and visible status labels; a
blinded or fresh-context check is not claimed. This is written LLM
scrutiny, not formal verification or external expert certification.

## SCOPE_CHECKED_AND_NOT_CHECKED

TVB1 is a pointwise deterministic extremal supersolution for every
0<sigma<2 and every fixed one-dimensional ellipticity interval.
TVB2–TVB4 apply in every dimension to the actual constant-small-jump,
finite-remainder kinetic processes, with full increment-even
ellipticity and arbitrary measurable time, position, base-velocity and
increment dependence. Constants are uniform in their positive
microscopic cutoff, deterministic initial time and state, slab center
and direction. Alternatively the conclusions apply under the stated
bounded-test Dynkin premise for another process; no general rough
process existence theorem is supplied.

The conclusions are terminal slab anticoncentration, time occupation
bounds for arbitrary deterministic Borel moving directions and centers,
and zero occupation of a countable family of deterministic absolutely
continuous spatial trajectories. The stopped version concerns killed
or pre-exit occupation and the survival-restricted terminal event; it
does not concern a process held fixed after exit.

No projected spacetime occupation modulus for arbitrary sets, uniform
joint density, arbitrary receiving-set bound, position-dependent random
center, uncountable-curve exclusion, or full target Holder theorem is
certified. The prospective Burgers-center result is not reviewed here.

## VERDICT

**NO_GAP_FOUND** in complete frozen TVB1–TVB4, with exactly the stated
scope.

## ISSUES

No material mathematical gap located. In particular, the velocity
projection is used only on test functions, without claiming the
projected coordinate is itself a closed Markov process. Deterministic
time-dependent slab parameters are frozen separately at each terminal
time; no differentiation or correlated conditioning is hidden in that
argument.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. Every centered difference has the required core sign

For beta=1/2 and `psi(z)=(1+z^2)^(-beta/2)`,

    psi''(z)=beta[(1+beta)z^2-1](1+z^2)^(-beta/2-2).

If |z|<=z_0=1/10 and |w|<=2|z|, the entire segment from z-w to z+w
lies in [-0.3,0.3], where this second derivative is negative. Concavity
therefore makes the centered difference nonpositive. If |w|>=2|z|,
both |z+w| and |z-w| are at least |z|. Monotonicity of psi in absolute
value gives the same sign. The z=0 and equality cases are included.

On 1<=|w|<=2, both receiving magnitudes are at least 1-z_0, while
psi(z)>=psi(z_0). Thus the second difference is at most
`2[psi(1-z_0)-psi(z_0)]<0`, uniformly in the core. Since no positive
second differences occur anywhere there, the upper extremal uses only
the lower ellipticity constant ell, giving TVB1.4 with a strictly
positive c_sigma. There is no positive-tail term left to absorb in this
core estimate.

### 2. The global collision bound is relative to psi

For |w|<=1, the Hessian throughout the segment is bounded by a constant
times psi(z): nearby values of psi have a uniform ratio and
`|psi''(y)|<=C psi(y)`. Hence the small-increment integral is bounded
by `C psi(z) integral_0^1 w^(1-sigma)dw`, finite for sigma<2.

For |w|>1, it suffices to bound the two translated positive tails and
the finite-mass multiple of psi(z). When A=|z|>4, the part
1<|w|<=A/2 stays at receiving magnitude at least A/2 and is bounded by
C psi(z). On the rest, receiving magnitudes above A/2 are treated the
same way. For |z+w|<=A/2, put u=z+w; then |w|>=A/2 and

    integral psi(z+w)|w|^(-1-sigma) dw
       <= C A^(-1-sigma) integral_(|u|<=A/2) psi(u)du
       <= C A^(-beta-sigma) <= C psi(z).

The key fact is beta=1/2<1. No assumption beta<sigma is needed here,
so the estimate also covers arbitrarily small positive sigma. Bounded
z and the z-w term give the remaining cases. This verifies the global
absolute integral bound, not only a signed estimate, and hence
`M^+psi<=C_sigma L psi`.

### 3. The selfsimilar powers and supersolution signs match

Write A=r^sigma+t and `z=y/(R A^(1/sigma))`. Differentiation gives the
bracket `-alpha psi-(z/sigma)psi'`. Stable scaling gives the collision
term `R^(-sigma)M^+psi` with the same outer factor
`C_0 r^(sigma alpha) A^(-alpha-1)`. Positive homogeneity of the
extremal is applicable because that factor is positive.

Outside the core,
`-(z/sigma)psi' >= d_0 psi` with the displayed positive d_0. Choose
R>=1 so that `C_sigma L R^(-sigma)<=d_0/4`, then positive alpha no
larger than 1/2, d_0/4 and `c_sigma ell R^(-sigma)/2`. The exterior
bracket is at least d_0 psi/2. In the core, `-z psi'>=0`, psi<=1 and
the strict negative extremal bound make the bracket at least
`c_sigma ell R^(-sigma)/2`. Thus the pointwise supersolution holds
everywhere with fixed structural parameters.

At t=0, |y|<r implies |z|<1/R. Choosing
`C_0=1/psi(1/R)` therefore majorizes the slab indicator. Also
`1<=C_0<=2^(1/4)<2`, and the supremum estimate is immediate. For each
r>0 the barrier is smooth up to time zero, bounded, and has bounded
velocity derivatives and time derivative on finite horizons. Their
possible dependence on r causes no problem in the subsequent Dynkin
application.

### 4. Projection and backward terminal testing need no closure

For a fixed direction e, write w=ze+q with q perpendicular to e and
integrate q. The resulting projected jump density has the exact
`|z|^(-1-sigma)` bounds in TVB2.1. Under z to -z, change q to -q;
full increment evenness then proves the projected evenness even when
the coefficient depends arbitrarily on the current full state.
The symmetric second-difference form is absolutely integrable at zero
by the local Hessian bound and at infinity by boundedness. It therefore
justifies this projection and Fubini directly.

On an elapsed horizon [0,T], use
`F(u,x',v')=U_r(T-u,e dot v'-a)`. Its drift is

    partial_u F + spatial transport F + L F
       <= -partial_t U_r + M^+U_r <= 0.

The spatial term is zero for either transport sign. Thus arbitrary
position dependence of the actual kernel is harmless. The bounded
smooth-test formula applies to the actual finite-remainder process;
alternatively it is the explicit premise for any other process under
consideration. At the endpoint F majorizes the slab indicator, and
its initial value is bounded by TVB1.3. This proves TVB2.2 from every
deterministic start without a receiving density assumption.

Stopping at T wedge exit preserves the inequality. The exit value of
F is nonnegative, so discarding it bounds the terminal indicator on
the survival event. No exit contribution is assumed to vanish, and no
claim about a frozen-after-exit path is made.

### 5. Moving deterministic slabs and countable curves have the stated limits

At each deterministic time t>s, apply the terminal estimate with the
fixed pair e(t),a(t). Borel measurability makes the time-dependent
indicator jointly measurable. Neither parameter is differentiated.
For r^sigma<=T, split the elapsed-time integral at r^sigma. The first
piece costs r^sigma; the rest is bounded by
`C r^(sigma alpha) integral_(r^sigma)^T u^(-alpha)du`.
Because alpha<1, both are bounded by the stated
`C r^(sigma alpha)T^(1-alpha)`. For shorter horizons the bound T is
sufficient. Letting r decrease to zero proves both fixed-terminal
hyperplane noncharging and zero occupation of every deterministic
moving hyperplane.

For one deterministic AC spatial curve gamma, each actual position
path is AC with derivative V almost everywhere. An AC real function
has derivative zero at almost every point of its zero set: use
differentiability and the density points of that set. Componentwise
application to X-gamma shows that, outside a pathwise time-null set,
`X_t=gamma(t)` implies `V_t=gamma'(t)`.

Choose a deterministic Borel representative of gamma' outside its
deterministic exceptional set, and project on any one fixed unit
direction. The equality of velocities is contained in the deterministic
moving hyperplane with center e dot gamma'(t), whose expected
occupation was just proved zero. This proves the one-curve statement.
Countable subadditivity gives TVB4.1. Under backward transport the
same reasoning gives V=-gamma', precisely the stated sign change.

This reasoning does not extend to a random current-position center or
to an uncountable collection of deterministic curves. Those are
substantive missing interfaces to a general projected occupation
estimate, and the candidate explicitly retains them.

## SOURCE_AND_HYPOTHESIS_CHECKS

The barrier, projection and curve argument are supplied directly in the
candidate and reconstructed above; no external PDE regularity theorem
is used. The process interfaces read and checked are:

| Source | Blob | Used scope |
| --- | --- | --- |
| `conditional_holder_bridge.md` | `2cd23572809bca17986841017590f6810fba2d10` | CB7a explicit actual cutoff process and stopped classical Dynkin formula |
| `same_kernel_coupling_bridge.md` | `8534bd3914824215dbe715243d7f41e839c21089` | SK2 full stable baseline plus finite proposals; no hypothetical coupling premise is used |
| `mathematical_research_goal.md` | `64805277286a091ae28f0cbea6b485e5fb8ce8d3` | Exact target and Section 9 audit requirements |

The inequalities 0<sigma<2, ell>0, beta=1/2<1 and alpha<1 each have
the explicit uses described above. Neither kernel continuity, pair
symmetry, a small ellipticity contrast, spatial independence, nor a
limiting rough-process assertion enters the proof.

---

## Separate addendum: TVB5--TVB6

### CANDIDATE_VERSION

Complete new sections TVB5--TVB6 of `terminal_velocity_barrier.md`, in
whole-file frozen blob `46ebd30b42b974c06cb65a1b933ec09c62d2e3bf`.
The exact prefix before the separator introducing TVB5 hashes to
`4cebc4e2f9960f0110a8a9d7d3a7a65ba4abbe32`, the previously reviewed
TVB1--TVB4 source. Both hashes were verified directly from the bytes.

The original audit above, whose whole-file blob before this addition
was `86f3310d560846979f573d0503d4c7a605f1b087`, is preserved verbatim.
Its scope and provenance have not been retrospectively enlarged.
No proof source was edited during this review.

### REVIEW_MODE_AND_ACTUAL_PROVENANCE

This addendum was written by the separately instantiated reviewer
`/root/small_contrast_independent_audit`, who did not write TVB5 or TVB6.
The reviewer read the full current proof file, the original audit, and
the relevant actual-process constructions in CB7a and SK2. It then
reconstructed the new barrier, stopping argument, time-pair identity,
parameter choices, and measurable-center selection.

The reviewer had inherited project context and could see the earlier
audit verdict. This is separate written LLM scrutiny, not a blinded
review, formal verification, or an external expert certificate. No
child reviewer was used for this addendum. The verdict below is the
reviewer's own reconstruction, not an extension inferred from the
previous TVB1--TVB4 verdict.

### SCOPE_CHECKED_AND_NOT_CHECKED

The new claims checked are:

- TVB5, in dimension one: a terminal velocity slab centered on a
  classical Burgers field, with the stated one-sided spatial derivative
  bound, survival restriction, and transport orientation.
- TVB6, in every dimension: uniform occupation of one arbitrary
  deterministic Borel moving spatial slab/tube, and the time-integrated
  concentration-function formulation, with exponent
  `theta=sigma*alpha/[32(1+sigma)]`.

The process scope remains the actual globally extended
constant-small-jump finite-remainder class, or another process having
the stated generator characteristics and bounded-test Dynkin formula.
The constants are uniform in the microscopic cutoff and arbitrary
measurable base and increment dependence. TVB5's constants additionally
depend on its prescribed one-sided derivative bound and horizon as
displayed. TVB6 uses only structural parameters, with `T<=1`.

For stopped paths the conclusion is pre-exit occupation or the terminal
event restricted to survival. It is not a statement about positions
held fixed after killing. Arbitrary current-state-dependent centers,
general small-measure spacetime sets, uniform spatial terminal density,
and the full target Holder estimate remain outside the conclusion.
The earlier TVB1--TVB4 proof was read as a dependency; its original
separate audit scope remains exactly as stated above.

### VERDICT

**NO_GAP_FOUND** in the complete new TVB5--TVB6 at the frozen whole-file
version stated above, within precisely the displayed process and
geometric scope.

### ISSUES

No material mathematical gap found. In particular, the potentially
dangerous use of a terminal velocity estimate is made with a
deterministic difference-quotient center, without conditioning on the
current random position. The time-pair argument explicitly excludes
pairs outside the observation horizon, and its short-lag contribution
is retained. The reversed Burgers orientation uses the opposite
one-sided derivative hypothesis; it is not silently covered by the
forward hypothesis.

### MOST_FRAGILE_STEP_RECONSTRUCTED

#### 1. Burgers centering and the scalar clocks

Let `y=V-u(t,X)`. Along the forward process, the continuous drift is

    -(u_t+V u_x)=-(V-u)u_x=-y u_x.

Velocity jumps leave `(t,X)` fixed, so they add exactly their original
increment to y. Thus their one-dimensional extremal bound is unchanged
by the center. With `q'=1+sigma L q`, the exact solution is

    q(tau)=exp(sigma L tau)[r^sigma+b_L(tau)]

and `b_L'=exp(-sigma L tau)`. Therefore
`1/q=b_L'/(r^sigma+b_L)`, which integrates `A'/A=-alpha/q` to the
displayed power formula for A. The limit `L=0` gives `q=r^sigma+tau`
and the original barrier amplitude.

Differentiating `W=A psi(y/[R q^(1/sigma)])` gives

    W_tau-M^+W+y u_x W_y
      =(A/q)[-alpha psi-(z/sigma)psi'
              -R^(-sigma)M^+psi+q(u_x-L)z psi'].

The first three terms are the established TVB1 nonnegative bracket.
Since `z psi'<=0`, the final term is nonnegative under the upper bound
`u_x<=L`; no lower bound on `u_x` is introduced. Applied to elapsed
time theta, the backward terminal test has drift
`-W_tau-y u_x W_y+L_K W<=0`, the required sign.

Localizing time and position inside the open domain of u, and velocity
inside increasing compact sets, justifies the C1 time/space and C2
velocity test. The test is bounded and nonnegative, and is defined at
all receiving velocities at every interior base position. Thus large
velocity overshoots do not require an extension of u in velocity.
On every path surviving strictly past the terminal time, compact
localizations eventually exceed that time. Fatou and nonnegativity
then give the survival-restricted terminal estimate after discarding
the exit values. No boundary value of u outside its domain is used.

Finally `b_L(T)>=exp(-sigma L T)T`; hence

    r^sigma+b_L(T)>=exp(-sigma L T)(r^sigma+T),

which proves the stated exponential comparison with the original
terminal slab estimate.

For decreasing physical time and spatial drift `-V`, the continuous
relative-velocity drift is instead `+y u_x`. Replacing the derivative
coefficient by `-u_x` in the preceding barrier requires `u_x>=-L`.
Equivalently, under time reversal and velocity reflection the field is
`-u`, which still solves Burgers and has spatial derivative `-u_x`.
Both descriptions give the same orientation and hypothesis.

#### 2. Conditional velocity increments are controlled for the actual law

At a deterministic restart time, split original increments at
`eta/2`. The larger-mark intensity is bounded by
`C Lambda eta^(-sigma)`, and the smaller compensated martingale has
conditional expected quadratic variation at most
`C Lambda h eta^(2-sigma)`. Every finite annular drift vanishes by
increment evenness. The explicit CB7/SK2 construction has no continuous
velocity martingale part or additional velocity drift.

A conditional union bound and the conditional second-moment maximal
inequality therefore prove TVB6.2. The acceptance decisions retain
their actual state dependence; only their compensator upper bound is
used. No independence between future states and accepted increments,
or moment of unrestricted large marks, is required.

#### 3. The two-hit implication uses a deterministic terminal center

Fix deterministic `t,h` with `t+h<=T`. If both tube indicators equal
one, integration of `dX=V dt` gives an average projected velocity
within `2r/h` of

    c(t,h)=[gamma(t+h)-gamma(t)]/h.

Outside the increment-error event, that average is within eta of
`e dot V_t`. The value `c(t,h)` is deterministic even for an arbitrary
Borel gamma. Discarding the first-hit indicator, the terminal slab
estimate at time t gives, for `t>=a_0` and `h>=h_0`,

    P(I_t I_(t+h)=1)
      <= C a_0^(-alpha)(r/h_0+eta)^(sigma alpha)
           +C H eta^(-sigma).

The harmless factor two in the slab radius is absorbed into C. This
uses neither a terminal estimate conditional on X_t nor regularity of
gamma. Joint measurability in `(t,h)` permits the subsequent Tonelli
integrals.

#### 4. Ordered pairs and horizon boundaries

If `[a_0,T]` is nonempty, partition it into intervals of length at most
H. Their number satisfies

    N=ceil((T-a_0)/H)<=1/H+1<=2/H,

because `T<=1` and `0<H<=1`. In each interval the integral over pairs
with first time smaller than the second is `m_j^2/2`; the diagonal has
zero two-dimensional measure. Every such pair satisfies both `h<=H`
and `t+h<=T`, and hence is counted in J. Therefore

    J >= (1/2) sum m_j^2 >= (H/4) M_late^2.

Pairs of lag less than h_0 contribute at most `h_0 T<=h_0` to the
expectation. The remaining t-length is at most one and h-length at
most H. If B denotes the displayed pair bound, the upper bound is
`h_0+H B`. Dividing by H and applying Cauchy--Schwarz gives TVB6.5
with exactly `h_0/H`, not an omitted short-lag or final-time term.
When `a_0>=T`, the deterministic bound `M<=T<=a_0` handles the empty
late interval directly.

#### 5. Every parameter power is favorable

For `b=1/[8(1+sigma)]`, the choices give

    h_0/H = r^(1/4),
    a_0^(-alpha)(r/h_0+eta)^kappa <= C r^(kappa b/2),
    H eta^(-sigma) = r^(1/4-sigma b),

where `kappa=sigma alpha`, since `r^(1/2)<=r^b` for `0<r<1`.
Also `1/4-sigma b>=1/8`. After taking the square root, the smallest
exponent is `kappa b/4=theta`; it is smaller than the first and third
exponents and no greater than the early-time exponent `sigma b/2`.
The previously fixed `0<alpha<=1/2` suffices for all these comparisons.
At r=1 the unit time bound applies. No hidden parameter choice depends
on the curve, initial point, cutoff, or coefficient regularity.

For backward transport, the average projected velocity has the
opposite sign; replacing the deterministic center by its negative
leaves the proof intact. Stopped occupation is bounded by occupation
of the globally constructed extension on the same path.

#### 6. The concentration-function formulation has a measurable selector

For each fixed center and radius, the probability of the moving-time
spatial event is Borel in t, by joint measurability of the actual path.
The real-center supremum is measurable as well: at a fixed time the
probability of an open interval is lower semicontinuous in its center,
by Fatou, so its supremum agrees with the countable rational supremum.
Every real-center radius-r interval lies inside a rational-center
radius-2r interval. The countable rational supremum is therefore a
Borel upper bound for the real-center concentration function. Enumerate
the rational centers and select the first one whose probability is
within `1/n` of that countable supremum. This selector is a
deterministic Borel function of t.

Applying TVB6.1 to the selected curve, integrating the `1/n` error,
and then letting n tend to infinity proves TVB6.6 with radius 2r and
an absorbed factor `2^theta`. The case `r>=1/2` follows from the
trivial unit time bound. This proves the stated time-integrated
concentration estimate, without choosing a center from the realized
random state.

### SOURCE_AND_HYPOTHESIS_CHECKS

No external theorem is used in TVB5--TVB6. The relevant checked source
versions were:

| Source | Blob | Actual use in this addendum |
| --- | --- | --- |
| `terminal_velocity_barrier.md` | `46ebd30b42b974c06cb65a1b933ec09c62d2e3bf` | Complete new TVB5--TVB6, with TVB1--TVB4 read as dependencies |
| `conditional_holder_bridge.md` | `2cd23572809bca17986841017590f6810fba2d10` | CB7a actual cutoff construction, compensator, zero symmetric drift, compact stopped Dynkin formula |
| `same_kernel_coupling_bridge.md` | `8534bd3914824215dbe715243d7f41e839c21089` | SK2 alternative full-stable-baseline construction and arbitrary measurable finite remainder |
| `mathematical_research_goal.md` | `64805277286a091ae28f0cbea6b485e5fb8ce8d3` | Exact target/procedure and audit fields |

