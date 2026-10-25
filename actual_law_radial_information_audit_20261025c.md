# Independent audit of the actual-law radial information obstruction

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas/audit_cantor`.

## 1. Frozen source, provenance, and review scope

The complete candidate reviewed was
`actual_law_radial_information_obstruction_20261025c.md`, 12,068 bytes,
with SHA-256

```text
b95516876c6cf89218da0e30ee030b264b4ceb73a9785081db48b4c119fbe36f
```

The candidate was read in full and its estimates reconstructed independently.
Its author-status sentence was not evidence of correctness. No author
confidence packet, private author explanation, or preceding audit was used.
The earlier Cantor-measure assignment of this reviewer is mathematically
separate from this audit.

`launch_message.txt` was read only to identify the exact research target and
distinguish an auxiliary obstruction from a resolution of that target.
The only fetched mathematical dependency was `scalar_entropy.md`, at the
root-specified fixed repository commit
`d6bad21a0c0023af9102b8f5b9270936961c94df`, via the GitHub file connector.
The returned Git blob SHA was
`b38f928464bd6784d3904bd2f47507a0cd29cb7c`.
Its SE4 definition agrees with the candidate's triangular smoother. The
present audit uses only that definition and reconstructs the probability,
velocity-marginal, and tail properties needed here; it does not rely on the
scalar theorem's audit status or certify that separate theorem.

Pinned dependency:
https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/blob/d6bad21a0c0023af9102b8f5b9270936961c94df/scalar_entropy.md

This report is the only file written by this audit. No candidate, source,
checkpoint, summary, or repository metadata was edited.

## 2. Verdict and exact quantifiers

**Verdict: NO SUBSTANTIVE GAP FOUND in ARI1.1--ARI1.2 as an auxiliary
obstruction, with the shell-index clarification recorded in Section 8.**

More explicitly, with the intended index range `j=1,...,N`, the proof gives:
for every fixed `0<sigma<2` and `0<lambda<Lambda`, there are one fixed
nonnegative `C_c^infinity(R^2)` probability density `rho_0` and `c_*>0`
such that, for every positive integer `N`, there is one autonomous,
globally defined, increment-even elliptic kernel and an actual Markov
kinetic evolution from `rho_0` satisfying

```text
integral_0^T integral_0^1 E_N(t,h) dh dt >= c_* T N,
                                         every 0<T<=1,
sup_(N,t>=0) ||rho_t^N||_infinity <= ||rho_0||_infinity.
```

The initial density and the lower-bound constant can depend on the fixed
structural parameters but not on `N` or `T`. The unit-time lower bound is
in fact established at every physical time `0<=t<=1` before integrating
in time. The kernels and the process construction depend on `N`; derivative
bounds and the finite proposal rate need not be uniform in `N`.

This is a dimension-one obstruction to a uniform estimate on the displayed
nonnegative diagonal posterior coefficient energy. It excludes the equality
case `lambda=Lambda`, where its amplitude vanishes. It is not a solution or
counterexample to the launch target's backward local Holder estimate.
In particular, the construction uses global laws and a broad fixed phase
box; it does not claim that the same lower bound has already been proved
with all spatial and velocity integrals restricted to the target's unit
interior cylinder, or with initial support there. The claimed global
auxiliary obstruction needs no such restriction.

## 3. Shell cancellation and construction of actual laws

Write `nu(dw)=|w|^(-1-sigma)dw`,
`a0=(lambda+Lambda)/2`, and `epsilon=(Lambda-lambda)/2`.
Both integrals `A,B` in ARI2 are strictly positive. With the stated even
two-piece function `q`, direct integration gives

```text
integral q(r)(cos(r)-1)|r|^(-1-sigma)dr
 = 2[-AB/(A+B)+AB/(A+B)] = 0.
```

Also `D_q>0`: the integrand defining it is nonnegative and positive on
sets of positive measure. For `j=1,...,N`, the shells
`I_j={2^(-j)<=|w|<2^(1-j)}` are disjoint and lie in `|w|<1` up to a
null endpoint. Their union stays a positive distance from zero for each
fixed `N`.

The variable part is therefore an ordinary finite-activity integral. Its
adjoint applied to `1` is

```text
epsilon sum_j integral_(I_j)
 [cos(n_j(v-w))-cos(n_j v)] q(n_j w) nu(dw).
```

Expanding the cosine difference produces an odd sine term, whose integral
vanishes, and `cos(n_j v)` times the scaled zero integral above. Thus the
full velocity generator annihilates Lebesgue measure in the adjoint sense.
Transport has zero divergence in `(x,v)`, so it introduces no adjoint
source on the constant density. This calculation is not a detailed-balance
claim: symmetry in the increment does not imply exchange symmetry in the
two velocities, and the proof does not require it.

The actual process can be constructed without appealing to a formal
adjoint equation. Split the jump density into the translation-invariant
Levy density

```text
nu_N^0(dw) = [a0-epsilon 1_(U_N)(w)] nu(dw)
```

and the nonnegative finite-activity kernel

```text
k_N(v,w)dw
 = epsilon sum_j 1_(I_j)(w)
       [1+cos(n_j v)q(n_j w)] nu(dw).
```

Here `nu_N^0>=lambda nu`, and `k_N(v,w)<=2 epsilon 1_(U_N)nu`.
Use a Levy process with density `nu_N^0`, and an independent finite-rate
Poisson proposal process with intensity `2 epsilon 1_(U_N)nu`; accept a
proposal in shell `j` with probability
`[1+cos(n_j V_(t-))q(n_j w)]/2`. Recursion over the finitely many proposal
times on each bounded time interval constructs the velocity path. Define
`X_t=X_0+integral_0^t V_s ds`. Cadlag velocity paths are locally bounded,
so this integral exists pathwise and there is no finite-time explosion.
The resulting generator on smooth compactly supported tests is exactly
`v partial_x+L_N`; increment evenness supplies the stated PV convention.

There is also a rigorous measure-invariance argument. The finite jump
operator has bounded incoming and outgoing rates. Its adjoint annihilates
`1` by the calculation above (the additional shell-constant term cancels
separately). Uniformization by a finite rate larger than every outgoing
rate yields a positive Markov step preserving Lebesgue measure, and hence
a positive Lebesgue-preserving finite-jump semigroup. The additive kinetic
Levy semigroup preserves Lebesgue measure because, for each noise path,
the initial-point map is an affine shear of determinant one. Bounded
perturbation, or its alternating-semigroup approximation, then gives
Lebesgue invariance for the full process. The same conclusion follows from
the forward bounded-perturbation equation on `L1` and its dual.

Consequently an initial density `0<=rho_0<=M` evolves into a density
`0<=rho_t<=M`: apply the transition kernel to the measure inequality
`rho_0 dz<=M dz`. Probability conservation and positivity also give `L1`
contraction of densities. These statements hold for all `t>=0` for every
fixed `N`, with the same maximum bound `M`; they do not use a nonexistent
finite probability law proportional to global Lebesgue measure.

## 4. Posterior functional: the small-denominator check

For a bounded label `|a|<=M`, the convolution posterior pairs lie in the
convex cone `p_i>=0, |q_i|<=M p_i`. On `p_0<=p_1` and positive
denominators set `r_i=q_i/p_i`. The exact derivatives of

```text
G = p_0(r_0-r_1)^2
```

are

```text
partial_(q_0) G = 2(r_0-r_1),
partial_(q_1) G = -2(p_0/p_1)(r_0-r_1),
partial_(p_0) G = r_1^2-r_0^2,
partial_(p_1) G = 2(p_0/p_1)r_1(r_0-r_1).
```

Thus the two `q` derivatives are bounded by `4M`, and the two `p`
derivatives by `4M^2`; these are valid non-sharp constants. The opposite
region is obtained by symmetry. At `p_i=0`, the corresponding `q_i=0`
and `0<=G<=4M^2 min(p_0,p_1)`, so the asserted continuous extension
exists. A segment in the cone crosses `p_0=p_1` at most once unless it
lies in that plane. Integrating the one-sided derivative bounds and
then taking endpoint limits proves the global Lipschitz bound, including
the cone boundary.

Integration in `z`, with the two translated endpoints, yields

```text
|J(mu,a)-J(mu',a)|
 <=8M^2 ||S mu-S mu'||_1
   +8M ||S(a mu)-S(a mu')||_1
 <=16M^2 ||mu-mu'||_1.
```

The argument requires only probability-convolution contraction and a
fixed common label; it does not require a lower bound on the density,
label derivatives, or estimates on reciprocal posteriors. It applies
separately to every label `b_N(.,w)` with the same `M=Lambda`.

## 5. Actual kinetic localization for unit physical time

The uniform velocity displacement estimate in ARI4 follows directly from
the jump characteristics of the constructed process, not merely those of
its translation-invariant component. For `B>=1`, the compensator of jumps
larger than `B/2` has mass at most `C Lambda B^(-sigma)` during unit
time. Removing those jumps leaves a square-integrable martingale: each
annular first moment vanishes because `b_N(v,w)` is even in `w` at every
predictable state. Its expected quadratic variation is at most
`C Lambda B^(2-sigma)`. Doob's inequality, together with the probability
of at least one large jump, gives ARI4.1 uniformly in `N` and the initial
phase point. For `sigma<=1` no mean of the large jumps is required.

Let the initial density be `c0 1_E`, with
`E=[-S,S]x[-R,R]` and `c0=(4RS)^(-1)`. Invariance implies the evolved
density is at most `c0`, so conservation of probability gives exactly

```text
||rho_t-c0 1_E||_1 = 2 integral_(E^c) rho_t
                  = 2 P_(rho_box)(Z_t notin E).
```

On the event `sup_(s<=1)|V_s-V_0|<=B`, velocity remains in its box if
`|V_0|<=R-B`, and
`sup_(s<=1)|X_s-X_0|<=R+B` for every initial `|V_0|<=R`.
The relative masses of the excluded initial boundary layers are `B/R`
and `(R+B)/S`. A union bound proves ARI4.2 for every `t<=1`.
This explicitly accounts for kinetic transport rather than treating
position as static.

Taking `B` large, `R` a multiple of `2pi` with `R` comparable to `B^2`,
and `S=R^2` makes all three errors tend to zero. Independently mollifying
the box density with one sufficiently small smooth compactly supported
probability mollifier makes its `L1` distance `delta_0` arbitrarily small.
The same seed is used for every `N`. The `L1` contraction just established
gives ARI4.3 uniformly over `N` and `0<=t<=1`.

## 6. Triangular smoothing and the flat-box energy

SE4 is the characteristic exponent of the symmetric Levy measure formed
by jumps `(-rw,w)` with intensity
`c(1-r/h) dr nu(dw)` for `0<=r<=h`. This defines a probability
convolution. For each fixed `h>0`, its exponent controls a positive
constant times `|xi|^sigma+|eta|^sigma` after the corresponding kinetic
rescaling, so its characteristic function is integrable and it has a
density. At `xi=0`, its characteristic exponent is
`kappa h |eta|^sigma`, with `kappa=c c_sigma/2`, exactly as claimed.

The phase jumps satisfy `|(-rw,w)|<=sqrt(2)|w|` for `h<=1`, and their
total mixing weight is `c h/2<=c/2`. The same large-jump and small-jump
second-moment split proves the uniform tail estimate ARI5.1. No first
moment in velocity or position is used.

For `J=[-S/2,S/2]x[-R/2,R/2]`, `R` sufficiently large, and shell
increments `|w|<=1`, both endpoints are separated from `E^c` by at
least `R/2-1` in the needed coordinate bounds (`S=R^2>=R`). Therefore
the omitted convolution mass is at most `eta_R`, uniformly in `h<=1`.
The stated denominator error is at most `c0 eta_R`; the numerator error
is at most `c0 Lambda eta_R`. The full-space convolution of the cosine
is exactly

```text
exp(-kappa h n_j^sigma) cos(n_j v),
```

because the label is independent of `x` and uses only the symmetric
velocity marginal. With `eta_R<1/2`, division changes the ideal
posterior by at most a fixed multiple of `Lambda eta_R` at each endpoint.

The weight is at least `c0/2`. Applying
`|u+e|^2>=|u|^2/2-|e|^2` and integrating on `J` gives an ideal-energy
coefficient `c0/4`. Since `R` is an integer multiple of `2pi`, its
velocity interval of length `R` contains an integer number of periods
for every integer `n_j`, and the cosine-difference square has exact
average `1-cos(n_j w)`. Finally `c0 |J|=1/4`, giving the stated
`epsilon^2/16` coefficient. The residual error is actually bounded by
`C Lambda^2 eta_R^2` at this stage; the candidate's weaker
`C Lambda^2 eta_R` bound is valid. Thus ARI5.2 has the correct
normalization and no hidden dependence on `N`.

## 7. Integration, finite energy, and what the obstruction proves

Transfer ARI5.2 to the actual law using Section 4, with error
`16 Lambda^2(delta+delta_0)`. For
`H_j=[n_j^(-sigma)/2,n_j^(-sigma)]`, the changes of variables
`r=n_j w`, `u=h n_j^sigma` give exactly

```text
positive shell contribution
 = (epsilon^2 D_q/16) integral_(1/2)^1 exp(-2 kappa u)du
 = c_main>0,

|H_j| integral_(I_j) nu(dw) = (1-2^(-sigma))/sigma.
```

Hence the total error for one rectangle is bounded by
`C Lambda^2(eta_R+delta+delta_0)`, independently of its shell index.
Choose the box and mollifier once so that this is at most `c_main/2`.
This is possible because every error tends to zero with the choices in
Section 5; no choice depends on `N`. The `w` shells are disjoint, so the
rectangles are disjoint in `(h,w)` even when some `H_j` overlap. Summing
nonnegative contributions proves the pointwise-in-physical-time lower
bound `(c_main/2)N` and then ARI1.1 with `c_*=c_main/2`.

For each fixed `N`, this is not a vacuous lower bound on infinite
energy. Outside the finite union `U_N`, the label is constant and its
posterior difference vanishes. Inside that union the squared difference
is at most `(Lambda-lambda)^2` and the integral of the minimum density
is at most one. Since `nu(U_N)<infinity`, `E_N(t,h)` is finite and
uniformly bounded in `(t,h)` for that fixed `N`. Mild `L1` continuity
of the laws and convolution also provide the needed measurability.

A constant subtraction from the labels subtracts the same constant from
each posterior and leaves all differences unchanged, so the assertion
about `b_N-c` is exact.

The construction therefore rules out bounding this positive square-error
functional by only the fixed structural parameters, the unit physical
time interval, and the uniformly bounded density/initial-entropy data
present here. It does not rule out estimates retaining signed coefficient
balance. The reference to zero entropy production for a flat law should
be understood as a local/formal or per-volume invariant-density identity:
global Lebesgue measure is not a probability law with finite total
entropy. The actual finite-mass process construction and energy lower
bound do not depend on assigning such an entropy to Lebesgue measure.

## 8. Issues and limits of the verdict

1. **Write the index range explicitly.** ARI2 should say
   `j=1,...,N` when defining `n_j`, `I_j`, `b_N`, and the sums. The
   proof plainly uses this intended range, but it is not literally stated.
   Without it, `b_N` is under-specified, and an infinite range would destroy
   the finite-activity construction. This is a presentation repair, not
   an obstruction to the claimed theorem.
2. **The semigroup argument needs its standard functional interpretation.**
   A Levy/transport semigroup need not be strongly continuous on all of
   `L-infinity`. The candidate's bounded-mild-solution wording should be
   read in its weak-star or kernel sense, or replaced by the explicit
   uniformization/`L1` bounded-perturbation argument in Section 3. The
   required invariance and density bound remain rigorous.
3. **Keep the claimed scope.** The broad global seed and full phase-space
   energy are sufficient for this auxiliary obstruction. Neither target
   Holder failure, a failure of occupation integrability, a unit-cylinder
   energy obstruction, nor a uniform lower bound for all physical
   horizons `T>1` has been proved. The candidate already disclaims the
   first two. Its all-time density maximum principle is valid separately
   from its unit-time lower bound.

No source or checkpoint modification was made to incorporate these
clarifications. The verdict applies to the frozen source hash above,
interpreting its finite collection of shells as `j=1,...,N`.

## 9. Recheck of the narrow repairs, 2026-10-25

After the initial independent audit was complete, the author requested a
recheck of three specified repairs. This request identified changes to
inspect; it was not treated as evidence that the repairs were correct.
The revised candidate at the same local path was read in full. Its size is
12,574 bytes, and its independently computed identities are

```text
SHA-256:
2b208888681b1247d50b2ff5b1301f02f0a1126d81659ca8945672ab77d6f850

Git blob SHA-1:
36be808ebe54277686fdd5204963438db64cc3bd
```

The latter agrees with the blob identifier supplied in the recheck request.
The fixed SE4 dependency and its provenance in Section 1 are unchanged.

The three repairs address the corresponding review points:

1. ARI2 now explicitly declares `j=1,...,N` before defining the shells and
   the kernel. This resolves Section 8's missing finite index range, including
   the `|w|<=1` fact and the finite-activity construction that depend on it.
2. The semigroup paragraph now uses finite uniformization, preservation of
   Lebesgue measure by the additive kinetic shear, and `L1` bounded
   perturbation. It expressly avoids strong continuity on all of
   `L-infinity`. This is the rigorous route reconstructed in Section 3
   and resolves Section 8's functional-analytic wording issue.
3. The conclusion now restricts the invariant-flat-density entropy statement
   to local or per-volume production and expressly assigns no finite global
   entropy to Lebesgue measure. This resolves the interpretive qualification
   at the end of Section 7.

The revised source has the same theorem, posterior functional, algebraic
estimates, and physical-time quantifiers. No calculation needs replacement.
The global auxiliary scope and the limitations described in Sections 2,
7, and 8 remain unchanged; they are limits of the result rather than
unrepaired proof defects.

**Recheck verdict: NO GAP FOUND for the stated global auxiliary theorem
ARI1.1--ARI1.2 at SHA-256
`2b208888681b1247d50b2ff5b1301f02f0a1126d81659ca8945672ab77d6f850`.**
This does not certify a local unit-cylinder obstruction, the launch target's
Holder estimate, or its negation. Only this audit appendix was written during
the recheck; the candidate and checkpoint were not edited by the reviewer.
