# Whole audit of the moving velocity-face identities

Date: 2026-10-25. Reviewer: `/root/phase_capture_audit`.

CANDIDATE_VERSION: `moving_face_budget_20261025.md`, frozen blob
`f53c5b4529ba08edbf929197199c7d53a012223f`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate spawned reviewer continuing
in the auxiliary-review context. I read the complete MFB source, checked
its hash, and reconstructed all endpoint, storage, entropy, local-model and
fan calculations. The procedure and exact target were read completely earlier
in this session after summary-first retrieval. Related KABP/CFM/CPO sources
had also been read, but the identities below were derived directly rather
than accepted from their prior reviews. No MFB verdict was supplied. This
is written LLM scrutiny, not formal verification or expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: Complete MFB1--MFB6 in one spatial and velocity
dimension, on one persistent smooth face with the stated equality PDE and
projected source. The entropy identities require their displayed integrability;
the smooth fan calculation additionally requires the indicated mixed derivatives
and a common initial point. The local diffusion example is a diagnostic
outside the bounded nonlocal target class. No face-creation/deletion rule,
rough-envelope extension, positive entropy estimate, uniform fan Jacobian
bound or Holder theorem is established.

VERDICT: **NO_GAP_FOUND in the stated scoped identities and diagnostics.**

ISSUES: No material issue found. J_fan(0)=0 in MFB5 uses the common-origin
fan convention X(0,c)=x_* independent of c. For arbitrary initial center
positions the same differential identity holds, but its initial datum must
instead be -X_c(0,c). The sign interpretation is a sign in that identity,
not a uniform comparison between different functions whose w_c also changes.
The candidate's endpoint-motion caveat is necessary and correct.

## Endpoint differentiation and transport on the face

Differentiate u(t,x,a)=p a+q in t. The two chain-rule terms involving a_t
cancel because u_v(a)=p, yielding u_t(a)=a p_t+q_t. The same argument
in x gives u_x(a)=a p_x+q_x, and both formulas hold at b as well.
This uses a,b,p,q of class C1 and the specified classical derivatives;
it does not set endpoint derivatives to zero or assume fixed endpoints.

The two endpoint PDEs are therefore

    i p_t+q_t+i^2 p_x+i q_x=L_Ku(i)+g,  i=a,b.

Subtracting and dividing by ell gives MFB2.1. Multiplying the a equation
by b and the b equation by a, then subtracting, gives

    ell(q_t-ab p_x)=bL_Ku(a)-aL_Ku(b)+ell g,

which verifies MFB2.2 and its minus sign. Projectedness of g is precisely
what cancels it in the slope equation; no v-dependent source is covered
by that cancellation.

At a velocity v between the endpoints,

    theta_a a+theta_b b=v,
    theta_a a^2+theta_b b^2=v^2+(v-a)(b-v).

The barycentric endpoint equation differs from T Gamma by exactly
p_x V(v). Subtract the original PDE at v; both projected sources cancel.
The result is

    T W=theta_a L_Ku(a)+theta_b L_Ku(b)-L_Ku(v)-p_x V(v),

which is MFB2.3. No spatial or velocity derivative of the kernel enters,
and no symmetry between its base and receiving velocities is used.
An inequality PDE would not give this identity, as the source explicitly
states.

## Moving-endpoint storage and arbitrary scalar entropies

Leibniz's rule gives

    A_t=integral_a^b W_t dv+W(b)b_t-W(a)a_t,
    B_x=integral_a^b vW_x dv+bW(b)b_x-aW(a)a_x.

Both boundary contributions vanish because W(a)=W(b)=0. Thus
A_t+B_x is the integral of T W. Also

    integral_a^b V(v)dv=ell^3/6,
    integral_a^b theta_a dv=integral_a^b theta_b dv=ell/2.

These identities prove MFB3.1 with its full bulk collision term. Solving
it for -ell^3 p_x/6 gives exactly

    -ell^3 p_x/6=A_t+B_x-integral_a^b J(v)dv.

The collision remainder has not acquired a sign through this rewriting.
In particular the term integral L_Ku cannot be integrated by parts as if
the original nondivergence kernel had pair symmetry.

For Phi of class C1 with Phi(0)=0, its boundary values at both contacts
also vanish. Apply the same moving-endpoint differentiation and the chain
rule T Phi(W)=Phi'(W)T W. This proves MFB3.3, including the sign of
p_x integral V Phi'(W). Convexity or positivity of Phi is not used and
is not enough by itself to sign the right side. Integrability is required
as explicitly stated. Bounding the storage A controls a signed increment
only, while any integrated spatial flux still requires a boundary or
weighted-test estimate.

## Exact local-diffusion diagnostic

For U=-(v^2-1)^2,

    U'=4v-4v^3,   U''=4-12v^2.

The proposed u has u_t=4a_0 and u_x=-12a_0v, so
Tu=4a_0-12a_0v^2=a_0u_vv and the source is zero. The concave majorant
of U is zero on [-1,1] and U outside that face, since U''<0 for
|v|>=1 and U' matches zero at both contacts. Adding the affine velocity
and constant terms preserves the face. Thus a=-1, b=1,
p_x=-12a_0, W=(1-v^2)^2 and V=1-v^2.

At both endpoints L u=-8a_0, so

    J(v)=-8a_0-(4a_0-12a_0v^2)
         =-12a_0(1-v^2)=p_x V(v).

Direct integration gives A=16/15 and B=0. The left side of MFB3.1 is
(8/6)(-12a_0)=-16a_0. On the right, the endpoint term is -16a_0,
and the bulk integral is a_0[U'(1)-U'(-1)]=0. Both sides therefore
agree exactly. The positive harmful defect -ell^3 p_x/6=16a_0 is
canceled by the negative integral of J even while the storage is constant.
This proves the stated diagnostic against simply discarding that remainder.
It is not a counterexample to a bound that explicitly pays for it.

The example is used only on a bounded neighborhood. Its local second-order
collision operator and globally unbounded polynomial velocity profile are
outside the nonlocal bounded-velocity-strip target assumptions. That scope
limitation is correctly explicit.

## Smooth fan Jacobian and the endpoint-motion caveat

At a smooth strict local maximum of f(w)-(w-c)^2/(2kappa), stationarity
is c=w-kappa f_v(t,x,w). Under 1-kappa f_vv>0, implicit differentiation
gives

    w_c=1/(1-kappa f_vv)>0,
    w_x=kappa f_xv/(1-kappa f_vv).

These formulas require the indicated smoothness and do not automatically
apply to a multivalued envelope or a topology-changing face.

For X_r=-w(t-r,X,c), differentiate in c:

    (X_c)_r=-w_x X_c-w_c.

Therefore J_fan=-X_c obeys J_r=-w_x J+w_c. With a common starting
point X(0,c)=x_*, its initial value is zero. Equivalently,

    J(r)=integral_0^r w_c(s)
              exp[-integral_s^r w_x(u)du]ds>0

for positive r in the smooth existence interval. Negative f_xv gives
negative w_x and an expansive contribution in this formula; positive
f_xv gives the compressive sign. This is an algebraic sign observation,
not a data-uniform bound on the coefficients or the Jacobian.

If the original profile itself is exactly affine in velocity on a region,
f_xv=p_x there. Thus the sign p_x<0 that makes the face transport defect
positive agrees there with the backward expansion sign. This cannot be
transferred automatically to the original function at a general endpoint
of a face lying above it. Differentiating u_v(t,x,a(t,x))=p(t,x) gives

    u_xv(a)+u_vv(a)a_x=p_x.

The extra endpoint-motion term does not cancel, unlike the first derivatives
of the contact-value equality. The source states this distinction correctly;
it is essential to avoiding a false fan/face correspondence.

## Dependencies and remaining obligation

No external theorem or probabilistic construction is load-bearing in MFB.
The connection to KABP4 was independently derived in MFB2 above. The CFM
benchmark motivates the question but is not assumed in proving these
identities. The general moving-face collision remainder, spatial flux and
possible topology changes remain uncontrolled. A fan argument using the
favorable sign would still need a quantitative comparison without assumed
mixed-derivative or endpoint-motion bounds. These identities alone prove
neither a projected maximum estimate nor the unrestricted Holder target.
