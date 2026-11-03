# Ancient parabolic-homogeneous profiles have a positive degree floor

Date: 3 November 2026. Author: `/root/copy_current`.
Status: complete auxiliary candidate; independent audit requested.
This concerns one active position coordinate and arbitrary velocity
dimension. Unlike HPD/DHP it allows genuine physical-time dependence.
It is a restricted classical-profile theorem, not the unrestricted
kinetic Holder estimate and not an assumption that a failure has a
homogeneous tangent.

## AHO1. Precise profile theorem and its ancient interpretation

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, and k=1+sigma. Let M^-,M^+
be the increment-even d-dimensional velocity extremals with row bounds
lambda|w|^(-d-sigma), Lambda|w|^(-d-sigma), in the repository's centered
second-difference convention. Put y in R, z in R^d, and

    B=((k/sigma)y+z_1) partial_y+(1/sigma)z dot grad_z.

There is a structural gamma_*>0 such that no nonzero sign-changing
function F, globally C1 in y and C2 in z with continuous displayed
derivatives, can satisfy

    M^-F <= B F-(gamma/sigma)F <= M^+F,          (AHO1)
    |F(y,z)|<=C max(1,|y|^(1/k),|z|)^gamma,
    0<gamma<gamma_* .

The finite growth constant C is arbitrary; the equation is homogeneous
in F. Almost-everywhere extremal inequalities suffice, since these
classical derivatives, the growth envelope, and dominated receiving
tails make the two extremal expressions continuous.

Consequently the same positive floor excludes sign-changing ancient
profiles U on

    {t<=0, x in R, v in R^d} \ {(0,0,0)}

that are continuous there, classical for t<0, satisfy

    M^-_v U<=partial_t U+v_1 partial_x U<=M^+_v U,
    U(r^sigma t,r^k x,r v)=r^gamma U(t,x,v)       (AHO2)

for every r>0, and have 0<gamma<gamma_*. No equation or C2 test at
the kinetic origin is used. The continuity hypothesis on the compact
parabolic unit sphere pays the growth bound below; it is not an
unstated compactness assertion for a sequence of candidates.

Indeed, with tau=-t>0,

    U(-tau,x,v)=tau^(gamma/sigma)
                 F(x/tau^(k/sigma),v/tau^(1/sigma)).

Differentiation gives exactly AHO1. Conversely this formula is the
classical selfsimilar reduction. Continuity on the parabolic unit
sphere gives F's displayed growth. A sign seen at t=0 is also seen
at negative time by continuity, so a sign-changing U gives a
sign-changing F. The proof below establishes AHO1 directly.

## AHO2. A smooth anisotropic Lyapunov function

Introduce the diagonal drift coordinate q=y+z_1. Then

    Bq=(k/sigma)q,       Bz=z/sigma.

Let rho=rho(q,z)>=1 be the unique positive solution of

    rho^2=1+|z|^2+q^2 rho^(-2sigma).             (AHO3)

The left side minus the right side is strictly increasing in rho,
so rho is smooth globally by the implicit function theorem. It is
comparable, with structural constants, to
`max(1,|y|^(1/k),|z|)`. Write

    A=q^2 rho^(-2sigma),       D=rho^2+sigma A.

Direct differentiation gives

    partial_q rho=q rho^(1-2sigma)/D,
    grad_z rho=z rho/D                 (q held fixed),
    B rho^p=(p/sigma)rho^p(1-1/D).               (AHO4)

A physical velocity jump w changes `(q,z)` to `(q+w_1,z+w)`.
Along this direction,

    |D_w rho|<=2|w|,
    |D_w^2 rho|<=C_sigma |w|^2/rho.             (AHO5)

For the second assertion, the separate derivative bounds are
`|rho_qq|<=C rho^(-1-2sigma)`,
`|rho_qz|<=C rho^(-1-sigma)`, and
`|rho_zz|<=C/rho`. They follow either by another implicit derivative
or by rescaling q=rho_0^k Q, z=rho_0 Z at a point with rho=rho_0.
The rescaled equation is
`r^2=rho_0^(-2)+|Z|^2+Q^2 r^(-2sigma)` at r=1; its implicit
denominator is at least two and `(Q,Z)` lies in a fixed compact set.
Thus all first and second rescaled derivatives are uniformly bounded.

Fix once and for all

    0<beta<min(1,sigma).

For 0<p<=beta, AHO5 proves the uniform upper bound

    M^+ rho^p <= C p rho^(p-sigma).              (AHO6)

Here and below C may depend on d,sigma,Lambda,beta. To check the
factor p, split velocity marks at |w|=rho/8. On the small part the
centered second difference is bounded in absolute value by
`C p rho^(p-2)|w|^2`, giving `C p rho^(p-sigma)`. On the large
part use the global directional Lipschitz bound
`rho(q+w_1,z+w)<=rho+2|w|`. Its positive increment is at most

    p rho^p (1+2|w|/rho)^beta log(1+2|w|/rho).

The radial integral after scaling by rho is finite because beta<sigma.
Only an UPPER generator bound is needed; no absolute estimate for
large negative increments is silently used.

## AHO3. Exterior comparison anchors the full range in one compact set

For a fixed gamma define

    A_gamma G=M^+G-BG+(gamma/sigma)G.

By AHO4--6,

    A_gamma rho^p
       <=-((p-gamma)/sigma)rho^p+C p rho^(p-sigma). (AHO7)

The drift correction `p rho^p/(sigma D)` is absorbed here because
D>=rho^2 and sigma<2. Fix epsilon=1/4. There are a structural R>1
and a structural upper bound gamma_0<=beta/2 such that, whenever
0<gamma<=gamma_0 and rho>=R,

    A_gamma(rho^gamma-epsilon)<0,
    A_gamma rho^beta<=-(beta/(4sigma))rho^beta<0.  (AHO8)

For the first inequality AHO7 gives
`C gamma rho^(gamma-sigma)-gamma epsilon/sigma`; choose R large
uniformly for gamma<=beta/2. The second follows by the same choice
enlarged if necessary. Both inequalities hold for EVERY admissible
even row, and hence for M^+.

Normalize F by its finite nonzero weighted norm and, if necessary,
negate it so that

    |F|<=rho^gamma,       sup_(y,z) F/rho^gamma=1. (AHO9)

Put C_R={rho<=R}, M=max_(C_R)F, m=min_(C_R)F. Then

    M>=1-epsilon,       m<0,
    m c_gamma <= F <= M c_gamma  everywhere,
    c_gamma=(rho^gamma-epsilon)/(1-epsilon)>=1.   (AHO10)

Here is the comparison proof, including infinity and the positive
zeroth-order coefficient. Set `M_+=max(M,0)` and

    W=(M_+/(1-epsilon))(rho^gamma-epsilon)+delta rho^beta,
    delta>0.

W is positive everywhere, dominates F on C_R, is a strict exterior
supersolution by subadditivity and AHO8, and dominates F at infinity
because beta>gamma. If F/W had a maximum theta>1, it would occur
outside C_R. At that point F-theta W has a GLOBAL maximum zero,
including every receiving velocity. Thus the upper inequality of
AHO1, or its upper patched test, gives

    0<=A_gamma(theta W)=theta A_gamma W<0,

a contradiction. More explicitly the velocity second differences of
F at contact are at most those of theta W and their transport
derivatives coincide. This quotient argument does not use an invalid
maximum principle for an operator with positive zeroth-order term.
Let delta decrease to zero. If M<=0 it would give F<=0, contradicting
AHO9; hence M>0, and the upper comparison follows. Apply the same
argument to -F. Since F changes sign, m<0 and the lower comparison
follows. Finally divide the upper comparison by rho^gamma and take
the supremum to obtain M>=1-epsilon.

In particular M-m>=3/4 and |M|+|m|<=2R^gamma_0. On every fixed
compact set the excess over [m,M] is O(gamma). Globally,

    (F-M)_+ +(m-F)_+
       <=C gamma rho^beta log rho.              (AHO11)

This follows from `rho^gamma-1<=gamma rho^beta log rho` and AHO10.
The integrable receiving-tail excess, rather than a missing uniform
angular modulus, will pay the next step.

## AHO4. The inherited fixed-set crossing works for the linear OU drift

Choose a fixed closed box C containing C_R in its interior. There is
a larger fixed open box D, a fixed horizon T_0, and p_E>0 such that
every literal cutoff process with generator

    A_k=L_k-B,

started anywhere in C, has an event of probability at least p_E on
which it stays in D and its scalar Y-coordinate crosses the entire
position interval of C. The row equals lambda for |w|<=zeta and lies
in [lambda,Lambda] elsewhere, with zeta sufficiently small. On this
event and before leaving D, `|Y'|<=V_D` for a fixed finite V_D.

Here is the construction, spelling out the only change from ST/PSH.
Between noise marks the deterministic drift is

    Y'=-(k/sigma)Y-Z_1,       Z'=-Z/sigma.

An impulse +M e_1 at time t_1 contributes

    -M[exp(-(t-t_1)/sigma)-exp(-k(t-t_1)/sigma)]

to Y at a later time t. The bracket is positive. Choose two fixed
times, first a large positive impulse and then a sufficiently large
negative impulse, so that uniformly over the compact initial box
the skeleton passes strictly below and then strictly above C's
position interval. Its entire phase path remains in some fixed D.
Small neighborhoods of those times and marks retain strict margins.

Require exactly these two large proposals, each with acceptance mark
at most lambda/Lambda, and no others above a smaller fixed threshold
r. This has fixed positive probability. Conditional on the whole
LARGE-PROPOSAL configuration, the independent small driving measures
still give a compensated martingale of bracket at most
`C Lambda T_0 r^(2-sigma)`. The linear drift amplifies its supremum
by only a fixed Gronwall factor. Taking r small makes the probability
of preserving all margins at least one half, uniformly for zeta<r.
No future accepted event is used as a predictable mark. The process
itself is literal additive lambda-stable noise with linear drift and
finitely many residual proposals above zeta.

For a closed A subset C let h_A(y) be the d-dimensional volume of its
velocity fiber and b_C the velocity volume of C. The scalar area
formula on the crossing event gives

    integral_0^(T_0) h_A(Y_t)dt>=|A|/V_D.

Stop at the first hit of A, exit of D, or T_0. If P_A is its hit
probability, removing post-hit occupation loses at most T_0 b_C P_A.
Every receiving velocity in A from a pre-stop point of D has a
uniformly bounded jump length, so its density is at least some fixed
j_D>0. Counting the at-most-one jump landing in A up to the stop,
first with finite mark cutoffs and then monotonically, yields

    P_A>=j_D E integral_0^tau h_A(Y_t)dt,
    P_A>=c_H |A|,
    c_H=j_D p_E/[V_D(1+j_D T_0 b_C)]>0.          (AHO12)

If the starting point is already in A the bound is immediate after
decreasing c_H if needed. Continuous hits can only improve it. This
is a FIXED-SET hitting statement at a variable physical comparison
time, not a transition-density bound or a moving spacetime-set lemma.

## AHO5. One-scale oscillation contradicts a sufficiently small degree

Take fixed smooth cutoffs chi_y,chi_z between zero and one, equal to
one on a neighborhood of D and compactly supported in larger boxes.
AHO10--11 allow a structural C_0 such that, with

    eta=C_0 gamma,

F lies in `[m-eta,M+eta]` everywhere on the support of chi_y chi_z.
The constants are uniform over all normalized candidates with
gamma<=gamma_0. One of the closed subsets of C

    A_-={F<=(M+m)/2},       A_+={F>=(M+m)/2}

has at least half of C's volume.

Suppose it is A_-. Define the nonnegative global classical test

    G=chi_y chi_z(M+eta-F).

At bases in D all cutoff derivatives vanish. Comparing receiving
values with `G_0=M+eta-F`, the possible positive collision error is
bounded by

    Lambda integral (1-chi_z(z+w))(F(y,z+w)-M-eta)_+
                                      |w|^(-d-sigma)dw
       <=C gamma.                                  (AHO13)

There is a fixed positive separation between a base in D and the
cutoff-complement receivers. AHO11 pays the last integral, since
beta<sigma. This calculation keeps the WHOLE receiving tail; it
does not silently assume F is globally between m and M.

From the right inequality in AHO1,

    M^-G_0-BG_0<= (gamma/sigma)F.

Therefore `M^-G-BG<=C gamma` on D. Select G's exact minimizing even
row and replace it by lambda on |w|<=zeta. Since G is classical on
a neighborhood of closure(D), this changes its generator by at most
`e_zeta=C_G zeta^(2-sigma)->0` for this fixed candidate. Apply
Dynkin to the literal process from AHO4, stopped at its actual hit,
exit, or T_0. Nonnegativity at EVERY receiver, including the true
post-exit phase, and `G>=(M-m)/2` on A_- give

    G(start)>=c_H |C|(M-m)/4
                            -(C gamma+e_zeta)T_0.  (AHO14)

Start at an actual maximizer of F in C_R, which lies in C. Then
`G(start)=eta=C_0 gamma`. Let zeta decrease to zero. Since
`M-m>=3/4`, AHO14 is impossible for gamma below a structural positive
constant. If A_+ has half volume instead, use
`G=chi_y chi_z(F-m+eta)`, the left inequality in AHO1, and an actual
minimizer in C_R. The identical contradiction follows.

Together with gamma<=gamma_0 this gives the asserted gamma_*>0.
There is no unproved regularity compactness at grazing velocity, no
velocity-density claim for the physical rough row, and no passage
from a finite current to a favorable signed entropy current.

## AHO6. Provenance and exact limits of the conclusion

The new calculation is the confining OU eigenprofile reduction, its
global anisotropic exterior comparison, and its use to pay all
receiving-tail errors by O(gamma). The fixed-set crossing and
test-dependent small-jump cutoff method are inherited from, and here
explicitly adapted from:

* `../../stationary_holder.md`, ST2--4, blob
  `6284deb73f74ef832b40ac7e9d3773ce692776c7`;
* `../2026-10-28-window/planar_stationary_holder_all_velocity_dimensions.md`,
  PSH2--5, blob `ca515cb48068f2035f7e33d02cae35c98bcd2384`.

Both complete sources were read in full. They already prove the
classical STATIONARY Holder theorem in their respective scalar and
planar scopes. AHO instead permits ancient physical-time dependence
through exact parabolic homogeneity. No ordinary parabolic regularity
theorem is required in AHO's proof, and no assertion is made about
general bounded velocity drifts at supercritical stable orders.

The argument in AHO5 uses classical profiles to choose a minimizing
row and remove its small-jump cutoff for the fixed test. It does not
silently extend that comparison to arbitrary continuous viscosity
profiles. The exterior comparison AHO3 itself is valid with patched
viscosity tests, but that alone is not a viscosity proof of AHO1.

Continuous homogeneity is used in the ancient-to-stationary profile
reduction. Discrete ancient homogeneity introduces an extra periodic
logarithmic-time variable; its level sets move in that variable, so
AHO4's scalar fixed-set crossing does not automatically apply. General
ancient solutions, arbitrary multi-position geometry, and a homogeneous
tangent extraction from the original sharp failure family are also
not supplied. The unrestricted repository target remains unresolved.

## AHO7. The sign-changing hypothesis can be removed in this classical scope

There is a useful strengthening of AHO1--2: every NONZERO profile in
their scope is already sign-changing. Thus their degree floor excludes
all nonzero profiles, not just those initially stipulated to have both
signs. This section does not change any earlier calculation.

In fact, let c>0 and let F>=0 be a globally classical function with
an integrable sub-stable receiving-growth envelope, satisfying

    M^-F-BF+cF<=0.                                (AHO15)

Then F is identically zero. Fix the same beta in (0,min(1,sigma)).
AHO4--6 imply, outside a fixed compact C_R,

    M^+rho^beta-B rho^beta<=-b rho^beta<0

for some b>0. For every delta>0, the nonnegative function
`F+delta rho^beta` is proper and attains a global minimum. If its
minimizer were outside C_R, its smooth lower test for F and the
global receiving minimum would give

    M^-F-BF+cF
       >=-delta(M^+rho^beta-B rho^beta)+cF>0,

contradicting AHO15. Thus its minimizer lies in C_R. Letting delta
decrease to zero shows

    F(z)>=min_(C_R) F                 for every z.

F therefore attains its global minimum m in C_R. If m>0, a constant
lower test gives `M^-F-BF+cF>=cm>0`, again impossible. Hence m=0.

Suppose F is positive somewhere. Continuity supplies a closed small
ball A of positive phase volume on which F>=a>0. Choose a comparison
box C containing that ball and the zero minimum, and a larger D as in
AHO4. Take fixed compact smooth cutoffs chi between zero and one,
equal to one near D, and put G=chi F. Then G>=0 globally and at a
base in D every cutoff-modified receiving value is at most the original
one. Thus the receiving correction has the FAVORABLE sign:

    M^-G-BG<=M^-F-BF<=-cF<=0  on D.              (AHO16)

Choose G's minimizing even row and make its small marks equal lambda,
with the same fixed-test error e_zeta->0 as before. Dynkin from the
zero minimum, stopped on hitting A, exiting D, or reaching T_0, gives

    0=G(start)>=a P(hit A)-e_zeta T_0.

AHO12 supplies a positive hit probability independent of zeta. Sending
zeta to zero is a contradiction. This proves the one-sign assertion.
It uses neither a density for the physical process nor an invariant
measure theorem. The same proof applies to -F for a nonpositive
solution of the full pair of extremal inequalities.

For AHO1 use c=gamma/sigma. For AHO2, a nonzero sign somewhere in the
ancient domain appears at t<0 by continuity and hence on its profile
slice. If the ancient function has only one sign, so does F, which
AHO15--16 exclude. Therefore the following stronger conclusion is
proved: for some structural gamma_*>0 there is NO nonzero ancient
classical profile satisfying AHO2 with 0<gamma<gamma_*, in the stated
one-position, arbitrary-velocity-dimensional, continuous-at-nonzero-
terminal-points scope. No equation at the origin is imposed or used.
