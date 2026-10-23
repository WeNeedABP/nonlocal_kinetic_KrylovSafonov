# Interior Holder estimate for kernels independent of jump radius

**Post-audit ledger, 2026-10-23.** The independent review in `angular_holder_audit.md` (Git blob `970d13f7606982d9971a533478f544e09ca39ca6`) found **NO_GAP_FOUND** for the complete proof at frozen blob `54209e05906e058ee9f1bef5db5f7d3e871734cf`, in the explicit `C1(t,x)/C2(v)` domain and with the angular radius-independent restriction. This is an established partial theorem at the level of written independent-agent mathematical review, not formal verification or a solution of the full target. The proof below is unchanged; its pre-audit status wording is retained as history. This ledger is the only edit after that audited version.

**Status: complete candidate partial theorem; written proof and self-review, fresh independent audit pending.** The theorem below concerns the proper angularly homogeneous subclass of the target kernels. The full radius-dependent target remains unresolved. The new interface is an explicit construction for smooth angular approximants and an entropy-controlled comparison limit for each fixed classical test. No existence theorem or Markov selection for a rough limiting process is needed.

## AH1 — Precise partial theorem and classical domain

Fix `d>=1`, `0<sigma=2s<2`, and `0<lambda<=Lambda`. Use exactly the domains

\[
D=[0,1]\times B_1\times\mathbb R^d,
\qquad Q=(0,1]\times B_1\times B_1
\]

from the target. Impose the additional hypothesis

\[
K(t,x,v,v+w)=a(t,x,v,w/|w|)|w|^{-d-\sigma},
\quad a(t,x,v,\theta)=a(t,x,v,-\theta),
\quad\lambda\le a\le\Lambda.
\tag{AH1.1}
\]

The angular coefficient is otherwise arbitrary measurable; in particular it has no continuity in time, position, velocity, or direction. The equality and bounds are required at the same interior base points as in the target, for every nonzero increment. Modifying a surface-null set of directions has no effect on the operator.

Let `f` be bounded on `D`, continuous in the equation interior, locally `C1` in time and position and locally `C2` in velocity, with these derivatives continuous on compact interior sets. Its values at exterior velocities need only be bounded measurable. Suppose the classical equation

\[
(\partial_t+v\cdot\nabla_x)f=L_af+h
\]

holds in `Q`, with `h in L-infinity(Q)`. Both norms below are essential norms. Then there are `alpha in (0,1)` and `C<infinity`, depending only on `d,s,lambda,Lambda`, such that

\[
\|f\|_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
\le C\bigl(\|f\|_{L^\infty(D)}+\|h\|_{L^\infty(Q)}\bigr).
\tag{AH1.2}
\]

The theorem here is restricted to this explicit `C1/C2` classical domain. An extension to CB7's broader formulation using only a continuous kinetic derivative and locally uniform absolute second-difference control would require an additional test-domain approximation argument; that extension is not asserted here. Neither is an extension to merely conditionally convergent principal values.

The restriction is independence of the **jump radius**, not independence of the receiving velocity. The kernel need not be symmetric under exchanging `v` and `v+w`. All dimensions, including two and three, are included.

## AH2 — Inputs and exact dependencies

The proof uses the following previously written and independently inspected results.

1. **AE5**, `angular_entropy.md`: every existing narrowly continuous weak forward probability law for (AH1.1), from any initial probability, has spacetime density `rho` with

   \[
   \int_0^T\!\int_{\mathbb R^{2d}}
      (1+\rho)\log(1+\rho)\,dz\,dt
   \le C_0(d,\sigma,\lambda,\Lambda)(1+T).
   \tag{AH2.1}
   \]

   This is used only for the explicitly constructed smooth processes below. Its AE4--AE5 independent audit is in `angular_audit.md`.
2. **CB2--CB5**, `conditional_holder_bridge.md`: uniform support of controlled open boxes, the projected-occupation-to-nearly-full-cylinder hitting argument, expansion chains, and the geometric level-set recurrence. Their probability arguments use actual processes, uniform projected occupation, and stopped comparison. The comparison is supplied by AH5 below through an approximation limit. Their constants are structural once the occupation modulus is structural. The proof and its separate support audit are recorded in `conditional_bridge_audit.md` and `support_audit.md`.
3. **NB2**, `nonlocal_bridge.md`: one-scale oscillation reduction with a globally bounded velocity strip implies the desired local Euclidean Holder estimate, by the clipping-tail induction. Its independent check is in `partial_audit.md`.

Source snapshots read for this candidate:

| File | Git blob |
|---|---|
| `angular_entropy.md` | `afbb41377b07fb255b50a9f6ea2f25b41e82cfcc` |
| `angular_audit.md` | `c4560d6a4d86244798ea656d32cccffdffa9fd01` |
| `conditional_holder_bridge.md` | `2cd23572809bca17986841017590f6810fba2d10` |
| `conditional_bridge_audit.md` | `459c2645d03de762cdd828034494921b31aad6ec` |
| `support_audit.md` | `36ed78a5a5941e30b9e6f629a0c208dda7858951` |
| `projected_hitting.md` | `74d190becf40462d9a469b9a74a21972569cb871` |
| `nonlocal_bridge.md` | `98b0ccf67dd52113fa215e4a5e93707b4d44edf3` |
| `partial_audit.md` | `495158bbb82be7efbb9d3ffed321efda0d6c8710` |

The geometric input in CB5 is the inspected Imbert--Silvestre covering corollary; the constant-reference density input in AE4 is the inspected Hou--Zhang theorem. No new application of a variable-coefficient heat-kernel theorem is made here. This proof does not apply CB7's minimizing kernel or its increment cutoff, which would leave the angular subclass.

## AH3 — Actual smooth approximating processes

### Coefficient approximation

Extend `a` measurably to all times and all phase space by an admissible constant outside the original base region. Preserve evenness by the extension. Mollify in `(t,x,v)` and, if desired, by an even approximate identity on the sphere. For `d=1`, the sphere consists of two points and evenness already identifies their values. This gives coefficients `a_n` with

\[
\lambda\le a_n\le\Lambda,
\qquad a_n(t,z,\theta)=a_n(t,z,-\theta),
\qquad a_n\longrightarrow a
\quad\hbox{in }L^1_{\rm loc}(dt\,dz\,d\theta).
\tag{AH3.1}
\]

For each fixed `n`, the base derivatives are globally bounded, so `a_n` is globally Lipschitz in `z=(x,v)`, uniformly in direction. The Lipschitz constants may diverge with `n`. Angular smoothness is not required for the construction; measurability in direction and uniform base Lipschitz continuity suffice.

### Radial jump map and its exact kernel

Let `N(dt,dw)` be a Poisson random measure with intensity

\[
dt\,\nu(dw),\qquad \nu(dw)=|w|^{-d-\sigma}dw.
\]

Define the jump amplitude

\[
F_n(t,z,w)=a_n(t,z,w/|w|)^{1/\sigma}w.
\tag{AH3.2}
\]

It is odd in `w`, bounded in norm by `Lambda^(1/sigma)|w|`, and satisfies

\[
|F_n(t,z,w)-F_n(t,z',w)|\le L_n|z-z'||w|.
\tag{AH3.3}
\]

The positive lower bound on `a_n` makes the derivative of the power function bounded on its range. In polar coordinates the map leaves the direction unchanged and changes radius from `r` to `a_n(theta)^(1/sigma)r`. Since

\[
r^{-1-\sigma}dr
=a_n(t,z,\theta)\,r'^{-1-\sigma}dr',
\]

the pushforward of `nu` by `F_n(t,z,.)` is exactly

\[
a_n(t,z,u/|u|)|u|^{-d-\sigma}du.
\tag{AH3.4}
\]

This is the reason for radial scaling rather than thinning by a discontinuous acceptance indicator.

### Existence, characteristics, and restart

Solve

\[
\begin{split}
X_t&=x+\int_0^tV_r\,dr,\\
V_t&=v+\int_0^t\int_{|w|\le1}F_n(r,Z_{r-},w)\,\widetilde N(dr,dw)
       +\int_0^t\int_{|w|>1}F_n(r,Z_{r-},w)\,N(dr,dw).
\end{split}
\tag{AH3.5}
\]

Here `Z=(X,V)`. The small-noise integral is square integrable since `int_(|w|<=1)|w|^2 nu(dw)<infinity`. On an interval with no large mark, Picard iteration works in the norm `E sup_(r<=t)|Z_r|^2`: the compensated-integral isometry and martingale maximal inequality bound the difference of two iterations by a constant times

\[
(t+ t^2)(1+L_n^2)\,
\mathbb E\sup_{r\le t}|Z_r-\widetilde Z_r|^2.
\]

On a sufficiently short interval this is a contraction; concatenation constructs the unique small-noise solution on every bounded interval. The drift `(v,0)` is globally Lipschitz and has linear growth. There are only finitely many marks with `|w|>1` on a bounded interval. At each mark apply the finite map `v -> v+F_n(t,z,w)` and restart the small-noise construction. Conditioning on these finitely many finite marks requires no second moment of their sizes. This constructs a nonexplosive adapted cadlag velocity and continuous position from every deterministic state, and a measurable solution map. Arbitrary random initial states follow by conditioning.

Pathwise uniqueness and the independent increments of the driving Poisson measure give the time-inhomogeneous strong Markov restart: after a stopping time, the same integral construction, with shifted absolute time and current state, is driven by the future independent Poisson increments. This statement is needed only for these smooth approximants.

Equation (AH3.4) gives the asserted jump compensator. The compensation convention in (AH3.5) is based on `|w|<=1`, whereas the usual output convention uses `|F_n|<=1`. Their difference is an integral of `F_n` on a bounded annulus bounded away from zero. It vanishes because `F_n` is odd and the cutoff difference is even. Thus the velocity has zero drift under symmetric output compensation and no continuous martingale part. The uniform upper stable bound gives the usual maximal tail and confinement estimates, independently of `L_n`.

The Levy jump formula for compactly supported smooth tests shows that its one-time laws solve the forward equation with coefficient `a_n`. These laws are narrowly continuous: the stable upper bound gives stochastic continuity of the velocity increments, and `X` is the integral of a cadlag path. They therefore meet AE5's existing-weak-law hypotheses. Smoothness of the law itself is not assumed or needed.

The construction applies verbatim to spatial drift `-V` and coefficient `a_n(t_*-r,x,v,theta)` for backward characteristics. Reflecting `x` to `-x` turns that drift into `+V` and preserves all angular hypotheses, so AE5 applies to the backward process as well.

## AH4 — Uniform occupation and vanishing generator errors

### Entropy implies the required occupation modulus

For every approximating process, every deterministic starting state, and every horizon `T<=Tmax`, write its full joint spacetime density as `rho_n`. AE5 gives (AH2.1) with one constant `C_T=C0(1+Tmax)`. For a Borel set `E` of finite joint spacetime volume and every `M>=1`,

\[
\int_E\rho_n
\le M|E|+\frac{C_T}{\log(1+M)}.
\tag{AH4.1}
\]

Indeed `rho log(1+rho)<=(1+rho)log(1+rho)`, so the integral of `rho` on `{rho>M}` is bounded by the second term. This proof is uniform over starts and over coefficients.

Stop a process while its velocity lies in a fixed ball `U`. For a time-space set `B`, its stopped projected occupation is bounded by the full occupation of `B times U`. Thus (AH4.1) gives

\[
\mathbb E\int_0^{T\wedge\tau}\mathbf1_B(r,X_r)dr
\le\inf_{M\ge1}
\left(M|U||B|+\frac{C_T}{\log(1+M)}\right).
\tag{AH4.2}
\]

The right side tends to zero with `|B|`. In normalized unit boxes it is a modulus depending only on `d,sigma,lambda,Lambda`; for instance `M=|B|^(-1/2)` gives a square-root term plus a reciprocal logarithm for small `|B|`. The probability-mass bound handles large sets. Conditional restart gives the same estimate after a stopping time, with structural constants, because it holds for every new deterministic state and starting time.

Kinetic translations, Galilean changes of frame, and dilations preserve (AH1.1). Thus (AH4.2) supplies exactly the normalized PO used in CB2--CB5 at every scale for all the approximants, independently of their Lipschitz constants.

### Error estimate for a fixed classical test

Fix a compact comparison region `K` in time and phase space. Let `G` be bounded, locally `C1` in time and position, `C2` in velocity, and have compact velocity support inside the classical region; assume its relevant derivatives are bounded on the slightly enlarged compact region. An additional spatial cutoff equal to one near `K` gives a global bounded test without altering its generator on `K`. Define

\[
e_n(t,z)=(L_{a_n}-L_a)G(t,z).
\]

For

\[
H_G(t,z,\theta)=\frac12\int_0^\infty
 [G(t,x,v+r\theta)+G(t,x,v-r\theta)-2G(t,x,v)]
 \frac{dr}{r^{1+\sigma}},
\]

the small-increment second derivative bound and the large-increment supremum bound give `|H_G|<=C_G` uniformly on `K` and on the sphere. Consequently

\[
|e_n(t,z)|\le C_G\int_{\mathbb S^{d-1}}
 |a_n(t,z,\theta)-a(t,z,\theta)|d\theta,
\quad
\sup_n\|e_n\|_{L^\infty(K)}\le B_G<\infty,
\quad
\|e_n\|_{L^1(K)}\longrightarrow0.
\tag{AH4.3}
\]

These constants may depend on the individual test; they will disappear in the comparison limit before any uniform regularity estimate is drawn.

For every start in the fixed comparison configuration and every stopping time `tau` before leaving `K`, (AH4.1) gives the useful uniform bound

\[
\mathbb E_n\int_0^\tau |e_n(t_r,Z_r)|dr
\le M\|e_n\|_{L^1(K)}
     +\frac{B_G C_T}{\log(1+M)}.
\tag{AH4.4}
\]

Here `t_r` is forward or backward physical time. First let `n` tend to infinity with `M` fixed, then let `M` tend to infinity. The left side tends to zero uniformly over all such starts and stops. This is stronger than weak convergence of laws, and is exactly the needed comparison control.

Every joint Lebesgue-null exceptional set has zero occupation under each `n`, by AE5. Hence an almost-everywhere differential inequality is sufficient in the following step, including for an evolution started at a point in that exceptional set: a single initial time has zero time measure.

## AH5 — Essential norms and exact comparison after approximation

First perform the essential-norm repair of CB7. Put `M=||f||_(L-infinity(D))`. Interior continuity implies `|f|<=M` at every interior equation point. Clip the exterior values of `f` pointwise to `[-M,M]`. This alters the function only on a joint null set and leaves its interior values and derivatives unchanged. For almost every `(t,x)`, Fubini shows that only a null set of receiving velocities was altered, so the collision integral at every compact interior base velocity is unchanged. The altered velocities are separated from that compact base region. The equation is consequently preserved almost everywhere with the same essential source norm, and the target interior function is unchanged. If `M=0`, the conclusion is immediate.

Normalize on a unit kinetic cylinder as in OS. Write `u` for the resulting function, now pointwise bounded by one on the whole velocity strip, and put `H=||h||_infinity`. For either sign,

\[
g=1\mathbin{\pm}u+H(t+1)
\]

is nonnegative on the strip and satisfies

\[
Tg-L_ag\ge0\quad\hbox{almost everywhere},
\qquad T=\partial_t+v\cdot\nabla_x.
\tag{AH5.1}
\]

Take a smooth `0<=chi<=1` equal to one near the closed velocity ball `B_(3/4)` and zero outside `B_(9/10)`, as in CB7, and set `G=chi g`. All comparison base points, successful support paths, and receiving level sets in CB2--CB5 are arranged strictly inside `B_(3/4)`, with fixed spatial and time margins. At these base points,

\[
G=g,\qquad TG=Tg,\qquad L_aG\le L_ag.
\]

The last inequality uses `g>=0` at all receiving velocities and `chi<=1`. Thus `TG-L_aG>=0` almost everywhere on the comparison region. The cutoff makes `G` a classical global velocity test, regardless of the original exterior-velocity regularity. A nonnegative spatial cutoff, equal to one on a neighborhood of every comparison and stopping position, supplies a bounded global test if needed.

Start the actual `a_n` backward process from `z=(t,x,v)` in a fixed comparison configuration. Stop it at any bounded stopping time `tau` before its base point leaves that configuration, including its first hit of the relevant open high-value set or the comparison boundary. The jump formula and optional stopping give

\[
\begin{aligned}
\mathbb E_nG(t-\tau,X_\tau,V_\tau)-G(t,x,v)
&=\mathbb E_n\int_0^\tau
 [-TG+L_{a_n}G](t-r,X_{r-},V_{r-})dr\\
&\le\mathbb E_n\int_0^\tau |e_n(t-r,X_r,V_r)|dr.
\end{aligned}
\tag{AH5.2}
\]

The inequality uses the original almost-everywhere inequality, not a pointwise inequality for a smoothed solution. Its exceptional set has zero occupation by AH4. The jump endpoint may overshoot the velocity region; `G` is defined, bounded, and nonnegative there, and the cutoff ensures the jump formula is valid. Position has no jumps and the spatial stop occurs within the chosen cutoff neighborhood.

Combining AH4.4 and AH5.2 yields

\[
g(t,x,v)\ge
\mathbb E_nG(t-\tau,X_\tau,V_\tau)-\varepsilon_n(G,K),
\qquad\varepsilon_n(G,K)\longrightarrow0,
\tag{AH5.3}
\]

uniformly over starting points and allowed stops in this fixed configuration. No limiting process or limiting stopping time is asserted. For a general bounded nonnegative classical supersolution of the original angular equation, the same cutoff and argument apply without the preliminary normalization.

## AH6 — Close the growth and oscillation argument before iterating

Fix one cylinder and one bounded nonnegative original supersolution `g`. All following comparisons concern this fixed function and fixed compact configurations.

For every approximant, AH3 supplies the characteristics and strong Markov restart required in CB2. Its open-box accessibility probability is uniform in `n`, because CB2 uses only the stable bounds, increment evenness, and a fixed finite-intensity change of measure. AH4 supplies the same structural PO modulus for all `n`. Therefore the entire probabilistic support-plus-hitting argument of CB3 gives one number `p_m>0`, independent of `n` and `g`, for hitting the original open set `{g>A}` in a nearly full cylinder from each point of its forward stack. The missing-volume threshold `mu` is structural and independent of stack height, exactly as in CB3.

At that hitting time, `G>=A`; on other stopping outcomes `G>=0`. Apply AH5.3 to this stopped event to obtain

\[
g(z)\ge A p_m-\varepsilon_n(G,K)
\quad\hbox{for every point }z\hbox{ of the stack}.
\]

Now send `n` to infinity. This proves the exact deterministic implication

\[
|\{g>A\}\cap Q_r|\ge(1-\mu)|Q_r|
\quad\Longrightarrow\quad
g\ge p_m A\quad\hbox{on its full }m\hbox{-stack}.
\tag{AH6.1}
\]

If the debut of the open set is a boundary point, continuity gives `g>=A` there. The standard small threshold adjustment gives the same statement with the desired strict or non-strict level convention. This is precisely the original-function conclusion needed for the covering argument.

The open-box comparisons in the expansion chain of CB4 are handled identically: the support probability is uniform for each approximant and AH5.3 transfers it to an exact lower bound for `g` after sending `n` to infinity. At each fixed radius the doubling chain is finite. Obtain its exact bounds before passing to another radius. Thus CB4 gives its structural polynomial radius restriction for the original `g`.

At this point the two inputs to CB5 are exact deterministic statements about `g`: high-density cylinders have small radius, and their complete stacks lie in the lower superlevel set. The geometric covering and level recurrence apply without any approximation errors. They give the same half-measure-to-point statement

\[
|\{g\ge1\}\cap Q^-|\ge\tfrac12|Q^-|
\quad\Longrightarrow\quad
\inf_{Q^+}g\ge c_*>0,
\tag{AH6.2}
\]

with constants depending only on `d,sigma,lambda,Lambda`. In particular neither a Hessian bound on `g` nor a Lipschitz constant of `a_n` enters `c_*`.

For the normalized solution `u`, choose the sign in `g=1+-u+H(t+1)` for which the corresponding sign set occupies at least half of `Q^-`. Then AH6.2 implies

\[
1\mathbin{\pm}u\ge c_*-H\quad\hbox{on }Q^+.
\]

Choose the structural source threshold `epsilon0<=c_*/2`. The other global bound on `u` gives

\[
\operatorname{osc}_{Q^+}u\le2-c_*/2.
\tag{AH6.3}
\]

This is OS for the angular subclass. The order of arguments is essential: first fix the function and comparison geometry, then let the smooth coefficient index tend to infinity to obtain exact growth statements, then apply the geometric recurrence. An infinite covering or Holder iteration is never performed with unremoved errors.

## AH7 — Tail iteration, scale closure, and the final scope

The class (AH1.1) is invariant under every kinetic Galilean scaling used in NB2: the increment changes by a positive scalar, so its direction is unchanged and its radial power transforms exactly. The globally clipped functions in NB2 remain equal to the original smooth function on their current interior equation cylinder; the changed exterior tail contributes the explicitly bounded source term estimated there. The angular coefficient itself is not clipped, truncated, or selected.

Apply the audited NB2 induction using AH6.3 at each fixed scale. At that invocation, choose its own compact velocity test and send its own coefficient approximation index to infinity before advancing the induction. No uniform derivative bound over all scales or common approximation sequence is needed. NB2 yields intrinsic oscillation decay with an exponent `beta in (0,min(1,sigma))`, and then the Euclidean exponent

\[
\alpha=\frac{\beta}{1+\sigma}\in(0,1).
\]

The fixed interior cylinders and source normalization in NB2 give (AH1.2) on the exact target interior region, with constants depending only on the stated structural parameters.

This is a candidate complete proof for the radius-independent angular subclass in the stated classical domain. It supplies actual processes and comparison wherever the argument uses them, but does not claim to construct an evolution for every rough angular coefficient. That unnecessary assertion is bypassed by the uniform error estimate AH4.4. It proves neither PO for arbitrary radius dependence nor the original unrestricted target.
