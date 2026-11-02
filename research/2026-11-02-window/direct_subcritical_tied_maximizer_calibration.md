# Smooth actual-PDE calibration: finite subcritical residual with tied maximizers

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: complete elementary calibration, self-checked; independent
review requested. This tests the exact energy-only threshold in RMM.
It is not a counterexample to the original Holder estimate.

## TMC1. A bounded smooth potential with exactly two tied winners

Work in any velocity dimension n>=1. Fix B=1, a=1/4 and R=1/2.
Write v=(v1,v_perp), and set

    P(v)=B|v|^2-(v1^2-a^2)^2-|v_perp|^2.

Choose a radial smooth cutoff chi with 0<=chi<=1, chi=1 on |v|<=R,
and chi=0 on |v|>=2R. Set

    F(v)=chi(v)P(v)-(1-chi(v)).                            (TMC1.1)

This F is bounded, smooth and even. At center c=0,

    F(v)-B|v|^2
      =-chi(v)[(v1^2-a^2)^2+|v_perp|^2]
           -(1-chi(v))(1+B|v|^2)<=0.                     (TMC1.2)

Equality holds exactly at v=+a e1 and v=-a e1. Both points are inside
the original source velocity ball B1. Thus g(c)=sup_v[F(v)-B|v-c|^2]
has g(0)=0 and exactly two tied global maximizers at c=0.

The Hessian of F(v)-B|v|^2 at these maxima is negative definite:
its diagonal entries are -8a^2 in the first coordinate and -2 in
the remaining coordinates. The implicit function theorem therefore
gives two smooth local maximizing branches for c near zero. A fixed
gap away from the two original maxima and the quadratic confinement
ensure that every nearby global winner belongs to one of these two
branches. Their values have expansions

    g_+(c)=+2Ba c1+O(|c|^2),
    g_-(c)=-2Ba c1+O(|c|^2),
    g(c)=2Ba|c1|+O(|c|^2).                                (TMC1.3)

In particular the maximizing branch switches across c1=0, and there
is a macroscopic maximizer jump as c tends to zero from opposite
first-coordinate directions.

## TMC2. Exact self-residual threshold

Choose the source maximizer v0=a e1 at c=0. Define the actual
self-envelope residual exactly as in RMM:

    R_self(w)=exp(F(v0)-F(v0+w))-exp(g(0)-g(w))>=0.

Its logarithmic gap is

    r(w)=g(w)-g(0)-F(v0+w)+F(v0)
        =2Ba(|w1|-w1)+O(|w|^2),                            (TMC2.1)

because grad F(v0)=2Bv0. On a fixed cone w1<=-3|w|/4 and at
sufficiently small |w|, this gives r(w)>=c|w|. Bounded log height
then implies R_self(w)>=c'|w| on that cone. Conversely, the bounded
potential and quadratic envelope make g locally Lipschitz, while
F is smooth, so 0<=R_self(w)<=C|w| near zero. The residual is bounded
at infinity because both F and g have bounded oscillation.

For the fixed constant even row K(w)=kappa |w|^(-n-sigma),

    E_self=integral R_self(w)K(w)dw

is therefore finite for 0<sigma<1, and infinite for 1<=sigma<2.
The radial integrand on the cone is proportional to rho^(-sigma),
so this is exactly the same critical threshold as RMM2.5.

At sigma<1, one center thus has finite actual self-residual energy
but has two tied winners and no direct modulus of all neighboring
maximizers. The energy-only uniqueness and direct-modulus conclusion
cannot be extended below order one without an additional hypothesis.

## TMC3. This calibration can satisfy the exact classical PDE

Put U(v)=exp(-F(v)) and f(t,x,v)=U(v) throughout the target domain.
Use the fixed row K(w)=kappa |w|^(-n-sigma), so lambda=Lambda=kappa,
and set h=-L_K U. Then T f=0=L_K f+h exactly. The function is bounded
and smooth, with bounded first and second velocity derivatives and
constant tails. Its principal value exists at every sigma<2, and h
is bounded by the elementary even small-mark second-difference bound
plus the finite large-mark tail. Thus this is an actual classical
solution of the original target equation, not an abstract envelope
unconnected to any admissible PDE.

If QLE's notation U=u+delta0 is desired, choose
delta0=(1/2)inf U>0 and u=U-delta0. Then u>=0 and its source is still
h, so the same F=-log U and the same residual are obtained.

The underlying f is one fixed smooth velocity-only function, so it
does not threaten the original Holder estimate. For sigma>=1 its
classical source is still bounded although E_self is infinite. This
illustrates why bounded original TF alone does not automatically pay
the envelope residual at a corner: the self-envelope collision has
its own nonsmooth singularity there.

## TMC4. Smooth receiving tests and exact scope

At a smooth QLE upper contact in the center variable, differentiating
the joint contact already forces every actual maximizing velocity
to equal c+grad phi(c)/(2B), independently of sigma. The nontrivial
energy-only assertion in RMM extends beyond that smooth-test setting.

The present g has a genuine corner at zero and admits no smooth
upper receiving test touching there. Therefore this example refutes
only an extension from finite SELF energy to uniqueness/modulus
below order one; it does not contradict the algebraic uniqueness at
a smooth upper contact. A local upper test also cannot be used to
claim a global energy payment without its receiving-tail extension.
