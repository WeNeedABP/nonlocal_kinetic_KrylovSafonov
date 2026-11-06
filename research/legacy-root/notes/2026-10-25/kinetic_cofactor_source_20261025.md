# A projected-source cofactor weight in one spatial dimension

Version KCS1, 2026-10-25. Author: `/root/signed_flux`.
**Exact smooth auxiliary lemmas; no closed estimate.**
This uses the notation of `kinetic_monge_ampere_energy_20261025.md`
(frozen da13a5ee9f4bd7cc2cab16952c9ecfd2f5903129). It gives a second,
lower-dimensional source weight, distinct from the full contact-map
Jacobian. All nonsmooth contact and collision obligations remain.

## KCS1 — A positive cofactor is an actual projected Jacobian

Work in d=1 and fix a time. Let A be positive definite, Delta=det A,
N=A^(-1)+D^2F>=0, Phi=z+A grad F=(Y,W), and

    C=Delta cof N,       a=A e_x,
    R=[[0,-1],[1,0]],    b=R a,    b_hat=b/|a|.

Then

    b^T C b = Delta partial_a Y >=0.             (KCS1.1)

Indeed the two-dimensional cofactor identity gives
b^T cof(N)b=a^T N a. Also D Phi=A N, so
partial_a Y=e_x^T A N A e_x=a^T N a. This is a pointwise identity,
not a uniform lower bound on any Jacobian.

Consequently Y is nondecreasing on every line parallel to a. For a
nonnegative Borel projected source g and a bounded Borel output
region E, suppose first that the maps are smooth on the relevant
lines. Use coordinates z=u a+r b, whose Jacobian is |a|^2. Then

    integral_E g(Y(z)) b_hat^T C(z)b_hat dz
       <=Delta |proj_r(E)| integral_R g(y)dy
       <=Delta diam(E)/|a| * ||g||_L1(R).         (KCS1.2)

The first bound follows by the monotone one-dimensional substitution
in u. Restricting to E can only decrease the nonnegative integral.
The r-coordinate is b dot z/|a|^2, which gives the second bound.
No injectivity of the complete phase map is needed for this step.

For the kinetic matrix A_t in KJS,

    Delta=epsilon_x epsilon_v,
    a=(epsilon_x+tau^2 epsilon_v,tau epsilon_v),

so |a|>=epsilon_x and the last constant is at most

    epsilon_v diam(E) ||g||_L1.                  (KCS1.3)

Thus this cofactor weight has a projected L1 source bound independent
of the size of the full determinant J. It also does not replace g by
a spatial neighborhood supremum.

## KCS2 — A positive quadratic Jacobian moment

Assume now that F>=0 is smooth, compactly supported in phase space,
and N>=0. For any constant vector e in R^2 define

    Q_e(F)=integral (e dot z)^2/2 * (J(z)-1) dz,
    J=det(I+A D^2F).

Although J-1 has both signs, this particular moment is positive:

    Q_e(F)= e^T A e integral F
                -(Delta/2) integral ((R e) dot grad F)^2, (KCS2.1)

and hence

    (1/2)e^T A e integral F <= Q_e(F)
                                    <= e^T A e integral F. (KCS2.2)

To verify KCS2.1, expand J=1+tr(A D^2F)+Delta det(D^2F).
Twice integrating the linear term against the quadratic gives
(e^T A e) integral F. For the determinant term, the divergence-free
Hessian cofactor and one further integration by parts yield

    integral (e dot z)^2/2 det(D^2F)
       =-(1/2) integral ((R e) dot grad F)^2.

Finally semiconvexity gives

    integral ((R e) dot grad F)^2
       =-integral F (R e)^T D^2F(R e)
       <=(R e)^T A^(-1)(R e) integral F
       =(e^T A e)/Delta * integral F.

This proves the lower bound. The boundary assumptions are essential;
all integrations here are on the full space with compact support.

## KCS3 — Exact evolution and the remaining rotation term

Let A=A_t be transported by the kinetic shear and let S=T F. The
Jacobian equation T J=div(C grad S), tested against a quadratic, gives
for a possibly time-dependent vector e(t),

    d/dt Q_e(F)
      = integral [(e dot z)((e'+B^T e) dot z)](J-1) dz
          + integral S e^T C e dz.              (KCS3.1)

The compact-support assumption means that all background and boundary
terms are justified. The first term cannot be omitted merely because
A_t itself is transported.

For the source-adapted unnormalized vector b(t)=R A_t e_x, one has

    b=Delta A_t^(-1)e_v,
    b'+B^T b=-Delta A_t^(-1)e_x.                 (KCS3.2)

In particular, with d=b'+B^T b,

    (d^T A_t d)/(b^T A_t b)
       =epsilon_v/(epsilon_x+tau^2 epsilon_v).  (KCS3.3)

The quadratic form e -> Q_e is positive by KCS2.2. Polarization and
Cauchy–Schwarz consequently bound the absolute value of the first
term in KCS3.1 by

    2 sqrt(2 d^T A_t d/(b^T A_t b)) Q_b(F).      (KCS3.4)

This is an explicit paid coefficient, not a zero commutator. Its time
integral can grow logarithmically as epsilon_x/epsilon_v tends to zero
on a fixed time interval. Choosing a kinetic relation
 epsilon_x comparable to T^2 epsilon_v on a time window of length T
keeps the corresponding rescaled coefficient bounded; it does not
by itself address the collision term.

## KCS4 — Exact unresolved terms

If S=(L_K f)(Phi)+g(Y) on genuine smooth contacts, KCS1 controls the
g source part of the last term in KCS3.1. The original collision part

    integral (L_K f)(Phi) b^T C b

still has no automatic favorable sign. The source-adapted vector's
rotation term is explicitly KCS3.2–4. A nonsmooth extension must also
account for the singular cofactor/contact-map mass and must charge
sources only at genuine PDE contacts. These are substantive remaining
obligations; no projected maximum or oscillation estimate follows
from KCS1–3 alone.
