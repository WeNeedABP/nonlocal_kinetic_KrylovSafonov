# Independent reconstruction of the controlled vector-acceleration theorem

Date: 2026-10-28. Auditor: /root/lph_audit.
Source: `vector_acceleration_bounded_ratio_holder.md`, Git blob
`2caa6d3d930cd1a78c512a713cae54be1ff64745`.
Verdict: **NO GAP FOUND**, relative to the separately audited original-classical
failure/LSP bridge, actual tube theorem, QPU/QLP, and DMT.
This audit independently reconstructs the new vector algebra and the
parameter and specific-law interfaces. It does not independently reprove
the entire imported failure/LSP bridge.

## VAA1. Exact scope and why the parameter restriction survives failure

The new theorem concerns

    kappa(x1+a t+q1 t^2/2, v+q t, w),
    |q_perp| <= B(1+|a|+|q1|),  1 <= sigma < 2,

with arbitrary measurable dependence on exactly those displayed arguments.
It gives the authoritative target's classical estimate with constants also
depending on B. There is no separate physical-time or transverse-position
argument. This is a proper subclass; the unrestricted target is not claimed.

For a total kinetic rescaling from the original cylinder,

    a_r=(a+q1 t0+v01)/r,   q_r=q r^(sigma-1),

and therefore, for r<=1 and |t0|,|v01|<=1,

    |q_perp,r|
      <= B[2 r^(sigma-1)+r^sigma |a_r|+2|q1,r|]
      <= 2B(1+|a_r|+|q1,r|).

The first line follows by substituting a=r a_r-q1 t0-v01; the second
uses sigma>=1. Thus literal preservation of the narrower homogeneous
cone is unnecessary. A single fixed enlargement of B suffices for the
complete failure sequence. Using the total original rescaling avoids
any accumulation from repeated notation.

The exact coefficient class is preserved: original accelerated velocity
equals a constant vector plus r(v'+q_r t'), while original scalar phase
equals a constant plus r^(1+sigma)(x1'+a_r t'+q1,r t'^2/2).
These affine changes are absorbed in kappa. The original even increment
kernel and original-classical realization remain those of QPU2.

Every resulting parameter sequence has either bounded |a|+|q1|, hence
bounded full q, or L=|a|+|q1| tending to infinity with q_perp/L bounded.
Those are exactly the two alternatives proved in the source.

## VAA2. Bounded parameters: direct drift and transport reconstruction

Put W=V1+a+q1 t, Z=V_perp+q_perp t, and y=Y. The raw autonomous state
is (Y,W,Z), with deterministic drift (W,q1,q_perp) and the original
jump kernel kappa(Y,W-a,Z,w). Its Markov structure is supplied by the
actual finite-interlacing construction, not by uniqueness of a proposed
rough transformed equation.

On a positive W branch choose global increasing h agreeing with W^2/2,
and define

    E1=h(W)-q1 y,
    R_y(y,e)=q_perp/h^-1(e+q1 y),
    E_perp=Z-R(y,E1).

The y-clock deterministic velocity drift is (q1/W,q_perp/W).
Consequently the ordinary drift of E1 is q1-q1=0, and that of E_perp
is q_perp/W-R_y=0. A smooth extension of R outside the compact retained
e interval makes this an actual global triangular velocity diffeomorphism
with uniform bounds along the bounded convergent parameter sequence.
DMT therefore retains and controls the actual transformed truncation
drift, including sigma=1. It is not set to zero by a false symmetry claim.

After the harmless restart constants are absorbed, the arrival vector is

    A=(t, X_perp+q_perp t^2/2),
    A'=(1/W, [E_perp+R(y,E1)]/W).

Since dW/dE1=1/W on this branch, the first row of D_E A' has first
entry -W^-3 and all other entries zero. Its transverse diagonal block
is W^-1 I. Hence its determinant is exactly -W^(-(d+2)), independently
of the added first-column derivatives of R. All needed derivatives
and the common time modulus are bounded on the retained compact set.

The arrival vector retains the spatial tag: at fixed y one recovers
x1=y-at-q1 t^2/2 and x_perp=A_perp-q_perp t^2/2. Parameter convergence,
a strictly positive clock, a physical-time buffer and a generic fixed
energy radius give the same specific killed-Q marginal as in QPU4.
No future-survival conditioning is inserted into the Markov family.

## VAA3. Large L: the transverse correction is exact

Use QLP's longitudinal variables, with delta=q_perp/L bounded,
theta=Y/L, y=epsilon theta, T=phi^-1 on a safe signed branch, and

    A=c^2+2d theta,  B=A+2E1/L,
    G1=L(B^-1/2-A^-1/2),  H_y(y,e)=G1(y,e),
    E_perp=Z-q_perp T(theta)-delta H(y,E1).

The longitudinal energy has zero ordinary drift. Since
dy/dt=sqrt(B) and epsilon T'(theta)=1/sqrt(A),

    (Z-q_perp T(theta))'
      =q_perp(B^-1/2-A^-1/2)=delta G1.

Subtracting delta H cancels it exactly. A smooth global extension in
e gives a global triangular diffeomorphism with bounded first and second
velocity derivatives; bounded delta is sufficient. A small Hessian is
unnecessary for DMT, since a uniform bound provides a common small-scale
range. The huge deterministic drift and huge time derivative of the
coordinate are allowed: they cancel exactly before estimating the
remaining transformed jump drift.

The original rough kernel is still closed in (y,E):

    W=L h^-1(c^2/2+d epsilon y+E1/L),
    Z=E_perp+q_perp T(theta)+delta H(y,E1).

Here T(theta) is a deterministic clock function, not the actual arrival
time. The global monotone h and the triangular map also determine every
receiver, including killing jumps. Thus the original autonomous Markov
law, its monotone clock and the invertible velocity coordinate give an
actual common killed continuation.

Now define

    U1=L[t-T(theta)],
    U_perp=X_perp+(q_perp/2)[t^2-T(theta)^2].

Differentiation before substitution gives

    U_perp'=Z/sqrt(B)-q_perp T/sqrt(A)
      =[E_perp+delta H]/sqrt(B)+delta T G1,
    U1'=G1.

This checks the crucial cancellation of actual t from the additive
observable. Its derivative has first row (-B^-3/2,0,...,0) and
transverse diagonal block B^-1/2 I, so

    det D_E G=-B^(-(d+2)/2).

Because A,B stay away from zero and delta stays bounded, the derivative,
inverse derivative, second velocity derivatives and time modulus are
uniform. DMT's raw killed Fourier estimate applies to the full arrival
vector in every stable order, before the parameter restriction is used
to conclude the sigma>=1 theorem.

## VAA4. Confinement and the actual limiting marginal

Let s0=b(T(theta)). The exact identities are

    t=T(theta)+U1/L,
    X1=-s0 U1-d U1^2/(2L),
    V1=2E1/(s+s0)-d U1,
    V_perp=E_perp+delta H-delta U1,
    X_perp=U_perp-delta T U1-delta U1^2/(2L).

On a fixed E-ball, the bounded additive transport first bounds U1 and
U_perp. These identities then bound every original physical coordinate
and keep arrivals within O(1/L) of the deterministic T(theta). The
argument is a bootstrap before any physical-buffer exit, so it does not
assume the original compactness that it is meant to prove.

After passing to c,d,delta and H limits, at physical time t,

    E1=b(t)V1-dX1,
    E_perp=V_perp-delta X1/b(t)-delta H(epsilon phi(t),E1),
    U1=-X1/b(t),
    U_perp=X_perp-delta t X1/b(t).

These formulas give J1 convergence of physical energy paths on bounded
prefixes. A generic radius removes the equality case for the running
energy maximum, for almost every terminal plane and both tags. The
actual no-jump-at-deterministic-time property, together with the exact
confinement identities, therefore identifies the limit with the specific
confined marginal of Q. It does not merely construct some law having
the same generator. The O(1/L) dependence of initial clock time on
initial X is covered by the uniformly positive elapsed-clock mixture
argument already proved in QLP.

At a limiting plane, X can be recovered from U by

    X1=-b(t)U1,  X_perp=U_perp-delta t U1.

Thus Fourier smoothing gives smooth spatial densities for the two actual
confined tagged marginals, and the actual LSP classifier separates them.

## VAA5. Support and contradiction; scope boundary

The source's constant-original-velocity base paths are valid. Along such
a path E1 is constant and

    (X1/b)'=E1/b^2,
    [H(epsilon phi(t),E1)]'=-E1/b^2.

The second equality follows from H_y=-E1/|b|^3 and y'=|b| in the limit.
Consequently E_perp is constant too. They supply strict energy margins;
small control perturbations vary the arrival vector over an open set
by the nondegenerate derivative above. Applying the original actual
velocity-tube lemma after the common phase-box restart supplies full
support for both tags in one common open arrival ball.

Two continuous nonnegative densities with full support there have open
dense positivity sets there. Their positivity sets intersect on a
nonempty open set, so the associated measures cannot be mutually singular.
This is the precise contradiction to the binary LSP label.

Finally the all-order exact-ratio shear corollary is correctly separate.
The map (x1,x_perp)->(x1,x_perp-(q_perp/q1)x1), applied simultaneously to
x and v, preserves transport and makes q longitudinal. Its distortion
is controlled by B, preserving the stable bounds up to structural
B-dependent constants. QPU plus interior cylinder localization gives the
claimed estimate; q1=0 forces q=0 in this exact-ratio class.

For sigma<1, the additive constant in the affine cone is not preserved
under blowup. A nonzero fixed transverse acceleration at a phase-critical
center can become arbitrarily dominant. The source correctly leaves
that case and unrestricted transverse acceleration unpaid. PAF shows
that a uniform theorem for the transverse-dominant family would already
contain the full unrestricted lower-dimensional target.
