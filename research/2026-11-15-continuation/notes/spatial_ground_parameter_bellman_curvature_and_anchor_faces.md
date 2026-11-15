# Full-mark ground-parameter Bellman curvature and exact anchor faces

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **GPC**, version 1.
Status: proved parameter-curvature lemma and exact d=1 change of variables;
independent audit requested. The native sender-current estimate remains open.

This note strengthens EGLP's first parameter derivative by a one-sided
FULL-MARK parameter generator estimate. It also records an exact
Jacobian cancellation in the suggested anchor integration. Neither
statement changes the physical path law. The remaining reference-row
term and true-anchor support are kept explicit.

## 1. Existing actual values and a positive fixed-path representation

Use EGLP v2's existing native stage, SAME original control class,
Student ground g, common rewards Y_0=Y and Y_1=1-Y, and a horizon at
most H. The current physical starting point is (s,z) with velocity v.
The parameter e changes only g_e(u)=g(u+e); the physical row, canonical
control functional, starting state, and reward are held fixed.

Write f_b(e)=E_(s,z)^(g_e,b)Y_i for one fixed control. Put

    G_v(e)=g(v+e),       A_b(e)=G_v(e) f_b(e).

The exact EGLP prefix identity against the FIXED original g-ground
controlled law gives, at the deterministic end t_* of the reward,

    A_b(e)=g(v) E^(g,b)[Y_i g(V_(t_*)+e)/g(V_(t_*))
                 exp(-int_s^(t_*)[V_e^b-V_0^b]dr)].          (GPC1)

Here V_e^b=L_(q+b)g_e/g_e is the frozen-row potential. The same
formula holds with 1-Y_i. It also holds for each own physical cutoff,
using that cutoff in the physical potentials and laws. The physical
cutoff and the parameter cutoff introduced below are different.

The bounds used in EGLP extend through two parameter derivatives:

    |V_e^b|+|grad_e V_e^b|+|D_e^2 V_e^b|<=C.                 (GPC2)

For small physical marks, pair before differentiating and use relative
Student derivatives through order four. For the full large tail, every
derivative of g of order at most two is bounded by Cg and the complete
relative Student convolution applies. Thus the differentiation is
dominated, with constants independent of e, v, the individual native
coefficient derivatives, the physical cutoff, and the control annulus.

It follows from GPC1 that

    |D_e^k A_b(e)|<=C A_b(e),       k=1,2,                    (GPC3)
    int_(|w|>1) A_b(e+w) nu_sigma(dw)<=C A_b(e).              (GPC4)

For GPC4 the exponential in GPC1 at e+w differs from that at e by
at most exp(2CH), uniformly in w. Integrating the terminal factor
g(V_(t_*)+e+w) over the complete stable tail gives at most
C g(V_(t_*)+e). Fubini is applied to a nonnegative integrand.
This is why the estimate is genuinely full-mark; a polynomial
ground-comparison bound in w alone would not prove it.

## 2. One-sided full parameter generator estimate

Let a(w) be ANY nonnegative bounded even parameter multiplier,
0<=a<=A. It need not lie in the original small control ball and is
not being used to assert a new physical process. For epsilon>0 define

    L_(a,epsilon)^(G_v) f(e)
       =int_(|w|>epsilon) a(w) G_v(e+w)/G_v(e)
                                      [f(e+w)-f(e)]nu(dw).   (GPC5)

The multiplier can be chosen separately at each sender e. All
statements below are pointwise at that sender.

Pairing the small parameter marks in GPC3 and using GPC4 gives

    |L_(a,epsilon) A_b(e)|<=C A_b(e).

The constant is uniform in epsilon. The ground-conjugation identity
and the same full-mark bound for G_v yield

    |L_(a,epsilon)^(G_v) f_b(e)|<=C f_b(e).                   (GPC6)

Applying the same argument to the complementary fixed-control reward,
and using L^(G_v)1=0, strengthens this to

    |L_(a,epsilon)^(G_v) f_b(e)|
                         <=C min(f_b(e),1-f_b(e)).            (GPC7)

Now take the actual upper value P_i^e=sup_b f_b(e). At a fixed
epsilon the natural parameter rate is finite. Choose b_n with
f_(b_n)(e) increasing to P_i^e at the sender. Positivity of the
receiving kernel gives

    L_(a,epsilon)^(G_v) P_i(e)
      >=L_(a,epsilon)^(G_v) f_(b_n)(e)
           -lambda_(a,epsilon)(e)[P_i(e)-f_(b_n)(e)].

Let n tend to infinity before changing epsilon. From GPC7,

    L_(a,epsilon)^(G_v) P_i(e)
                         >=-C min(P_i(e),1-P_i(e)).           (GPC8)

This is the new estimate. It is uniform in the parameter cutoff,
the own physical cutoff, and all original control annuli. No
receiver-dependent optimizer is selected inside an expectation.

Equivalently define the centered parameter increment

    D_(G_v)P_i(e,w)
       =G_v(e+w)/G_v(e)[P_i(e+w)-P_i(e)]
        +G_v(e-w)/G_v(e)[P_i(e-w)-P_i(e)].

It is even in w. Choose a(w) to be the indicator of its negative
set in GPC8, then let epsilon decrease to zero. Monotone convergence
of the nonnegative integrand gives

    (1/2)int [D_(G_v)P_i(e,w)]_- nu(dw)
                         <=C min(P_i(e),1-P_i(e)).            (GPC9)

Both actual upper coordinates satisfy P_0+P_1>=1. Thus for either
immutable source bit I and p_i=eta+(1-2eta)P_i,

    sum_i int [D_(G_v)p_i(e,w)]_- nu(dw)
                                      <=C(1-2eta)P_I(e).     (GPC10)

This negative parameter curvature is paid linearly on the literal
sources and their complete actual futures, by the same source and
conditional supermartingale budgets as EGLP11d. The positive
parameter curvature is NOT asserted to be integrable or paid.
Suprema can have upward corners.

For comparison, the same fixed-control argument before integration
also gives the local ordinary centered estimate, for |h|<=1,

    P_i(e+h)+P_i(e-h)-2P_i(e)
                    >=-C |h|^2 min(P_i(e),1-P_i(e)).          (GPC11)

It follows by selecting a sender optimizer and integrating the
second derivative of its fixed-control value; the complementary
relative first-derivative bound controls the nearby minimum.
Consequently the upper values are semiconvex in the parameter.
No twice differentiability of a Bellman envelope is assumed.

## 3. The exact d=1 fixed-offset change and the e=0 set

Keep an actual original path up to r, with current physical state
(x,v), and true terminal anchors T in [A,B] with r<T. Put

    tau=T-r,       xi=tau e,
    Y=(x-xi,v+e).

The common native values P_i^e(r,x,v) and the literal prefix weight
W_r^e from EGLP12 do not depend on T. The harmonic field becomes

    h_i(r,x-xi,v+e).

Choose an auxiliary density pi(e)=|e| kappa(e). For e!=0,

    pi(e) de dT = kappa(e) de dxi.                            (GPC12)

Thus the 1/|e| Jacobian cancels exactly. The e=0 line has zero mass
under this original auxiliary density; no artificial interior
1/e score is produced. This is a geometric identity, not by itself
a new verification of all coarse/fine source constants for a chosen
kappa.

The transformed domain remains

    D_r={ (e,xi): e!=0,
          max(A-r,0)<xi/e<B-r }.                             (GPC13)

In particular a nonlocal e move at fixed xi changes the anchor.
Both true anchor faces are still present through 1_(D_r), as is
any separate shear cutoff in kappa. They are not periodic faces
and cannot be discarded.

At fixed physical (r,x,v), the ACTUAL original multiplier q(r,x,v,w)
is independent of e and xi. Its natural parameter operator is
exactly GPC5. By contrast the REFERENCE multiplier

    q(r,x-xi,v+e,w)

still depends on e and xi. GPC12 does not make this reference row
constant and does not supply a derivative bound for it.

## 4. Exact actual-row adjoint and the boundary issue

At positive parameter/physical cutoff, freeze the actual even
multiplier a(w)=q(r,x,v,w). Its natural parameter operator is
reversible against G_v(e)^2 de: its symmetric conductance is

    a(w) G_v(e)G_v(e+w).

For any integrable actual weight m(e,xi), including
1_(D_r)kappa(e)W_r^e, finite-rate change of variables gives

    int m p_i L_a^(G_v) log h_i de
      =int G_v^2 log h_i L_a^(G_v)[m p_i/G_v^2] de.            (GPC14)

All zero extensions and full remaining parameter marks are kept.
The logarithm is bounded by the entropy floor, so this identity
requires no ordinary derivative of h or of the original q.
The domain restriction must remain INSIDE the adjoint in GPC14.

A lower bound of the form

    L_a^(G_v)[m p_i/G_v^2]
       >=-C m p_i/G_v^2 -C m P_I/G_v^2                        (GPC15)

would bound the actual-row logarithmic current above by its
cross-entropy plus C L_eta times native fidelity. GPC9--11 and
EGLP's relative weight derivatives provide genuine inputs for the
interior part of this test. They do not establish GPC15 for the
true-anchor weight.

Vanishing smooth anchor and shear profiles alone do not provide a
uniform bound. If two support boundaries nearly meet, their local
product can have the form

    m_ell(e)=(e-a)^2(a+ell-e)^2 1_(a<e<a+ell).

At its midpoint the ordinary curvature ratio is -16/ell^2.
More relevantly, write m_ell(e)=ell^4 phi((e-a)/ell), where
phi(u)=u^2(1-u)^2 1_(0<u<1). For a constant positive even parameter
row and fixed smooth positive Student ground near a, at the midpoint

    L^(G_v) m_ell / m_ell = -c_sigma ell^(-sigma)+O(1),
    c_sigma>0,                      ell down to 0.             (GPC16)

Indeed phi has its strict global maximum at 1/2, so its complete
stable generator there is a finite strictly negative number.
Stable scaling gives the displayed leading term. The paired
ground correction is O(1): for |w|<=1 its relative even error
is O(w^2), and the complete large natural rate is bounded.

This is an obstruction to a uniform auxiliary-weight bound such as
GPC15 based only on those vanishing profiles. It is not a native
solution counterexample, not a source-to-fine contradiction, and
not a proof that all Gronwall approaches fail. It identifies the
specific nearly pinched anchor layer that a repair must pay.

## 5. What remains for the actual research gate

SLC's positive harmonic relative term and sender defect are still

    J_H = <int d_ref sum_i p_i Psi(h_(i,+)/h_i)>,
    C_log = <int(c_e-d_ref)sum_i p_i log(h_(i,+)/h_i)>.

The full parameter estimate GPC9 pays a new genuine part of an
auxiliary adjoint argument. The exact substitution GPC12 removes
one interior Jacobian score. Neither controls the reference
q(r,Y,w) logarithmic term, changes the physical source law, or pays
the true-anchor boundary layer in GPC14.

A useful next estimate could be a timewise
C_log <=(1-theta)J_H+C D_raw+small with structural C, retaining the
same source and terminal faces; Gronwall would then be available.
No such estimate is proved here. The stricter integrated sector
gate in SLC is likewise open. The unrestricted target is unresolved.

## Exact sources and provenance

- EGLP v2: 77029d4a3a9b56b062ee4f79836d209a49244a86.
- EGB v1: a02cad54e21abbcb7efa8b671d65d4f724f5f842.
- FCL v1: c660ddcf041cbbd39a7383a1761c5e98a535857f.
- SLC v1: b7d11f600e71b2d5593631cb3abecae6321cd117.

The parameter-curvature proof and exact |e| Jacobian cancellation
were derived by /root/spatial_trace. Parent suggested testing the
anchor-preserving vector field and a possible Gronwall alternative.
The nearly pinched profile check arose while testing parent's
suggested vanishing-boundary repair. /root/lag_flux independently
confirmed the fixed-control second-derivative input in discussion;
a whole-note independent audit is still requested.

This note was saved as a GitHub blob after the local execution
environment became unavailable; no local-file write is claimed.
Fixed deadline: 2026-11-16 00:37:22 UTC.
