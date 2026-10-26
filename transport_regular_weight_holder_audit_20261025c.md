# Independent audit: transport-regular invariant weights

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen statement, provenance, and verdict

The complete reviewed source is
`transport_regular_weight_holder_20261025c.md`, Git blob
`eef89528ca675a7d2a7226c72537d9788b028de4`, SHA256
`7ba70fa44e77ebff3558ef12e8dcf0e96954117104f46a644f4c5f926c5a8518`.
These hashes were computed from the local source bytes. The source remained
frozen throughout this review, and no source or shared checkpoint was edited
by the reviewer.

The exact target in `launch_message.txt` was reread. Dependencies and their
unchanged frozen Git blobs are:

- CIW: `f959beb32d7a3d1829592ef7bb332c602b36dae5`;
- PEG: `46b8be9ea1b25188a2e3fdca1a79bae410abfa72`;
- BAH: `f52659d22d110db5703c3ca297da2c3fe99158f6`;
- BSC: `368074aafba130290435b04216d8bf0380c440c8`;
- the independent barrier repair: `8e1c2ab75ecadcaae56ef4d977433d38855a4c95`.

CIW and PEG were reread for this review; the localized BAH truncation and
iteration interfaces were also rechecked. Their complete earlier audits
were carried out by this same reviewer, including the BSC sector proof,
CIW endpoint averaging, PEG homogeneous level-set optimization, and BAH's
corrected barrier and propagation horizon. The present audit independently
reconstructs the new moving-mass construction, nonlinear time chain,
viscous comparison, limiting equation, and endpoint traces. It does not
infer those steps from the fixed-weight theorem or the author's confidence.

**Verdict: NO_GAP_FOUND for the stated proper subclass.** In particular,
the new argument does not require multiplication by q to preserve H^s,
H^1, or the variational test space. No repair was requested. The global
extension, a common bounded positive invariant weight at each (t,x), and
the bound on Tq are additional hypotheses. The original target imposes
none of the latter two requirements, so it remains unresolved by TRW.

## 1. Weighted form and the free-flow change of variables

At each (t,x), the outgoing kernel q(t,x,v)K(t,x,v,v') remains increment
even, lies between lambda nu and kappa Lambda nu, and has distributional
transpose balance by TRW1.1. Thus the BSC sector and coercivity arguments
apply to this kernel directly. They yield a bounded form on H^s times
H^s, with coercivity on the homogeneous H^s seminorm. This defines qLF
as an H^(-s) distribution. It does not define multiplication of an
arbitrary H^(-s) distribution by q, and does not assert qF belongs to H^s.

Let U_t F(y,v)=F(y+tv,v). This is an L2 isometry, preserves positivity,
commutes with taking the positive part, and preserves the velocity support.
The distributional identity Tq=B becomes

    partial_t q_tilde = B_tilde,
    q_tilde(t,y,v)=q(t,y+tv,v).

Fubini and the one-dimensional weak derivative theorem supply a
representative absolutely continuous in time on almost every (y,v)
characteristic, with |q_tilde(t)-q_tilde(r)|<=M|t-r|. Therefore the
multiplication operators Q(t) on H=L2(y,v) are uniformly positive and
Lipschitz in operator norm. Their derivative in the identities below is
the bounded multiplication form supplied by B_tilde; no derivative in
position or velocity is introduced.

For fixed bounded time interval and 0<s<1, the inverse-flow transform maps

    V=H_y^1 intersect L_y^2 H_(0,v)^s(B_n)

boundedly into the corresponding physical energy space. In the fractional
increment calculation, the additional increment is a translation in y by
t(v'-v). Integrating this translation cost against |v'-v|^(-d-2s) yields
the homogeneous H_y^s seminorm with factor |t|^(2s); large increments use
the L2 norm. Equivalently this follows from the Fourier multiplier
inequality for |eta+t xi|^s. Reversing the transform gives

    ||D_v^s F_tilde||_2
      <=C(||D_v^s F||_2+|t|^s||D_y^s F_tilde||_2).

Thus the transformed form is bounded on V. Its positive physical velocity
energy plus epsilon||grad_y F_tilde||² controls the V norm up to an
epsilon-dependent L2 term: interpolate H_y^s between H_y^1 and L2, choosing
the interpolation coefficient small relative to epsilon. This is the
required Gårding coercivity for existence at each fixed epsilon. Its
possibly poor dependence on epsilon is not used in the subsequent uniform
physical energy estimate.

Zero exterior values in velocity are understood in the fractional energy
space, so all receiving velocities and the associated Dirichlet energy
are retained. This is compatible with the full-space weighted form and
with the limit n to infinity.

## 2. The rough-mass time chain, including the positive part

The fragile point is that Q(t) need not map V into V. The proof correctly
uses the derivative of Qu in V', not an unjustified product rule for a
V'-valued derivative of u.

Suppose u belongs to L2_t V, (Qu)' belongs to L2_t V', and Q is the
positive Lipschitz multiplication family above. The exact identity

    <Q1u1-Q0u0,u1+u0>
      =<Q1u1,u1>-<Q0u0,u0>+<(Q1-Q0)u1,u0>

has the sign stated in TRW3. Apply it at t and t+h and integrate against a
smooth time test. Difference quotients of Qu converge in L2(V'), while
translations of u converge strongly in L2(V). The mixed term converges
to <Q'u,u>, because Q is uniformly Lipschitz and the scalar coefficients
have their almost-everywhere time derivatives. Consequently

    <(Qu)',u> = (1/2)d_t<Q u,u>+(1/2)<Q'u,u>

in distributions, with an integrable right-hand derivative. None of these
pairings puts Q times a test function in V.

For completeness, the corresponding positive-part chain follows from a
convex difference squeeze. Put Phi(z)=(z_+)²/2, and let q_i>0 and u_i be
two scalar values. Convexity gives

    (q1u1-q0u0)(u0)_+ -(q1-q0)Phi(u0)
      <= q1Phi(u1)-q0Phi(u0)
      <= (q1u1-q0u0)(u1)_+ -(q1-q0)Phi(u1).

After integration, the two bounds have the same time-difference-quotient
limit, because positive-part composition is continuous on H^1_y and on
H^s_v for 0<s<1. Thus translations of u_+ converge strongly in L2(V), and

    <(Qu)',u_+>
      =(1/2)d_t integral q(u_+)²
          +(1/2)integral q'(u_+)².

The same argument applies to the negative part. This supplies the nonlinear
chain used for comparison and positivity, without differentiating q in
velocity or space. Energy quantities have absolutely continuous time
representatives. Weak H traces follow first from (Qu)' and the bounded H
norm of Qu; continuity of Q(t) and its inverse transfers them to u.

## 3. Galerkin construction and the uniform estimate

In free-flow coordinates the equation can be written either as

    Q u' + A_epsilon u = q_tilde H0_tilde

on finite Galerkin spaces, or as

    (Qu)' + A_epsilon u = q_tilde H0_tilde+Q'u

for the limiting variational solution. Its finite-dimensional mass matrix
is positive and Lipschitz; after inversion the system is an ordinary
linear system with measurable bounded coefficients and integrable source.
Use initial projections converging in the Q(a)-weighted H norm.

Multiplication of the finite system by its coefficient vector gives

    (1/2)d_t integral q F² + E_q(F,F)
          +epsilon integral q|grad_x F|²
      =integral q H0 F +(1/2)integral B F².

Young and Gronwall, with q between 1 and kappa and |B|<=M, give exactly
TRW3.2. The constants are independent of n and epsilon. The homogeneous
velocity control together with the L-infinity_t L2 bound gives the stated
inhomogeneous L2_t H_v^s norm on a finite interval.

For each fixed n and epsilon, the transformed Gårding bound additionally
controls the Galerkin sequence in L2(V). Weak compactness passes every
linear form against a dense set of fixed test functions. Integration by
parts in time is performed on Qu, with the Q'u term retained. This gives
the variational equation and (Qu)' in L2(V'). A uniform derivative estimate
for arbitrary Galerkin projections is unnecessary; the limiting equation
provides the derivative. Strong compactness of q or of the coefficients is
also unnecessary.

Positivity is now a property of the variational limit, by the nonlinear
chain above and the nonnegative source and initial datum. The required
kernel inequality is valid: for W=W_+-W_-, disjoint supports and positivity
of K imply E_q(W_-,W_+)<=0, hence

    E_q(W,W_+)>=E_q(W_+,W_+)>=0.

Approximation in the energy space extends this identity to the nonsmooth
parts. The transformed form has the same property, since U_t preserves
positive parts. This verifies F_epsilon>=0.

## 4. Comparison before the viscosity limit

The comparison uses the particular classical truncation G. Its compact
support and local classical regularity give finite H_x^1 and H_v^s norms;
its kinetic derivative is locally an ordinary integrable function. The
weighted weak inequality is obtained directly from smooth convex
approximations of the truncation. It is not obtained by multiplying a
singular defect measure by a rough representative of q.

The defect in this particular weighted inequality belongs to the dual
energy space: qTG is locally L2 and qLG is supplied by the sector form.
Its nonpositive distributional sign therefore extends from smooth
nonnegative tests to the nonnegative energy tests by density. This permits
testing the difference inequality by (G-F_epsilon)_+.

With W=G-F_epsilon and the regularized operator moved to the left, the
extra right-hand term is precisely

    -epsilon div_x(q grad_x G).

Pairing it with W_+ gives epsilon integral q grad_x G.grad_x W_+.
Young absorbs half the viscous energy and leaves at most
C epsilon||grad_x G||². The B contribution is at most
(M/2)||W_+||². The common initial datum makes the initial positive part
zero. Gronwall then gives TRW4.1, uniformly in the velocity cutoff.

It is essential, and correctly stated, that ||grad_x G|| need only be
finite for this fixed classical truncation. One first sends epsilon to
zero for that G; the resulting bound on the limiting comparison function
has only the uniform data from TRW3.2. No estimate of the original spatial
derivative by the target norms is claimed or required.

## 5. Removing the cutoffs, exact equality, and endpoint traces

The uniform physical energy gives weak compactness as n tends to infinity
and epsilon tends to zero. Multiplication by the fixed bounded coefficient
q is continuous on L2, and the form qL is bounded from H^s to H^(-s), so
all linear terms pass against compact smooth tests. The viscosity tends
to zero, since

    |epsilon integral q grad_x F_epsilon.grad_x phi|
       <=C sqrt(epsilon)
             (sqrt(epsilon)||grad_x F_epsilon||_2)||grad_x phi||_2.

The closed positive cone preserves F>=0 in the weak limit. The bound for
(G-F_epsilon)_+ and weak lower semicontinuity preserve G<=F. The resulting
equation is the exact conservative distributional equality

    T(qF)=qLF+qH0+BF.

All three terms on its right belong to L2_(t,x)H_v^(-s): the first by the
sector bound, the second and third by bounded multiplication on L2. Their
norms are controlled by the data in TRW3.2, with dependence on M and
kappa. The equation is not an assertion that LF itself is H^(-s).

For a fixed compact smooth physical test phi, the derivative of
<qF_epsilon,phi> consists of the form term, qH0, BF_epsilon, the bounded-
velocity transport pairing <qF_epsilon,v.grad_x phi>, and the viscosity
term. These derivatives are uniformly L2 in time. Together with the
uniform L-infinity_t L2 bound, this yields continuous compact-test
pairings and, by a countable dense-set argument, weak L2 endpoint traces
of g=qF with the required uniform bound. No global vF in L2 is used.

The initial trace is q(a)G(a), with q(a) taken in its characteristic
representative. The energy inequality on [a,t] gives a uniform upper
bound tending to the initial weighted norm as t decreases to a: the
source contribution tends to zero by Cauchy--Schwarz and the B contribution
by the interval length. Weak initial convergence and lower semicontinuity
then give strong initial convergence in the weighted H norm. Translating
back from free flow causes no issue: U_t is strongly continuous on L2,
and Q(t) is Lipschitz there. PEG in fact only requires the weaker bounded
L2 traces of g, which have already been obtained.

## 6. Integrability, iteration, scaling, and scope

The constructed pair f=F and g=qF satisfies every PEG hypothesis:
0<=F<=qF, velocity H^s energy for F, an L-infinity_t L2 bound for qF,
the exact transport equation with an H^(-s) source, and L2 endpoint
traces. PEG yields a structural p>2 and the homogeneous local-velocity
Lp estimate. Its dependence on the input is linear at the norm level,
so squaring gives exactly TRW5.1. There is no uncharged additive constant
that could spoil the small-level-set iteration.

For G=(u+phi-1)_+, the outgoing smooth-cutoff and convexity calculation
gives H0=C delta^(-2)1_(G>0). Direct integration of the smooth convex
approximations against q uses Tq=B only in the transport integration by
parts. The finite classical x regularity permits the pre-limit comparison
above. The resulting estimate is precisely the Lp input for BAH4's
superlinear recurrence, with exponent 1-2/p>0.

The corrected outgoing barrier depends on increment evenness and stable
bounds, which remain unchanged. For the original classical supersolutions,
its comparison follows from the usual touching argument for a positive
jump kernel, or from the justified comparison of compact positive parts.
The already audited propagation and oscillation argument therefore has
the analytic input it needs. This uses the corrected BAH barrier and its
corrected propagation horizon, not the erroneous printed parameter choice
in the primary source.

Under kinetic translation and scale r, the transformed weight has the
same bounds and fiberwise invariance, and its transport derivative is
r^sigma times the old B. Contractions preserve M. The finitely bounded
expansions in the fixed propagation geometry change it only by a fixed
factor. The compact-cylinder localization and conversion to the Euclidean
Holder norm are the same as in the audited BAH target interface. Thus the
claimed constants may depend only on d,s,lambda,Lambda,kappa,M.

The example q(t,x,v)=q0(x-tv,v) has Tq=0 distributionally even for arbitrary
bounded measurable q0. Setting L=q^(-1)L0 for a globally balanced
increment-even L0 verifies invariance directly, and changes ellipticity
only through kappa. It illustrates the expanded proper subclass without
providing an invariant weight or a controlled transport derivative for an
arbitrary target kernel. No full-class closure follows from this audit.
