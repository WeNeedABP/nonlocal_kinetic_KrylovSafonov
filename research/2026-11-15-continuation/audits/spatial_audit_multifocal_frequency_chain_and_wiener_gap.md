# Audit of the multifocal frequency chain and its Wiener-payoff scope

Date: 2026-11-15 UTC. Reviewer: `/root/spatial_trace`.

**CANDIDATE_VERSION:** WFC v1,
`../notes/alternate_multifocal_fourier_chain_and_wiener_payoff_gap.md`,
Git blob `7b57eaf4aa1b68530be272cfbbf3999633f1086e`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** independent-agent written-proof
review. The complete candidate was read. The reviewer reconstructed
the two Fourier equations, the positive frequency chain, both kinetic
integral estimates, the Hardy constants, the renewal induction and
the bounded Boolean-interpolant calculation. The new proof is
self-contained at its finite-template and Fourier-norm scope.

**VERDICT:** CHECKED / NO_GAP_FOUND in the stated auxiliary estimate.
There is no arbitrary bounded-payoff or total-variation conclusion.

## 1. The actual equations and positive domination

In free coordinates (a,v)=(x-tv,v), each velocity mark shifts phase by
(-tw,w). The original even band multiplier has Fourier symbol
-A_n(t,p), with eta_p=l-tk. Multiplication by cos(p_n.z) transfers a
FIELD input coefficient to p+/-p_n, so WFC3 correctly evaluates A_n
at the input frequency. The forward law's characteristic-function
identity instead tests one fixed output exponential and has A_n(t,p)
at that output, as in WFC4. The two equations are transposes.

Disjoint even physical bands imply sum_n A_n(t,p)<=A_p(t), without a
factor N. The absolute off-diagonal field equation has outgoing rate
epsilon sum A_n and diagonal loss a0 A_p. Its difference is the
nonnegative killing rate, at least (a0-epsilon)A_p. All transitions
have bounded total rate at each fixed finite row because the union of
bands has finite stable measure. A path has finitely many frequency
jumps; its affine-frequency killing hazard is well defined on each
finite holding interval. Thus the chain and its nonnegative path
expansion need no hidden explosion hypothesis.

The signed Duhamel expansion is dominated termwise by this positive
chain. Coincident frequencies can be kept on separate labels before
pushforward. This only enlarges absolute Fourier mass. The same bounded
translation operators on finite Fourier measures justify the stated
measure version.

## 2. Uniform Hardy estimate and frequency moments

WFC7 is valid for vector affine functions. If the backward increment
has norm at most twice the terminal value, the first quarter remains
at least half that value. Otherwise the last quarter does. The factor
c_e=2^(-sigma-2) follows exactly. Consequently
A_p(r)D_p(s,r)<=c_e^(-1)/(e a0(r-s)).

For WFC9, split off the theta=0 integral, whose value is
(1-D_p(s,t))/a0. The first-half excess costs at most
(2^theta-1)/a0. The second-half bound contributes exactly

    [c_e^(-1)/(e a0)] [2^theta/(1-theta)-1].

Adding these terms gives the displayed D_sigma(theta)/a0. In
particular D_sigma(theta)->1 as theta decreases to zero. Therefore
(epsilon/a0)D_sigma(theta)<1 is available at every FIXED positive
contrast reserve a0-epsilon, with a potentially small exponent.

The projection/minimization estimate WFC11 has constant
1/[2^sigma(1+sigma)]: the optimal scalar intercept is at the midpoint
of the interval. Maximizing the two damped powers separately gives
the two stated contributions to C_0 in WFC12. Their time powers both
equal -(theta), because beta=sigma theta/(1+sigma) and gamma=sigma theta.
No extra split of the exponential or missing factor two is needed.

The WFC6 induction then has continuation coefficient at most
(epsilon/a0)D_sigma(theta), uniformly in the postjump frequency and
all templates. Choosing C as in WFC13 closes every finite-transition
level. Monotone convergence removes that level and yields WFC14.
The coefficient l1 contraction is also valid independently of the
weighted estimate. The explicit condition theta<min(1,1/sigma)
keeps both physical phase exponents in (0,1).

## 3. Classical connection and physical interpretation

At each finite N, the nonconstant part is a finite-rate perturbation
bounded on every C_b^m, with finite individual base derivatives. The
additive full stable transport evolution and Duhamel construction
therefore produce the actual classical field for a Fourier polynomial.
The complete row retains its inner stable core and full far tail.
The estimate does not need uniform derivative bounds as N changes.

For a forward common-row terminal test, reverse physical time and
reflect x. The transformed row has xi'_n=-xi_n and
zeta'_n=zeta_n-T xi_n, so it remains exactly in WFC1. The initial
Fourier total variation is unchanged by that invertible frequency
transformation. This verifies the claimed terminal-payoff application
without identifying the two original same-chronology Fourier equations.

The estimate is for globally linear UNWRAPPED physical transport.
PCE's smooth periodic b(v), which is only locally v, is a different
global process and is correctly excluded. The Fourier source cost in
the inhomogeneous statement is likewise retained; it is not replaced
by the target source's supremum norm.

## 4. Decoder norm and Boolean check

The physical mode at time t is exp(i[k.x+(l-tk).v]). The elementary
power bound on an exponential difference gives WFC15 directly from
WFC14, separately in x and v. Integrating against a common initial
velocity receiver is therefore legitimate.

An average of N carrier cosines has Wiener norm at most one, independently
of their frequency size. For the multilinear interpolant P, Parseval
on the Boolean vertices gives sum_S a_S^2<=1, and Cauchy--Schwarz gives
sum_S|a_S|<=2^(N/2). Each product of cosines has Fourier l1 norm at
most one, including possible collisions. Thus WFC17 is the stated
UPPER BOUND; equality is not needed or claimed by the proof.

This polynomial interpolant is not the discontinuous classifier of
the signs of its cosine coordinates. The latter can have infinite
Wiener norm. Consequently the candidate correctly retains the real
norm gap between its result and an arbitrary bounded terminal payoff.
The condition log(1/delta_N)/N->infinity makes
2^(N/2)delta_N^beta decay faster than exp(-cN) for every fixed c,
which verifies the final restricted decoder consequence.

The source's comparisons with HHC, NFH and the prescribed CP9 product
are scope descriptions, not ingredients of the new chain proof, and
are not newly re-audited here. No native law is replaced by that
auxiliary frequency chain or by a prescribed Riesz density.

The unrestricted target remains unresolved. Fixed research window:
2026-11-15 14:37:22 UTC through 2026-11-16 00:37:22 UTC.
