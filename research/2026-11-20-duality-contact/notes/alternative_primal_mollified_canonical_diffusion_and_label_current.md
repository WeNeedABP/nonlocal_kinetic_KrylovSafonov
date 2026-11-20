# PMC35 — Primal kinetic mollification gives a canonical diffusion floor

20 November 2026. Author: /root/duality_alternative.
Written auxiliary construction; independent audit requested.
The unrestricted target remains open.

Inputs: NLR35 v2 b0d6ac553343ed0379f9c8d77413c3eae95a96dc,
PSG35 d000eb391a68dcee61451c8b890d65a3ed7a6863,
SFM35 cf32df9ddcd9239de485f8940848088c959eabf6,
and LPG35 original_local_proper_dual_gradient_current.md.
The construction is different from observing an existing canonical measure:
it smooths the PRIMAL convex potential, then takes its canonical measure.
That distinction is kept in every identity below.

The result supplies a positive kinetic diffusion floor on this newly
regularized canonical measure and a same-normal estimate making its
native mean label nearly binary. The exact label equation retains a
feature-parameter flux; it is not the original kinetic equation.

## PMC1. A constant-row convex inequality on ordinary phase centers

Use PSG's rebuilt plateau envelope, with fixed curvature c, fixed
bounded native label parameter eta, and all optional other feature
parameters retained as base variables. Write

    Gamma_eta=conv(q+Rhat_eta),       K_eta=Gamma_eta-q,
    Y=partial_t+v dot grad_x,         Yq=0.

All constants refer to nested legal compacts and a finite time strip.
Choose a fixed finite mark radius r0>0. At an ordinary center z let
mu_z be an active full-mean-phase representation by genuine contacts a.
Convexity and the active equality give

    delta_w² Gamma_eta(z)
                    <=integral delta_w² Gamma_eta(a)dmu_z(a). (1)

The original contact positive-curvature budget uses the actual row
k_a>=lambda. Since
delta_w² Gamma=delta_w² K+w^T Q_vv w, it follows that

    lambda L_(0,<r0)Gamma_eta(z)
               <=integral P_K(a)dmu_z(a)+C_q r0^(2-sigma), (2)

where L_(0,<r0) is the unweighted symmetric truncated stable generator.
Convexity makes its integrand nonnegative.

NLR/PSG's exact source reserve therefore proves

    YGamma_eta >=lambda L_(0,<r0)Gamma_eta-C_0             (3)

on ordinary phase-time points of the declared compact. The original
gap and positive union birth were discarded only in their favorable
directions. C_0 includes the true negative-tail and bounded quadratic
prices, source error, and optional feature source. It is uniform in
the native stage on this fixed scope and independent of eta on a
slightly enlarged parameter interval.

Equation (3) is a center inequality for the convex potential.
It does not assert an original equation at a filled-face center.

## PMC2. A localized kinetic Gaussian mollifier

Set beta=2-sigma, h=e^sigma, and take the fixed shape

    Sigma_e=e² [[a h² I,b h I],[b h I,c_1 I]],            (4)

with c_1>0, b<0 and a c_1>b². Choose the constants as in SFM5 so that
the matrix defined in (10) below is positive. The covariance is
constant in PHYSICAL time.

To avoid using (3) outside the legal source region, choose one fixed
even smooth cutoff chi supported in a small phase ball B_l and equal
to one on B_(l/2). Let

    rho_e(z)=Z_e^(-1) gamma_(Sigma_e)(z)chi(z),
    G_e=Gamma_eta*rho_e.

All centers in question, the convolution support and the |w|<r0
receivers lie in one slightly larger legal compact. The expected
Euclidean displacement of rho_e is O(e). Uniform local convex slope
bounds therefore give

    |G_e-Gamma_eta|<=C e                                 (5)

on every smaller compact, uniformly in the native stage and eta.

The cutoff changes Gaussian identities only by a uniformly
superpolynomially small error. Here is the precise local reason.
On the cutoff annulus |z|>=l/2 the Gaussian and every fixed finite
derivative are bounded by a polynomial in e^(-1) times
exp(-c_l/e²). The original Gamma and its phase gradient are uniformly
bounded on the enlarged compact. Its positive Hessian measure also
has uniformly bounded local trace, by convexity and the slope bound.
All integrations against those cutoff errors therefore are O(e^N)
for each prescribed N, with constants depending on N and the fixed
local geometry. No exterior time derivative or exterior original
source is used.

For a fixed classical stage, time regularity is locally Lipschitz.
Phase convolution consequently makes all displayed phase derivatives
classical while retaining locally Lipschitz time coefficients.
One may smooth in eta on a scale e² inside an enlarged interval.
This preserves phase convexity, eta concavity, and (3), and changes
(5) by only O(e²). In what follows this harmless eta smoothing is
included when a classical eta derivative is used.

Finally add a small positive transported quadratic:

    Gamma_e=G_e+e² q_*(t,z),      Yq_*=0,                 (6)

where q_* has a uniformly positive phase Hessian on the fixed strip.
This makes Gamma_e smooth and strictly convex in phase. It retains
(5), with a changed constant, and its global coercivity and local
bounds remain uniform. This added quadratic contributes only an
explicit O(e²) local source allowance in the calculations below.

## PMC3. Convex curvature turns Gaussian observation into local coercivity

Let A=D_z² Gamma denote the positive phase Hessian measure of the
unsmoothed convex function. The paired Gaussian shift identity gives,
for every vertical |w|<=e and 0<=theta<=1,

    [gamma_(Sigma_e)(u+(0,theta w))
      +gamma_(Sigma_e)(u-(0,theta w))]/2
                                  >=c_* gamma_(Sigma_e)(u). (7)

The constant is structural because the squared Sigma_e-inverse
length of these shifts is bounded. For the cut off kernel, the same
inequality holds with an additive O(e^N) error on the fixed annulus.
Integrate it against the positive Hessian measure. The exact second-
difference/Taylor formula for a smooth convex function and the
angular integral of w tensor w then give

    L_(0,<=e)G_e
                   >=c_*' e^beta tr D_v²G_e-O(e^N).      (8)

This is a lower bound for convex curvature. It does not use a
pointwise upper bound on a Gaussian-observed matrix coefficient.

The exact uncut Gaussian transport commutator, with the above
localized error, is

    YG_e=(YGamma)*rho_e
          -b e²h Delta_x G_e
          -c_1 e² grad_x dot grad_v G_e+O(e^N).          (9)

Indeed u_v gamma=-Sigma_(v,.) grad gamma. Integration by parts
has the displayed minus sign. The cutoff derivative is paid as
in PMC2 using only the original local phase slope bound.

Convolve (3), commute the fixed translation operators, discard the
nonnegative convex marks e<|w|<r0, and use (8)--(9).
After accounting for the transported quadratic (6), this proves

    C+YGamma_e >= tr(A_e D_z²Gamma_e),                    (10)

where C is a fixed local constant and

    A_e=[[ -b e²h I, -(c_1/2)e² I],
          [-(c_1/2)e² I, ell_* e^beta I]].              (11)

Here ell_*>0 depends only on the structural parameters and fixed
Gaussian shape. The constants in (4) can be chosen uniformly:
take c_1=1, b=-B, a>=2B². The vertical inverse covariance is then
at most 2/e², so ell_* has a positive lower bound independent of B.
Choose B ell_*>1/4 and enlarge a if needed. Consequently

    A_e>=kappa e^beta diag(h² I,I).                      (12)

The spatial, cross and velocity scales are respectively
e^(2+sigma), e² and e^(2-sigma). All error terms in (8)--(10)
are absorbed in the single REAL constant C; it is not set to zero.

## PMC4. A positive local diffusion floor on the new canonical measure

Let

    H_e=D_z²Gamma_e>0,       F_e=cof(H_e),
    m_e=det(H_e),            R_e=C+YGamma_e,
    M_e=R_e F_e.                                           (13)

The constant C in (10) is chosen uniformly on a slightly larger
physical patch. Since tr(B)=0 for Bz=(v,0), the Hessian chain rule
and divergence-free cofactor rows give the exact identity

    partial_t m_e+div_z(Bz m_e)=div_z div_z M_e.           (14)

For verification,
D²(YGamma_e)=YH_e+B^T H_e+H_e B.
Contraction with cof(H_e) cancels the last two terms because their
trace is 2 tr(B)det(H_e)=0. The cofactor rows are divergence free,
so cof(H_e):D²(YGamma_e)=divdiv[(YGamma_e)cof(H_e)].
Adding the constant cofactor background C F_e leaves the equation
unchanged. The finite-stage time-Lipschitz chain rule suffices.

A positive-matrix inequality now supplies a genuine floor:
for H>0 and A>=0,

    tr(AH) H^(-1)>=A.

Conjugate by H^(1/2) to reduce this to
tr(H^(1/2)AH^(1/2))I>=H^(1/2)AH^(1/2).
Using (10) and F_e=m_e H_e^(-1) therefore gives

    M_e>=A_e m_e.                                       (15)

Thus this REGULARIZED canonical occupation has an actual local
kinetic diffusion floor at scale e. It is not merely a positive
matrix on a possibly disjoint carrier.

The density m_e is exactly the local canonical image of ordinary
full normal measure under grad Phi_e, Phi_e=Gamma_e^*.
The added transported quadratic ensures the ordinary smooth
change of variables. Local properness and the NMC/LPG quadratic
test give uniform local mass and total-trace bounds for m_e and
M_e on fixed compact scopes. They use the source upper bound
D Phi_e<=C, the uniform primal bounds, and all real normal margins.
No global finite-mass kinetic law is asserted from this local current.

Crucially, m_e is NOT rho_e*(MA Gamma). Determinants do not commute
with convolution. Nor is M_e the original small-mark segment flux.
The construction has changed the canonical carrier, and the next
section pays its label fidelity directly on that changed carrier.

## PMC5. Same-normal binary fidelity for the regularized canonical label

Use precisely PSG's native plateau parameter:
the original obstacle contains delta eta g_0(W), with delta>0 fixed.
On the declared full-normal and eta compacts all genuine active
contacts have g_0(W) in {0,1}. Thus at almost every normal/parameter
point the original joint convex dual satisfies

    partial_eta Phi(t,p,eta)=-delta I(t,p,eta),
    I in {0,1}.                                         (16)

The primal slope is in [0,delta] even at nongenuine center points.
Phase/eta convolution preserves that interval, so

    b_e(t,z,eta)=delta^(-1)partial_eta Gamma_e in [0,1],
    partial_eta Phi_e(t,p,eta)
                   =-delta b_e(t,grad_p Phi_e,eta).       (17)

Both Phi and Phi_e are jointly convex in (p,eta): the primal is
convex in phase and concave in eta. Uniform coercivity localizes
all relevant primal maximizers. The local estimate (5) therefore
implies

    |Phi_e-Phi|<=C e                                    (18)

on a slightly enlarged normal/eta compact, uniformly in the native
stage and physical time.

For each fixed (t,p), convexity and (16) imply that the old eta
derivative makes at most one step, from -delta to zero. If the
step is outside the chosen interval, the derivative is constant.
The new derivative stays in [-delta,0]. Hence the difference
Phi_e-Phi is nondecreasing to the old step and nonincreasing
after it. Its total variation is at most four times its sup norm.
Therefore

    integral |partial_eta Phi_e-partial_eta Phi|deta
                                                        <=C e. (19)

This is stronger here than a generic convex-gradient estimate;
it uses the exact binary endpoint slopes.

Let Z_e=grad_p Phi_e. Since u(1-u)<=|u-i| for 0<=u<=1 and
i in {0,1}, (19), integrated over bounded time/normal patches, gives

    integral b_e(t,Z_e,eta)[1-b_e(t,Z_e,eta)] dt dp deta
                                                        <=C_delta e. (20)

A physical compact has a uniformly bounded normal preimage.
The change of variables dp=m_e dz thus proves on that compact

    integral b_e(1-b_e) m_e dt dz deta<=C_delta e.         (21)

This pays intrinsic mixing of the regularized canonical label
on its OWN canonical carrier. It does not evaluate the original
W at the artificial points Z_e.

For completeness, ordinary convex-gradient stability also gives
on smaller joint normal patches

    integral |grad_(p,eta)Phi_e-grad_(p,eta)Phi|²
                                                   <=C_delta e. (22)

Integrate by parts the squared gradient of their difference
against a cutoff. The sup-norm error in (18) multiplies the
uniform local Hessian trace of the two convex potentials.
The uniform slope bounds pay the cutoff terms.
Thus the phase contact maps, as well as their label coordinates,
are close on the SAME normal prior. No physical image density
of the unregularized measure is inferred.

## PMC6. The exact label equation retains a parameter flux

The regularized label b=b_e is smooth in phase and eta after the
declared eta convolution. Suppress e and let H,F,m,R,M be (13).
Because C is independent of eta,

    Yb=delta^(-1)partial_eta R,
    partial_eta m=delta div_z(F grad_z b).                (23)

The second identity is the derivative of a determinant and Piola's
identity. Combining (14) and (23) gives the exact coloured current

    Y(bm)
       =div_z div_z(bM)-2 div_z(M grad_z b)
                           +delta^(-1)partial_eta(Rm).   (24)

Here Y applied to a density means partial_t+div_z(Bz .);
tr B=0 makes the notation consistent.

For any C² scalar entropy Fcal(b), direct product differentiation gives

    Y(Fcal(b)m)
       =divdiv(Fcal(b)M)
          -2 div(Fcal'(b)M grad b)
          +delta^(-1)partial_eta[Fcal'(b)Rm]
          +Fcal''(b) D,                                 (25)

where

    D=grad b^T M grad b-(R m/delta)partial_eta b>=0.       (26)

Indeed partial_eta b=Gamma_(eta eta)/delta<=0.
Every term in (24)--(26) is on the regularized canonical carrier
or its actual positive matrix. There is no original-jump replacement.

For the concave binary variance Fcal(b)=b(1-b), the last term is
-2D, but the parameter-divergence term remains. On an eta interval
whose lower and upper traces have labels one and zero, its
integral feeds the variance by the two positive endpoint Rm
contributions. With a compact eta cutoff the same quantity appears
through its derivative. These are exactly the label-normal faces
identified by LFB; properness in physical normals does not remove
them.

Thus the small variance (21) does not imply D is small. A real
parameter source can balance the positive kinetic diffusion.
Neither the plateau identity Yg_0(W)=0 at ORIGINAL contacts nor
its O(alpha) original jump work is an estimate for
partial_eta(Rm) in (24). Replacing one by the other would lose
the selection/face response of the convex envelope.

## PMC7. Supported advance and the remaining action

PMC provides three compatible resources:

* an original-source-derived convex kinetic inequality on ordinary
  centers, with its true structural source constant;
* a localized primal kinetic mollification whose OWN canonical
  current has the positive floor (15);
* an O(e) native binary-label variance on that SAME regularized
  canonical measure, obtained from joint convex dual stability.

This avoids identifying a cofactor matrix with a Gaussian-observed
original segment flux. It is a concrete implementation of the
local matrix mechanism on a different, explicitly constructed
carrier.

The remaining question is whether the original plateau work and
the full NLR birth/receiver reserve control the REAL feature flux
in (24)--(26), or allow a comparison in which it has a favorable
paid sign. Its generic boundary balance is not zero. A local
diffusion floor whose strength vanishes with e, together with
(21) alone, does not prove communication or a target Hölder
estimate. Those missing steps are not claimed.
