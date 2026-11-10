# Scoped audit: fixed-clock broad source and fast-weight Brownian limit

Date: 2026-11-10 UTC. Reviewer: /root.

CANDIDATE_VERSION:
notes/fixed_clock_dilated_source_and_fast_weight_diffusion.md,
Git blob f6bc228d23bce4e0fa99d8f04cefd983bed4ee21.

VERDICT: **NO_GAP_FOUND in the stated auxiliary scaling, weak-limit,
and conditional fixed-decoder criterion.**
The required actual spatial occupation estimate is not proved.
This is written independent reconstruction, not formal verification.

## Genuine source and product change of law

The complete candidate was read. Under v=Ru,y=Ru', both the lower
stable density and g_R(v)r_R(y) acquire R^(-d-sigma).
The source remains genuinely dominated by the original row.
Its total rate is g_R(v), not g(v), and its transformed rate is
a_*R^(-sigma), not a_*.

The normalized original row retains evenness and the same bounds.
Homogeneity gives the exact potential factor R^(-sigma).
The initial normalizer a0(R)=integral r0(v)g(v/R) is bounded below
by a0(1)>0 and tends to g(0). Thus the initial product denominator
cancels, leaving the uniform endpoint density in FCD6.
The potential is bounded below, and its positive part is locally
bounded in velocity. Finite cadlag paths make its integral finite.
The stopped FGT martingale argument gives a true bounded density;
its strict positivity gives equivalence on each finite horizon.
The initial spatial and tag laws are unchanged.

Multiplying the transformed marked rate by R^(2+sigma) gives
a_*R^2, with receiver eta_R and covariance R^2 Sigma.
The Poisson likelihood and its q-moment in FCD8--9 have the correct
power 2q+sigma(q-1). FCD10 is a bounded-observable Holder transfer;
no unbounded native energy is passed without a separate moment bound.
Unlike ARH, the physical horizon stays fixed.

## Residual normalization and source-start estimates

In (X,U=V/R), the exact generator is
R u.grad_x+R^(-sigma)L_res+a_*R^2(P_eta-Id).
The residual normalized row can depend on the full true state and
is not even. Its large-jump compensation remains included.

FGT/RLB's velocity-only potential, tail and Lyapunov arguments do
not differentiate x or use the value of the transport multiplier.
Changing to normalized velocity time therefore gives duration
R^(-sigma)ell, even though transport then has speed R^(1+sigma)u.
The uniform initial normalizer gives the same bounded stopping
moments for the first leg as for subsequent fresh source draws.
Uniformity in an arbitrary specified velocity is not assumed.

Last-reset renewal at rate a_*R^2, combined with residual growth
exp(kappa R^(-sigma)ell), proves uniform normalized P-moments and
the Lp drift envelope. The short-leg bracket is
C sqrt(R^(-sigma)ell); its exponential-age average costs
C R^(-1-sigma/2). Multiplying by the expected 1+a_*R^2T starts
gives the full integrated bracket C_T R^(1-sigma/2).
Every final partial leg and every receiving tail is retained.

## Corrector and Brownian identification

For Z=X+U/(a_*R), transport cancels the mean reset drift.
The remaining full drift has prefactor R^(-1-sigma)/a_* and
vanishes in expected total variation. The full residual martingale
has maximal squared error C R^(-1-sigma/2) by the bracket estimate.
The reset bracket is exactly
a_*^(-1) integral(Sigma+U tensor U)dt.

The generator identity divided by a_*R^2 averages bounded smooth
velocity tests to eta. Its residual drift term is controlled by the
full bracket just obtained and the Lp envelope. Smooth truncation
and the P>2 moment then give the deterministic bracket limit
2t Sigma/a_*.

A stopping-moment union bound over O(R^2) actual leg starts gives
P(sup|U|>epsilon R)<=C(1+R^2)(epsilon R)^(-P)->0.
The constant is uniform even on the first full leg because
R^(-sigma)T<=T. Thus the corrector disappears uniformly in
probability and reset martingale jumps vanish. Drift, bracket
increment and martingale bounds give tightness. The martingale
limit has deterministic bracket and is Brownian in a filtration
containing the immutable initial tag and starting position.
Consequently its increments are independent of those initial
variables. The unique limiting tagged law is the asserted common
Brownian convolution on the unchanged physical clock.

The joint occupation product limit follows from the same tensor
test as ARH; the transport contribution is now O(R^(-1)).
It is only weak local equilibrium. No original or transformed
density is used in this derivation.

## Conditional fixed-decoder criterion

If one specified original law already has
I=chi(t,X_t) almost everywhere in physical time and path measure,
each finite equivalent change preserves precisely that same chi.
There is no time rescaling of the decoder in FCD.

Uniform integrability of the ACTUAL spatial occupations relative
to dt dx on compact positive-time boxes, together with path
tightness, would pass this fixed bounded Borel function to the
Brownian limit by continuous approximation and small-set control.
The limiting tagged Brownian densities overlap on a ball, which
contradicts exact separation by that chi.

This is a valid sufficient premise, not a proved conclusion.
Uniform integrability of the nearby corrected coordinate would
not imply it for X. If the native alpha,j family varies directly,
the decoder may vary even on this fixed clock; uniform
integrability alone would then not suffice. The candidate states
both distinctions explicitly, as well as the required nontrivial
tagged birth fibers when an additional birth coordinate is observed.

FCD is a fast-weight compatibility refinement of the archived
fixed-clock fast-reset experiments. It does not claim an
improvement over their observed mixing estimates and does not
resolve their microscopic trace/occupation gate. No unrestricted
Holder theorem or counterexample is obtained.

