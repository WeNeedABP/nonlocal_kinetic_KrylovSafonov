# The folded sharp profile paired with the current source posterior

Date: 2026-11-17 UTC. Author: `/root/native_information`.
Identifier: **FPT26**, version 2.
Status: complete quantitative parent pairing and exact residual ledger;
independent audit requested. The fresh transport/source gate is open.

This returns to the SAME original sharp profile and its minimizing
folded row, rather than treating the future reward martingale as an
arbitrary harmonic field. The current periodic joint-copy source
posterior is a legal quantitative test for the OLD-parent transport
pairing. The exact remaining term is still evaluated at the fresh
receiver. A raw affine fold loss has a favorable field contribution,
but its product commutator and clipping/ground corrections must remain.

## 1. Exact native objects and order

Keep CPB/RRP/GSM/NLA's classical stage j at fixed alpha, its original
bounded increment-even smooth row q, natural row

    Q(t,x,v,w)=q(t,x,v,w) g(v+w)/g(v),
    g(v)=c<v>^(-m),    m=d+sigma,
    eta(v)=c_eta g(v)^2.

The original raw profile is W=W_j, f=clip_[0,1] W, and

    H_raw=min(W,1-W),      H_f=min(f,1-f).

The ordinary parents mu_i are the SAME conservative natural-law
first-source descendants, with original birth S and immutable bit I.
The literal receiving measure is B_i=(pi_x mu_i) tensor eta. The
parent velocity is denoted p and the independent new receiver v.
No survival-normalized parent, alternate source, or new law is used.

Retain the original box/gray stopping time tau_* and the bounded
stopped clipped sharp process

    F_t=f(t wedge tau_*,Z_(t wedge tau_*)),
    H_t=min(F_t,1-F_t).                                (FPT1)

After tau_* these are path-dependent frozen variables. They must not
be identified with the unstopped phase functions f(t,Z_t), H_f(t,Z_t).
The actual natural process itself continues, exactly as in NLA.

All identities below are first at a positive copy floor and before
the native limits. Interior tests lie after all original births and
before the future reward strip. One can instead retain S throughout
and integrate the same identities over its unchanged finite marginal.

## 2. The old-parent stopped drift is paid on the natural law

CPB/CWF/GSM give on the original law

    E TV(B^F)+E[M^F]_T+sup_t E|F_t-I|<=C delta,        (FPT2)

with true stopped receiving states, sharp overshoot and clipping
compensators included. The same bound for the drift of H_t follows
from concave Tanaka: its compensator has expectation at most
E H_birth+E TV(B^F), and H_t>=0. Also [M^H]<= [M^F].

Under the exact natural prefix density
g(V_t)/a0 exp(-int V_g), the old bounded-variation terms remain
O(delta), because that density is bounded above. The martingale drift
correction is the full jump bracket with g. Its expected absolute
variation is at most

    C E_original int q |Delta F| |Delta g| nu(dw)dt
       <=C (E_original int q |Delta F|^2)^(1/2)
             (E_original int q |Delta g|^2)^(1/2)
       <=C sqrt(delta).                              (FPT3)

The endpoint g cancels the denominator in the natural correction;
it has not been bounded below. The full paired generator of g and
its jump square are bounded, including every large receiver. The
same argument applies to H. Therefore, writing their natural-law
semimartingale drifts as B_F and B_H,

    E^g TV(B_F)+E^g TV(B_H)<=C sqrt(delta),
    sup_t E^g|F_t-I|+sup_t E^g H_t<=C delta.           (FPT4)

Constants absorb delta for 0<delta<=1. This is a statement about
the ORIGINAL stopped sharp processes on the SAME natural paths.
It does not assert a fresh-receiver derivative estimate.

NLA9 and binary affinity give the exact source bounds

    int E_(mu tensor eta)|f(t,x,v)-I|dt
        =int E_mu |theta_j(t,X_t)-I|dt<=C delta,

    int E_(mu tensor eta)
           (|f(t,x,v)-F_t|+|H_f(t,x,v)-H_t|)dt<=C delta.
                                                               (FPT5)

The second line also uses FPT4. It holds even after the parent stop;
there the old stopped field remains frozen and its near-bit error
is retained. No sender gate has been inserted into B.

## 3. A quantitative HWT identity for receiver-dependent tests

Let A(t,x,v) be deterministic after the actual laws have been fixed,
independent of the OLD parent velocity p. It may depend on the NEW
receiver v. Assume on the chosen positive-floor strip

    |A|<=M,
    |partial_t A|<=M(1+|v|),
    |grad_x A|<=M.                                   (FPT6)

where time derivative includes any prescribed diagonal copy-age
dependence. In particular |T_p A|<=M(1+|p|+|v|): the spatial
derivative bound is UNWEIGHTED, so no product |p||v| is introduced.
Slightly different fixed polynomial weights can be handled with the
corresponding explicit moments. Use a compact
time cutoff, or keep the endpoints below.

At fixed v, t->A(t,X_t,v) has finite variation because X is absolutely
continuous. There is NO physical jump bracket with F_t. Put
e(t,v)=f(t,X_t,v)-F_t and T_p=partial_t+p dot grad_x. Product
integration gives EXACTLY

    int E_(mu tensor eta)[A T_p f]dt
      =[E_(mu tensor eta)(A e)]_(left)^(right)
        +E^g int [int eta(v)A(t,X_t,v)dv] dB_F(t)
        -int E_(mu tensor eta)[e T_p A]dt.            (FPT7)

The stochastic integral has zero expectation after standard bounded
localization. The formula remains valid for the clipped f because
its composition with each finite-variation spatial path is absolutely
continuous, and the usual clipped-chain derivative holds almost
everywhere on that path. Alternatively use smooth clipping and pass
in this transport-only identity. No fresh L_Q f is involved in FPT7.

The identical formula with f,F replaced by H_f,H has drift B_H.
This is a receiving-parameter version of HWT, with its old endpoint
primitive and the same actual parent retained.

For some structural q_*>1, the two independent velocity variables
have uniform q_* moments. For the parent one may choose q_*<m:
NLA's endpoint density gives

    E^g |p_t|^(q_*)
       <=C sup_v[|v|^(q_*)g(v)]<infinity.

The literal eta receiver has all moments below d+2sigma, so decrease
q_* if necessary to have q_*<min(m,d+2sigma). Both upper limits
exceed one. Since |e|<=1 and FPT5 holds, Holder on the full actual
time/source measure yields, for theta_*=1-1/q_*>0,

    int E[(1+|p|+|v|)|e|]dt<=C delta^(theta_*).

Consequently, for a compact-time test, FPT7 implies

    |int E[A T_p f]dt|
      +|int E[A T_p H_f]dt|
       <=C M [sqrt(delta)+delta^(theta_*)].           (FPT8)

For nonzero endpoint tests, the two exact primitives in FPT7 must
be added. FPT5 pays them after a justified physical-time/horizon
average, not at every arbitrarily selected time.

## 4. The CURRENT JMK source posterior meets this test class

Use the actual periodic joint-copy observation

    y=(x+tau v+W_tau) modulo 2R,
    Psi=psi(v+S_tau),       |Psi|=1,

and the literal source moment matrices N_i(t,tau,y). Let Z be the
CURRENT symmetric source optimizer, so 0<=Z<=Id. Keep the original
birth fiber if it is observed. Define the deterministic test functions

    A_Z(t,tau,x,v)=E_copy[Psi^T(Id-2Z(y))Psi],
    B_Z(t,tau,x,v)=E_copy[Psi^T Z(y)^2 Psi].           (FPT9)

Then |A_Z|<=1 and 0<=B_Z<=1. JMK's global periodic floor and
spatial derivative estimates provide polynomial bounds for the
spatial derivatives of Z, with constants independent of the native
individual derivative norms. The physical-time derivative is also
controlled here, since the LITERAL source only depends on the
ordinary spatial marginal:

    partial_t m_i=-div_x j_i,
    j_i=int p mu_i(dp),
    ||partial_t N_i||_infinity
           <=C a_tau^(-d-1) E|p_t|,
    a_tau=tau^(1+1/sigma).                           (FPT10)

This is just the old parent's exact continuity equation. No derivative
of q appears. Differentiating the Sylvester equation, using the JMK
floor, gives a polynomial bound for partial_t Z.

For completeness, a partial_tau bound follows from the same explicit
joint-copy generator. It shifts the copy feature by w and output by
tau w. A paired Taylor expansion uses two bounded feature derivatives
and at most two output derivatives; the complete large tempered rate
is finite. The additional derivative of x+tau v is v dot grad_y.
After integrating the source receiver, E_eta|v|<infinity. Thus
partial_tau N_i and, by the same Sylvester equation, partial_tau Z
have global polynomial bounds as well. This uses only JMK's actual
kernel and finite trigonometric feature expansion, not a hypothetical
relative joint score.

Applying the copy generator once more directly to FPT9, and using
the first two spatial derivatives of Z, proves for some FINITE
structural K,P

    |partial_t A_Z(t,T-t,x,v)|
       <=C tau^(-K)<R>^P (1+|v|),
    |grad_x A_Z|<=C tau^(-K)<R>^P.                  (FPT11)

The same holds for B_Z. The first two velocity derivatives of these
tests are also bounded by a structural polynomial in tau^(-1) and
R, by differentiating the bounded trigonometric feature and the
shift tau v. The bounded natural small second moment, canonical
drift and full large-mark rate then give a polynomial bound for
L_Q A_Z and L_Q B_Z. All bounds are at fixed positive floors and
for the SAME source posterior. For example one may take P=12m
and a sufficiently large K dominating JMK's u_2 and its kernel
time-derivative powers; no sharp exponent is required here.

Therefore FPT8 applies quantitatively to A_Z, B_Z and any fixed
finite list of their smooth bounded algebraic combinations, with
M=C tau_min^(-K)<R>^P. The polynomial native schedule can be made
slower if necessary: choose rho>0 with rho(K+P)<theta_*/2, then
tau_min>=delta^rho and R<=delta^(-rho). This preserves a positive
power of delta. One must not silently use a previously fixed rho
if it fails this new finite list of exponent inequalities.

## 5. The complete folded-loss substitution at the literal source

For a fixed structural C>=1 define the affine clipped-fold loss

    ell_fold=B_Z+A_Z f-C H_f.

At f=I in {0,1}, this is exactly the matrix Brier loss
E_copy |(I Id-Z(y))Psi|^2. It is not required to be nonnegative
away from the bits. Its literal-source expectation obeys

    R_fold,B=R_I,B+D_Z,
    D_Z=E_B[A_Z(f-I)-C H_f],
    |D_Z|<=C' E_B|f-I|.                              (FPT12)

Thus its integrated source difference is O(delta), on the unchanged
source. The positive coarse/fine faces may only be transferred with
the same pointwise or averaged error convention; FPT12 is not a
new uniform pointwise source-fidelity bound.

On the reverse characteristic the exact ordinary-source identity is

    R_fold,B' = T_parent^I + C_B^copy + D_Z',           (FPT13)

where OPJ's original old-parent flux remains

    T_parent^I
      =2 E_(mu tensor eta,copy)
          [(I Id-Z)Psi dot ((p-v) dot grad_y Z)Psi].   (FPT14)

This is an exact identity, not an estimate of its sign. Replacing I
by f in FPT14 changes its integrated value by at most the polynomial
test bound times delta^(theta_*), by FPT5 and the same velocity
moments. The current live field therefore has the SAME leading
old-parent flux. FPT7 supplies the legal field-transport terms when
FPT13 is derived by differentiating ell_fold directly.

For deterministic C1 weights, the D_Z' term has its exact endpoint
primitive and integration-by-parts error -int weight' D_Z. It is
paid if those weights and derivatives obey the prescribed polynomial
test bounds, with endpoint averaging when needed. An unbounded
native A-clock would instead require its explicit A|D_Z| payment;
FPT12 alone does not supply that weighted trace.

## 6. Where the genuine pointwise fold reserve enters

On GSM's good senders before the ORIGINAL box exit, RRP gives for
the original even row, in its full annulus/Tanaka interpretation,

    A_q H_raw<=e_j-c A_W,
    |A_q W|<=e_j+C1 A_W,
    A_W=int |delta_w^2 W|nu(dw),
    A_q=partial_t+v dot grad_x+L_q.                  (FPT15)

Choose C sufficiently large that Cc>C1+1. Since |A_Z|<=1,

    A_Z A_q W-C A_q H_raw>=A_W-C' e_j.               (FPT16)

This is a genuinely favorable FIELD-only contribution. For the raw
loss B_Z+A_Z W-C H_raw the complete product rule is, with
D_q=partial_t-partial_tau+v dot grad_x+L_q,

    D_q ell_raw
       =D_q B_Z+W D_q A_Z+Gamma_q(A_Z,W)
                     +A_Z A_q W-C A_q H_raw.         (FPT17)

There is no raw Gamma(W,W) term in this affine loss. Nevertheless
the mixed term Gamma_q(A_Z,W), the test terms, and every true exit
remain. FPT16 must not be applied outside its original good sender
and box scope.

Two further exact corrections matter for the actual bounded source
loss in Section 5. First, on the natural law,

    A_Q F=A_q F+C_g F,
    C_g F=g^(-1)int q Delta g Delta F nu(dw).          (FPT18)

The field correction is A_Z C_g f-C C_g H_f, and the mixed product
term is Gamma_Q(A_Z,f). Parent estimates such as FPT3 do not bound
these expressions at an independent fresh receiver automatically.

Second, clipping is not harmless for the pointwise reserve. Away
from the clipping levels set a_cl=1_{0<W<1}, s=sign(1/2-W), and
let K_- and K_+ be the nonnegative full jump Bregman terms for
(-W)_+ and (W-1)_+. Concave/convex chain rules give

    A_Z A_q f-C A_q H_f
      =A_Z A_q W-C A_q H_raw
        +(a_cl-1)(A_Z-C s)A_q W
        +(A_Z-C)K_-+(-A_Z-C)K_+.                    (FPT19)

On 0<W<1 the middle correction vanishes, but both clipping
coefficients are nonpositive. Thus the raw favorable contribution
does not imply the same contribution for the clipped loss without
retaining these receiving compensators. At cusp senders use smooth
clipping/fold regularization and the exact nonnegative measures.
No separate finite fresh-source integral of K_+ or K_- is asserted.

## 7. The exact residual commutator, with no hidden product law

For a smooth test phi(t,tau,x,v,I) define the literal product
commutator pairing

    C_B[phi]
       =E_(mu tensor eta)
          [(p-v) dot grad_x phi-L_Q phi].             (FPT20)

The original parent law is conservative, and its velocity generator
does not act on a test independent of p. Hence EXACTLY

    d/dt <B_t,phi(t,T-t)>
        =<B_t,D_Q phi>+C_B[phi],
    D_Q=partial_t-partial_tau+v dot grad_x+L_Q.        (FPT21)

All natural tails and its canonical drift are retained. For nonsmooth
folded losses, first use smooth finite regularizations in FPT21;
the complete signed identity, rather than a separately divergent
fresh term, is the legal object when removing them.

In particular the small-amplitude source corrector

    phi_Z=A_Z(f-I)-C H_f

does NOT automatically have a small C_B pairing. Its full receiver
operator is

    D_Q phi_Z
       =(f-I)D_Q A_Z+Gamma_Q(A_Z,f)
                       +A_Z A_Q f-C A_Q H_f.         (FPT22)

The first term is paid by source fidelity and the polynomial test
bound. The remaining terms contain precisely the receiver field,
ground and clipping contributions in FPT16--19. FPT21 also gives

    C_B[phi_Z]
        =d/dt <B,phi_Z>-<B,D_Q phi_Z>.                (FPT23)

Thus any raw collision reserve spent in D_Q phi_Z appears with the
OPPOSITE sign inside the unresolved product commutator. It cannot
be counted once as a favorable physical term and omitted from the
source. Smallness of the primitive <B,phi_Z>, or the quantitative
old-parent HWT pairing FPT8, is not an independent bound on the
second term of FPT23. Splitting T_p=T_v+(p-v) dot grad_x in FPT7
leaves exactly this fresh transport/collision discrepancy.

This is the complete residual of the proposed folded-profile test.
The pointwise minimizing-row structure has been used explicitly,
but no favorable sign or tight clock for FPT14/FPT20 has been proved.
The common-level receiving exit measures from CLF/JKS can be added
with their exact bounded loss at the exit state; they do not change
the commutator or authorize a surviving-row lower bound.

## 8. Exact sources and provenance

- CPB, **9c264371414cff9e6206dfe9c9abb6c36147c00d**;
  RRP v2, **af4902ae2fb3a7182a5275638cf8fa503bb8298c**;
  GSM v2, **56bc611c05c4d75045a0b37a1f0ff2e354fced1a**;
  FPR, **7c1ff7b4ed5a69584c75f81e158f04698308def3**.
  All complete folded inequalities and their original-box/good-sender
  scopes were read in this calculation.
- NLA v2, **a0b78dd9cf86ae5c47327a3028c7754b878fd8e9**, for the
  exact natural prefix, stopped sharp family, true source, and NLA9.
- HWT, **e0c75d92c3274517b99dfc30d701f093e1a222b4**, and HWT-D,
  **e286419e478b8e17bdb269adf5c67a90d48a060d**, for the inherited
  signed transport principle and its fixed-floor scope.
- JMK26 v1, **f3a922b215c404ab35fd4a441ea00b07f0941200**;
  OPJ26 v1, **36e00215160bb55da97a55693c30b985670bebc5**;
  CLF26 v2, **6f65e33509a6873d008e67857737e565f2413e71**.

The parent requested the same folded-profile/JMK test after the finite
stencil calculation. The scoped addition is the quantitative legal
old-parent test class and the explicit affine-fold/correction ledger.
It is not a new unconditional fresh trace or target theorem. A separate
written audit is required before checked status.

Version 2 preserves v1 and separates the unweighted spatial test
derivative from the linearly velocity-weighted time derivative in
FPT6/FPT11. This makes the stated q_*>1 moment argument literal;
no mixed parent/receiver moment has been assumed.
