# Exact storage and transport on a moving velocity face

Version MFB1, 2026-10-25. **Auxiliary identities, author checked.** The
unrestricted Holder estimate remains unresolved. This note isolates the
term that must be controlled if the concave-fiber maximum estimate in
`concave_fiber_maximum_20261025.md` is to be applied to a velocity envelope.
No regularity of a general envelope, and no integration across changes of
its contact topology, is asserted here.

## MFB1 — Hypotheses on one smooth face

Work in one spatial and one velocity dimension. On an open time-position
region let a,b,p,q be C1, with a<b, and suppose a classical function u has
a supporting affine velocity face

    Gamma(t,x,v)=p(t,x)v+q(t,x),   a(t,x)<=v<=b(t,x).

Thus u<=Gamma on the face, u(a)=Gamma(a), u(b)=Gamma(b), and both contacts
are interior differentiable velocity contacts, so u_v(a)=u_v(b)=p. Write
ell=b-a, theta_a=(b-v)/ell, theta_b=(v-a)/ell, and

    W=Gamma-u,       V(v)=(v-a)(b-v).

Assume the original equation is an equality

    u_t+v u_x=L_K u+g(t,x)

at all velocities of the face, including its endpoints. The collision
operator is the original increment-even operator; it is not replaced by
one with pair symmetry. The algebra below only requires that the displayed
values L_Ku and velocity integrals exist. A merely one-sided PDE does not
give the identities stated here. The projected source is an additional
feature of the auxiliary maximum problem, not of a general target solution.

## MFB2 — Endpoint motion cancels exactly

Differentiating u(t,x,a)=pa+q and using u_v(a)=p cancels a_t and a_x.
The same cancellation applies at b. Consequently, for i=a,b,

    u_t(i)=i p_t+q_t,       u_x(i)=i p_x+q_x.

Substitution in the endpoint equations and subtraction gives

\[
 p_t+(a+b)p_x+q_x
       ={L_Ku(b)-L_Ku(a)\over b-a}.                 \tag{MFB2.1}
\]

Eliminating p_t instead gives

\[
 q_t-abp_x
       =g+{bL_Ku(a)-aL_Ku(b)\over b-a}.            \tag{MFB2.2}
\]

In particular the projected source cancels from the slope equation.
There is no coefficient differentiation in either identity.

Define

\[
 J(v)=\theta_a L_Ku(a)+\theta_b L_Ku(b)-L_Ku(v).
\]

The weighted endpoint equation has quadratic transport coefficient
theta_a a^2+theta_b b^2=v^2+V(v). Therefore

\[
 (\partial_t+v\partial_x)W
                   =J(v)-p_xV(v).                \tag{MFB2.3}
\]

This is the exact moving-face version of the commutator in KABP4.

## MFB3 — Gap area and every scalar gap entropy

Put

\[
 A(t,x)=\int_a^b W\,dv,\qquad
 B(t,x)=\int_a^b vW\,dv.
\]

Although the endpoints move in time and position, every endpoint term
in A_t+B_x vanishes because W(a)=W(b)=0. Integrating MFB2.3 and using
integral_a^b (v-a)(b-v)dv=ell^3/6 yields

\[
 A_t+B_x+{\ell^3\over6}p_x
       ={\ell\over2}\big(L_Ku(a)+L_Ku(b)\big)
                      -\int_a^b L_Ku(v)\,dv.       \tag{MFB3.1}
\]

Thus the integrated harmful transport defect has the exact signed form

\[
 -{\ell^3\over6}p_x=A_t+B_x-\int_a^b J(v)\,dv.  \tag{MFB3.2}
\]

For any C1 scalar Phi with Phi(0)=0, the same calculation, whenever its
terms are integrable, gives

\[
 \partial_t\int_a^b\Phi(W)\,dv
 +\partial_x\int_a^b v\Phi(W)\,dv
 +p_x\int_a^b V(v)\Phi'(W)\,dv
       =\int_a^b\Phi'(W)J(v)\,dv.                 \tag{MFB3.3}
\]

These are identities, not positive entropy estimates. In particular the
bulk term integral L_Ku has not been discarded or given a pair-symmetric
integration-by-parts interpretation. The original hypotheses provide no
such interpretation. Boundedness of A controls its signed time increment;
it does not by itself control either the positive part of the defect or
the collision remainder. Integrating B_x also requires an actual spatial
boundary or test-weight estimate.

## MFB4 — Exact local diffusion diagnostic

The following is a calculation for the local model L=a0 partial_vv,
a0>0, on a bounded (t,x,v) neighborhood. It is not a target example:
the target has sigma<2, global bounded velocity data, and a fixed cylinder.

Let

\[
 U(v)=-(v^2-1)^2,\qquad
 u(t,x,v)=U(v)-12a_0xv+4a_0t.
\]

Then u_t+v u_x=4a0-12a0v^2=a0U''=Lu, so the projected source is zero.
The upper concave envelope on any symmetric velocity interval containing
[-1,1] has the face a=-1,b=1 with

    Gamma=-12a0 x v+4a0 t,  p_x=-12a0,
    W=(1-v^2)^2,           V=1-v^2.

Indeed U<=0, U(+/-1)=0, and U is concave outside this face since
U''=4-12v^2<0 for |v|>=1; its derivative matches zero at +/-1.
Here

\[
 L u(\pm1)=-8a_0,\qquad
 J(v)=-12a_0(1-v^2)=p_xV(v).
\]

The gap area A=16/15 and flux B=0 are constant. Both sides of MFB3.1
equal -16a0. Thus a strictly positive integrated harmful defect, namely
16a0, can persist while the gap storage stays constant: the collision
remainder supplies the exact cancellation. Any derivation that removes
this remainder by a generic nonnegative-entropy assertion is already
incorrect for this explicit local model. This does not rule out an
estimate that pays for the remainder with endpoint collision dissipation.

## MFB5 — Sign relation to a smooth contact fan

There is a useful sign to retain rather than replace by an absolute value.
Suppose a smooth Moreau contact is a strict local maximum of

    f(t,x,w)-(w-c)^2/(2 kappa),

with 1-kappa f_vv>0. The stationarity relation is
c=w-kappa f_v(t,x,w), so

\[
 w_c={1\over1-\kappa f_{vv}}>0,\qquad
 w_x={\kappa f_{xv}\over1-\kappa f_{vv}}.         \tag{MFB5.1}
\]

For a smooth backward fan X_r=-w(t-r,X,c), set J_fan=-X_c. Then

\[
 (J_{\rm fan})_r=-w_xJ_{\rm fan}+w_c,
                  \qquad J_{\rm fan}(0)=0.       \tag{MFB5.2}
\]

Thus negative f_xv promotes backward expansion and positive f_xv
promotes compression. On the interior of an exactly affine velocity
profile Gamma=pv+q, f_xv=p_x: the sign p_x<0 that makes the envelope
transport defect positive is also the expansion sign. This is an exact
algebraic correspondence only where the indicated profile and smooth
contact assumptions hold. It is not justified to identify f_xv at a
general endpoint contact with p_x: differentiating u_v(a)=p gives
u_xv(a)+u_vv(a)a_x=p_x, and the endpoint-motion term remains.

Consequently a joint fan/face argument might profit from retaining this
signed geometry. MFB5 is not a uniform Jacobian bound and does not extend
by itself across multivalued contacts or moving flat faces.

## MFB6 — Exact remaining obligation

For the moving-face route, the first unproved step is a bound or favorable
signed cancellation for the collision remainder in MFB3.2, compatible
with spatial flux, face creation/deletion, and the original measurable
coefficients. Endpoint negativity alone does not remove the bulk term.
An alternative is a joint contact-fan estimate that makes expansion pay
for the harmful transport sign without assuming a bound on f_xv or on
endpoint motion. Neither step is proved here. No projected ABP estimate,
uniform velocity modulus, or full-target Holder estimate follows from
these identities alone.
