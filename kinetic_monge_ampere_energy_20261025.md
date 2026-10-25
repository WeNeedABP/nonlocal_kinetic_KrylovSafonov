# A bounded real Monge–Ampere energy for the sheared contact map

Version KME1, 2026-10-25. Author: `/root/signed_flux`.
The energy direction was proposed by `/root`; the derivation below is an
independent calculation from the contact-map identities in
`kinetic_joint_supconvolution_20261025.md` (frozen
c138d366c25797fb5c68015a3078ba1e7ede0c2b).
**Exact smooth auxiliary identities and bounds; no maximum estimate.**
In particular, the collision term below has no asserted favorable sign.

## KME1 — Definitions and fixed-parameter first variation

Let n=2d, z=(x,v), and let A be a positive definite symmetric n by n
matrix, constant in z. Initially take F smooth with compact support in
R^n. Put, for 0<=theta<=1,

    H=D_z^2 F,
    J_theta=det(I+theta A H),
    C_theta=det(A) cof(A^(-1)+theta H),
    e_A(F)=F integral_0^1 J_theta dtheta,
    E_A(F)=integral_R^n e_A(F) dz.                (KME1.1)

The cofactor is the symmetric cofactor matrix of its symmetric input.
The matrices C_theta are divergence free in each column, because
A^(-1)+theta H is a Hessian. This is also verified directly by
expanding its minors and cancelling the paired third derivatives.
Moreover

    partial_theta J_theta=C_theta:H,
    delta J_theta=theta C_theta:D^2(delta F).     (KME1.2)

Here ':' denotes full matrix contraction. Twice integrating by parts
and using the divergence-free property gives

    delta E_A(F)[phi]
      = integral phi integral_0^1
                [J_theta+theta partial_theta J_theta]dtheta dz
      = integral phi J_1 dz.                    (KME1.3)

Thus the full contact-map Jacobian is exactly the first variation of
this energy. No inverse matrix is required; the formula is polynomial
and remains algebraically valid when J_1 vanishes.

On a fixed bounded smooth domain Omega, the full first-variation
formula has the additional boundary term

    integral_0^1 theta integral_(partial Omega)
        [F C_theta grad phi-phi C_theta grad F] dot n
                                                dS dtheta. (KME1.4)

It vanishes when both F and phi vanish on the boundary, or under
compact support. It does not vanish for an arbitrary boundary value.

## KME2 — Concavity and a positive bounded energy

Assume joint semiconvexity

    A^(-1)+D^2 F >=0.                             (KME2.1)

The admissible set is convex. For a compactly supported variation phi,
(or a variation vanishing at a fixed zero Dirichlet boundary),

    delta^2 E_A(F)[phi,phi]
      = - integral grad phi dot C_1 grad phi dz <=0.
                                                        (KME2.2)

Indeed differentiating KME1.3 yields C_1:D^2 phi, and one integration
by parts gives the display. C_1 is nonnegative because it is the
cofactor of a nonnegative symmetric matrix, multiplied by det(A)>0.
Hence E_A is concave on this admissible set.

If in addition F>=0, then

    (1/(n+1)) integral F dz <= E_A(F) <= integral F dz.
                                                        (KME2.3)

For the lower bound, I+theta A^(1/2) H A^(1/2) is
(1-theta)I plus theta times a nonnegative matrix. Its determinant is
at least (1-theta)^n. Multiply by F and integrate in theta and z.
For the upper bound, use concavity along rF, 0<=r<=1, and
E_A(0)=0, delta E_A(0)[F]=integral F. This upper bound is an integrated
statement; J_theta need not be bounded pointwise.

Thus the energy is bounded and controls the ordinary mass of a
nonnegative regularized function, despite arbitrarily large Hessians.
This is more useful than an unweighted fan-entropy assertion, but it
does not supply a collision sign.

## KME3 — The kinetic shear and exact local flux

Let

    B=[[0,I_d],[0,0]],        b(z)=Bz=(v,0),
    T=partial_t+b dot grad_z,
    A_t=M_t A_0 M_t^T,       M_t=exp((t-t0)B).

Then det M_t=1 and A_t'=B A_t+A_t B^T. This is exactly the matrix
A_t from KJS when A_0 is diagonal with entries epsilon_x,epsilon_v.
For a smooth time-dependent F put S=T F and use A=A_t in KME1.
Commuting derivatives with T yields

    T H=D^2 S-B^T H-HB,
    T(I+theta A H)
       =B(I+theta AH)-(I+theta AH)B+theta A D^2 S.

Taking the determinant derivative cancels the commutator, so

    T J_theta=theta C_theta:D^2 S.               (KME3.1)

In particular, for J=J_1 and C=C_1,

    T J=div_z(C grad_z S).                       (KME3.2)

The Piola cancellation removes derivatives of C. Define

    Fflux=int_0^1 theta
          [F C_theta grad S-S C_theta grad F]dtheta.

A product rule and KME1.2 now give the exact local balance

    T e_(A_t)(F)=S J+div_z Fflux,                (KME3.3)

or equivalently

    partial_t e+div_z(b e-Fflux)=S J.            (KME3.4)

Consequently, on a FIXED bounded phase domain Omega,

    d/dt E_(A_t),Omega(F)
      = integral_Omega S J dz
         + integral_(partial Omega)(Fflux-b e) dot n dS.
                                                        (KME3.5)

Both the cofactor flux and the ordinary kinetic boundary flux are
retained. Zero values of F at a fixed boundary alone do not generally
remove them, because S=T F need not vanish there. If the phase domain
moves with the free kinetic flow and F is zero on that moving boundary,
then S is zero there and Reynolds' moving-boundary term cancels b e;
under those additional conditions both remaining boundary terms vanish.

For compactly supported F on the whole phase space, all boundary terms
vanish and one obtains the requested identity

    d/dt E_(A_t)(F)=integral_R^(2d) (T F) J dz.    (KME3.6)

It also follows directly by the change z=M_t zeta: the shear has
unit determinant, the transformed matrix is A_0, and the transformed
time derivative of F is T F. Formula KME3.5 is the precise version
needed when such a full-space reduction is not justified.

## KME4 — Constant baseline subtraction

If F=c+U for a fixed constant c and a compactly supported U, define

    E_A(F|c)=integral_0^1 integral U
                    det(I+theta A D^2 U) dz dtheta.       (KME4.1)

This is finite and is just E_A(U). All preceding identities apply to U,
with S=T U=T F, and the semiconvexity condition is unchanged. If U>=0,
KME2.3 controls its mass. The baseline is fixed, not an unrecorded
time-dependent constant.

Equivalently one may subtract the constant integrand from the formal
energy of c+U, because

    integral [det(I+theta A D^2 U)-1] dz=0

for compactly supported smooth U. The equality follows by expanding
the determinant into Hessian minors, each nonconstant minor being a
compactly supported divergence. On a finite domain there is a boundary
flux for this identity; it cannot be silently discarded. Using the
explicit relative definition KME4.1 avoids any infinite-volume
subtraction ambiguity.

## KME5 — The exact projected-source interface

Suppose F is the KJS joint sup-convolution on a smooth contact region,
with actual contact map Phi_t(z)=(Y_t(z),W_t(z)), and all contacts lie
in the original PDE domain. At those points KJS gives the equality

    S(t,z)=(L_K f)(t,Phi_t(z))+h(t,Phi_t(z)).      (KME5.1)

For projected h(t,y,w)=g(t,y), injectivity of the actual contact map
and its Jacobian J give, on a smooth region E whose contact velocities
lie in B_R,

    integral_E g(t,Y_t(z)) J_t(z) dz
       <= |B_R| integral |g(t,y)|dy               (KME5.2)

for nonnegative g (and the analogous absolute-value estimate).
Substituting in KME3.5 or KME3.6 retains the collision contribution

    integral (L_K f)(t,Phi_t(z)) J_t(z) dz.       (KME5.3)

When the change of variables is justified, this is the original
nondivergence collision integral over the contact image. There is no
automatic sign for it. Replacing it by integral L_Ktilde F times J is
only a one-sided comparison and also leaves a collision term without
a favorable sign. Increment-evenness is not pair symmetry.

Thus a projected-source term is concretely controlled by its original
L1 norm in this weighted energy identity. The quantitative conclusion
still needs an argument for the collision contribution, all true
boundary terms, and the nonsmooth contact part described next.

## KME6 — The normal-cone interface cannot be skipped

Even for a smooth input f, a supremum over phase points can have
positive-gradient shocks where two maximizers compete. The smooth
Jacobian density then misses a singular part of its convex-gradient
contact map. The image of that singular normal cone consists generally
of phase points which are NOT genuine maximizing contacts of f.
Neither the original PDE nor g(t,Y) can automatically be assigned to
those filled-in phase points.

A simple diagnostic is a narrow positive input bump and its quadratic
sup-envelope: the envelope can have a wide parabolic region and a
positive-gradient corner where that region meets the zero branch.
Its bounded positive energy sees this geometry, although the smooth
contact-map Jacobian in the nearly parabolic region can be tiny.
Dropping the singular part would therefore lose exactly the term
needed in the energy variation. This is not a target counterexample;
it identifies an invalid smooth-to-nonsmooth passage.

A causal obstacle with a proved contact-only transport source, or an
explicit face/normal-cone balance with the correct sign and source
control, could address this interface. No such extension is asserted
here. The identities establish a bounded candidate energy and its exact
source weight; they do not establish an ABP estimate or the target
Holder estimate.
