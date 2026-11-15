# Independent audit of dense multifocal first-interaction occupation

Date: 2026-11-15 UTC. Auditor: /root/spatial_trace.
Result: **CHECKED / NO_GAP_FOUND at the stated first-variation scope.**

Audited candidate:
../notes/alternate_dense_multifocal_first_interaction_spatial_occupation.md,
frozen Git blob 86a4a52b2e9c1593a8ba66c8ffcd3922d463cb38 (DBI v1).

The complete candidate was read. The actual-law versus field Fourier
orientation was independently reconstructed, and all uniform estimates
in DBI3--11 were checked directly. No all-order Duhamel or bounded-data
conclusion is inferred from this audit.

## 1. Actual first variation and the two frequencies

For the characteristic convention exp[-i(k.X+l.V)], the unperturbed
law is

    R_0(r;k,l)=muhat_0(k,l+rk)
            exp[-a_0 int_0^r |l+(r-u)k|^sigma du].

The spatial output (n,0) propagated back to interaction time r has
velocity frequency (t-r)n. Thus the multiplier is A_j((t-r)n), at
the OUTPUT frequency. After multiplication by the signed cosine
phase, the earlier free input is

    (n+e n_j, (t-r)n+e(zeta_j-rn_j)).

Propagating that pair through duration r gives initial velocity
frequency tn+e zeta_j, exactly independent of r. Its incoming damping
is int_0^r |tn+e zeta_j-u(n+e n_j)|^sigma du. This proves the sign,
factor 1/2 and both exponent pieces in DBI3. In particular, replacing
the multiplier by a shifted INPUT symbol would be wrong.

For each finite marked family the perturbation has a finite bounded
jump-operator norm. Duhamel differentiation at epsilon=0 is therefore
legitimate on the actual finite-proposal realization. The norm may
depend on the family; it is needed only for existence of the first
variation, not in the uniform estimate. Signed initial measures are
handled linearly, with |muhat_0|<=M. The zero output coefficient vanishes
because every A_j(0)=0.

## 2. Time split, damping and exact total mark budget

On r<=t/2 and t in [h,2h], the outgoing damping is at least
c_h |n|^sigma. Summing A_j before estimating gives the prefactor
|(t-r)n|^sigma, whose polynomial growth is absorbed by a slightly
weaker exponential. No mode count appears in DBI4.

For r>=t/2 the affine norm inequality is valid for vector a,b:
rescale to [0,1], normalize |a|^sigma+|b|^sigma=1, and use compactness.
Only the span of the two vectors is relevant, so no growing parameter
is hidden. With r>=h/2 it gives the two independent exponential
penalties in n+e n_j and tn+e zeta_j. The outgoing factor is retained
in the a=t-r integral. Extending that nonnegative integral to infinity
gives exactly b_j(n).

Disjointness yields

    sum_j b_j(n)
      <=int_0^infinity |n|^sigma a^sigma
            exp[-a_0 |n|^sigma a^(1+sigma)/(1+sigma)]da
      =1/a_0.

The final equality is the derivative of the displayed exponential.
This checks DBI6 without any lower mark cutoff or total-rate constant.

## 3. The dense-block estimate and the time gain

Let k=|n|^(1/(1+sigma)), and substitute a=k^(-sigma)u.
Then

    b_j(n)=k^(-sigma) int_(B_j) int_0^infinity
      [1-cos(k u n_hat.w)]
              exp[-a_0 u^(1+sigma)/(1+sigma)]du nu(dw).

For k|w|<=1 the u integral is bounded by C k^2|w|^2 using its finite
second moment; for k|w|>=1 it is bounded by a constant. On one
dyadic spatial block k is comparable to k_N. This proves the same
beta_j(N) upper bound for EVERY output n in that block.

Its summed mark integral is bounded because

    k_N^(-sigma) int min(k_N^2|w|^2,1)nu_sigma(dw)=C_(d,sigma).

Pairwise disjointness of B_j is exactly the premise needed here.
The torus frequencies n_j are integers, so translating the discrete
sum of exp[-c_h|n+e n_j|^sigma] leaves a uniformly bounded lattice sum.
Summing beta_j(N) then proves DBI9 with no spatial-dimension factor
N^d and no count of the modes.

Weighted Cauchy--Schwarz in DBI7 may use weights
b_j(n)exp[-c_h|n+e n_j|^sigma]. Their sum over j,e is at most 2/a_0.
The remaining squared focal factor integrates to C_h/|n|:
project zeta_j onto the direction of n, discard its orthogonal
component in the upper bound, and change variable t|n| plus the
fixed parallel shift. This proves DBI10 and, together with DBI9,
the whole-block estimate C_h M^2/N in DBI11.

The Sobolev weight changes the dyadic series to
sum_N N^(2s_x-1), over N=1,2,4,... . It converges for every s_x<1/2.
The proof does not establish the endpoint s_x=1/2. The exponentially
decaying early term is harmless at every fixed Sobolev order.

## 4. Density identification and scope

Plancherel supplies an L2_t H_x^s density with the computed Fourier
coefficients. The actual first-variation measures have finite time
total variation for each fixed finite family by the same bounded
perturbation argument. Equality on the countable trigonometric
basis identifies the measures for almost every time, and hence
identifies the space-time measure. No initial density or moment
was required.

The uniformity is specific to the coefficient of epsilon at zero,
on a positive-age time strip and with globally linear unwrapped
velocity transport. It does not transfer to PCE's modified periodic
velocity transport, to arbitrary bounded terminal payoffs, to a
fixed-time density, or to the sum of all interaction words.

WFC v1.1, blob3428817839d04be8a8943d6017b99b5d591a6299, was already
fully audited by this worker with its exact v1.1 binding
95e88014dfa86e46fdec1eede48c267544f8f296. The SCH recovery receipt
4e98ac6583697589ba3ec3b466466f128e8263b2 was read for the scope
comparison; SCH is not a mathematical input to DBI3--11 and was
not independently re-audited here.

DBI5 correctly leaves the higher-interaction issue open: damping at
an intermediate frequency cannot be reassigned to the final output
after arbitrary subsequent shifts. No correction is requested.
