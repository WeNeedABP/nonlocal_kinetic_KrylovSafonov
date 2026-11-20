# Joint phase faces remove the kinetic transport commutator

Version JPF1, 2026-10-25. Author: `/root/signed_flux`.
**Exact local face identities and a paid collision comparison.**
The original full target is unresolved. Unlike an envelope only in
velocity, an envelope in the whole phase vector has no affine-transport
face commutator. Its source is instead interpolated across different
spatial positions. This note keeps that remaining source obligation
explicit.

## JPF1 — A transported quadratic and genuine phase contacts

Write z=(x,v) in R^(2d), b(z)=(v,0)=Bz, and T=partial_t+b dot grad_z.
Let q_t(z)=z^T Q_t z/2, where

    Q_t=M_t^(-T) Q_0 M_t^(-1),  M_t=exp((t-t0)B),

and Q_0 is positive definite. Then T q_t=0. Let Gamma(t,z) be the
convex envelope below q_t(z)-f(t,z), and put U=q_t-Gamma>=f.
This definition can be made on a fixed convex phase domain; for the
local face identity below, all contacts must lie in the original PDE
domain. No equation at an artificial boundary is inferred.

Suppose on a time interval one has a smooth full-dimensional affine
face

    Gamma(t,z)=p(t) dot z+a(t)

with smooth genuine contact vertices z_i(t), barycentric coefficients
theta_i>=0, sum theta_i=1, and z=sum theta_i z_i. At each contact,

    (q-f)(t,z_i)=p dot z_i+a,
    grad_z(q-f)(t,z_i)=p.

Differentiation in time cancels z_i'(t), giving

    partial_t(q-f)(t,z_i)=p'(t) dot z_i+a'(t).

Since b is affine, sum theta_i b(z_i)=b(z). Therefore

    T Gamma(t,z)=sum_i theta_i T(q-f)(t,z_i),
    T U(t,z)=sum_i theta_i T f(t,z_i).            (JPF1.1)

All face-vertex motions have canceled. No derivative of a variable
coefficient is used. For an equality Tf=L_Kf+h at the contacts,

    T U(t,z)=sum_i theta_i [(L_K f)(t,z_i)+h(t,z_i)].
                                                        (JPF1.2)

The same formula holds whenever a differentiable convex-envelope
representation has the displayed contact and differentiation properties;
this note does not assert a general nonsmooth face-creation theorem.

The mechanism differs from a velocity-only face: the entire phase
gradient of q-f is common at all contacts. The term b(z) dot p is
therefore exactly affine in the contact points. There is no remaining
mixed spatial-slope covariance.

## JPF2 — Exact source on the filled-in face

If the original source is projected, h(t,x,v)=g(t,x), the face source is

    g_face(t,z)=sum_i theta_i g(t,X_i),            (JPF2.1)

where X_i is the spatial component of z_i. It is not, in general,
g(t,x), with x=sum theta_i X_i. There is no generic estimate of its
integral by the original L1 norm of g.

An elementary source-only diagnostic is enough to see the issue. In
d=1 choose smooth nonnegative g_epsilon with g_epsilon(-a)=
g_epsilon(a)=1, supported in epsilon-neighborhoods of +/-a, and
||g_epsilon||_L1=O(epsilon). Any phase rectangle whose contact vertices
have spatial coordinates +/-a receives the barycentric source one
throughout its interior, independently of the rectangle's velocity
coordinate. Its interpolated source integral is of fixed positive
size although the original projected source mass tends to zero.
This is a diagnostic for the proposed source substitution, not an
actual target-solution counterexample. It does not assert that those
faces and sources can coexist with small normalized PDE data for a
fixed positive time.

## JPF3 — Contact gap and a controlled-curvature collision comparison

For this paragraph suppose f is defined and bounded by 0<=f<=M on
all phase space, q is positive definite, and Gamma is its global convex
envelope as above. Then q-M is an admissible convex minorant and
Gamma<=q-f<=q, so

    0<=U=q-Gamma<=M,      W=U-f>=0.              (JPF3.1)

At a genuine smooth contact z_i=(X_i,V_i), W(z_i)=0, and hence

    (L_K f)(z_i)=(L_K U)(z_i)-D_i,
    D_i=integral W(X_i,V_i+w) K_i(w) dw >=0.     (JPF3.2)

The full gap integral converges under the stated local smoothness:
W has a minimum zero at the contact and is O(|w|^2) locally, while
its tail is bounded. This formula uses the actual base-point kernel
K_i and no pair symmetry. The whole-phase extension in this paragraph
is additional auxiliary data; it is not assumed for target spatial
points outside B1.

Write qv(w)=w^T Q_vv w. Convexity of Gamma gives

    delta_w^2 U(z_i)<=qv(w),
    delta_w^2 Gamma(z)<=sum_i theta_i delta_w^2 Gamma(z_i),

where each increment changes velocity only, at the respective spatial
position. The second inequality follows by applying convexity to the
translated contact vertices and using equality on the original face.

Let L_lambda be the constant baseline operator with kernel
lambda |w|^(-d-sigma). For every rho>0, ellipticity and the nonnegative
second differences of Gamma imply

    sum_i theta_i (L_K U)(z_i)
      <= L_lambda U(z)
         +C_(d,sigma)(Lambda-lambda)||Q_vv|| rho^(2-sigma)
         +C_(d,sigma)Lambda M rho^(-sigma).       (JPF3.3)

To verify the first term, on |w|<=rho write
 delta_w^2 U=qv-delta_w^2 Gamma.
The positive quadratic term costs at most Lambda qv, while the
negative convex term costs at least lambda delta_w^2 Gamma. The
barycentric convexity inequality then yields the baseline second
difference at z plus (Lambda-lambda)qv. On |w|>rho, use boundedness
of U to bound the difference of the two tail expressions by
C Lambda M rho^(-sigma). All tail terms are retained.

For ||Q_vv||>0, choosing rho=(M/||Q_vv||)^(1/2) gives the paid bound

    sum_i theta_i (L_K U)(z_i)
      <=L_lambda U(z)
           +C_(d,sigma)Lambda M^(1-sigma/2)
                                      ||Q_vv||^(sigma/2). (JPF3.4)

Combining JPF1–3 gives the exact full gap deduction

    T U <= L_lambda U
         +C Lambda M^(1-sigma/2)||Q_vv||^(sigma/2)
         +g_face -sum_i theta_i D_i.             (JPF3.5)

If all contact kernels are the same constant baseline kernel, the
convexity comparison works on every increment directly and the error
is zero: L_lambda U(z)>=sum_i theta_i L_lambda U(z_i).
For the full measurable class the displayed error is paid, not omitted.

## JPF4 — Scope of the possible bridge

Joint convexification removes the earlier kinetic face commutator and
retains a positive full contact-gap term. Its curvature price is
explicit, and it is compatible with the transported quadratic used
in the contact-map energy. These are concrete favorable facts.

A projected-source maximum estimate still requires controlling the
barycentric source JPF2, proving the relevant boundary and nonsmooth
face interface, and returning any whole-phase extension to the actual
spatial domain. The source-only diagnostic shows why assigning
original g to the filled-in normal cone would be invalid. Neither a
target counterexample nor a Holder proof is claimed.
