# Observing large jumps restores polynomial density but loses the uniform current

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **LHP**, version 4.
Status: auxiliary construction and conditional current reduction.
The remaining native small-jump current is not estimated here.

CPF showed precisely why compact parent positions would repair JBP's
polynomial fine gate, but CPB supplies only growing boxes. There is a
different actual-path construction that gives determinate polynomial
moments: reveal the finitely many large jumps and subtract their known
ballistic contributions. This retains every physical jump. It trades
JBP's approximation gate for a small-jump current gate; its large
receiving form cannot be reused after making those jumps observable.

## 1. Exact original-path realization and a legal birth thinning

Use NLA version 2,
`../../2026-11-13-continuation/notes/
natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
Its natural law Q^g is the exact bounded-density transformation of
the unchanged original first-product descendants. All actual paths,
all exits, all later marks and the original immutable bit are retained.
No new continuation is chosen at a later time.

At a fixed classical stage its full velocity generator is

    L^g f=b^g(t,x,v).grad_v f
       +int_[|w|<=1] [f(v+w)-f(v)-w.grad_v f(v)]
                      q(t,x,v,w) g(v+w)/g(v) nu(dw)
       +int_[|w|>1] [f(v+w)-f(v)]
                      q(t,x,v,w) g(v+w)/g(v) nu(dw).
                                                               (LHP1)

Here g is NLA's original Student ground. Its canonical b^g is kept.
NLA proves, with structural constants,

    |b^g|<=C,
    c<=q(t,x,v,w)g(v+w)/g(v)<=C,        |w|<=1,
    r_lg(t,x,v):=int_[|w|>1]q g(v+w)/g(v)nu(dw)<=C.  (LHP2)

The full large-mark kernel is not pointwise bounded in w,v by the
original kernel; only its actual total rate is used below.

First choose the fixed compact ball K_x and common birth strip [a,b]
using the STRONGER time-by-time native source premise

    m_i(ds,K_x)=m_(s,i)(K_x)ds,
    m_(s,i)(K_x)>=m_*>0,       i=0,1, a.e. s in [a,b]. (LHP2b)

This premise is DCA Section 1, blob
`e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646`, together with its uniform
spatial moment input. Its explicit first-source derivation is FPC7
and the paragraph immediately following it in
`../../2026-11-09-signed-current/notes/
first_product_source_cohort_native_ledger.md`, blob
`df7c59b45683c4dee3b570780eceb1469e283adc`. A uniform positive color
mass and uniform spatial p-moment, p>0, leave at least half that mass
in one fixed ball, separately at almost every s. For NLA's natural
product source the same direct compact prebirth/survival argument
is spelled out in Section 2 of the NCM audit
`../audits/alternate_audit_native_compact_color_mass.md`: the stable
maximal bound retains a fixed fraction of EACH initial tag on one
compact through the prebirth horizon, g has a positive minimum there,
and the bounded first-source rate loses at most its bound times the
chosen short strip. The allowed prebirth gray/box gate loses only
O(alpha)+o_j(1) in the prescribed native order. Enlarging K_x and
shortening the structural strip if necessary gives (LHP2b).

NCM1 itself, blob `31486bd63d25acf9b11c776f089dc4fd977e7c5e`, records
only the integrated consequence. That weaker integrated statement
alone would NOT prove the time-dependent source floor in Section 5:
the two colors could otherwise occupy disjoint birth-time sets.

Now apply the CAUSAL gate S in [a,b], X_S in K_x to the literal
first births. This gate depends only
on information available at birth, and it does not condition on
later survival or alter any future physical transition. Since it
does not depend on the receiving velocity, the product receiver
remains exactly eta. All nonnegative native error/work bounds pass
to this subpopulation by domination.

NLA's first product receiver eta is positive and has Student tails.
Choose a fixed positive probability density r_e(v)=c_e exp(-<v>).
There exists gamma>0 such that gamma r_e<=eta pointwise. At the
ONE genuine first product birth accept a particle with independent
probability gamma r_e(V_S)/eta(V_S). This is a bounded thinning at
the actual birth, independent of its color and position after
conditioning on the birth velocity. Its retained first receiver is
exactly gamma r_e(v)dv. Both positive source-color masses are
multiplied by the same fixed gamma. All later continuations remain
the same Q^g paths. Every nonnegative native fidelity or work bound
passes to this subpopulation by domination.

The resulting literal source is exactly

    B_i^ret(dS,dX,dv)
      =1_{S in [a,b], X in K_x} gamma r_e(v)
                                     m_i(dS,dX)dv.    (LHP2a)

Both restrictions are at this ONE birth. The entire subsequent
Q^g continuation, including every later physical mark, is retained.

Keep original birth S latent. The construction below does not require
revealing it. The initial source position is compact because of the
explicit gate just imposed; it is NOT assumed compact at later ages.

## 2. The actual large-jump record and corrected coordinates

For each descendant retain the finite list

    H_t=((R_k,w_k): S<R_k<=t, |w_k|>1)

of its ACTUAL postbirth large jumps, with their actual times and
increments. LHP2 bounds their count by a dominating finite-rate
Poisson proposal count on every fixed time strip. Define

    L_t=sum_[R_k<=t] w_k,
    A_t=sum_[R_k<=t] (t-R_k)w_k,
    V_t^o=V_t-L_t,      X_t^o=X_t-A_t.              (LHP3)

These are identities on the same sample path. In particular

    dX_t^o=V_t^o dt,
    dV_t^o=b^g(t,X_t,V_t)dt+dM_t^sm,               (LHP4)

where M^sm is the original compensated |w|<=1 jump martingale.
Its marks have magnitude at most one and its predictable row is
the actual row in LHP1. The coefficients may depend on the whole
actual state and hence on the record; no independence is asserted.

At one fixed T, tau=T-t, and fixed epsilon>0, take the same independent
Y with positive exponential-tail density and Z standard Gaussian as
in JBP. Observe

    F^o=X_t^o+tau V_t^o+epsilon Z,
    D^o=V_t^o-Y,
    O=(H_t,F^o,D^o).                                (LHP5)

No endpoint or output ground is inserted into this finite Q^g law.
Conditional on H_t, the original ballistic observation is exactly

    X_t+tau V_t+epsilon Z
       =F^o+C_T(H_t),
    C_T(H_t)=sum_[R_k<=t](T-R_k)w_k.                (LHP6)

Thus the original native fine classifier is available from O by a
known shift. Revealing H and D can only decrease its unrestricted
Bayes risk. The record is not substituted for the actual dynamics.

A small jump w changes (F^o,D^o) by (tau w,w), with H unchanged.
A large jump changes the record by appending (t,w), while F^o and
D^o are EXACTLY unchanged. Between jumps the usual characteristic
transport cancellation holds for F^o. These distinct transitions
must be used in the current; they cannot both be treated as JBP5.

## 3. Uniform exponential moments of the corrected observations

The source receiver r_e has a positive exponential moment. LHP2--4
give exponential moments for the corrected phase uniformly over
the original smooth rows and classical indices on fixed strips.
Here is a direct verification that requires no independence of
increments from the starting velocity.

For a fixed terminal t and vectors xi,eta, use the exponential test

    exp(xi.X_s^o+[eta+(t-s)xi].V_s^o).

Its explicit time derivative cancels its X^o transport. Write
theta_s=eta+(t-s)xi. The remaining generator divided by the test is

    theta_s.b^g
       +int_[|w|<=1](exp(theta_s.w)-1-theta_s.w)
                        q^g(t,X_s,V_s,w)nu(dw),

whose upper bound is C_(H,xi,eta) by LHP2 and the finite small-mark
second moment. Exponential localization followed by the positive
supermartingale bound therefore yields

    E exp(xi.X_t^o+eta.V_t^o)
       <=C_(H,xi,eta)
          E exp(xi.X_S+[eta+(t-S)xi].V_S).           (LHP7)

Choose |eta|+H|xi| smaller than a fixed exponential-moment radius
of r_e. The right side is uniformly finite because X_S is compact
and the finite source mass is bounded. A sum over the finitely many
coordinate sign choices yields

    E exp(c_H[|X_t^o|+|V_t^o|])<=C_H.              (LHP8)

The same conclusion holds for the accumulated first-birth measure,
integrating the exact estimates from each original S. With tau<=H,
epsilon<=1 and the full independent Y,Z laws, it follows that

    E exp(c_H[|F^o|+|D^o|])<=C_H.                   (LHP9)

This does not give exponential moments for X_t or V_t themselves.
Their entire heavy contribution is still present in the observed
large-jump record.

## 4. Conditional polynomials are now dense

Let P_N denote polynomials in the 2d real coordinates (F^o,D^o) of
total degree at most N, with arbitrary measurable coefficients in
H. Let E_N be the homogeneous least-squares risk for I in this
space, at the same fixed t,T,epsilon. The finite moment Gram matrix
is positive definite for almost every nonzero history fiber: the
independent positive Gaussian and Y densities make the conditional
observation density positive everywhere. Its inverse gives a
measurable coefficient vector. In particular

    0<=E_N<=M_t(1)/4,       E_(N+1)<=E_N.            (LHP10)

Disintegration of LHP9 shows that almost every history-conditional
observation measure has a positive exponential moment. Polynomials
are dense in L2 of each such measure. One elementary proof is to
let a square-integrable function be orthogonal to every polynomial.
Its signed product with that measure has an exponential total-
variation moment by Cauchy--Schwarz. Its Fourier transform is
analytic in a strip, and every derivative at zero vanishes. Its
power series and then continuation along the real axes make the
transform zero everywhere. Convolution with Gaussian approximate
identities, or ordinary Fourier uniqueness, makes the signed measure
zero. Thus the orthogonal function is zero.

Conditional projection and dominated convergence using LHP10 give

    E_N downarrow B(I | H,F^o,D^o).                 (LHP11)

This is actual polynomial density, not an assumption that the
original soft-ground JBP law is moment determinate.

The unchanged fine classifier and LHP6 give the original constant
logarithmic fine budget for the right side of LHP11. A positive
displacement moment under Q^g is enough: it follows either from
the established native natural-law moment or from NLA's bounded
whole-prefix density relative to the original full stable law,
using any positive moment smaller than the physical stable order.
The first-birth thinning does not increase a nonnegative error.
The fixed-alpha, fixed-minimum-floor, classical/true-exit order is
the same as in LFB; no floor is chosen after a derivative norm.

## 5. Positive source floor and the finite large-record cost

At every literal first birth the new record H is empty. The source
observation density conditional on its compact spatial coordinate x
is exactly

    tau^(-d) E_Z[
      r_e((f-x-epsilon Z)/tau)
      rho((f-x-epsilon Z)/tau-d')],                 (LHP12)

up to the fixed retained mass gamma. On compact x,f,d' and the
buffered coarse source-age strip this has a structural positive
lower bound by restricting |Z|<=1. Both colors retain structural
source masses at the SAME physical birth time by (LHP2b). Thus the
literal source loss of EVERY polynomial
predictor, including history-dependent coefficients, has the same
positive coarse lower bound. Its source history is always the
same empty history; no mark can encode the color at that instant.

For a fixed degree, work on each existing history fiber between its
last large mark and the next one. Its actual small process is killed
at r_lg, and every incoming longer history carries a NONNEGATIVE
minimized polynomial risk. Consequently its contribution to the
reverse-time upper current is at most

    E r_lg(t,X,V)(I-p_N(H,F^o,D^o))^2<=C E_N.       (LHP13)

This inequality needs only the actual bounded total rate in LHP2.
No pointwise ratio bound for the full natural large row is used.
At a new history boundary the incoming term is its own nonnegative
least-squares birth risk; one must not assign it the old history's
predictor or use a nonexistent overlap between those fibers.

Here is a uniform-in-history fixed-degree domination for that
calculation. Freeze a physical phase and history. As a function of
the independent auxiliary variables (Z,Y), the residual

    I-p_N(H,X^o+tau V^o+epsilon Z,V^o-Y)

is a polynomial of total degree at most N. On this finite-dimensional
polynomial space the L2(Gamma times rho) norm is positive definite.
Each first or second derivative and each translation in a fixed
compact set is a bounded operator on that space. Compactness of
the translation set gives a common bound for its operator norms.
After the displayed change of variables, a physical increment w
acts by (Z,Y)->(Z+tau w/epsilon,Y-w). For tau<=H, epsilon fixed
positive, and |w|<=1, the resulting first and second physical
derivative bounds therefore have constants C_(N,epsilon,H),
INDEPENDENT of the phase center and of the history coefficients.

For the square of the residual, Cauchy--Schwarz bounds each first
or second derivative integral by C_(N,epsilon,H) times the residual's
own squared L2 norm. Taylor's formula with its complete second-
derivative remainder, followed by the bounded compensated small
row and the bounded canonical drift in LHP2, consequently gives

    E_aux |L_(small,Q^g)^V (I-p_N)^2|
       <=C_(N,epsilon,H) E_aux (I-p_N)^2.             (LHP13a)

The displayed domination follows by applying the derivative integral
bounds to the compensated small integral before its absolute value.
No derivative of the physical coefficient is taken. Integrating
over the full actual phase/history measure proves global absolute
integrability of the small current. This avoids assuming uniformly
bounded conditional Gram inverses or coefficients. The constant is
only a FIXED-DEGREE bound and is not uniform in N.

Finite-history, finite-moment, positive-Gram localization can now be
removed using this domination. Each NEW history's minimized incoming
risk is nonnegative and at most one quarter of its incoming mass.
Those masses and their observation moments are integrable by
r_lg<=C and LHP9. The literal first-birth loss is retained at the
existing empty history. One obtains the integrated upper ledger

    dE_N <= [J_(N,sm)+C E_N]dtau-S_N dtau,           (LHP14)

with the true first-birth source S_N retained. In this display

    J_(N,sm)=E[-L_(small,Q^g)^V
                  (I-p_N(H,F^o,D^o))^2],           (LHP15)

and the small generator includes b^g, the compensated full
|w|<=1 row, and shifts (F^o,D^o)->(F^o+tau w,D^o+w).
The physical coefficients are evaluated at the ORIGINAL actual
(X,V), equivalently at their record-dependent corrected values.
Transport has canceled, and the birth/source faces are not omitted.
Equations LHP14--15 are an upper-current reduction, not a bound
for J_(N,sm).

If one had a native integrated bound J_(N,sm)<=C_1 E_N plus a
vanishing native error uniformly in N, the source floor and zero
original initial face would give a positive fine lower bound for
all N. Taking N to infinity by LHP11 at each fixed classical stage
would then conflict with the unchanged constant fine budget.
The needed small-current estimate is OPEN.

## 6. Why JBP's uniform pointwise inequality does not transfer

The favorable large receiving form in SPC/JBP is no longer present
in LHP15. Those jumps leave the corrected polynomial coordinates
fixed and instead update the observed history. A uniform pointwise
degree-independent small-current inequality is false even before
any heterogeneous coefficient complication.

In d=1 at v=0, take I=0 and the polynomial

    p_n(v)=(1-v^2)^n.

Its squared residual is one at zero, its first derivative there is
zero, and it lies between zero and one on |v|<=1. For every small
row bounded below by c nu, the canonical drift vanishes on this
test at zero and

    -L_sm(p_n^2)(0)
       >=c integral_[n^(-1/2)<=|w|<=2n^(-1/2)]
                   [1-(1-w^2)^(2n)]nu(dw)
       >=c' n^(sigma/2).                            (LHP16)

Use n>=4 and (1-w^2)^(2n)<=exp(-2nw^2)<=exp(-2).
The same example extends to higher d by depending on one coordinate
and integrating over a fixed rescaled conical mark box. It also
persists with a radial soft ground multiplying p_n^2. Hence no
pointwise bound J_sm<=C|I-p|^2 with C independent of the polynomial
degree can be imported from the complete JBP current. Retained
nonnegative small squares would only make that proposed upper bound
stronger, so they do not repair this counterexample.

The example is a pointwise algebraic obstruction, not a native
population/field counterexample. A genuinely integrated estimate
using the synchronized native field and its work remains possible
and is exactly the remaining obligation in LHP14.

The useful new facts are the literal finite-record construction,
uniform corrected exponential moments, conditional polynomial
density, positive original source floor, and finite large-record
cost. The construction does not supply a degree-independent native
small-jump current, and it does not resolve the target.

Version notes: frozen v1, blob
`db7d7d6772bfa2b2db27b634c5fd22aca06db9e1`, is preserved in
`../versions/lag_observing_large_jumps_v1.md`. Root's audit requested
an explicit global domination because a conditional Gram inverse
need not be bounded over all histories. Version 2 adds LHP13a,
proved through the fixed auxiliary-noise polynomial space. This
repairs that legality argument; it supplies no uniform-degree
current estimate.

Frozen v2, blob `0bc3c040b4d91832c6821803db492a7374f9ed27`, is preserved
in `../versions/lag_observing_large_jumps_v2.md`. The alternate worker
correctly required the compact birth-position restriction to be made
explicit: the entire native first-source population need not have
compact birth positions. Version 3 adds the causal NCM1 compact
birth gate before the velocity thinning. This supplies the exact
initial exponential-moment premise used in LHP7--9, while preserving
positive source colors, the product receiver, and all future paths.

Frozen v3, blob `47f27f763fd1cfae249dba6c43cf58dc963b0416`, is preserved
in `../versions/lag_observing_large_jumps_v3.md`. While deriving the
padded-proposal source ledger, the author noticed that the Section 5
source floor needs color mass at the SAME physical birth time. Version
3 cited only NCM1's integrated display. Version 4 explicitly retains
and binds the stronger already inherited DCA/FPC time-by-time mass and
moment input, with the direct native verification in the NCM audit.
No source floor is inferred from integrated color balance alone.
The prior v3 audit remains attached to the preserved v3 bytes; this
source-interface clarification requires its own review.
