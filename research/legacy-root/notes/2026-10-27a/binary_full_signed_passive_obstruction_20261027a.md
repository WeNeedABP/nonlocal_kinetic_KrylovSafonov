# Exact binary colors retain the full signed canonical obstruction

Date: 2026-10-27. Author: /root/near_local_audit.
Status: complete auxiliary consequence, author checked; independent
review requested. This is a frozen-prior statement, not a trajectory
construction or a counterexample to the target Holder estimate.

Inputs read in full:

- CFS, canonical_full_signed_passive_obstruction_20261027a.md,
  884d05f88d803e0b1f4aa11fcafd56e32dd4bf01;
- FNP, finite_prior_nonadditive_clock_profile_20261027a.md,
  f73a9b9b7b5b3b6ed8beb73e7816122260453f3e;
- APB, arbitrary_phase_binary_clock_bound_20261027a.md,
  95b50583ea127d988977468f96264ce5605df4ee;
- BCP, binary_color_purification_passive_obstruction_20261026b.md,
  ff1a9dbbec6ed669c13179b998a1d1d67f8c4dfd.

BCP purified the older selected-band obstruction and explicitly left
the signed current outside those bands unresolved. The new point below
is to pay the entire additional finest-scale charge, so that CFS's FULL
signed conclusion also holds with deterministic colors exactly 0 or 1.
The purification idea was also independently considered by the
viscosity worker; the written proof here uses the existing BCP mechanism.

## BFP1. Precise strengthened conclusion

Fix the structural parameters of CFS1. There are finite priors on
distinct spatial states (x,0), deterministic colors in {0,1}, and
one q-independent odd canonical increasing tail map at every state,
with exactly CFS's fixed bi-Lipschitz and stable ellipticity bounds,
such that the ENTIRE signed passive current satisfies

    integral_(h>0) dh integral_(q>0) nu(dq) integral da/a
                          E_copy T_pass >= c sqrt(N)-C.

Each fixed-N full-quadrant integral is absolutely convergent. All
constants c>0,C are independent of N. Thus imposing a binary color
does not restore a structural bound for the full signed frozen current.

## BFP2. Add one finer digit with a conditional Bernoulli law

Use CFS's signs b_1,...,b_N,H, its stopped martingale L_N,
delta_N=kappa/sqrt(N), kappa=1/32, epsilon=1/8, and colors

    theta=1/2+L_N+epsilon H.

The stopping convention gives |L_N|<=1/4+delta_N<=9/32, so

                         3/32<=theta<=29/32.               (BFP2.1)

Conditional on all old signs, introduce U in {-1,1} with

    P(U=1|b_1,...,b_N,H)=theta,
    P(U=-1|b_1,...,b_N,H)=1-theta.

The new actual state and its actual color are

    Y=sum_(j=1)^N r^j b_j+r^(N+1)H+r^(N+2)U,
    F=(1+U)/2.                                            (BFP2.2)

For 0<r<1/3 the finitely many locations are distinct. Their probability
list is positive, fixed for each N, and independent of r. Give the two
U descendants of an old atom the SAME CFS canonical map T, ignoring U.
The old bits are recoverable from the actual distinct state, so this
is a genuine state-dependent map and uses no hidden-label dependence
at coincident phase states. Extend it by the identity off these states.

The canonical map slopes, stable density bounds, and measurability
are exactly those verified by CFS6. In particular every map is the
identity below ell_N, the lower endpoint of its finest modified annulus.

## BFP3. The old hierarchy currents are unchanged

For each fixed old scale n<=N+1, normalize h=h_n u,q=q_n k as in
CFS5 and then let r tend to zero with N,u,k fixed and positive.
The additional displacement r^(N+2)U disappears from the normalized
observation. Conditional on the old atom,

                         E[F|old atom]=theta.              (BFP3.1)

Since the two descendants have identical maps, this conditional mean
holds both before and after the passive jump. Therefore the limiting
state density, colored density, and PRE-posterior are precisely those
of CFS, whose attached color at the old atom was theta. The bounded
expectation formula for the first variation then proves convergence
to exactly the same current, not merely to an inequality.

Thus every active n<=N contributes

    P(A_n=1)[2 epsilon delta_N a_*+delta_N^2 d_*],

and the old H scale n=N+1 contributes -epsilon^2 B_*, with the same
constants as CFS. Future stopped-martingale increments are averaged
by their conditional mean, as in CFS5; they are not deleted pointwise.

## BFP4. The one new charge has a uniform finite bound

At scale n=N+2 all old signs are resolved. The remaining experiment,
conditional on an old atom, is the binary spatial prior at (-1,0),(1,0),
with probabilities 1-theta,theta and colors 0,1. Its normalized passive
map tends to the identity, because

    ell_N/lambda_(N+2)
           =r^(-(3/2)/(1+sigma)) -> infinity.               (BFP4.1)

The current is therefore the common additive binary current. If m is
its original posterior, J is independent of the hidden bit and of the
observation, so conditioning on the original observation and J gives

    T_pass=-E|m(O+E_v J)-m(O)|^2<=0.                        (BFP4.2)

Let B(theta)>=0 be its full absolute integral. APB gives finiteness.
Moreover its proof is uniform for theta in the compact interval
[3/32,29/32]: the only probability parameter in its classification
estimates is the bounded log-odds log(theta/(1-theta)). Consequently

              sup_(3/32<=theta<=29/32) B(theta)=:B_0<infinity. (BFP4.3)

The full extra charge, averaged over the old atom probabilities, is
-E B(theta)>=-B_0. It is one charge in total, not one unweighted
charge for each of the exponentially many old atoms.

## BFP5. Control the entire quadrant before taking the limit

Fix N. Apply FNP to the new finite probability list and its uniformly
Lipschitz maps. Pair distances are comparable to r^n, according to
the first differing digit, for 1<=n<=N+2. Hence the same argument as
CFS4 bounds the full ABSOLUTE q current outside the N+2 horizon
windows W_n(R)=(h_n/R,R h_n) by

                            C_N R^(-gamma beta).

Here gamma=1+1/sigma and beta=min(sigma/2,1-sigma/2)>0. The list
of probabilities and C_N are fixed before r tends to zero; C_N is
not claimed uniform in N. The centered translated-Gaussian bound
C min(1,k u^(-2/sigma)) supplies the same full-k domination on
each compact normalized horizon window as in CFS5.

First let r tend to zero with N,R fixed. All local limits in
BFP3--4 hold under their integrals. Then let R tend to infinity;
FNP's absolute complement bound tends to zero. This proves the
ordinary finite signed limit

    lim_(r->0) J_(N,r)
       =sum_(n=1)^N P(A_n=1)
                     [2 epsilon delta_N a_*+delta_N^2 d_*]
                          -epsilon^2 B_*-E B(theta).        (BFP5.1)

Every integral before the limit is absolutely convergent. Using
P(A_n=1)>=p_*>0, N delta_N=kappa sqrt(N),
N delta_N^2=kappa^2, and BFP4.3 gives

    lim_(r->0) J_(N,r)
       >=2 epsilon p_* a_* kappa sqrt(N)
                          -kappa^2|d_*|-epsilon^2B_*-B_0.

Choose one sufficiently small actual r_N for each N so that its
full signed integral differs from the limit by at most one.
This proves BFP1.

## BFP6. Boundary of the result

The color is deterministic and exactly binary on every actual state.
Neither a nonbinary label nor selected omitted current bands explains
the divergence. The atom count and spatial color complexity increase.
No uniform Holder modulus is present; HCB's positive modulus-dependent
budget remains compatible.

The construction supplies no physical-time evolution that maintains
these priors, no solution of the kinetic PDE with controlled source
and exterior norm, and no violation of the target Holder estimate.
The immutable-label actual-evolution problem in ILE remains separate.
