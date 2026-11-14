# Root audit: actual amplitude and conditional-fiber interfaces

Date: 2026-11-14 UTC. Reviewer: /root.
Verdict: PASS for the exact auxiliary statements and explicitly
conditional implications. The authoritative Holder target is unresolved.
This is a written mathematical review, not formal verification.

## Exact reviewed sources

- SCA v1: `conditional_current_self_absorption_and_exact_edge_weight_obstruction.md`,
  `4b2bd7a739d5266cace86b618351d5712d3a4a48`.
- IAG v2: `ira_amplitude_bit_risk_keeps_its_age_and_ground_forces.md`,
  `307e76b86c07e61a57a6605420b1705007251734`.
- FVC v1: `conditional_velocity_fiber_dispersion_and_exact_transport_coercivity.md`,
  `51672f7ed7c6f88610ddb4c0b660290f45356397`.
- KDL v1: `positive_kernel_deletion_controls_weighted_bit_risk_variation.md`,
  `ddad2a3575cd977115c49c21f4d28d84acb76e8d`.

The files are in the adjacent notes directory. Separate exact-file
audits have been supplied by other workers. Root contributed to the
forced functional, its scalar sign check, the matched age-force
discussion and the request for the fiber formulation; those parts of
this review are not independent provenance.

## SCA: complete current and feedback signs

Moving the symmetric generator from the likelihood onto the original
bit loss gives `P=-2 int m Lu+int v Gamma u`, hence `C=-P` for
the stated common channel. Substituting `E<=P+B+C0 R` into
`C<=-J'/2-dD+A E` gives `(1+A)C<=-J'/2-dD+AB+AC0R`.
Subtracting the actual lower face B leaves exactly SCA3. In particular
no assumption A<1 is used. This does not establish the three premises
for a differently weighted physical channel.

For the two-output edge, direct subtraction gives

    u1-u0=-epsilon delta/((1+epsilon)*(1+delta+epsilon)).

The exact formulas for c, v and the majority kernel square give
`H=-2(Lambda-lambda)epsilon^2 delta^2(1+o(1))`,
`D=2lambda epsilon^2 delta^2(1+o(1))`, and
`E=(lambda/2)epsilon^2 delta^2(1+o(1))`.
Their ratio is the displayed `2(Lambda-lambda)/lambda`.
The scalar theta contraction therefore cannot alone imply the proposed
uniform numerical edge bound. The source does not promote one edge
to an integrated stable or native counterexample.

## IAG: every auxiliary force is retained

Integration by parts in b gives

    L0 int_a^infinity p_b db/b=-p_a/a+int_a^infinity p_b db/b^2.

At fixed tau, the corresponding output generator shifts F by tau w.
It shifts BOTH K(y) and k(W). The product rule therefore adds exactly
`K Lk+Gamma(K,k)`, while the positive age-bulk term must be subtracted
to recover the lower-age derivative. The signs in IAG4--6 check.

For arbitrary forced moment equations, differentiating the SAME
unweighted posterior gives the forcing

    (1-2u)F_w+u^2 F_v-2c(F_n-u F_p).

With I binary this is the latent force tested by
`q(I-u)^2-2c(I-u)`. Its second term is essential. For q=lambda on
color zero and q=Lambda on color one, the color-one test divided by
`(1-u)^2` is `Lambda-2u(Lambda-lambda)`, verifying the restricted
high-contrast sign witness. There is no assertion of an unfavorable
integrated force for every law or contrast.

Comparing a physical V+w jump at fixed F to the output F-tau w
jump leaves `K(y-w)[k(W)g(V+w)-g(V)k(W-w)]`; its paired counterpart
has the opposite signs of w. The outgoing terms cancel. This checks
both incoming terms in IAG15 and the reverse-current sign in IAG16.

For the ungrounded finite-upper-age comparison, integration by parts
retains `p_(b*)/b*` in U. Thus `LK=U-p_a/a`, and `C=B-P_U`.
The full forced test has absolute value at most
`[1+2(Lambda-lambda)/lambda]q(I-u)^2`. Moving that multiple of
`P_U=B-C` to the left gives IAG21 WITH its density cross retained.
This checks the positive restricted absorption and also the reason for
the finite upper age: the unconfined critical infinite-age kernel
cannot be treated as a finite risk.

Finally the source explicitly distinguishes a fixed-snapshot
partial_a derivative from the full trace a=A tau. The latter includes
the original evolving law, output map, normalization and source faces;
no derivative of measurable q is invented. This is an exact interface,
not a completed physical-time telescope.

## KDL: total variation for the actual confined likelihood

For positive deletion `K'=-H`, the Brier envelope derivative is
`R'=-int H(I-u)^2=-B_I`. The weighted risk is not optimized for its
own q weight; its derivative must therefore retain the same posterior
response. Differentiating gives exactly

    J_q'=-int H[q(I-u)^2-2c(I-u)].

Since `|c|<=(Lambda-lambda)u(1-u)` and
`u(1-u)<=|I-u|` for EACH bit value, the absolute derivative is at
most `[Lambda+2(Lambda-lambda)]B_I`. Its integral bounds TOTAL
VARIATION by the drop of R, not just the endpoint difference of J_q.
Finite deletion steps follow by interpolation through the decreasing
positive likelihood and then by positive limits; no new posterior is
substituted in this argument.

The actual IRA lower-age derivative at fixed tau and z is exactly
`-g(V)k(W)p_a(W-V)/(a z tau^d)`, so this theorem applies directly,
including the original terminal factor and full tails. At fixed
positive a0, that confined finite observation dominates the kernels
as a increases, proving the stated vanishing upper-age risk by dominated
convergence. Multiplying by a varying common normalization adds its
actual derivative, as the source records. None of these facts permits
an infinite unweighted mark sum or a physical-time derivative of q.

## FVC: the exact dispersion relevant to spatial transport

The median minimizes `E|p.V-b|`; integrating its lower and upper
tails gives the CDF expression. The bounded centered dual is attained
by the median sign, with its value on the median atom chosen to make
the mean zero. The independent-pair bounds follow respectively by
the triangle inequality and by averaging possible centers. The
seminorm and nondegeneracy claims then follow from finite first
moment, compactness of the unit sphere, and the fact that zero
dispersion means p.V is constant almost surely.

Completing the square gives exactly the conditional covariance in
the squared version. The variance-one rare-tail example correctly has
absolute dispersion sqrt(epsilon), so covariance without uniform tail
control is not a quantitative L1 replacement. The two-sided mass and
all-center small-ball premises give the displayed lower bounds directly.

Applied fiberwise, these are algebraic inequalities for every actual
temporal derivative; they do not require that the separately optimal
centers be realizable by one global field. A spatial field has exactly
zero velocity generator and square, leaving its FULL transport
derivative in the inequality. A literal positive product-birth velocity
law supplies uniform two-sided mass, but the needed source derivative
trace is not thereby proved.

The CGL/CGQ projection proof is parentwise and colorwise before mixing.
It therefore holds on a single graph branch, whose exact conditional
velocity fiber is Dirac. This verifies the separation from joint
likelihood spread. On the two branches, the equal weights and constant
separation D give absolute dispersion D|p|/2 and variance D^2/4,
recovering SGL. Neither frozen example is asserted to be an actual
old-source kinetic law.

## Remaining target obligations

The signed terminal reaction RKR10/PCC6, compatible source/fine estimate
for any changed population, and the actual full-mark/time telescope
remain unproved. These exact identities identify the missing inputs;
they do not replace them with value closeness or frozen geometry.

## Final exact interface checks

FVC's final pin changes only parentheses in the pair-variance formula,
making the intended expectation of the square explicit. The proof
reviewed above already used that expectation; no theorem changed.

NGM v3, `696d0415be43bca3db472f8421ca84438e2e0abd`, was read in full.
In its inner expansion the ground difference vanishes at w=0, so
the kernel Hessian costs |w|/s^2 and the paired second derivative is
O(1/s), rather than O(1/s^2). Integration gives s^(1-sigma), which
is paid by any chosen fraction of the s^(-sigma) lower face plus a
constant. The far-output example uses the ACTUAL moderate sender
ground exponent d+sigma and the fast terminal weight. Its physical
incoming ratio is bounded, whereas the output jump to the terminal
core removes that fast weight. The displayed divergence is therefore
a valid pointwise split obstruction. The added scalar identity
E_phys=E_g-E_a cancels the terminal commutator in the COMPLETE matched
kernel current. It does not cancel the characteristic terminal
dilation, and prevents an unwarranted integrated no-go conclusion.

FST final, `c30aeb829b11095a61ce56bc2c4ed283e220314c`, was read in full.
For its fixed product family, parent collision acts on a quantity
independent of V and is zero. Parent Dynkin then gives the exact
T_V versus T_W difference, including the parent birth and endpoint
ledger. Solving for T_W theta gives the stated receiving collision
and signed mismatch transport with the correct signs. In the face
example, differentiating h=-t cancels the v derivative, while the
full stable multiplier cancels the derivative of the exponential.
At h=0 the value and velocity square vanish but the time derivative
does not agree with that of the spatial theta. The scope is a face
substitution diagnostic, not native all-time work.

OBV final, `7eb7c0076c86f11f6b91a934af295938340e5815`, was read in full.
The centered old-bit witness has covariance
min(pi0,pi1)(m1-m0); truncating its support and recentering under that
same truncated fiber preserves zero mean without moment assumptions.
At a literal product birth both conditional velocity laws agree, so
this PARTICULAR witness is zero, although median-sign witnesses can
give positive dispersion. Root checked these algebraic statements.
The pinned NKT/RVP source-scope claims were additionally checked by
the independent audit `831269699b809aeb84f5885b8d58127debb12ef5` after
full reads of those sources. A fixed Borel witness version must be
used in any actual NKT variation pairing; the conditional occupation
version alone does not identify a trace on a possibly singular
variation measure. OBV6 remains an unproved sufficient interface.
