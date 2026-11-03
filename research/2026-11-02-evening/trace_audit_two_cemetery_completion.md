# Audit of the two-velocity source completion

Date: 3 November 2026. Auditor: `/root/trace_geometry`.

Source: `entropy_two_cemetery_moment_completion.md`,
blob `5ff4e90651890ae0ea1c67454246c9ccd6e9ad3d`.

Verdict: **NO_GAP_FOUND** in TCM1--4 under the already audited FSC
hypotheses. I reconstructed the complete note, including the reflected
CDF sign and the retained signed phase source. The own-chart, rather
than old-chart, scope in TCM5 is essential.

The signed base measures `(q+b/M)/2` and `(q-b/M)/2` have the displayed
mass and momentum sum identities. Their Jordan completions at +M and
-M each have source minus that signed measure: positive Jordan mass
is present before its source time, while negative Jordan mass is
present after it. Both resulting cemetery measures are positive.
At every interior source atom the cancellations occur at its actual
spatial point. Summing gives zero total mass source and zero total
momentum source, with the stated finite constant total mass.

Therefore the raw completed hinge has precisely the positive moment
Hessian. No hidden time-only correction remains. Bounded support and
velocities give the gradient bounds needed for compact localized
chart images.

For the +M lines the positive crossing flux is `Mrho-j`. For a -M
line, differentiating the increasing moving CDF gives `Mrho+j` and
the identity

    flux = terminal - initial - source.

Its upper bound is consequently `m_T+|q|`, exactly as written. Both
fluxes are nonnegative because M>R. Replacing each half-line by its
complete line and applying Tonelli therefore preserves the upper
bound and proves TCM9. The cemetery Hessian factor is
`(v-c)(-c,1)`, so these are exactly the two positive fluxes required
for its absolute mass estimate.

The current being lifted remains the original ACTIVE physical current.
Thus there is no cemetery-cemetery current factor. Its own active-active
pressure estimate and the two mixed estimates give the complete
horizontal push mass. Synchronized spatial convolution followed by
the fixed-spatial-scale time diagonal, and the normal-current inverse
pushback, use the same already audited argument as FSC/CBL.

Finally the extra phase source is exactly
`-q_+ delta_M-q_- delta_(-M)`. It cancels only the two stated moments.
For a general compact entropy it remains
`-eta(M)q_+-eta(-M)q_-`, with no favorable sign asserted. The completed
law is not claimed to inherit a stable row or a particle martingale
representation. Consequently raw convexity and a normal own-chart
lift do not transfer TEC, identify a source-history subcurrent, or
remove the weighted/old chart-transition obligation.
