# Independent audit of RGC27 receiving domination and spatial channels

Date: 2026-11-17 UTC. Reviewer: `/root/joint_current`.
Target: `notes/audit_pressure_student_large_receiver_domination_and_spatial_garbling.md`,
RGC27 v1, blob `5f45a9a11c2e50b51dc61cb6b4d10007a38a5fc7`.
Result: **NO_GAP_FOUND** at the stated large-jump/Student/product-channel scope.

The RGP upper receiving comparison is colorwise and uses the actual
sender at the same X. The matched Student kernel has the stated
subconvolution bound: at every convolution point at least one of the
two arguments has size at least half the output size; that factor is
bounded by a constant times the output kernel and the other factor
has unit mass. Scaling gives the bound at epsilon.

Convolving the ACTUAL restricted receiver and discarding only its
nonnegative gray indicator therefore gives
`kappa_large,A^i<=C Lambda epsilon^(-sigma) mu_A^i` as a physical
dt-occupation measure inequality. A large-jump exit has an ordinary
dt compensator with a finite bounded rate; no continuous hitting
trace is being equated to a dt density.

Applying the SAME post-processing Markov kernel preserves each
colored measure inequality. Testing it by the nonnegative loss
`(i-u_B)^2` proves RGC7 at the ordinary posterior. The Bayes
conditional-variance identity for A to B, valid also for finite
measures, gives the exact risk increment in RGC8. Splitting the
receiving loss around u_A and using the colorwise domination on
the remaining square yields RGC9 with its factor two. Inserting
the already audited RGP estimate gives RGC10 and its actual
same-law native-error term.

For a cutoff r<epsilon, shifts up to epsilon preserve the Student
kernel within a fixed factor; integrating the stable measure over
that annulus costs `C r^(-sigma)`. The remaining larger marks use
the proved subconvolution bound. This gives the sharper direct
clock in RGC11. It remains divergent as r decreases to zero at a
fixed observation width.

The post-processing channel may use only the already observed A
and physical time, with the same kernel on ordinary and receiving
measures. Independent spatial noise satisfies that condition.
Unobserved latent V or its realized velocity noise does not. In
particular the correlated kinetic Gaussian has not been identified
with this Student/product channel. Continuous and initial removal
atoms retain their trace/secant terms. No full physical-current
identity or target closure is supplied by this domination alone.
