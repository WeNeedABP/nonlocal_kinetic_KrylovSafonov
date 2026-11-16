# Decreasing convex age weights preserve the hinge estimate but retain the shear-prior flux

Date: 2026-11-16 UTC. Author: `/root/native_current`.
Identifier: **CAP**, version 1.
Status: auxiliary parameter-family theorem and exact finite-rate balance;
independent audit requested. No terminal-prior gate is closed.

## 1. Positive superpositions of hinges

OAH8 proves, with one constant C, that

    L_(a,delta)[A(e)(e-l)_+]>=-C A(e)(e-l)_+

for every hinge location l, when the original frozen row a is even
and has the fixed structural bounds, A>0 has bounded relative first
two derivatives, and the positive receiving tail is finite.

Consequently the SAME lower bound holds with (e-l)_+ replaced by
any nonnegative convex function psi on R which vanishes on e<=0
and has the required finite receiving tail:

    L_(a,delta)(A psi)>=-C A psi.                  (CAP1)

Indeed such a convex function is a positive superposition

    psi(e)=a0 e_+ +int_(l>=0)(e-l)_+ mu(dl),

where a0>=0 and mu is its distributional second derivative away
from zero. At positive physical cutoff, the nonnegative receiving
and outgoing terms may be integrated separately by Tonelli; their
finiteness is precisely the stated tail/integrability requirement.
Integrate the hinge inequality against the positive measure. No
norm or derivative of psi enters C. Ground conjugation transfers
CAP1 to OAH's L_a^G in the same way as OAH10.

## 2. A broad legal family of running anchor weights

Retain the original OAH sources, physical laws and true anchors
s<T<B. Let w:[0,H]->(0,infinity) be C2 and satisfy

    w'<=0,   w''>=0,   w(0)<infinity.               (CAP2)

Multiply the live anchor weight B-T by the RUNNING factor w(T-r).
This changes neither the anchor nor the physical path law. Its time
derivative at fixed e,T is -w'(T-r)>=0.

With L=B-r, xi=(T-r)e and l=xi/L, the exact parameter density at a
fixed original path and xi>0 is

    m_w(e)=L chi(e) W_r^e psi_(l,xi)(e),
    psi_(l,xi)(e)=(e-l)_+ w(xi/e).                 (CAP3)

For e>l a direct calculation gives

    psi''(e)= -2 xi l e^(-3) w'(xi/e)
                +xi^2(e-l)e^(-4) w''(xi/e)>=0.    (CAP4)

The right derivative at the hinge is w(L)>=0. Thus the zero extension
is convex. At xi=0 the limiting profile is simply w(0)e_+.
Its growth is at most w(0)e, so the original Student-tail choice
of chi suffices for CAP1.

Apply CAP1 with A=chi C_r/g(v), then conjugate by G(e)=g(v+e).
This proves

    L_(a,delta)^G(m_w/G^2)>=-C m_w/G^2,            (CAP5)

with exactly the SAME structural C as OAH: it does not depend on
w, w', w'', or a concentration parameter in w. This statement
concerns the actual frozen row a(w)=q(r,x,v,w), not a reference row
evaluated at a varying sheared state.

In particular every power family

    w_epsilon( tau )=(tau+epsilon)^(-p),
    p>0, epsilon>0,                               (CAP6)

is allowed. At fixed xi its convex parameter factor is
epsilon^(-p)(e-l)_+[e/(e+xi/epsilon)]^p. No constant growing with
epsilon^(-1) is needed in CAP5.

The source floor is retained for each fixed w by restricting to the
same late compact anchor interval, where w(T-s) has a positive
minimum. The true exit vector is multiplied by the scalar w(0),
so its native own posterior entropy is still paid, with that fixed
factor, by the original fine bound. The physical cutoff, native
index and sharp-family limits must retain their prescribed order.

## 3. Bayes entropy chain and the positive clock term

Let G_i^w be the live color vectors with the running weight, and
let p_i=G_i^w/(G_0^w+G_1^w). Use LBE's clipped homogeneous entropy
Phi_eta and nonnegative bounded scores gamma_i. The adjoint CAP5
gives the complete collision contribution

    Collision_eta^w(r)>=-C R_eta^w(r),
    R_eta^w=int Phi_eta(G_0^w,G_1^w).               (CAP7)

There is also the nonnegative vector clock source

    C_i^w(r,dY)=int dN_i^r int pi(e)W_r^e
       int_0^L (L-tau)[-w'(tau)]
                       delta_(x-tau e,v+e)(dY)d tau de.         (CAP8)

The exact entropy chain includes sum_i int C_i^w gamma_i. This
term must not be silently omitted in a claimed equality. Dropping
it gives a lower bound, but can lose the entire balance with a
concentrated terminal prior.

## 4. Exact clock-minus-exit identity

To state the full shear-weighted flux with ordinary finite measures,
choose the auxiliary chi to decay with exponent p_chi>4+sigma.
This is a harmless stronger choice of an auxiliary profile, not a
new target-kernel assumption. It ensures
sup_v int e pi(e)g(v+e)/g(v)de<infinity by domination by a fixed
stable density. OAH itself required only p_chi>3+sigma.

For a fixed r and the same unweighted original path/source measure
N_i^r, define the offset-tau color measure

    n_i^tau(dY)=int dN_i^r int pi(e)W_r^e
                              delta_(x-tau e,v+e)(dY)de,

and n_i^(tau,1) with an extra factor e. The physical path and its
weight do not depend on tau. Therefore the exact distributional
identity is

    partial_tau n_i^tau=partial_y n_i^(tau,1).      (CAP9)

Now write

    G_i^w=int_0^L (L-tau)w(tau)n_i^tau d tau,
    G_i^(w,1)=int_0^L (L-tau)w(tau)n_i^(tau,1)d tau,
    K_i^w=int_0^L w(tau)n_i^tau d tau,
    l_i^w=L w(0)n_i^0.                            (CAP10)

Integration by parts in tau, retaining both endpoints, gives

    C_i^w-l_i^w=partial_y G_i^(w,1)-K_i^w.          (CAP11)

The upper endpoint is zero because L-tau vanishes. The lower
endpoint is exactly the true terminal l_i^w. All terms are finite
at a fixed w and positive physical cutoff. They have densities for
almost every r by LBE's finite-history Jacobian argument. CAP11
therefore makes G_i^(w,1) a function with L1 weak y-derivative.

Substitution in the entropy chain yields

    (R_eta^w)'=BirthScore+Collision_eta^w+F_eta^w-KScore_eta^w,
    F_eta^w=sum_i int gamma_i(p)partial_yG_i^(w,1),
    KScore_eta^w=sum_i int K_i^w gamma_i(p)>=0.      (CAP12)

This equality is valid even when w is strongly concentrated near
zero age. The clock and terminal terms have become an exact spatial
flux and a nonnegative upper-anchor remainder; they have not become
a vanishing error.

If ptilde is the posterior of the e-weighted vector G^(w,1), the
Sobolev chain rule as in EOF11 gives

    F_eta^w=sum_i int [gamma_i(p)-gamma_i(ptilde)]
                                  partial_yG_i^(w,1).          (CAP13)

Thus the same conditional-shear prior mismatch remains. The
coefficient e cannot be replaced by a common constant merely
because the original auxiliary sampling was independent of color.

## 5. Precise meaning of age concentration

At each fixed finite-rate stage, offset measures can converge to
their zero-offset values as tau decreases; obtaining such convergence
does not by itself estimate the native gate. In CAP6 the true exit
is multiplied by epsilon^(-p). Any claimed use of posterior
convergence must control that factor, the simultaneous live entropy,
and the positive clock term in CAP8 uniformly in the native limits.
Neither a fixed-stage continuity statement nor choosing epsilon
after an unknown individual coefficient norm supplies this.

CAP11 is a direct test of the proposed shortcut. Even if the exit
posterior is approached at each fixed stage, the remaining flux
and K score are literal terms. No uniform smallness or favorable
sign for them is proved here. A full reference-current or
terminal-prior estimate remains necessary.

## Sources and provenance

OAH v1, blob eb2dc051f52601f84d0b8ad0976a5fc6f3d34f87;
LBE v1, blob be9aeab9a924aa015c31f7709c6ef603f539b709;
EOF v1, blob a9bcac2906cf4ad89a264219455fe46eadf9b477.
Their exact source paths and inherited versions are listed in those
notes. The positive hinge-superposition and convex-age composition
were derived here. The parent and Fourier agent discussed parallel
terminal-prior and exponential-offset probes; CAP13 is the same
prior distinction, now exposed for this broader legal age family.
Independent audit is requested; no formal verification is claimed.
