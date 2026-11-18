# Bounded power tests and the feedback between mark precision and factor size

Date: 2026-11-18 UTC. Author: /root.
Identifier: **RQP28**, version 1.
Status: exact approximation and parameter calculations; independent audit requested.
The original target and the binary integrated-current obligation remain unresolved.

This revisits PEA for a specific new reason: its superlinear power gradients
are bounded at every positive observation scale. Thus the unbounded-gradient
objection for a sublinear affinity does not automatically apply. However,
the approximation precision and PEA's guaranteed exponent are coupled.
Treating that exponent as independent of the mark partition gives an invalid
parameter selection. The calculation below retains this feedback.

## 1. The actual bounded tests

Let r=1+delta, 0<delta<=1/2, and suppose 0<=p<=M. For a vector density
n=p B with ||B||<=B0, the PEA potentials have derivatives

    d(p^r)/dp = r p^delta,
    grad_n [||n||^2 p^(r-2)] = 2 p^delta B,
    partial_p [||n||^2 p^(r-2)] = (r-2)p^delta ||B||^2.    (RQP1)

These are bounded on the whole cone, with the continuous zero-density
interpretation. In particular a literal signed L1 source e in the physical
density equation contributes at most r M^delta ||e||_1 to its power chain
rule. No density lower floor is needed.

For two original colors let p=p0+p1 and

    R_r = p^r-p0^r-p1^r.

The exact color derivative is r[p^delta-pi^delta], lying between zero and
r M^delta. Therefore literal same-law color sources e_i contribute at most

    r M^delta (||e0||_1+||e1||_1)                  (RQP2)

to the derivative of the integrated binary polarization. After normalization
by its coarse size delta, the bound is divided by delta. There is no
uniform additional factor delta in RQP2: at fixed positive p, the derivative
approaches r p^delta as pi tends to zero. This observation is about this
absolute L1 estimate, not a prohibition on a more precise signed or weighted
source estimate.

The bounded gradients do NOT produce a binary current by subtracting three
inequalities for p^r, p0^r and p1^r. The physical equations can be subtracted
as exact identities, but the separate upper inequalities cannot. BPF already
records the coefficient-variance and density-score terms of this problem.

## 2. The mark approximation also applies to the PEA stable smoother

Use FRA/PEA's exact two-oblique probability convolution K_h, 0<h<=1:

    Khat_h(xi,eta)
      =exp[-sum_(i=1,2) a_i int_0^h |eta-b_i t xi|^sigma dt],
    b2=1, 0<b1<=1/2, a_i=(lambda/4)b_i.

With S_h=diag(h^(1+1/sigma)Id,h^(1/sigma)Id), exact scaling gives

    K_h(z)=(det S_h)^(-1) K_1(S_h^(-1)z).

The second oblique family alone has an L1 probability density with L1
derivatives through order two and bounded supremum. FRA6.1a proves these
facts by Gaussian subordination and separated stable-clock intervals.
Convolution with the first family's probability measure can only decrease
these derivative L1 norms and the supremum. Hence the needed bounds are
uniform as b1 tends to zero, not just for each fixed b1.

For the physical velocity direction D0 w=(0,w), and also the directions
D_i(h)w=(-b_i h w,w), their scaled norms are bounded by C h^(-1/sigma)|w|.
Consequently the proof of OGQ6--9 applies with kappa_h=C h^(-1/sigma):

    ||J_w K_h||_1 <= C min(kappa_h^2 |w|^2,1),
    ||D_w J_w K_h||_[op,L1]
          <= C kappa_h min(kappa_h |w|,1),
    ||D_w^2 J_w K_h||_[op,L1] <= C kappa_h^2.       (RQP3)

Only the probability normalization and these derivative estimates enter
OGQ's cell cancellation or JOP's reversible positive mark projection.
Their proofs therefore give the SAME full-tail approximation bounds for
this stable smoothing family. They do not require a Gaussian score here.

Declare h0<=h<=1 before choosing the fixed mark features, and put
Z=1+log(1/h0). With JOP frequency N>=2 and tail tolerance tau=N^(-sigma),
the literal observed residual satisfies

    int_(h0)^1 int_0^T ||e_(t,h)||_1 dt dh
       <= C T Z N^(-sigma),
    R_H(q_N)^2 <= C (Z+log N) N^d.                 (RQP4)

The first formula uses int_(h0)^1 kappa_h^sigma dh<=C Z and probability
mass one; a finite mass bound gives its corresponding multiplier.
The factor labels depend on physical time and the latent sender, but
remain fixed across this ENTIRE h interval. The actual row and law remain
the original q; the residual is not discarded. The positive lower bound
for q_N and FRA's exact transport commutator are retained.

Also ||p_h||_infinity<=C h^(-Q), Q=d(1+2/sigma), uniformly in b1. Thus
if delta Z<=C0, the factor M^delta in RQP1--2 is bounded uniformly on
the declared interval. This gives an actual bounded-gradient interface
with RQP4. It supplies neither binary coercivity nor a positive exponent
uniform as h0 tends to zero.

## 3. An explicit safe exponent in the existing PEA proof

Write R=max(1,R_H). Structural constants below may depend on d,sigma,
lambda,Lambda, but not on the partition, R, delta or the fine floor.

PEA4.2 has an adverse density term bounded by

    C delta R^2 epsilon_leg^sigma H_(D2),

where epsilon_leg=b1/(1-b1). Since D_(D2)^r>=c delta H_(D2), it is
absorbed by choosing

    epsilon_leg=c R^(-2/sigma),
    b1=epsilon_leg/(1+epsilon_leg).                (RQP5)

Here c>0 is fixed sufficiently small in the structural parameters.
The remaining coefficient-variance term is compared to the auxiliary
dissipation sum_i a_i M_(Di). Its only small-coefficient loss in this
displayed PEA proof is at most C/b1<=C R^(2/sigma): a2=lambda/4 is fixed
and a1=(lambda/4)b1. The finite-jump and three-point constants in PEA2--4
are uniform in 1<r<=3/2. Therefore the posterior boundary absorption is
valid for the explicit safe choice

    delta=c1 R^(-2-2/sigma),                      (RQP6)

with c1 further reduced to ensure Q delta<=1/2. The fixed-coarse kernel
and initial power-edge constants stay uniform because the second stable
family remains unchanged. RQP6 is an exponent supplied by this proof;
it is NOT an upper bound on the best possible exponent for a given row.

Set m=1+1/sigma. For the explicit JOP factor bound one may safely choose

    delta=c2 [(Z+log N)N^d]^(-m).                 (RQP7)

This is no larger than the admissible value from RQP6, after choosing c2
structurally. In particular delta Z is bounded and tends to zero along
any polynomially growing N, so the bounded-gradient estimate is valid.

## 4. The self-consistent normalized source calculation

Under RQP7 the absolute L1 certificate for the source term normalized by
the binary coarse power delta is

    C Z (Z+log N)^m N^(dm-sigma).                 (RQP8)

For N=ceil(Z^r0), r0>0 fixed, this is bounded by a structural multiple of

    Z^[1+m+r0(dm-sigma)].                         (RQP9)

Hence the displayed certificate tends to zero if

    sigma>dm,   r0>(1+m)/(sigma-dm).              (RQP10)

If sigma<=dm, the expression in RQP8 itself does not tend to zero for
Z tending to infinity and N>=2. Making the approximation finer does not
repair this PARTICULAR absolute-L1, PEA-exponent calibration. This is
not a lower bound on the true signed source, or an impossibility theorem
for finite-factor methods.

For d=1, RQP10 is equivalent to sigma>(1+sqrt(5))/2. For d>=2 it never
holds with 0<sigma<2, because d(1+1/sigma)>sigma throughout that range.
The favorable one-dimensional range still has an UNPROVED binary current;
the parameter inequality by itself is not a partial target theorem.

For OGQ's cell-averaging certificate, write a=min(1,sigma) and use mark
mesh epsilon. Ignoring only the additional adverse logarithm at sigma=1,
the corresponding mixed expression under the same safe exponent is

    C Z^(1+m) epsilon^(a-dm)                     (RQP11)

when log(1/epsilon)=O(Z), with Z replaced by the actual declared width
plus log(1/epsilon) otherwise. Since dm>a for every d>=1 and 0<sigma<2,
this expression cannot be made small by taking Z large and epsilon small.
The logarithm at sigma=1 does not improve it. Thus the naive proposal
"choose a finer polynomial mesh to pay division by delta" omits a real
feedback: that same mesh makes the available delta smaller.

## 5. Remaining mathematical use-points

1. A full signed binary or original-color tensor current is still required.
   PEA's unpolarized phase occupation theorem cannot be renamed such a
   current. Its positive pair Hessian is lost under naive subtraction.
2. The stronger same-law signed residual may carry additional entropy or
   cancellation factors that RQP2 discards. None is proved here.
3. An improved factor-dependent exponent, a different factor norm estimate,
   or a different approximation/current norm changes RQP8. The calculation
   excludes only the specified certificate, not these alternatives.
4. Tensor fine-face amplification addresses an endpoint term. It does not
   change the source precision/exponent feedback without a proved tensor
   current and its actual constants.
5. The actual h0->0 limit cannot be taken at a fixed exponent: the declared
   factor bound diverges. No unrestricted phase absolute continuity is
   asserted (the saved AVS/HPS examples prohibit that inference).

Exact sources read for this note:

- PEA, `research/2026-10-29-window/root_factorized_power_occupation.md`,
  `6b070a27abe74cc07f319026ce1036ddfd7f0b54`, Sections 2--6.
- FRA, `research/legacy-root/notes/2026-10-27a/finite_rank_nonlocal_adjoint_entropy_20261027a.md`,
  `2f510031b18ab0f23d485fe1b806a6c45185c454`, Sections 3 and 6.
- OGQ28 v2, `145d6b46de510e0bc0c8dd5dad341936d9149aab`.
- JOP28 v1, `b3c4e22e051f5b4007fa0949dd7400471ae1ae3b`.
- BPF, `research/2026-11-09-signed-current/notes/binary_polarization_matrix_potential_fine_face_gate.md`,
  `36bbd00ea2d52419a69c013eb4575ab9efbee323`.

Fixed deadline: 2026-11-18 04:39:15 UTC.
