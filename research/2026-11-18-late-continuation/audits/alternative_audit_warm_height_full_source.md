# Independent audit of warm proximal height with a full bounded source

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.

Reviewed source: `notes/communication_warm_height_storage_full_source.md`,
WHS31 v1, Git blob `d1394d9d8ac10a0054d9e22d08430a3eee2b6cc1`.

**Verdict: NO_GAP_FOUND at the stated one-field scope.**
This is not a complementary native pair, an obstruction to
unconditional averaged overlap, or a counterexample to the original
regularity target.

## 1. Source reconstruction

I read the complete WHS31 proof and reread the exact SOF and NSE sources
`8722c1037b5281e83375a0a2b2e89c891a4c2300` and
`15ac751466206b6d6582058b09d1e3eaa28de537`. I had independently audited
BSC31 v1, and the NBG input is used only for its already scoped actual
selected-law ledger. The additive stable process in WHS Sections 2--4
defines the deterministic backward solution; it is not substituted for
the physical Brownian proximal law.

Each lower bound in the prescribed interval for p is strictly below
`2/sigma` when `0<sigma<2`, so the parameter interval is nonempty.
The choice of beta makes the power confinement sublinear, stable
integrable, and `R^beta=o(a^2)`.

## 2. One-large-mark coarea and the full initial receiver seed

Split the additive Poisson marks at `delta R`. The probability of two
or more such marks is `O(R^(-2 sigma))`. For the remaining compensated
small-jump velocity, the exponential parameter `c log R/R` gives a
moment exponent bounded by `C(log R)^2 R^(-sigma+c delta)`. Choosing
c for the desired polynomial tail and then delta small makes the
small-jump displacement of a fixed fraction of R have probability
`O(R^(-K))`.

On the remaining velocity-band event, the single large mark has size
comparable to R. After removing it, the condition on the integrated
coordinate restricts its time to an interval of length `C a/|w|`.
Integrating its original Poisson intensity gives `C a R^(-1-sigma)`.
This calculation does not condition a feedback law or assume a kinetic
transition density. It proves WHS6 in precisely the required range.

At time zero the terminal forecast coordinate is
`x-integral_0^H s dL_s`, independent of the initial velocity. Therefore
the velocity operator acts only on Q_a in WHS10. The bound WHS12 uses
scale-a second derivatives on the enlarged velocity interval and the
distance-R tail of Q_a outside it. Combining it with WHS6--7 gives
every term of WHS13. In particular the conditions

    p>3/(1+sigma),  p>1/sigma,  p>(2-sigma)/sigma

pay all powers in WHS11 and WHS13. The remote receiver contribution
has not been omitted.

Since `h_a>=Psi>=1` and its value at the origin tends to one, every
global initial minimizer tends to the origin and its value tends to
one. At that genuine minimum the unpaired full receiving differences
are nonnegative and their integral is exactly `L_1 h_a`. This proves
the uniform receiving seed from WHS13 and the global confinement
operator bound. The full two-sided source is bounded because u_a
solves the exact backward constant-row equation and `T Psi=0`.

## 3. Actual broad-law bounds and remote-cell scaling

Testing the initial envelope by its center gives
`E D_0<=C(a^(2-sigma)+R^beta)=o(a^2)`. The original BSC/NSE ledger
then gives action `O(a^2)` and positive material work `O(a^(2-sigma))`
on the actual selected Brownian law. The latter does not bound all
material variation by a smaller scale.

In an interior remote cell, division by a^2 and subtraction of the
free flight gives the limiting potential

    M_0 psi(y-tw) Theta(q+w).

The remaining stable increments divided by a vanish in probability
uniformly in time. Bounded terminal derivatives, the margin of the
velocity cutoff, `a/R->0`, and `R^beta/a^2->0` justify uniform
convergence through two y,w derivatives on compact sets.

This compactness is not assumed along an already bounded trajectory:
the lattice competitor `w=-q` has scaled stable expectation
`O(a^(-sigma))`. Nonnegativity and the quadratic penalty give
`|w|<=C(1+|y|^(beta/2))`; the actual equation `y'=w` then bounds y
and all winners on the fixed horizon. This closes the trajectory
localization used in the uniform convergence.

## 4. The warm branch and actual global receiver comparison

The Brownian tube event has a fixed positive probability independent
of a and the remote cell. Before the ramp, the competitor `w=eta_t`
has zero limiting field cost as long as the forecast argument stays
in the zero region of psi. Its quadratic penalty is uniquely minimal.
The stated first-exit bootstrap and the strict d_0 margin prove this
relation uniformly, and the short ramp gives WHS18.

On the post-ramp strip, for every `u in [-0.45,0]`, the forecast
argument lies between d_1 and L. The limiting objective is exactly
`M_0 u^2+b(u-u_c)^2`. For `u>=0` the quadratic penalty alone is at
least `b u_c^2`; for `u<=-0.45` it is strictly larger than that value.
Thus the displayed quadratic branch is the unique GLOBAL minimizer,
including all other periodic wells and far velocities. Its minimum
is uniformly positive. The bound on kappa keeps the entire actual
trajectory in the strip; finite-a uniform convergence also handles
Young-measure winner realizations. This proves the all-warm lower
height bound with a fixed positive prior fraction.

## 5. Conditional compression and precise limitation

For a common residual Brownian path and two parameters in the same
good cell, the pre-ramp velocity difference is `a Delta q`, the ramp
cost is `O(a epsilon_t)`, and the post-ramp velocity difference is
`a kappa Delta q`, up to uniform o(a) errors. Integrating these
differences gives WHS23. With the prescribed choices, its ratio to
`t a Delta q` is below one half simultaneously for all warm times.

The original scalar ordering places the entire parameter interval
inside the corresponding endpoint interval. Its uniform-prior mass
therefore contradicts the proposed conditional density cap whenever
the capture constant is greater than one half. This comparison does
not assume that the endpoint law itself has a density.

The conditional nature is essential: the construction does not rule
out a different favorable Brownian event, nor prove disjoint
unconditional color occupations. Its field is not coupled to a second
opposite native deficit from one sharp profile. Only the specified
one-field warm-height and universal conditional-capture deductions
are ruled out.
