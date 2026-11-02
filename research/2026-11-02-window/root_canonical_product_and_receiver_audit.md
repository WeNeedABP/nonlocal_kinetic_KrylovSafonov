# Independent checks of canonical pressure product and singular receivers

Date: 2026-11-02. Auditor: `/root`.
Candidates read in full:

- `rank_canonical_pressure_product.md`, Git blob
  `9a7dcc53d745e234faa5c76c93d28e9276808273`.
- `direct_paid_residual_singular_receiver_law.md`, Git blob
  `c17bdafeddb637a18a6eddee188375774f798fc4`.

Verdict: **NO_GAP_FOUND in either stated auxiliary result.** CPP retains
finite global second velocity moments. BMC is a calibration of an
auxiliary receiving map, not a counterexample to the target.

## Canonical product

Adding a single initial independent Gaussian displacement to X preserves
X'=V and the martingale velocity. Both original and observed ranks are
uniform. The old rank determines X, so conditioning V through the
observed rank really does give T_epsilon u and T_epsilon e, rather than
a different hidden conditional moment. Convergence of the coupled
ranks, Jensen's inequality and density of continuous functions prove
strong Lr convergence of T_epsilon to the identity, including r=1.

The observed partial Legendre formulas give

    H_mm=1/rho, H_tm=J/rho,
    -H_tt=P-J^2/rho,
    det D2 H=-P/rho=-e_epsilon.

Thus pi q equals the conditional variance in uniform rank coordinates;
the integration measure is dm, not dx. Uniform first-moment bounds
control both first derivatives on compact mass strips. Uniform
convergence of the convex-concave potentials gives almost-everywhere
gradient convergence and then strong L2 convergence by domination.
The stated div-div identity for the Hessian determinant has the correct
sign: expanding it yields H_tt H_mm-H_tm^2. Its gradient products
therefore pass to the limit in L1. This proves Det D2 H=-e.

Direct nonnegative mollification of H has pi_delta,q_delta>=0 and
u_delta->u in L2. The same determinant identity now gives
pi_delta q_delta->e-u^2 distributionally. Positivity and compact
cutoff tests upgrade this to weak convergence of positive measures.
Under a whole graph the limit is zero, including its full local mass.
This is stronger than mere mutual singularity of the Hessian measures.

The final energy flux contains pi_delta partial_t q_delta. No bound
for this expression follows simply by dividing the vanishing product
by a regularization scale. The note does not make that inference.
It also correctly avoids importing the infinite-second-moment stable
tail into the conditional L1 second-moment argument.

## Singular physical receiver calibration

The Bernoulli product measure with digit bias p!=1/2 has all level-k
cylinder masses between m^k and M^k. Any interval contains a dyadic
subinterval of length at least one quarter of its length and meets
at most three dyadic intervals at the appropriate scale. This gives
the claimed upper Holder and lower power bounds. Their exponents and
the inverse Holder exponent all tend to one as p tends to one half.

The binary-frequency sets prove mutual singularity of the biased
measure and Lebesgue measure. Its strictly increasing CDF beta sends
the biased measure to Lebesgue measure; hence beta sends a uniform
input to a singular receiving probability. This is a statement about
the actual pushforward, not only the image of a null set.

Convolution of beta preserves both increment bounds with uniform
constants. The derivative is strictly positive because the original
positive derivative measure charges every open interval. The smooth
inverses consequently have the same uniform inverse Holder modulus,
without a lower derivative bound. The inverse-potential construction
H'=2B Psi gives the exact global maximizing map beta_epsilon.

The original and envelope gradients agree at contacts and both have
uniform Holder exponent alpha>sigma-1. Their first-order terms cancel
in the residual, leaving O(|w|^(1+alpha)), which is integrable against
the stated stable upper row. The same remainder and increment evenness
bound the original source of exp(-F_epsilon). These are smooth bounded
classical velocity-only solutions with uniform Lipschitz norm.

Uniform convergence of beta_epsilon gives weak convergence of their
smooth receiving laws to the singular law. An open neighborhood of a
null set carrying that limit contradicts any proposed common absolute-
continuity modulus, by the open-set Portmanteau inequality. Thus this
stronger receiver conclusion is valid for every fixed 0<sigma<2.
The intermediate map (c+beta(c))/2 still has a 2-Lipschitz inverse;
its proved bounded-density conclusion is fully compatible with BMC.
