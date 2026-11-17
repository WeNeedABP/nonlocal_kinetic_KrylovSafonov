# The Student lower flux is an exact spatial energy of the affine decoder

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **BFE27**, version 1.
Status: complete auxiliary observation theorem; independent audit requested.

Under an explicit positive spatial Gram-density hypothesis, SEE's
zero-noise normal flux has a direct fractional spatial energy formula.
This identifies the quantity that a native kinetic boundary estimate
would have to control. The density hypothesis is NOT inferred from the
rough-row target or from a natural path moment. A genuine original
product birth shows why reset work and velocity-slope scores alone
cannot pay this flux without using positive physical time.

## 1. One prior, full features, and the explicit density hypothesis

Let X be the observed position in R^m, V in R^D, and G a square
integrable target under one probability law. Assume E|V|^2<infinity.
Put phi(V)=(1,V). Suppose the matrix-valued measure

    E[phi(V)phi(V)^T; X in dx]=M(x)dx                 (BFE1)

is absolutely continuous and M(x) is positive definite for Lebesgue
almost every x in ALL of R^m. In particular the X density is positive
almost everywhere. Define

    E[G phi(V);X in dx]=c(x)dx,
    theta_X(x)=M(x)^(-1)c(x),
    F_X(x,v)=theta_X(x) dot phi(v),
    R_X=E|G-F_X(X,V)|^2.

All entries of M and c are integrable. The predictor has finite L2
norm by conditional projection, even when its coefficients are not
bounded. Its conditional normal equations are

    E[(G-F_X(X,V))phi(V)|X]=0.                       (BFE2)

For Student exponent b=m+nu, nu>0, observe

    Y=X+epsilon Z_m,
    k_epsilon(r)=c_(m,m+nu) epsilon^nu
                              (epsilon^2+|r|^2)^(-(m+nu)/2).

Let theta_epsilon(y), F_epsilon(y,v), R(epsilon) be the exact affine
optimizer and risk at Y, as in SEE. The physical prior is held fixed.

Define the extended nonnegative energy

    D_nu(theta_X;M)
      =c_(m,m+nu) int int
          [theta_X(x)-theta_X(y)]^T M(x)
          [theta_X(x)-theta_X(y)]
                       /|x-y|^(m+nu) dx dy,                       (BFE3)

which is allowed to equal infinity. The source and output coordinates
are integrated against dx and dy; M(x) is the unnormalized source
Gram density. In particular there is no extra source-density factor
M(y) in the denominator.

## 2. Exact leading boundary term and weighted normal derivative

The claim is

    BOX:
    lim_(epsilon downarrow0)
         [R(epsilon)-R_X]/epsilon^nu=D_nu(theta_X;M). (BFE4)

Using SEE's monotone concavity in r=epsilon^nu, this implies

    BOX:
    q(0+):=lim_(epsilon downarrow0)
                 epsilon^(1-nu)R'(epsilon)
                    =nu D_nu(theta_X;M),                         (BFE5)

with the same extended-infinity convention. These statements apply
to full velocity features under partial position observation as soon
as the declared observed-position Gram density hypothesis holds.

### 2.1 Orthogonal decomposition of the noisy affine loss

For any measurable coefficient field theta(y) of finite noisy loss,
independent observation noise and BFE2 give

    E|G-theta(Y) dot phi(V)|^2
       =R_X+int int k_epsilon(y-x)
           [theta_X(x)-theta(y)]^T M(x)
           [theta_X(x)-theta(y)] dx dy.             (BFE6)

The cross term vanishes after conditioning on X and the independent
noise. Thus R(epsilon)-R_X is precisely the infimum of the second
term, attained by theta_epsilon. No optimization or observation has
been changed in this identity.

### 2.2 Pointwise optimizer convergence and the lower bound

The noisy moment densities are M_epsilon=k_epsilon*M and
c_epsilon=k_epsilon*c. Student kernels are an approximate identity:
at a common Lebesgue point of the finitely many integrable entries,

    M_epsilon(y)->M(y),       c_epsilon(y)->c(y).

One direct justification splits off |x-y|>delta, where the kernel
is at most C epsilon^nu delta^(-m-nu), and uses radial monotonicity
with ball-average convergence in the inner region. Therefore positive
definiteness of M(y) gives

    theta_epsilon(y)->theta_X(y)

for Lebesgue almost every output y. For x!=y,

    k_epsilon(y-x)/epsilon^nu
          ->c_(m,m+nu)|x-y|^(-m-nu).

Apply Fatou to the nonnegative double integral BFE6 at the exact
optimizer. This proves liminf in BFE4 is at least D_nu, including
the case D_nu=infinity. The almost-everywhere hypothesis on ALL output
space matters here: a region on which M=0 would not fix theta_X(y),
yet such outputs can contribute at order epsilon^nu.

### 2.3 The matching upper bound

If D_nu is finite, use theta(y)=theta_X(y) as a noisy candidate.
Since

    k_epsilon(y-x)/epsilon^nu
                  <=c_(m,m+nu)|x-y|^(-m-nu),

its extra loss is finite, and BFE6 gives

    [R(epsilon)-R_X]/epsilon^nu<=D_nu.

Combined with the lower bound this proves BFE4. If D_nu is infinite,
the Fatou lower bound has already proved the extended equality.
No coefficient regularity or hidden domination of theta_epsilon was
assumed.

Finally let f(r)=R(r^(1/nu)). SEE proves f is bounded, increasing and
concave and f(0)=R_X. For such a function, its right derivative at
zero equals the limit of [f(r)-f(0)]/r, possibly infinity. Since
epsilon^(1-nu)R'(epsilon)=nu f'(epsilon^nu), BFE5 follows.

## 3. Symmetry, finite-energy examples, and support limitations

Swapping x,y in the nonnegative integral gives the equivalent form

    D_nu=(c_(m,m+nu)/2) int int
       [theta_X(x)-theta_X(y)]^T [M(x)+M(y)]
       [theta_X(x)-theta_X(y)]/|x-y|^(m+nu) dx dy.    (BFE7)

For 0<nu<2, bounded Lipschitz coefficient fields have finite energy:
their near-diagonal difference is O(|x-y|), and their far difference
is bounded; integrate these bounds against tr M(x), whose integral
is finite. Less regular fields may also have finite energy. For
nu>=2, a nonconstant smooth field generally has infinite BFE3,
consistent with a lower-order epsilon^2 noise increment producing
infinite normalized epsilon^nu flux.

If the spatial Gram density vanishes on a region, BFE4 is NOT being
claimed with an arbitrary value of theta_X on that region. The
zero-noise optimizer is unspecified there, whereas positive-noise
optimization sees it. An extension minimization would be required.
Likewise, singular spatial laws are outside this theorem. SEE's
general flux identity remains valid for them, but BFE3 does not
silently replace that general identity.

## 4. A genuine two-color product edge with positive flux and zero work

Take m=1, choose 0<nu<1, and let X have a smooth strictly positive
probability density rho on R, bounded near zero, with

    int rho(x)|x|^(-nu)dx<infinity.

A centered Gaussian is one example. Let the ORIGINAL immutable bit be
I=1_(X>0). At this true product birth let V be independent with the
actual eta_D natural receiver, choosing fixed D so its covariance is
finite and positive. Use G=I and the complete natural q=1 row as the
continuation; no path is changed by the following birth-time calculation.

At zero noise the affine coefficients are

    theta_X(x)=(1_(x>0),0,...,0),       R_X=0.

At every positive noise width, V remains independent of (I,Y) at
this birth time. Thus its fitted velocity slope b_V(y) is identically
zero, as are every y/epsilon derivative of that slope. The actual
full feature work and the projected pressure are

    J(epsilon)=0,          Pcal(epsilon)=0.           (BFE8)

These are evaluated against the true natural collision bracket;
the work vanishes because its coefficient is zero, not because
the collision row is removed.

The Gram density is rho(x)E[phi phi^T], positive definite at almost
every x. The scalar coefficient difference is one exactly across
the two half-lines. For x!=0,

    int_(y x<0) |x-y|^(-1-nu)dy=|x|^(-nu)/nu.

Consequently

    D_nu=(c_(1,1+nu)/nu) int rho(x)|x|^(-nu)dx,
    q(0+)=c_(1,1+nu) int rho(x)|x|^(-nu)dx>0.       (BFE9)

This gives an exact positive lower flux with R_X=J=0, full natural
velocity moments, and zero velocity-slope score energy at a genuine
original product edge. A pointwise bound paying q(0+) only by those
quantities is therefore false at that edge.

The remaining localized Student scale term also has smaller leading
order here. Let chi=epsilon^2/(epsilon^2+|Y-X|^2),
L=E[e^2 chi], L2=E[e^2 chi^2]. SSC gives, with z=-log epsilon,

    R_z=-nu R+(1+nu)L.

BFE4 says f(r)=D_nu r+o(r), and concavity gives f'(r)->D_nu.
Therefore

    (1+nu)L=nu[f(r)-r f'(r)]=o(r),
    0<=L2<=L=o(epsilon^nu).                         (BFE10)

Thus the retained L2 scale production does not itself equal the
positive leading boundary flux. The intercept score energy is not
zero; SEE13 integrates it into BFE9. The distinction between intercept
and velocity-slope scores is essential.

## 5. What positive physical time must add

This product edge is not an evolved native counterexample. With
q=1 and the invariant centered eta receiver, BND6 gives immediately

    partial_t Cov(I,PV|Y)_birth
                      =-Cov_eta(PV) grad_y P(I=1|Y).

The nonzero spatial intercept gradient therefore generates a velocity
coefficient as soon as the actual kinetic equation evolves. Its reset
work cannot stay identically zero on that evolved family by declaration.
For a general row, the actual common force and pressure terms remain
in that equation. Any native positive-age flux estimate must use this
chronology or another genuinely kinetic input. BFE identifies the
spatial boundary quantity; it does not pay it.

In particular BFE1 must not be asserted for a limiting native measure
without proof. The exact Hölder target, lower-noise boundary control,
and general two-color communication problem remain unresolved.

## Frozen sources and provenance

- SEE27 v1, `bba22b78d98bab5da37db48fb3fcd6a37c871b9a`: complete
  affine extension identity, zero-noise endpoint, concavity, and q.
- SSC27 v1, `7f2a7d1cf6e1cb03c7d0df73693e9423e7c9ed90`: exact
  Student scale identity used in BFE10.
- BND27 v1, `a4aef614305a92f05e037910e5e8cd9f69ee95dd`: actual
  q=1 product-edge covariance forcing and boundary-debit distinction.
- NML v2, `4e3c82f3e99140dcb5623cce6f500514d923e758`: genuine
  natural eta product receiver and fixed-dimensional moment range.

The double-integral boundary representation and smooth-position
two-color calibration are derived here. joint_current independently
checked the need for positivity over all output space and the exact
half-line integral during discussion. Separate full audit is requested.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
