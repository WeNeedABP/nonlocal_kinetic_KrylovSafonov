# The natural Doob law supports the linear fine face and low-moment source score

Date: 2026-11-10 UTC. Author: /root.
Abbreviation: **NLI**.
Status: auxiliary same-law bridge; independent audit requested.

This puts the linear spatial fidelity, scalar tempered current and
copied-source estimate on the SAME natural ground-state family.
The high polynomial weight is not needed for these interfaces.
A velocity moment strictly above one suffices to pay the ordinary
colored-flux score on a polynomial native floor in every stable order.
The common conditional mean-velocity term and original even-row
covariance are still present.

## 1. Natural weight and the exact classical input

Let sigma=2s in (0,2), m=d+sigma>1, nu(dw)=|w|^(-m)dw,
r(v)=c_m<v>^(-m), and g(v)=epsilon r(v).
Choose the fixed structural epsilon so that

    K(v,dy)=g(v)[r(y)+r(2v-y)]dy

is a genuine finite EVEN subchannel of the original increment-even
stable-comparable row q. Its total rate is 2g(v), and its product
part is g(v)r(y)dy. All other jumps remain in the actual law.

Retain the immutable tag, observed birth coordinates, fixed finite
horizon T and strict future buffer. At product birth r0, use the
actual original classical stopped field f=clip W, with true exit tau.
Assume the exact CPB/CBRF budget used in CFL:

    sup_(t<=T)E|f(t cap tau,Z_(t cap tau))-I| <= C D,
    E integral_0^(T cap tau) integral |delta_w^2 f(t,Z_t)|nu(dw)dt
       <= C D,                 P(tau<=T)<=e.               (NLI1)

The full receiving values, including exit marks, enter the curvature.
For a first-source cohort these are its actual optional-sampling
budgets; the original exit is not restarted after an exiting birth.
A small posterior risk alone is not substituted for NLI1.

GSR's natural weight obeys the two-sided potential bound
|L_q g|<=C g. After the product tilt r0 g/a0, a0=integral r0 g,
its whole-path density through any bounded stopping time S is

    Z_S=g(V_S)/a0 * exp[-integral_0^S L_q g/g].              (NLI2)

The full natural transformed law is common to both tags. The product
part of K becomes a genuine constant-rate reset

    a(P_eta-Id),    a=integral r g,    eta=r g/a.            (NLI3)

For r0=r, its initial receiver is exactly eta, as required by the
corresponding natural TBC coarse-face statement. Using a different
r0 must retain that statement's separate birth premise.

## 2. Direct linear spatial fidelity on this natural law

The proof of CFL does not require a strictly faster power at this
step. GSR supplies NLI2 when g has exponent exactly m.

Put G_y=|f(t,x,y)-I| and G_v=|f(t,x,v)-I|. Binary affinity and
even pairing give

    integral K(v,dy)G_y =2g(v)G_v+(1-2I)L_K f,
    |L_K f|<=C integral|delta_w^2 f|nu(dw).

Hence the original pre-exit receiving deficit is at most C_T D.
For the deterministic spatial field

    theta_alpha(t,x)=integral eta(y)f(t,x,y)dy,

the product part of K yields

    g(v)|theta_alpha(t,x)-I|
       <=(||g||_infinity/a) integral K(v,dy)|f(t,x,y)-I|.

Keep the endpoint g(V_t) in NLI2 and apply its bounded potential.
After adding the same true-exit error on the unstopped continuation,

    E^g integral_0^T |theta_alpha(t,X_t)-I|dt
                                    <= C_T(D+e).           (NLI4)

Thus linear L1 fidelity holds on the ordinary NATURAL Doob law.
No finite channel has been removed, and the reset rate is the full a.

The same endpoint density gives, at every bounded stopping age,

    E^g <V_S>^P <= C_(T,P),          0<=P<=m,               (NLI5)

because g(v)<v>^P is bounded. The independent product-start
normalizer is fixed. These are actual endpoint/stopping moments;
the natural law need not have a fourth moment.

If the fixed-alpha classical limit gives the normalized spatial
modulus

    |theta_alpha(t,x)-theta_alpha(t,y)|
       <=exp(C alpha)|x-y|^(alpha/(1+sigma)),
    D+e<=C alpha,

then CFL/DLF's level-set proof gives C/z spatial noisy risk at
radius exp(-z), z>=z0 and alpha z<=1+sigma. CBF applies on the
same law to the scalar ballistic observation, because NLI5 supplies
a first velocity moment. The original birth/age coordinates and
the characteristic c=L-tau remain observed. This identifies the
law interface; it does not change TBC's current or its premises.

## 3. All fixed count moments cost only powers of the source age

To avoid confusing the ground state with age, denote the seeded
source age by ell in (0,1]. Let N be the actual rate-a reset count,
and set

    L_ell(t)=exp(-t/ell)
       +(a ell)^(-1) integral_0^t exp[-(t-s)/ell]dN_s,
    nu_(ell,i)(t)=E^g[L_ell(t)1_(I=i)delta_(X_t,V_t)].

The count has deterministic compensator at. The same full physical
continuation follows every reset. SRC's identity gives the genuine
seeded cohort and E L_ell=1. For each fixed integer k>=2,

    sup_(t<=T)E L_ell(t)^k <= C_(a,k,T) ell^(1-k).          (NLI6)

Here is a direct proof. With
S_t=integral_0^t exp[-(t-s)/ell]dN_s, the Poisson partition
formula is

    E S_t^k = sum_(partitions pi of {1,...,k})
                 product_(B in pi) a integral_0^t
                                      exp[-|B|(t-s)/ell]ds.

Each factor is at most a ell/|B|. Every partition has at least
one block, so for ell<=1 the sum is at most C_(a,k) ell.
Use (x+y)^k<=2^(k-1)(x^k+y^k) in the definition of L_ell.
The deterministic seed contributes at most one. This proves NLI6
without asserting independence of the count from the physical state.

Choose any 1<p<m and an integer k such that

    p k/(k-1)<=m,           kappa=1-1/k.

Holder, NLI5 and NLI6 imply

    integral_0^T integral |v|^p dnu_ell(t)dt
                                <= C ell^(-kappa).         (NLI7)

All constants are fixed before alpha tends to zero. The source age
is fixed across physical time within each experiment.

## 4. The ordinary colored flux needs only p>1

Let n_(ell,i)=pi_x nu_(ell,i), n_ell=sum_i n_(ell,i),
B_ell=dn_(ell,1)/dn_ell, and
G_(ell,i)=integral v nu_(ell,i)(dv).
Set E_ell=G_(ell,1)-B_ell G_ell.

Testing with theta_alpha, using its squared error bounded by its
absolute error, and applying the exact second moment of L_ell gives

    integral_0^T r(n_ell(t))dt
                              <= C ell^(-1/2)sqrt(alpha).  (NLI8)

For every q>1, binary conditional expectation gives

    E[|I-B_ell|^q | t,x]
       =B_ell(1-B_ell)^q+(1-B_ell)B_ell^q
       <=2 B_ell(1-B_ell).

Thus Holder on the finite tagged occupation, with conjugate
exponents p and p/(p-1), gives, theta=1-1/p>0,

    integral_0^T ||E_ell(t)||_TV dt
       <=C [integral r(n_ell)]^theta
             [integral |v|^p dnu_ell]^(1/p)
       <=C ell^[-theta/2-kappa/p] alpha^(theta/2).          (NLI9)

No fourth moment, derivative of B_ell, or unproved receiving trace
is used in this flux estimate.

For the fixed Student spatial copy k_rho with bounded relative
first score, |grad U|<=C/rho. Consequently the ordinary color-flux
part of the exact SCF13--14 transport current is bounded by

    C rho^(-1) ell^[-theta/2-kappa/p] alpha^(theta/2).       (NLI10)

This is precisely the part involving K_rho E_ell. The common
conditional mean-velocity term is retained separately.

## 5. One legal same-law diagonal in every stable order

Take beta in (0,theta/2), c>2T, and put

    rho_alpha=alpha^beta,
    z_alpha=beta log(1/alpha),
    ell_alpha=c/log z_alpha.                              (NLI11)

For sufficiently small alpha, ell_alpha<=1 and alpha z_alpha
is in the normalized modulus range. The spatial logarithmic trace
and SRC's componentwise seed give the exact SCF copied source/refit
bound

    C exp(T/ell_alpha) ell_alpha^(-3/2) z_alpha^(-1/2)
       <=C (log z_alpha)^(3/2) z_alpha^(T/c-1/2) ->0.

The color-flux term NLI10 also tends to zero: every power of
1/ell_alpha is a power of log z_alpha, while
alpha^(theta/2-beta) has a strictly positive exponent.
Thus copied source/refit, fine spatial risk and this flux score are
simultaneously paid on the natural Doob law in EVERY stable order.

For an explicit structural choice, take p=(m+1)/2 and an integer
k>2m/(m-1). Then theta=(m-1)/(m+1), so every
0<beta<(m-1)/[2(m+1)] is allowed. This remains positive when
d=1 and sigma is arbitrarily small.

## Scope and exact sources

NLI connects the natural TBC/Doob current to CFL's linear fidelity,
CBF's quantitative ballistic fine face and SCF's spatial-only
source equation. It does not identify their two observation maps:
the spatial-only source remains (m-n_ell)/ell; a ballistic source
must still be computed using its actual velocity receiver.

The SCF conditional mean-velocity commutator and TBC original
even-row covariance are UNPAID. Native polynomial error removal
does not make an R/tau clock integrable. All normalized-modulus
statements retain the original fixed-alpha classical/exit limit
order and strict future buffer.

Load-bearing versions:
- GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4 and matching audit
  5eb47ecbf978f31a926521f7955d11aacd89755c.
- CFL 78b977763852b4f062973019e640907d09d831bd and audit
  13da9ce6f2db4041eb1a24316045e49071eab6a0. The extension to
  exponent m is proved here from GSR, not silently assigned to CFL.
- SRC 0902b10295b966c4f4f785e91f00b5370c97144e and audit
  b0fdfc2b20200ad30d8a50af37efdb2cf8714fac.
- SCF f7a6b462c9564c8b0380d8ed564c6c55aae382d7 and CBF
  938529b7a5bb5f0cd8a5a514b8c591de0e652fa2, with matching
  audit 9f8af6b52c76020c67495b8534e8c2d90d712140.
- TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc and audit
  245d8b425bf4f42ea64665345e26e7a88f7c1b00.

The next action is a same-prior estimate for the retained common
transport/covariance term. No unrestricted Holder theorem follows
from these auxiliary interfaces alone.

