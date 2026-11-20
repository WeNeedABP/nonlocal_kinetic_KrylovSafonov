# Forecast averaging converts transport into a controlled deficit

Date: 2026-11-19. Author: `/root`.

Status: exact auxiliary and free-transport identities, with a conditional
actual-law comparison gate. Independent reconstruction requested. The
original-row collision input is the separately proved forecast theorem
`duality_forecast_average_collision_coercivity.md`, Git blob
`df6f90459f90f53b60cf6a6196f881cbc84b9445`. A separate actual-history
chain rule is required before applying the last section to a weak law.
No spatial density or unrestricted Holder conclusion is asserted here.

The new ingredient is averaging the power perspective over a short
interval of forecast times. This prevents an isolated rapidly separating
pair of packets from producing an uncontrolled instantaneous transport
term. It does not assume that the adjoint phase law has a density.

## 1. Definitions and the exact point maximum

Fix `d>=1`, `0<sigma<2`, `b=1-sigma/2`, `m>0`, and
`q=1+a in (1,2]`. Let `J=Psi_m*_v` be the probability Bessel observation.
For `h>0`, put

    epsilon=h^(1/sigma), delta_x=h epsilon,
    M_epsilon=integral_(B_epsilon) Psi_m,
    W(h)=M_epsilon^a,                         m epsilon^2<=1.

For a finite nonnegative original phase measure mu, of mass M, use

    f_(h,c)(y,v)=integral G_(delta_x^2)(y-X-cV)
                               G_(epsilon^2)(v-V)mu(dX,dV),
    g_(h,c)=J_v f_(h,c), r_(h,c)=f_(h,c)/g_(h,c),
    F_(h,c)=W integral f_(h,c)^q g_(h,c)^(1-q).          (A1)

Here G denotes a centered Gaussian whose subscript is its covariance.
The map `(X,V)->(X+cV,V)` is applied to the ORIGINAL prior before the
two independent Gaussian observations. J acts in the observed v variable
at fixed forecast y. These conventions are essential for the transport
identity below.

Write `phi=G_(epsilon^2)`, `k=J phi`,
`r0=phi(0)/k(0)`, and `C0=W r0^a`. The point-prior value is

    F_delta(h)=W integral phi(v)[phi(v)/k(v)]^a dv.       (A2)

It is independent of c, delta_x, and the location of the original
point. Gaussian--Gamma kernel comparison gives

    r<=r0, c<=C0<=C,
    2^(-d/2)C0<=F_delta<=C0.                            (A3)

Convexity and positive homogeneity of the perspective imply

    0<=F_(h,c)(mu)<=M F_delta(h),
    D_(h,c)=M F_delta(h)-F_(h,c)(mu)>=0.                 (A4)

This point maximum is exact. It is not replaced by the merely comparable
quantity C0 when differentiating a normalized deficit.

## 2. A compact forecast weight with two finite information constants

Set

    omega(u)=(15/16)(1-u^2)^2 for |u|<=1, and zero otherwise,
    Fbar_h(mu)=integral omega(u)F_(h,hu)(mu)du,
    Dbar_h=M F_delta-Fbar_h=integral omega(u)D_(h,hu)du.  (A5)

Then omega is a probability density, its boundary values and first
derivative vanish, and direct integration gives

    integral omega'(u)^2/omega(u) du=10,
    integral [omega(u)+u omega'(u)]^2/omega(u) du=5.     (A6)

The quotients in (A6) are defined by their integrable interior limits.
Both omega' and `omega+u omega'` have integral zero. For either one of
these functions, denoted by psi, (A4) and Cauchy--Schwarz give

    |integral psi(u)D_(h,hu)du|
      <=sqrt(integral psi^2/omega)
                                      sqrt(M F_delta Dbar_h). (A7)

Unlike a pointwise bound on a single forecast derivative, this uses only
the averaged deficit and has no original velocity-moment factor.

## 3. Exact free-transport derivative

Let `B_t(X,V)=(X+tV,V)` and `mu_t=(B_t)#mu`. Direct substitution in
(A1), including its denominator, gives

    F_(h,c)(mu_t)=F_(h,c+t)(mu).                         (A8)

Consequently the free-transport derivative of Fbar is

    Pbar_h(mu)=-(1/h)integral omega'(u)F_(h,hu)(mu)du
             =(1/h)integral omega'(u)D_(h,hu)(mu)du.    (A9)

In particular,

    |Pbar_h(mu)|<=sqrt(10 M F_delta Dbar_h)/h.           (A10)

The identity is valid even without a first moment of mu: (A8) is exact
for finite measures and convolution against the compact C1 forecast
weight differentiates the bounded function of c in the distributional
sense. If ordinary first variations against `V.grad_X` are used instead,
one may first assume the corresponding integrable current. No such
moment is needed for the group-averaged identity itself.

The original-row collision in the companion note acts by
`(X,V)->(X,V+w)`. It therefore shifts the observed pair by `(cw,w)`.
This is why its uniform forecast estimate, rather than the unsheared
one alone, is necessary here.

## 4. Auxiliary h derivative, with the moving forecast retained

At FIXED c, both f and g evolve under the same Gaussian auxiliary
diffusion with matrix

    B_diag(h)=diag[(1+1/sigma)h^(1+2/sigma)I,
                              (1/sigma)h^(2/sigma-1)I].

Thus the perspective chain rule gives

    partial_h F_(h,c) at fixed c
       =(W'/W)F_(h,c)
          -q a W integral g r^(q-2)|grad r|^2_(B_diag). (A11)

The Gaussian covariance in x is `h^2 epsilon^2`; its derivative divided
by two is exactly the first entry of B_diag. For the actual average
`c=hu`, one must add `u partial_c F`. Integration by parts in u gives

    partial_h Fbar_h
      =(W'/W)Fbar_h-Dissbar_h
         +(1/h)integral [omega+u omega']D_(h,hu)du,     (A12)

where Dissbar_h is the nonnegative omega average of the last integral
in (A11). In particular,

    partial_h Fbar_h
       <=(W'/W)Fbar_h+sqrt(5 M F_delta Dbar_h)/h.        (A13)

Radial monotonicity of Psi_m gives
`epsilon M_epsilon'/M_epsilon<=d`. Therefore

    0<=W'/W<=a d/(sigma h).                             (A14)

Formula (A12), not a passive-label assertion for a moving observation,
is the exact auxiliary ledger. No derivative of an original coefficient
is taken. The variance dissipation and the forecast derivative have
different origins and have both been retained.

## 5. Exact common-source test and its finite norm

Let S_c denote the observation map in (A1), including the forecast
pushforward. Its pullback on tests is S_c^*. For a signed perturbation
of the ORIGINAL prior, the first-variation test is

    U_(h,c)=S_c^*{W[q r^a-a J_v(r^q)]},
    Ubar_h=integral omega(u)U_(h,hu)du.                  (A15)

This is one original-source charge. The numerator and denominator must
not be charged as independently chosen sources. The conditional
Gaussian velocity width at every forecast y is epsilon. Hence the
reciprocal-potential lemma in `root_bessel_reciprocal_source_bound.md`,
blob `16b355f6f9e7ebe0b444a5687b4eab15ff7aa25c`, applies to the
forecast-pushed prior and yields

    ||J r||_infinity<=C(1+|log epsilon|),
    ||Ubar_h||_infinity<=C_q(1+|log h|).                 (A16)

Indeed `W J r^q<=W r0^a J r=C0 J r`. Probability pullback does
not increase the supremum norm. Constants are uniform in the forecast
parameter and in the original finite prior. The same positive
interpolation argument as in the reciprocal-source note gives
total-variation Lipschitz control at fixed h, including interpolation
to the zero measure. A derivative outside the positive cone is not
asserted.

For a finite signed original spacetime source S, its fixed-scale charge
is therefore at most `C_q(1+|log h|)||S||_TV`. Integration over a separate
auxiliary h interval is finite. Along a physical diagonal h=h(t), a
finite total source mass alone does NOT justify replacing this with a
finite logarithmic source moment; that moment must be checked or kept
explicitly. The fixed-h argument below avoids this extra issue.

## 6. A fixed-scale kinetic gap once the actual-history chain rule is available

Suppose an actual conservative original law has constant mass M and
the exact nonlinear chain rule at fixed h is justified. Let k be its
original predictable increment-even row, with the original stable
bounds. The companion collision theorem gives structural positive
constants kappa_a and B_a, independent of h and of the law, such that

    Collisionbar_h<=h^(-1)[-kappa_a C0 M+B_a Dbar_h].    (A17)

Here `epsilon^(-sigma)=h^(-1)` exactly. Combining (A9)--(A10) with
(A17), and differentiating at fixed h, gives

    Dbar_h'(t)>=h^(-1)[kappa_a C0 M-B_a Dbar_h
                                  -sqrt(10 M F_delta Dbar_h)]. (A18)

For the exact normalized gap `z=Dbar_h/(M F_delta)`, since
`C0/F_delta>=1`,

    z'(t)>=[kappa_a-B_a z-sqrt(10z)]/h.                 (A19)

Set

    eta=min{1/4,kappa_a/(4B_a),kappa_a^2/160}.          (A20)

Whenever `0<=z<=eta`, (A19) implies `z'>=kappa_a/(2h)`.
The elementary absolutely-continuous comparison principle then gives

    z(t)>=min{eta,kappa_a(t-t0)/(2h)},                  (A21)

for every conservative birth/restart t0, since the initial gap is
nonnegative. In particular the law stays a structural distance from
the point maximum after a structural multiple of h. The inequality
also prohibits reentry below eta.

At fixed h, no small-power limit is necessary: q=2 is allowed by the
collision proof, whose small-mark radius absorbs its baseline error.
The moving-h version can use (A12) and the exact moving point maximum,
but is not a prerequisite for (A21).

## 7. What this gate does and does not establish

The algebra isolates a genuine kinetic mechanism: free transport
differentiates the forecast parameter, while original velocity jumps
dissipate a nearly maximal perspective uniformly throughout that
parameter interval. Compact forecast averaging bounds the former by
the square root of the same deficit that enters the latter.

The actual-law theorem still needs its separate chain rule and source
passage. After that passage, (A21) is a quantitative nonconcentration
estimate for this specified Gaussian--Bessel perspective. It is not
an Lq or LlogL estimate for the full phase law, and it does not itself
bound spatial marginal entropy, contract two arbitrary spatial colors,
or supply the native same-history overlap gate. Those implications
would require additional mathematical arguments.
