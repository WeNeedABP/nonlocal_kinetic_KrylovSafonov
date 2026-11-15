# Root audit of the exact-harmonic observation ledger

Date: 2026-11-15 UTC. Reviewer: `/root`.
Status: **CHECKED / NO GAP FOUND at the explicitly conditional scope**.

Full source reviewed:
`../notes/spatial_exact_harmonic_observation_retains_a_moving_fiber_current.md`,
Git blob `6c5d114edef58cf9c043a49866638d9c12548e76` (EHO v1).
Root proposed the observation augmentation; the displayed smooth-test
identity and its conditional posterior specialization were then
independently reconstructed from the frozen proof. The prior lag-worker
check of the transport-covariance sign is disclosed in the source.

For the actual observation `(free phase+N,h)`, conditioning makes `h`
measurable. Expanding the generalized relative entropy proves EHO3:
the raw-minus-projected deficit is exactly the native-coordinate
conditional entropy. Adding this observation decreases the source's
Bayes label risk, so the previously proved source and fine inequalities
remain available for the defined projected functional. This requires
no density, smoothness or fixed-dimensional graph for the h marginal.

The free coordinate has zero kinetic transport derivative, whereas
`D_0 h=-L_d h`. Its mark receiver is the actual latent-dependent
`h(z+(0,w))`. It cannot be reconstructed from the current output
and mark alone. With the already revealed shear, exact sheared-state
observation would instead reveal the entire latent state; the note
correctly excludes that as a smoothing construction.

For arbitrary smooth test means `a_i`, direct differentiation of
`sum[p_i log(a_i/h_i)-a_i+h_i]` gives the explicit time term
`sum(p_i-a_i)partial_r log a_i`. Its h derivative minus the native
support gradient is
`sum(p_i-a_i)partial_h log(a_i/h_i)`. Multiplying this by
`-L_d h` proves precisely the sign and coefficient of EHO9.
The remaining h action is `Phi_h L_b h`. Combining it with the
native coordinate actions gives EHO7, after subtracting the actual
`log(a_i/h_i)L_b p_i` and continuous loss terms. This independently
verifies the complete support identity EHO8--10.

The affine-support algebra giving `Z_a+S_a+R_a` has positive
reference coefficient `d=c-b`, with the full ground ratio retained.
Its harmonic errors are zero at both ends of each actual mark, but
native errors are not centered under the sender-biased jump prior.
The refit remains one grouped paired current. Bounded tests and a
fixed positive eta justify the finite ledger using the established
native brackets and fixed-stage harmonic derivatives; no density for
the continuous loss is used.

Only if the actual posterior is sufficiently regular may `a_i=u_i`
be inserted in this differentiated identity. Conditional centering
then removes the explicit time term and converts the remaining h
term into the covariance EHO13. It does not remove that covariance.
Without such regularity, the variational projected functional and
the smooth-test identities remain valid, but a normal-trace limit
is a separate unproved obligation. No zero-noise or posterior
chain-rule passage is supplied by this audit.

EHO is a correct relocation of the open refit into a moving-level-set
current. It neither closes BPE22 nor refutes a native integrated estimate.
