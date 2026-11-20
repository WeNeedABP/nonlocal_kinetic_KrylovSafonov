# LPG35 — Proper dual gradients remove the physical normal-cutoff drift

20 November 2026. Author: `/root/original_law`, using the properness argument
proposed by `/root/envelope`.
**Written auxiliary theorem; independent review requested.**
The exact unrestricted target remains open.

This strengthens NMC35 locally when the primal convex potential is finite
and locally uniformly bounded. A physical test compact has a bounded full
normal preimage, uniformly through the transported regularization. A normal
cutoff can therefore be constant on that entire preimage, and its vector
current is invisible to the physical test. The resulting occupation is the
local unweighted normal image, equivalently the convex Monge--Ampere measure.
The positive matrix still need not be an original kinetic diffusion.

Inputs read: NMC35 `a184897d6fc9dd7f61f0823978ad869e63374a71`; PND35
`envelope_physical_normal_carrier_and_saddle_regularization.md`, especially
its local raw-envelope bound P3; DKN35; and SRD35. All source-domain and
full original receiver qualifications of those notes remain in force.

## 1. Hypotheses and the unweighted canonical normal image

Let Gamma(t,z) be finite and convex on the whole physical phase, with a
superlinear coercive lower bound, uniformly on the compact time interval
being considered. Let Phi=Gamma^* be its full Legendre dual. Assume the
local bounds and one-sided dual-source conditions in NMC35 on every normal
compact needed below. Suppose additionally that for every fixed physical
ball the primal has a uniform local upper bound on a slightly larger time
interval:

    sup_(t,z in I_1 times B_L) Gamma(t,z)<=C_L.             (G1)

The dual is finite everywhere by coercivity. At Lebesgue almost every
normal p, its gradient Z=grad_p Phi is unique. Define the locally finite
unweighted normal image by

    mu(dt,dz)=dt (grad_p Phi(t,.))_# dp.                   (G2)

Its local finiteness will follow from the properness bound below. No
normal probability normalization is inserted in G2.

## 2. A direct quantitative properness bound

Fix a physical test ball B_R and a positive margin a. By testing the
Legendre supremum at z=(R+2a)p/|p|, G1 gives for every p

    Phi(t,p)>=(R+2a)|p|-C_(R+2a).                         (G3)

At p=0 the same lower bound is trivial. Phi is also locally bounded above
near normal zero, by the coercive primal lower bound.

Use exactly NMC's transported mollification:

    Phi_tilde(t,pi)=Phi(t,exp(-tB^T)pi),
    Phi_delta(t,p)=Phi_tilde_delta(t,exp(tB^T)p).

In the original p variables its convolution samples Phi at

    (t-s, exp(sB^T)p-exp(-(t-s)B^T)xi),

where |s|+|xi|<=C delta. On a fixed time interval the smallest singular
value of exp(sB^T) is at least 1-C_B delta. Consequently, for delta small
depending on R,a and the fixed geometry, G3 gives

    Phi_delta(t,p)>=(R+a)|p|-C_R,a,
    |Phi_delta(t,0)|<=C_R,a.                             (G4)

The constants are uniform in the native stage whenever the corresponding
G1 and dual-zero bounds are uniform. Convexity at p gives

    p dot grad_p Phi_delta(t,p)
                         >=Phi_delta(t,p)-Phi_delta(t,0).

Therefore

    |grad_p Phi_delta(t,p)|<=R
                       implies |p|<=P_R:=C_R,a/a.         (G5)

The same implication holds for every subgradient of Phi in the unsmoothed
case, with a change of constant. This is properness of the inverse-gradient
relation on a fixed physical compact; it is not a Jacobian or density bound.

## 3. Choose a transported plateau on the entire preimage

Choose a smooth nonnegative rho_0 that equals one on a neighborhood of

    union_(t in I_1) exp(tB^T) B_(P_R),

and is supported in a slightly larger fixed normal compact. Set
rho(t,p)=rho_0(exp(tB^T)p), so D rho=0. Its plateau contains every
normal preimage in G5 at every relevant time. Hence, whenever a smooth
physical test varphi is supported in B_R,

    grad_p rho dot grad_z varphi(t,Z_delta)=0             (G6)

identically for all sufficiently small delta. At a point where the physical
gradient is nonzero, Z_delta lies in B_R, forcing p into the plateau.
Where p is outside the plateau, every physical derivative of the compact
test vanishes. Also rho=1 wherever its value or Hessian test is nonzero.

Apply NMC on the complete normal support of rho, after ensuring all its
actual original contacts are legal. The bound C in R_delta=C-D Phi_delta
is the REAL bound on this enlarged normal patch. Its value can depend on
R and the declared curvature parameter. The quadratic test from NMC gives
a uniform local trace bound for its positive matrix current, including the
normal annulus outside the plateau. That annulus is used to obtain a
finite bound; its vector term is then absent from the particular physical
tests by G6.

## 4. Local current with no normal-boundary vector term

Let delta tend to zero at the fixed classical native stage, exactly as in
NMC. G5 and gradient convergence identify the limiting occupation on B_R
with G2. Extract the positive matrix current on that physical ball. For
every smooth compact test in interior time and B_R,

    integral (partial_t varphi+Bz dot grad_z varphi)dmu
                  +integral D_z^2 varphi : dM_R=0,
    M_R>=0.                                               (G7)

It has the explicit finite local trace bound supplied by NMC's quadratic
test. Thus, on this physical region,

    partial_t mu+div_z(Bz mu)=div_z div_z M_R.             (G8)

Different physical compacts may require different upper source constants
C and corresponding matrix currents. The statement is local; it does not
assert a globally compatible single positive M without a common global
source bound or a separately justified patching construction.

If the native stages vary, first take delta to zero at each stage. Then
use the uniform G1, properness and NMC variation bounds for the native
limit. No original field is evaluated at a temporary averaged-gradient
point, and no original height bound is reassigned to M_R.

## 5. Why this is the Monge--Ampere occupation

For a convex finite Gamma, the local Monge--Ampere measure of a Borel set
E is the Lebesgue measure of its subgradient image partial Gamma(E).
Legendre reciprocity says

    p in partial Gamma(z) if and only if z in partial Phi(p).

Outside the Lebesgue-null set where Phi is not differentiable, the latter
set is the singleton grad Phi(p). Thus the two sets of normals defining
the subgradient image and the pushforward G2 agree up to that null set.
This proves the claimed identification, including the possible singular
part of the physical occupation. The local properness estimate ensures
finite normal measure on compact E.

This interpretation does not make the physical occupation absolutely
continuous. Convex Monge--Ampere measures can have singular components;
G7 is a current identity for exactly that measure.

## 6. The constant source reserve is a cofactor background

There is an important limitation even in the smooth strictly convex case.
Write A=D_z^2 Gamma and assume its gradient is a local diffeomorphism.
Then ordinary change of variables gives

    mu=det(A) dz dt,
    (grad Phi)_#[D_p^2 Phi dp]=cof(A) dz.                 (G9)

The Hessian cofactor has divergence-free rows. This can be verified by
differentiating its determinant-minor formula: every derivative of one
second derivative cancels the corresponding term with the two mixed
third derivatives exchanged. Consequently

    div_z div_z[cof(D_z^2 Gamma)]=0.                     (G10)

Adding a constant to the reserve C in R=C-D Phi therefore adds a positive
cofactor background to M_R but does not change G7. The same zero-test
identity survives through the convex regularization: it is simply
integral div_p[grad_z varphi(grad Phi_delta)]dp=0, with compact normal
support supplied by G5.

This shows why positivity by itself cannot be read as new physical
ellipticity. A part of the positive matrix can be a stationary null-
divergence background. In the singular case it may also charge physical
sets differently from the canonical occupation.

## 7. The extra label normal is outside this properness theorem

For an augmented binary label normal eta, the primal label coordinate is
confined to [0,1]. The primal is not finite on a ball extending past both
label endpoints. G3 with a margin beyond the physical label range is then
unavailable. For the basic dual Phi=phi(p)+eta_+, arbitrarily large positive
eta still maps to the bounded label value one, and arbitrarily negative
eta maps to zero. This is an explicit failure of the required properness.

Thus G6 cannot erase the eta-boundary term in LFB35. Its exact label-face
and boundary balance remains compatible with the present physical-normal
improvement.

## 8. Remaining mathematical obligation

G7 removes the ordinary physical normal-cutoff drift from NMC on a fixed
physical compact. The original dual source and true original receiver
budgets can now be compared with a local unweighted canonical current.

The next needed input is a structural relation between that positive
matrix/current and the actual nonlocal velocity receiver work. Neither
M_R being positive nor the Monge--Ampere identification supplies an
ordinary kinetic diffusion law, a suitable matrix floor relative to mu,
or same-time overlap of the native colours. Those claims require their
own argument with the current's singular physical carrier retained.
