# The classical narrow-cap prelimit pays its material derivative separately

Date: 2026-10-30. Author: /root/sharp_current.
Status: exact stopped classical calculation and limiting-interface audit,
author reconstructed; independent audit requested. The calculation does
not identify an off-law transport trace of the limiting spatial decoder.

Dependencies: NCF frozen 4590b4f1ea7698d90135d2d112aff62c77958577 and SSN
frozen bf8d3eeedd4af68b9520c275a3cb1a452ccefc33. The observation that the
material derivative deserves a separate payment was reached independently
by /root and /root/sharp_current.

## CMD1. Exact stopped classical interface

Use the reflected forward convention T=partial_t+v.grad_x. Let U be
classical on an open phase-time domain containing all DEPARTURE states
before a stopping time tau<=T0, and suppose there

    T U+L_k U=r,
    L_k U=(1/2)int k(t,z,w)D_w U(t,z)nu(dw),
    lambda<=k<=Lambda,                  nu(dw)=|w|^(-d-sigma)dw.

Full receiving values must be defined and the displayed U integral must
converge. For the original localized classical problem, this means retaining
the given exterior velocity values and its usual separated-tail bound.
All arguments below are stopped before leaving a compact departure domain;
there is no assertion that a fixed classical prelimit is globally ancient.

Let E be a finite symmetric mark annulus. On an EXISTING original actual
law make the finite-annulus likelihood change to

    q=m-a S_alpha(U)H(D_w U/(alpha eta(t)m0(w)))   on E,
    q=k                                          outside E,

with the SSN conventions. This is an actual finite change of law, and
lambda/2<=q<=Lambda+lambda/2. Equivalently the calculation below applies
to any supplied actual law with that exact row and the same classical
field identity. No arbitrary-Borel full-mark realization is being added.

Retain the initial bit only for the initial near-bit estimate. Let

    O_tau=sup_(t<=tau) dist(U(t,Z_t),[0,1]),
    R_tau=E int_0^tau |r(t,Z_t)|dt,
    Tail_E=E int_0^tau int_(E^c)|D_w U(t,Z_t)|nu(dw)dt.

Assume the quantities used below are integrable; localize first otherwise.
For a fixed smooth classical field on a compact departure set, the omitted
inner part is paid by its Hessian times delta^(2-sigma); the outer part
requires the actual exterior/tail envelope. Neither constant is asserted
uniform in the classical prelimit index without a separately chosen
diagonal. Tail_E is retained explicitly throughout.

## CMD2. Smooth caps with the SAME active-selector region

Set kappa=1/2-alpha. Choose 0<epsilon<min(alpha,kappa/2), a smooth
probability density on (0,epsilon), and let R_epsilon have that law. Put

    c_epsilon(y)=E min(y+R_epsilon,kappa)-E R_epsilon,
    kappa_epsilon=kappa-E R_epsilon.

Then c_epsilon is smooth, concave, nondecreasing, has derivative in [0,1],
equals y for y<=kappa-epsilon, and is the constant kappa_epsilon for
y>=kappa. In particular its derivative is supported where y<kappa.
It fixes c_epsilon(0)=0 and c_epsilon(1)=kappa_epsilon.

Define

    C_i=c_epsilon(i+e_i U),       e_i=1-2i,
    G=[C_0-C_1+kappa_epsilon]/(2kappa_epsilon),
    s_i=c_epsilon'(i+e_i U).

At every state with s_i>0 the SSN selector is EXACTLY S_alpha(U)=e_i.
Also s_0+s_1<=1 because their active regions are disjoint. Thus

    g'(U)=(s_0+s_1)/(2kappa_epsilon).                  (CMD2.1)

There is no differentiation of a nonsmooth cap in this calculation.
As epsilon decreases to zero these fields approach NCF's fields uniformly
on bounded U ranges. The normalizing constants remain bounded below by
a structural positive number for the admitted alpha and epsilon.

The cap sum has exactly the same estimates as NCF:

    kappa_epsilon-dist(u,[0,1])<=c_epsilon(u)+c_epsilon(1-u)
                                                <=2kappa_epsilon,
    |c_epsilon(u)+c_epsilon(1-u)-kappa_epsilon|<=|u-i|.

For u in [0,1] the lower bound follows from concavity and the endpoint
chord. Outside that interval it is an equality. The last bound follows
because the sum has Lipschitz constant at most one and takes value
kappa_epsilon at both endpoints.

## CMD3. The ACTIVE original curvature is separately paid

Let J_i(w)>=0 denote the paired concavity gap, so that

    D_w C_i=e_i s_i D_w U-J_i(w).

The classical product/chain formula gives

    (T+L_q)C_i=e_i s_i r
       +(e_i s_i/2)int_E(q-k)D_w U nu(dw)
       -(1/2)int q J_i nu(dw).                       (CMD3.1)

SSN's scalar inequality on the active region is

    e_i(q-k)D_w U<=-(lambda/2)|D_w U|
                                 +(a/4)alpha eta(t)m0(w).

Use the SAME positive source for both caps,

    dS_+= [c_* alpha eta(t)+|r(t,Z_t)|]dt,
    c_*=(a/8)int m0 nu.

Then the stopped cap processes have decompositions

    C_i(t wedge tau)=C_i(0)+N_i(t)+S_+(t)-A_i(t),

with continuous increasing A_i, and, as measures on [0,tau],

    dA_i >=(lambda/4)[s_i int_E |D_w U|nu
                                  +int J_i(w)nu(dw)]dt. (CMD3.2)

The J_i integral is over ALL marks: even the unchanged outside-annulus
row is at least lambda/2. This active-term inequality, rather than only
the weaker full capped-curvature bound, is the needed material-derivative
input.

With A=A_0+A_1, stopped endpoint expectations and the cap-sum bounds give

    EA_tau <= E|U(0,Z0)-I|+E O_tau
                       +2 c_* alpha log(1+T0)+2 R_tau. (CMD3.3)

The terminal receiving overshoot is included in O_tau. Dropping it or
assuming the stopped process cannot overshoot would be incorrect.

## CMD4. Separate material and collision total variation

The original classical equation and CMD2.1 imply pointwise

    |T G| <= (s_0+s_1)/(2kappa_epsilon)|r|
       +Lambda(s_0+s_1)/(4kappa_epsilon)
                                      int |D_w U|nu.

Use CMD3.2 on E and leave the outside error explicit. It follows that

    E int_0^tau |T G(t,Z_t)|dt
                        <=C[EA_tau+R_tau+Tail_E].     (CMD4.1)

Similarly

    |D_w G|<=[(s_0+s_1)|D_w U|+J_0(w)+J_1(w)]
                                                  /(2kappa_epsilon).

The same domination, including the all-mark concavity term, gives

    E int_0^tau int |D_w G(t,Z_t)|nu(dw)dt
                          <=C[EA_tau+Tail_E],
    E int_0^tau |L_q G(t,Z_t)|dt
                          <=C[EA_tau+Tail_E].          (CMD4.2)

Subtracting the two cap decompositions cancels their common S_+ exactly,
so the total field drift also has

    E int_0^tau |(T+L_q)G(t,Z_t)|dt<=C EA_tau.          (CMD4.3)

Consequently, whenever a classical approximation and its annuli have
E|U0-I|+EO_tau+R_tau+Tail_E=O(alpha), BOTH material and collision signed
measures have O(alpha) total variation. If only o(1) is available, the
corresponding o(1) conclusion follows. These rate premises cannot be
removed by naming a diagonal; the actual classical/exterior estimates
must permit the chosen annulus and stop.

At a smooth classical stage CMD4.1 can also be recovered by subtracting
CMD4.2 from CMD4.3. The active-curvature proof above shows exactly why
that separate collision payment is legitimate before passing limits.

## CMD5. What weak TV convergence DOES identify

Let mu_n(dt,dz)=1_(t<tau_n)P_n(Z_t in dz)dt. Under the paid assumptions,
the signed measures

    (T G_n)mu_n,           (L_(q_n)G_n)mu_n

converge to zero in total variation on compact tested domains. This
assertion is meaningful even when no limiting ordinary material
derivative exists. It does not identify a derivative of a weak limit
of G_n off the occupied states.

For a smooth compact test phi the exact classical product formula is

    (T+L_q)(G phi)
       =G(T+L_q)phi+phi(T+L_q)G+Gamma_q(G,phi),
    Gamma_q(G,phi)=int q(w)Delta_w G Delta_w phi nu(dw). (CMD5.1)

Integrating against the stopped actual law retains both the initial and
exit/terminal boundary measures. If the NCF jump-energy budget is o(1),
then by Cauchy--Schwarz the integrated absolute cross term is o(1):

    E int |Gamma_q(G,phi)|dt
       <=[E int Gamma_q G dt]^(1/2)
                               [E int Gamma_q phi dt]^(1/2).

The second factor is uniformly bounded for a fixed compact smooth test.
The BV-source term is also o(1). If G_n is near I under these same laws,
the limiting identity is therefore the already known TAGGED FORWARD
equation with the retained actual limiting row/control. When stops are
used, its literal stopped boundary measures remain. No transport-only
equation for the tagged phase measure has emerged: the term
`I L_q phi` remains in CMD5.1.

Separating T G_n and L_q G_n does not delete that term. The physical
generator still acts on the observation test phi, not only on the field.
This is the exact product-formula obstruction to the tempting shortcut.

## CMD6. What is still needed for a temporal primitive or free-flow argument

To integrate T G_n along a deterministic free flight starting from an
occupied state, one would need a bound for it under that PUSHED-FORWARD
source law. CMD4 controls it under the actual occupation mu_n instead.
There is no supplied domination, trace theorem, or quasi-invariance
relating those two measures. Positive-age small path distance alone
does not supply such a comparison for the rapidly varying fields.

Likewise the near-bit convergence is with respect to mu_n, rather than
a fixed reference measure on which distributional transport derivatives
could be passed. A time-dependent spatial decoder may therefore retain
an unpaid temporal derivative after the limit. The stationary primitive
argument cannot simply replace it by zero.

Thus CMD pays a concrete classical interface and excludes a possible
hidden-derivative gap in pursuing it. On its own it yields no new
off-law estimate beyond the known tagged forward identity. A genuine
advance along this route would be a free-flow trace/occupation transfer
using the actual common field or a weak temporal-primitive identity that
retains and controls its extra time derivative.
