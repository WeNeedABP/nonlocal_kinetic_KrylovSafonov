# Independent audit of compact-source and one-anchor density countertests

Date: 2026-10-29. Auditor: `/root`.

Frozen sources:

- `trace_compact_phase_outgoing_subsolution.md`, Git blob
  `0409e1d33cb95f1b79f3bdeaf92e8a1bda2508cf` (CPS1--5).
- `trace_anchor_gliding_hump_density_countertest.md`, Git blob
  `5403dc81f2b143a88c47fa1137055f08958449ea` (AGH1--6).
- The independently checked NSR/TNR finite-source realization
  interfaces and their recorded source chains.

Verdict: **NO_GAP_FOUND in CPS and AGH with their explicit scopes**.
I requested and checked CPS2's restriction to the single-interval
bumps actually used, instead of an unnecessary general statement
about arbitrary compactly supported nonnegative functions. The
author made that restriction before the frozen versions above.

## 1. Outgoing layer pays the spatial cutoff

The product weight W=eta^2 chi+eta(1-eta)omega equals chi near the
phase origin. The interpolation of omega between its left and
right versions occurs where eta=1, so it creates no extra W_x term.
Away from the phase origin, the positive profile F and its needed
weak velocity derivatives are bounded relative to F on the compact
regions involved. For each fixed single-interval bump, a fixed
interior receiving interval contributes positively near its flat
endpoints; its small-mark negative Taylor contribution tends to
zero there. The finite remaining negative part is proportional to
the bump itself. This verifies the needed CPS2 commutator bound.

Near x=R, eta'<0 and eta<1/4 make W_x nonpositive. Transport is
therefore favorable on outgoing velocities v>=0. For incoming
velocities -1<=v<0 the outgoing bump itself vanishes, while its
commutator receives a uniform positive contribution c_R F from
velocities in (1/4,1/2). Multiplied by eta(1-eta), this has order eta.
The unfavorable transport term has order eta|eta'| and the other
negative terms have order eta^2 chi. Since eta and eta' both tend
to zero at the boundary, the positive import dominates on one fixed
boundary layer. The left boundary is identical with reversed signs.
The remaining compact interior has eta bounded below and is paid
by a finite C_R. This proves the lower source inequality without
dividing by an unbounded logarithmic spatial-cutoff derivative.

Near the origin the weight reduces to the previously audited BCV
velocity cutoff. Its L1 commutator estimate uses gamma<p, exactly
as stated. Away from that point the weights are smooth and compact,
so the small-mark Taylor bounds and stable tails give absolute L1
integrability. Testing expanding cutoffs proves zero total mass.
No distribution supported at the origin or spatial cutoff boundary
has been discarded. Fixed jump cutoff four gives the exact compact
source velocity support [-5,5]. The lower spatial singularity remains
because the weight is unchanged near the origin.

Finally q_R<=C_R |x|^(-gamma/p) on its compact phase support. Since
gamma<p, this is an integrable spatial envelope. Its domination by
a finite multiple of g_R tensor nu is valid for any fixed nu with
a positive lower bound on the chosen compact velocity interval.

## 2. Disintegration and the one-law quantifiers

The Galilean transform retains jump sizes, velocity drift zero and
the same ellipticity interval; the singular lower density travels
along x=c t. Adding a positive admissible component to the initial
law makes its initial density exactly g_R tensor nu. This is a
genuine mixture of full laws, not conditioning on a future event.
Initial-X disintegration preserves the martingale identities on a
countable core and the exact same conditional initial velocity law
nu for almost every selected x. Coefficients may retain their
initial branch history; no uniqueness is used.

The lower moving density has infinite spatial square integral on
the chosen interior rectangle. Fatou therefore makes its Gaussian
blurred norms diverge. Jensen then supplies some conditional anchor
law with arbitrarily large blurred norm, at an arbitrarily small
chosen blur. Translating that anchor to zero shifts the interior
rectangle by at most R; the explicit spatial margin keeps it inside
the requested rectangle. Ellipticity is unchanged even though R,
the subsolution source constant, and the mixture weight vary.

The final countable gliding-hump construction is necessary and is
present. For component weight omega_k, requesting norm >n/omega_k
makes the mixed law's nonnegative blurred density have norm >n on
each basis rectangle along radii tending to zero. If this one law
had an L2 occupation density on any open rectangle, convolution
contraction on a smaller rectangle and the Gaussian tail across
its positive spatial margin would bound those norms uniformly.
This is the stated contradiction, including the possibility that
the occupation initially has a singular part. Uniform moment bounds
come from the common initial law and structural jump bounds, not
from the varying source constants.

## 3. Common-state and tag scope

State averaging the scalar flux and superposing preserves the
total one-time marginals and the exact initial law. For the
two-anchor version, defining I from X_0 in the final martingale law
does make both conditional branches solve its common Borel
coefficient martingale problem. It does not preserve their prior
separately tagged marginals and does not make I readable from the
current position. AGH states both limits explicitly.

A full-support Gaussian nu gives the no-L2-patch conclusion
throughout positive spacetime. A compact receiving law gives only
the open cone where its velocity density is bounded below. Bounded
jumps and Gaussian nu retain every polynomial phase moment.
Neither the sharp nearbinary field, its O(alpha) jump energy, nor
an immutable spatial label is constructed. The conclusion excludes
a generic density shortcut, including one based only on the anchor
geometry, but supplies no counterexample to the exact Holder target.
