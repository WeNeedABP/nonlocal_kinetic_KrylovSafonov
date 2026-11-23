# DKN35 — A canonical normal carrier, exact dual transport, and original receivers

20 November 2026. Author: `/root/envelope`. **Written auxiliary theorem;
independent review requested.** The unrestricted target remains open.

Inputs: ECR35 v2 `932eab201fe6a245074b3dbfcb6f5496917ce173`; RCH35
`95081ce2870df75dfa007ca4adc87be926b4dd1c`; NIC35
`f319504f4284835c39aec2e03eff58e77d2e327a`. The normalized source, global
nonnegative height, true original receiving values, and legal contact-domain
order from those notes are retained. The normal carrier constructed here is
NEW. Its source and receiver resources are proved on that carrier directly;
RCH's reference occupation is not reassigned to it.

## 1. Normalized original field and convex envelope

Work in the forward time convention used in ECR35. Put

    Y=partial_t+Bz dot grad_z,       Bz=(v,0),
    f_alpha=exp(−alpha F_alpha/2),
    psi_alpha=(1−f_alpha)/alpha=J_alpha(F_alpha)≥0,
    qbar(t,z)=z^T Qbar(t)z/2,
    Qbar'+B^TQbar+Qbar B=0.

The exact original exponential equation supplies

    Y psi_alpha−L_k psi_alpha ≥ −A0+B_alpha/alpha,
    B_alpha≥0.                                               (K1)

For the reversed original height equation this is ACH's convex exponential
remainder, with A0 retaining the full structural normalized source. Dropping
B_alpha is allowed only as an enlargement of a nonnegative budget.

Let psihat_alpha=(1−fhat_alpha)/alpha, where the continuous majorant fhat is
ECR's legal construction. Then 0≤psihat≤psi and equality holds near every
declared original contact. Define

    ghat_alpha=c qbar+psihat_alpha,
    phi_alpha=conv(ghat_alpha)=(Gamma_alpha+1)/alpha,
    K_alpha=phi_alpha−c qbar=H_alpha/alpha≥0.                 (K2)

Thus globally phi_alpha≥c qbar and phi_alpha≤ghat_alpha. RCH gives structural
local bounds for phi_alpha on fixed positive-age phase compacts. The true
original receiver gap is

    W_alpha=psi_alpha−K_alpha=(U_alpha−f_alpha)/alpha≥0.      (K3)

Its nonnegativity is global, even where the auxiliary obstacle differs from
the original field. The original PDE is always K1 for psi_alpha, not an
equation for psihat_alpha.

## 2. The full Legendre dual selects original contacts almost everywhere

Define the Legendre dual in ALL phase coordinates,

    Phi_alpha(t,p)=phi_alpha(t,·)^*(p)
                 =sup_z [p dot z−ghat_alpha(t,z)],
    p=(p_x,p_v).                                            (K4)

The second equality follows directly because replacing a function by its
greatest convex minorant does not change its affine supports/conjugate.
Equivalently, both sides are the smallest intercept of an affine majorant
of p dot z−ghat, or one may use the finite contact representation of ECR.

On any fixed normal compact |p|≤P and positive-age band, every maximizer is
in a structural phase compact. Indeed Phi_alpha≥−phi_alpha(t,0)≥−C and
ghat_alpha≥(c q_*/2)|z|², so a maximizing z satisfies

    (c q_*/2)|z|²−P|z|≤C.                                  (K5)

Quadratic coercivity and continuity give attainment. Enlarge the initially
legal source region to contain this fixed compact before invoking K1.
In the native expanding-stage order this is a finite requirement. At such
maximizers psihat=psi; no artificial exterior contact is used.

Phi_alpha is convex and locally Lipschitz in p, with structural Lipschitz
constant from K5. It is also locally Lipschitz in time at every fixed
classical stage, by the compact-maximizer comparison used in ECR. That time
constant is not yet asserted to be structural.

At every p-differentiability point, the maximizer z is UNIQUE and equals

    z_alpha(t,p)=grad_p Phi_alpha(t,p).                      (K6)

Indeed each maximizer is a subgradient of the convex function Phi; a unique
gradient permits only one. The maximizer is a genuine original contact:
phi≤ghat and equality of the conjugate values force phi(z)=ghat(z), and
legality gives ghat(z)=c qbar(z)+psi(z). Alternatively, a nontrivial active
face would supply several maximizers, contradicting differentiability.

Consequently, Lebesgue almost every normal p selects ONE genuine original
contact, without choosing barycentric weights on flat faces. This canonical
selection differs from the arbitrary active kernels in CST35. It remains a
possibly discontinuous gradient map; no C1 dual regularity is asserted.

## 3. Exact dual kinetic identity

At points where Phi is differentiable in time and p, the compact maximizer
version of Danskin's argument gives

    partial_t Phi_alpha(t,p)=−partial_t ghat_alpha(t,z_alpha),
    grad_p Phi_alpha=z_alpha,
    grad_z ghat_alpha(t,z_alpha)=p.                          (K7)

The last equality is the first-order condition at the smooth legal source
contact. No derivative of z_alpha(t,p) is taken. Since Y(c qbar)=0, K7 gives
the exact dual drift

    Ydual := partial_t−(B^T p) dot grad_p
           =partial_t−p_x dot grad_(p_v),

    Ydual Phi_alpha(t,p)=−Y psi_alpha(t,z_alpha(t,p))          a.e. (K8)

The transpose and minus sign are essential. Under the opposite original
kinetic drift B→−B both signs change accordingly. The dual drift is divergence
free because trace B=0.

This formula applies original source values at actual individual contacts,
not at an arbitrary barycentric average and not at a smooth reference point.
The a.e. normal formulation is legitimate because Phi is locally Lipschitz
and the normal carrier below has Lebesgue density.

## 4. Full curvature and original receiver gap on the normal carrier

At a unique original contact z=z_alpha(t,p), the affine support to phi gives
for every velocity mark w

    delta_w^2 K_alpha(z) ≥ −c w^T Qbar_vv(t)w.

Since K_alpha≥0 globally and K_alpha(z)=psi_alpha(z) is structural by NIC (or
directly by K5 and p dot z−Phi), one also has

    delta_w^2 K_alpha(z) ≥ −2K_alpha(z).

Hence the actual-row negative part is uniformly bounded:

    N_K(t,p):=(1/2)integral (delta_w^2 K_alpha(z))_- k(z,w)nu(dw)
      ≤ C_(d,sigma) Lambda [c||Qbar_vv||]^a K_alpha(z)^(1−a)
      ≤ C_N,       a=sigma/2.                               (K9)

This is a FULL-tail estimate. It uses positivity of the normalized height,
not a tail truncation or receiver symmetry. Define

    P_K(t,p)=(1/2)integral (delta_w^2 K_alpha(z))_+ k(z,w)nu(dw),
    R_W(t,p)=integral W_alpha(t,x,v+w) k(z,w)nu(dw)≥0.        (K10)

At the genuine contact W_alpha(z)=0. Its full integral is finite at the fixed
classical stage by the same support/contact expansion as ECR. The exact
receiving identity is

    L_k psi_alpha(z)=L_k K_alpha(z)+R_W=P_K−N_K+R_W.         (K11)

Substitute K11 and K8 in the ORIGINAL source inequality K1:

    Ydual Phi_alpha+P_K+R_W+B_alpha(z)/alpha
                    ≤ A0+N_K≤C_0.                         (K12)

This is the promised normal-source budget. Every positive term is evaluated
on the same canonical normal contact z_alpha(t,p). In particular R_W is the
ORIGINAL full receiver gap divided by alpha, not the gap to the majorant.

Let eta≥0 be a C1 compactly supported test in an interior normal/time patch.
The local structural bound on Phi and integration by parts in the divergence-
free drift Ydual give

    integral eta [P_K+R_W+B_alpha/alpha] dt dp
      ≤ C_0 integral eta + integral Phi_alpha Ydual eta
      ≤ C_eta.                                              (K13)

This is an actual finite bound on a positive normal carrier. No regularity
or Lq estimate for the original rough adjoint is used.

The positive curvature of the original psi is bounded by the SAME resources:

    P_psi:=(1/2)integral (delta_w^2 psi_alpha(z))_+ k(z,w)nu(dw)
          ≤P_K+R_W.                                         (K14)

Indeed delta²psi=delta²K+W(v+w)+W(v−w) at the contact, and W≥0. The negative
part of psi is bounded exactly as K in K9, since the same affine support
lies below c qbar+psi globally. Thus K13 also bounds the full original
absolute paired curvature on this normal carrier.

## 5. A full velocity-receiver height budget, proved on this carrier

Fix a receiving velocity ball B_R. The contact phases in K5 lie in a fixed
compact, so choose r>R+sup|v_alpha|. At a contact, positivity of psi and
the actual kernel lower bound give

    P_psi≥(lambda/2) r^(−d−sigma)
                          integral_(|w|≤r) (delta_w^2 psi)_+ dw
      ≥lambda r^(−d−sigma)
           [integral_(B_R) psi_alpha(t,x_alpha,v')dv'
                                  −|B_r| psi_alpha(t,z_alpha)].

The second line uses the ordinary Lebesgue paired-increment identity on the
symmetric ball; it does not replace a signed stable integrand by a lower
kernel bound. Rearranging and using the structural contact height gives

    integral_(B_R) psi_alpha(t,x_alpha,v')dv'≤C_R(P_psi+1).   (K15)

If the literal native field has a uniform positive exponential floor on this
FIXED receiving compact, as in RCH R7, then F_alpha≤C psi_alpha there.
Consequently K13–K15 prove

    integral eta(t,p) integral_(B_R)
                 F_alpha(t,x_alpha(t,p),v')dv' dt dp≤C_eta,R. (K16)

The measure here is explicitly the pushforward of eta(t,p)dt dp by the
canonical normal contact, followed by Lebesgue velocity receivers at the
SAME spatial position and time. It is a newly proved source/receiver budget
for this carrier. It is not RCH's reference coupling and not an original
kinetic-prefix law.

## 6. Structural temporal variation and compactness of the canonical map

Dropping the positive terms in K12 gives Ydual Phi_alpha≤C_0. On a fixed
normal compact, K5–K6 bound the dual drift term, so

    partial_t Phi_alpha≤C_t                                 a.e. (K17)

with C_t structural on that patch. Phi itself is structurally bounded above
by (c qbar)^* and below by −phi_alpha(t,0). At each finite stage it is time
Lipschitz. Fubini and K17 therefore show that, for almost every fixed p,
Phi_alpha(t,p)−C_t t is nonincreasing. Its total variation on a compact time
interval is bounded by the endpoint range plus C_t times the interval length.
After integration in p,

    ||partial_t Phi_alpha||_(finite measures on compact normal/time patches)
                  ≤C.                                     (K18)

Together with the uniform phase Lipschitz bound, K18 gives strong local L1
compactness of Phi_alpha. A direct translation proof is enough: normal
translations cost C|h|, while time translations cost C|tau| in L1. Approximate
by averages on a fixed finite spacetime grid, then refine the grid.

The canonical gradients z_alpha=grad_p Phi_alpha are also strongly locally
compact in every finite Lq. To see this, choose a subsequence for which the
potentials converge in L1 on normal slices for almost every time. Uniform
local Lipschitz bounds upgrade slice L1 convergence to uniform convergence
on smaller compacts. At a differentiability point of the limiting convex
potential, directional difference quotients bracket each gradient component;
first pass to the sequence limit, then let the quotient step decrease to zero.
The gradients converge a.e. and their structural bound supplies dominated
convergence. A diagonal extraction handles all interior patches.

This is compactness of a PARTICULAR canonical normal contact map. It does
not contradict CST's arbitrary-selection time-variation example. It also
does not give a prescribed kinetic continuity equation for the pushed-forward
spatial contact law: differentiating z_alpha would introduce derivatives of
the source in K12. Those derivatives are not controlled here.

## 7. Remaining dual-gradient obligation

For two native complementary heights, K16 can be used with the SAME normal
test eta for both canonical maps, and their literal same-velocity pair barrier
can be applied after retaining a common moderate-height normal subset. This
forces separation of the spatial components

    grad_(p_x) Phi_0(t,p),       grad_(p_x) Phi_1(t,p)

on that subset. The dual potentials need not be C1: a.e. uniqueness permits
jumps of their gradients on normal hypersurfaces. Therefore neither a
stationary point of Phi_0−Phi_1 nor equality of convex hulls automatically
gives a common original contact. A hypoelliptic dual-gradient regularization,
a controlled singular normal-image term, or a direct original off-contact
comparison is still needed. No target Hölder exponent follows from K13–K18
alone.
