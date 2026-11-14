# Independent audit of logarithmic terminal weights

Date: 2026-11-14 UTC. Reviewer: /root.
Candidate: LGR, `notes/logarithmic_terminal_weight_fine_budget_and_sharp_reaction_test.md`,
exact blob `ea96b762f3e149070b11a179da878d81ca5f87e4`.
This is a written reconstruction, not formal verification.

The large-age stable convolution bound follows by splitting receiver
space at A^(1/(2 sigma)): the inner density-volume product is
O(A^(-d/(2 sigma))) and the outer weight is O((1+log A)^(-p)).
Integration against dA/A is finite precisely for the used p>1.
For the displacement tail, splitting age at R^sigma gives a short-age
term z k(R) and a long-age term O((log R)^(1-p)); after division by z
and R=tau^(gamma-1), both are O(z^(-p)). The original separated-level
classifier therefore retains an integrable fine error and its same
native source and horizon limit order. No positive velocity moment
is asserted.

The fixed-floor receiving replacement uses compact receiver space
first, with the original product-channel receiving identity, and only
then sends its truncation radius to infinity. Large original senders
are paid by g(V); separated large receivers are paid by the radial
tail of |y|^(-d)k(W). This is a vanishing fixed-floor error, not a
linear uniform risk clock. The absolute ground-reaction tail follows
from the locally integrable |y|^(1-d) convolution against |grad k|;
the three regions in LGR9 are sufficient in every dimension, and
in dimension one the finite L1 norm of grad k gives the bound directly.

In the Cauchy calibration, K_tau(y)=arctan(|y|/tau)/(pi|y|) is the
exact integral of p_A/A. The limiting color densities and Bayes risk
coefficient in LGR14--15 have the correct normalization. One center
is always at distance at least one, supplying the integrable scaled
minimum used for dominated convergence. The apparently exceptional
reaction region |f-x_i|<tau^a is controlled by the opposite-color
density, and its normalized contribution is O(z tau^a). Off that
region the reaction multiplier times tau z tends to p and is bounded.
The same decomposition makes the lower-face ratio tend to zero:
p_tau(W)/K_tau(W)<=1 globally and is O(tau^(2-a)) off the small region.

Thus the total logarithmic risk exponent p+1 and the separate reaction
coefficient p are consistent. Restoring a sufficiently small positive
Gaussian width at each fixed tau is justified by finite receiver mass
and the fixed-floor continuity argument; the width stays fixed when
the current is differentiated.

No gap found at the stated scope. The example is a frozen finite
prior and does not satisfy the native common-continuation and fixed-
future constraints. It invalidates the proposed universal coefficient
p-1 inference, not a native signed-prefix estimate or the target.
