# The exact native Brier current and its scale-free live-source payment

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **NBC32**, version 1.
Status: auxiliary exact algebra and same-law source estimate; independent
audit requested. The signed coefficient/label covariance current remains
uncontrolled over a native positive-time strip.

## 1. Native law, live label and prior work

Let Z_t=(X_t,V_t) be an actual kinetic law, X'=V, with full increment-even
row `ell<=k(t,z,w)<=L`, and let F_t in [0,1] be a live label on that SAME
filtered law. Its semimartingale decomposition is

    dF=dB+dM,
    B continuous predictable of finite variation,
    M purely discontinuous,
    E TV(B;[0,T])+E[M]_T <= Delta.                     (NBC1)

At an actual mark w write D_F for the genuine receiving increment of F.
The compensated jump-square identity reads

    E[M]_T=E int_0^T int k(t,Z_(t-),w) D_F(t,w)^2 nu(dw)dt.

The increment may depend on the full sending history, not only Z_t.
This accommodates a label stopped at its honest domain exit while the
phase law continues. The true exit jump is included; afterward D_F=0.

CPB v2, blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`, with audit
`790be0c49ec3f659b2bcf76c9f001b2d94eb2b86`, supplies exactly (NBC1)
for the stopped clip of the ORIGINAL W_j on its common folded law,
with `Delta<=C_T alpha+o_j(1)`. It also separately pays the original
absolute material derivative and full paired curvature. ROR, blob
`e1d7c45d9de47a7899638bd64c6e40d005e209c3`, is an earlier original-
coefficient martingale route to the near-bit bracket. No envelope or
contact projection is needed for the calculation below.

The product identity with Gamma is already CTP11, source
`683475ca7ed9fd1d5e7433afd457e4116e866789`. MSC28, source
`11039302ef68962f96bc3bb8fcdb0cf55f3c1155`, audit
`8ef9ec4087b449c59dfbaafc48a58f577592f68a`, already proves same-prior,
full-mark live-source absorption for a regularized power of variance
under Gaussian observation. Here we record its elementary unregularized
Brier counterpart for the actual TAF32 observer, and identify the exact
remaining signed term. This is not a first source-absorption claim.

## 2. Exact moment source, with every receiver retained

Let mu_t be the phase marginal and mu_t^F the signed first-label moment
(in fact positive since F>=0). For every admissible smooth compact test
phi the ordinary product formula gives

    d E[F_t phi(t,Z_t)]
       =E[F_(t-) (T+L_k)phi(t,Z_(t-))]dt
         +E[phi(t,Z_t)dB_t]
         +E int k D_F Delta_w phi(t,Z_(t-)) nu(dw)dt.   (NBC2)

The last term is the genuine jump product. Thus mu^F solves the SAME
common forward equation as mu, with the additional source whose weak
action is

    S_F(phi)=E int phi(t,Z_t)dB_t
        +E int dt int k D_F Delta_w phi(t,Z_(t-))nu(dw).
                                                               (NBC3)

There is no derivative of F at an independently copied receiver.
At the fixed classical native stage the formula is justified by ordinary
localization; (NBC1) pays its jump product against a finite actual test
energy. A genuine stopped label need not remain a function of the current
un-stopped phase, which is why (NBC3) is written on the actual histories.

## 3. Observed Brier current, before bounding the native source

Fix a symmetric probability observation kernel K_h. Define

    P=K_h*mu,      Q=K_h*mu^F,      u=Q/P in [0,1],
    V=int Q^2/P,   R=E F^2-V.

R is the true posterior conditional variance, averaged over the output.
For 0<a<ell set

    N_w=K_h*((k_w-a)mu)=P b_w,
    Q_w=K_h*((k_w-a)mu^F),
    e_w=Q_w/P-b_w u.                                  (NBC4)

The covariance e_w is the posterior covariance between the residual
coefficient and the live label. At one physical mark write primes for
the TRUE output shift `(x,v)->(x,v+w)`. For Phi(P,Q)=Q^2/P,

    grad Phi=(-u^2,2u),
    Delta gradPhi=(- (u'+u)Delta u, 2 Delta u).

Using `Q_w=P b_w u+P e_w`, direct multiplication gives the exact physical
current for V:

    J_phys=-D_b-C_cov,
    D_b=(1/2)int nu(dw) int (P'b'_w+P b_w)(Delta_w u)^2,
    C_cov=int nu(dw) int Delta_w u Delta_w(P e_w).      (NBC5)

Indeed `2 Delta(Pbu)-(u'+u)Delta(Pb)=(P'b'+Pb)Delta u`.
All quantities in (NBC5) use the same original mark w, the same actual
prior and the same observation. Neither coefficient derivatives nor
an independently averaged mark have replaced this diagonal.

For an even row, a change of variable and w reversal give equivalently

    D_b=int nu(dw) int N_w(y)(Delta_w u(y))^2 dy>=0.   (NBC6)

The covariance term has no fixed sign. The coefficient-only defect in
TAF32 is not the same object and is unnecessary in (NBC5).

## 4. The complete live-label correction is paid without a copy score

Put `G_h(z)=int K_h(y-z)u(y)dy`. Then 0<=G_h<=1. The first-label
source in (NBC3) contributes `2 S_F(G_h)` to dV. The total second-label
moment has exact evolution

    d E F^2=2 E[F_(t-)dB_t]+E int k D_F^2 nu(dw)dt.

Consequently the COMPLETE additional term in the physical evolution of
R is the signed measure

    N_live=2 E[(F-G_h(Z))dB]
       +E int k [D_F^2-2D_F Delta_w G_h(Z)]nu(dw)dt.  (NBC7)

This combines the favorable actual square and the mixed jump source;
neither is thrown away before the identity is formed. Its full finite-
variation contribution is at most `2 E TV(B)` in absolute value.

For the jump part, Jensen on the SAME observation kernel gives

    (Delta_w G_h(z))^2
           <=int K_h(y-z)(Delta_w u(y))^2dy.

Since `k/(k-a)<=ell/(ell-a)=:c_a`, averaging against the actual full
sending measure, including all labels, proves

    E int k (Delta_w G_h(Z))^2 nu(dw)
                   <=c_a D_b.                         (NBC8)

The bracketed source may be supported only on live histories; discarding
that restriction only increases the nonnegative right side. Therefore,
for any eta>0 and any physical time interval,

    |N_live|(tested by a common nonnegative time weight)
       <= eta int D_b dt
          +2 E TV(B)
          +(1+c_a/eta) E[M]_T,                        (NBC9)

where the B and bracket terms carry that same time weight when one is
present. More precisely (NBC9) bounds the absolute total contribution
after integration, and each signed native-source integral separately
obeys the displayed Young bound; it does not identify a pointwise density
for dB. Constants are independent of h, the observation floor and the
number of physical marks. The test energy in (NBC8) is EXACTLY a reserve
already present in (NBC5).

This is a payment by the original live native bracket and variation.
At the CPB stages it is O(alpha)+o_j(1), with eta fixed, and no derivative
norm of W_j or inverse copy scale. Over an auxiliary-age interval the
native term costs only the integral of the chosen age weight. An
unintegrable age weight still requires a separate argument.

## 5. Insert the triangular observer without changing the law

Now take TAF32 v1, blob `88b7ad126f2be716c60122ff614419979e816454`:

    M_h=a int_(-h)^0 (1+s/h)^m (D_s)_*nu ds,
    C_h-A_h=(m/h)M_h.

For the convex pair potential Phi=Q^2/P, define the nonnegative
same-prior dissipation D_M as TAF13. Its explicit Brier integrand is
`(P(y+e)+P(y))(u(y+e)-u(y))^2/2`. Since EF^2 has no auxiliary-age
dependence, TAF20 and (NBC5)--(NBC7) give

    (partial_t-partial_h)R
       =(m/h)D_(M_h)+D_b+C_cov+N_live.                (NBC10)

Thus, after integrating native source measures,

    (partial_t-partial_h)R
       >=(m/h)D_(M_h)+(1-eta)D_b+C_cov
                   -[2 d E TV(B)+(1+c_a/eta)d E[M]]. (NBC11)

The interpretation of (NBC10)--(NBC11) is the same as TAF's integrated
balance: first finite symmetric mark annuli and legitimate spatial test
cutoffs, then the full-tail passage under absolute integrability or with
the signed cutoff-current limit retained. Any transport boundary current
from a compact spatial cutoff is an additional literal term. (NBC9)
is independent of that boundary issue; it does not assert its disappearance.
In particular this note supplies no unproved global Lp bound or phase
density for the rough native law.

For an immutable bit I, B=M=0 and the same identity has no live source.
For the native F with `sup_t E|F_t-I|<=Delta`, the two observed risks obey

    |R_F(t,h)-R_I(t,h)|<=4 Delta                      (NBC12)

at every h, by contraction of conditional expectation and the bounded
square identity. At each fixed classical j, the actual stopped estimator
also gives `limsup_(h downarrow0)R_F(t,h)<=P(tau_j<=t)`, as in CPB13.
Neither fact supplies a rate uniform in j for a varying fine floor.

## 6. Exact boundary of the remaining obligation

All newly displayed native source terms are paid. The needed remaining
estimate is a lower bound on the SIGNED full physical current C_cov in
(NBC5), combined with the positive D_b and own-observer dissipation,
on the genuine physical history and with the rectangle's entrance,
terminal, fine and exit faces retained. A generic coefficient potential
cannot be inserted here: MEB32's mark-entry example, and the actual
diagonal calibration, retain infinitely many critical physical channels.

Nor can C_cov be bounded pointwise by the native bracket or fold height.
MSC28 section 7 already explains the snapshot obstruction: a spatial
label can be constant on each of two observed source slices, have zero
velocity increments and a vanishing chosen material jet at that instant,
while a signed frozen coefficient current persists. Its failure to
maintain the same small native work over a full time strip is precisely
the temporal resource still to use.

QSD v1, blob `b2a3a73f191efa766fc21411a36ad74e2e478f8c`, with root
audit `0b62b8ea3c2f2ae01c5835f5b5494e276e2f3976`, already cancels a
full row-difference square using the native harmonic/Bellman identities,
leaving an uncolored adjoint action on a nonnegative square. NBC5 is
the posterior form of the same remaining type of issue, not evidence
that uncolored occupation is invariant under a physical shift.
BPF, blob `36bbd00ea2d52419a69c013eb4575ab9efbee323`, audit
`5d12b9307b6a919f3f3b2d059b2777b3b8e95314`, also rules out assigning
a free small density-exponent factor to coefficient/bit polarization.

The union-envelope construction NUI32 supplies original curvature at
TRUE CONTACTS. That fact alone does not imply (NBC1) for a center label
obtained by evaluating W_j at repeatedly reselected contacts. Such a
replacement requires its own live-label drift, bracket and complete
receiving-gap ledger. This note uses the actual original CPB/ROR native
labels throughout, avoiding that unproved contact-to-center transfer.
