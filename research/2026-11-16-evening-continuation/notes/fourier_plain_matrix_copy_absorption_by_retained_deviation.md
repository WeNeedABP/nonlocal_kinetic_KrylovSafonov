# The plain matrix copy is paid by retained deviation and a short-age error

Date: 2026-11-17 UTC. Author: `/root/fourier_contrast`.
Identifier: **MCP26**, version 1.
Status: complete same-population auxiliary estimate; independent audit
required. The actual physical covariance and signed source remain open.

This controls the PLAIN copy term in NCM26 at its CURRENT immutable
symmetric predictor. No product posterior is fitted. The proof keeps
the full true product source, every actual postbirth mark, and the
seeded recent population. It uses an equal-intensity decomposition
of the already chosen independent copy only as an identity in its law.

## 1. Precise setting and statement

Use the exact NLA/HVR ordinary tagged natural population mu_c, its
literal product source B_(i,c)=m_(i,c) tensor eta, and seeded recent
population

    nu_(h,i,c)=exp(-c/h)mu_(i,c)
       +int_0^c h^(-1)exp(-u/h)
                     (Q^g_(c-u,c))^*B_(i,c-u)du.         (MCP1)

The original birth record S remains observed and all norms below
sum the two colors and integrate its unchanged measure. The
source age h is constant along a characteristic, and
0<h<=tau<=1. Coarse age c=0 is allowed.

Let psi be either NCM's fixed normalized coordinate-cone feature
or TCM's fixed normalized trigonometric feature. More generally
the argument uses a fixed positive semidefinite matrix feature G
with bounded value and first two derivatives, together with

    int |v| eta(v)||DG(v)||_tr dv<infinity.              (MCP2)

Both declared features satisfy this. Put G=psi psi^T in the risk
application, so 0<=G<=I and Tr G<=1.

The copy has its original fixed coefficient A0>0 and Lévy density
A0 ell(w)nu(dw), ell(w)=<w>^(-d-sigma). Its ballistic density
k_(A0,tau) is the exact TBC law. Define its output generator

    L_(A0,tau)F(y)
      =PV int A0 ell(w)[F(y+tau w)-F(y)]nu(dw).          (MCP3)

Let M_i(y) and N_i(y) be the recent and literal product moment
densities using G(v)k_(A0,tau)(y-x-tau v). Let P_i and R_i be
their corresponding SCALAR output densities. Let W be the
CURRENT symmetric minimizer of the pair M_i. Define

    Tcal=int [P0 Tr(W^2)+P1 Tr((I-W)^2)]dy,

    Ccal_plain=int int A0 ell(w)
       Tr[(W(y+tau w)-W(y)) M(y)
                         (W(y+tau w)-W(y))]nu(dw)dy.    (MCP4)

Then

    BOX:
    Ccal_plain<=C_G A0 Tcal+C(A0,G)h/tau^2.             (MCP5)

Here C_G is independent of A0. The error constant can depend on
the fixed positive A0; no uniform claim is made as A0 decreases
to zero. Constants contain no classical row derivative norm.

Consequently, if NCM's feature injection has coefficient c_a>0,
choose A0 ONCE, before h, observation floors and native limits,
small enough that C_G A0<=c_a/2 and all earlier copy lower-channel
requirements hold. Then

    -c_a Tcal+Ccal_plain
              <=-(c_a/2)Tcal+C(A0,G)h/tau^2.            (MCP6)

For a prescribed larger A0, MCP5 still holds; only this absorption
requires the displayed additional smallness choice. No physical
coefficient or actual population is altered.

## 2. A bounded-feature version of the exact BSC short-leg estimate

For any fixed copy coefficient B>0, let H_(tau,B)^G map a phase
measure to its matrix output

    H_(tau,B)^G mu(y)
       =int G(v)k_(B,tau)(y-x-tau v)mu(dx,dv).

For an actual natural leg [s,c], u=c-s<=tau, put
b_r=c+tau-r. Its weighted free focal output is

    G(V_s) k_(B,tau)(y-X_s-(tau+u)V_s).

The matrix-valued Dynkin test is
G(v)k_(B,tau)(y-x-b_rv), paired with any bounded matrix-valued
test in y. As in BSC, its time/transport derivatives cancel
before expectation.

Write ell_r=b_r/a_tau; then ell_r is comparable to
tau^(-1/sigma), with upper bound 2tau^(-1/sigma). The TBC
first/second L1 derivative bounds have constants depending
only on fixed B. On |w|<=1, the matrix second difference
has L1 trace norm bounded by a constant times

    min(1,ell_r^2 |w|^2)
       +|w|min(1,ell_r|w|)+|w|^2
       <=C min(1,ell_r^2|w|^2).                       (MCP7)

The first term is the copied kernel difference; the other
terms are the cross with DG and the pure D^2G term. The
first difference has norm at most C min(1,ell_r|w|).

The natural small even row is bounded, and its odd part is
O(|w|), including the exact canonical drift. Pairing the
ORIGINAL even row therefore gives total small-mark norm
at most C(B,G)/tau, exactly as in BSC8--10. The complete
natural large-mark rate is uniformly finite; bounded G
pays its contribution. Every receiving tail is retained.

After actual-path localization and symmetric mark cutoff
removal, Dynkin and duality give

    ||H_(tau,B)^G[(Q^g_(s,c))^*delta_z]
      -G(v)k_(B,tau)(.-x-(tau+u)v)||_(L1,tr)
                          <=C(B,G)u/tau.              (MCP8)

This is uniform in the actual starting state and time. It
requires no differentiability of the physical row and no
phase transition density.

## 3. The actual weighted recent/source discrepancy

Set H(v)=eta(v)G(v) and H_b(y)=b^(-d)H(y/b). The fixed
Student receiver and MCP2 imply

    ||D H_b||_(L1,tr)<=C_G/b,
    ||H_(tau+u)-H_tau||_(L1,tr)<=C_G u/tau
                          for 0<=u<=tau.               (MCP9)

For the second bound,
||partial_b H_b||_1=b^(-1)int||dH+v.DH||_tr.
The term with DG is exactly MCP2. For the trigonometric feature
it is finite because eta has a first moment:
its tail exponent is 2(d+sigma), and d+2sigma>1.
The coordinate chart has still better derivative decay.

The ordinary actual natural law has a uniform first velocity
moment. This is BSC12; directly NLA7 bounds it by a constant
times sup_v |v|g(v), which is finite because d+sigma>1.
Consequently the SAME tagged path coupling gives
E|X_c-X_(c-u)|<=Cu. Convolution with H_tau and the independent
copy, followed by MCP9, gives the weighted counterpart of BSC13.

Combining this with MCP8 and the dilation comparison proves

    ||H_(tau,B)^G[(Q^g_(c-u,c))^*B_(i,c-u)]
                       -H_(tau,B)^G B_(i,c)||
       <=C(B,G)min(1,u/tau),                           (MCP10)

after summing colors and original birth fibers. For u>tau use
the finite total mass and bounded G. Because mu_0=B_0, the
same bound with u=c applies to the seed mu_c.

Integrating MCP10 against the ACTUAL exponential age mixture
MCP1, including its seed, therefore gives

    ||H_(tau,B)^G nu_h-H_(tau,B)^G B_c||_(col,L1,tr)
                         <=C(B,G)h/tau.               (MCP11)

This is the weighted extension of BSC17. Its proof preserves
the true source m_c and does not replace it by the spatial
marginal of nu_h. It does not reveal the later reset age.

Taking G=1 also recovers

    sum_i ||P_i-R_i||_1<=C(A0)h/tau.                   (MCP12)

## 4. An exact equal-intensity copy split pays the generator defect

Split the original Lévy intensity A0 ell nu into two independent
copies of intensity (A0/2)ell nu. Their ballistic sums give the
exact convolution identity

    k_(A0,tau)=k_(A0/2,tau)*k_(A0/2,tau).               (MCP13)

Let tilde M_i and tilde N_i denote the same actual/source moment
outputs, with the same ballistic slope tau and G, but using only
one half-copy density. Then

    M_i-N_i=(tilde M_i-tilde N_i)*k_(A0/2,tau).

The half-copy is only a proof decomposition of the fixed auxiliary
noise; neither the actual kinetic law nor the final observation
is replaced.

TBC13 and its first/second L1 score proof give

    ||L_(A0,tau)k_(A0/2,tau)||_1
       =2||partial_tau k_(A0/2,tau)||_1
       <=C(A0)/tau.                                    (MCP14)

Equivalently integrate the paired kernel second difference with
the bound min(1,|w|^2 tau^(-2/sigma)) against the full ell nu.
The equality concerns the density of the half-intensity copy;
it does not differentiate a varying phase population.

Apply MCP11 with B=A0/2 and use the convolution inequality in
the finite-dimensional trace norm. This proves

    BOX:
    sum_i ||L_(A0,tau)(M_i-N_i)||_(L1,tr)
                         <=C(A0,G)h/tau^2.             (MCP15)

No current predictor is differentiated and no inverse moment
matrix is used in this defect estimate.

## 5. The complete product generator is bounded by its scalar source

On the product source, the same change of physical velocity
variable used in TCM6, now WITHOUT conjugating the feature,
gives

    L_(A0,tau)N_i(y)
      =int [L_(A0 ell)^v(eta G)](v)
                       k_(A0,tau)(y-x-tau v)m_i(dx)dv. (MCP16)

For the fixed features under consideration,

    -C_G A0 eta(v) I
       <=L_(A0 ell)^v(eta G)(v)
       <=C_G A0 eta(v) I.                              (MCP17)

Here C_G is independent of A0. For |w|<=1 use the bounded
relative derivatives of eta, bounded C2 derivatives of G,
and bounded unit translations of eta, giving a paired
matrix second difference at most C_G eta(v)|w|^2.
For |w|>1 the copy density ell(w)|w|^(-d-sigma) is bounded
by C eta(w), and eta*eta<=C eta. This retains the full
far incoming receiving tail. These estimates also justify
MCP16 by absolute paired integration.

It follows in Loewner order that

    L_(A0,tau)N_i(y)<=C_G A0 R_i(y)I.                   (MCP18)

The right side uses the SCALAR literal-source density R_i.
It is not a bound by the rank-one or possibly ill-conditioned
matrix N_i itself.

## 6. Test at the CURRENT predictor and absorb

The exact stationary least-squares identity for the current
immutable symmetric predictor gives

    Ccal_plain
      =sum_i int Tr[(iI-W)^2 L_(A0,tau)M_i]dy.          (MCP19)

This is NCM's copy identity. In particular it is not asserted
for an arbitrary nonoptimal matrix field.

Split M_i=N_i+(M_i-N_i). Since 0<=W<=I, its two loss matrices
have operator norm at most one. MCP15 controls the defect by
C(A0,G)h/tau^2. MCP18 bounds the product part by

    C_G A0 int [R_0 Tr(W^2)+R_1 Tr((I-W)^2)]dy.

There is NO source refit in this expression. Its predictor is
the same W as in MCP19. Each squared loss matrix has trace
at most n, so MCP12 shows that this last scalar source loss
is at most

    Tcal+C(A0)n h/tau.

Because tau<=1, this error is bounded by a constant times
h/tau^2. Thus MCP5 follows. Combining it with NCM16 gives
MCP6 for the fixed structural choice of A0.

Accordingly the exact NCM reverse-age inequality becomes

    Rcal'<=C_a Rcal-(c_a/2)Tcal
                  +Jcal-Dcal+Scal+C(A0,G)h/tau^2.       (MCP20)

For TCM's feature one can retain the corresponding NCM
ordinary-shift split of its physical term when using the
feature injection. The same original physical covariance
and literal source remain in MCP20; this proof pays only
the actual PLAIN copy term.

## 7. Parameter order, source scope and remaining task

A0 and the feature parameter a are fixed structurally before
h, the observation floor, the native small parameter, and the
classical/exit limit. All error constants may depend on those
fixed choices. The existing PRS/GAC schedules already pay
a fixed-constant h/tau^2 error. No limit A0->0 is used after
the process or copy floor has been fixed.

This result concerns the IMMUTABLE binary matrix regression.
For a live harmonic U, a regression using E[U G] has its own
U-weighted literal source. Differentiating eta U G would
introduce U derivatives and is not paid by MCP17. A separate
same-law live-to-bit or refit estimate is needed before MCP20
is imported into that different ledger.

The physical receiving covariance and Scal remain unsigned.
Neither the finite product generator estimate nor the short-age
TV comparison makes Scal small after its factor h^(-1).
The unrestricted mathematical target remains unresolved.

## 8. Exact sources and provenance

- BSC v2,
  `../../2026-11-10-transport/notes/ballistic_recent_source_cancellation_and_full_mixture_current.md`,
  `88882729ae4723847f06e644d59d3a4c33dbae9e`,
  complete BSC8--17 proof read. MCP2--3 extend its focal Dynkin
  and literal seeded source comparison to the fixed bounded
  matrix feature.

- TBC,
  `../../2026-11-10-transport/notes/tempered_ballistic_copy_scores_and_conditional_native_ledger.md`,
  `f23d3bc7796fb18dc49b423d1a43ad40fd456cfc`,
  complete kernel proof read, especially TBC6 and TBC13.
  These apply separately at the fixed intensities A0 and A0/2.

- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`;
  HVR v1, `39f5d7e13dbbb32466bbae912a7c1c5a05834c14`.
  They supply the same actual law, product start, original birth
  record, marked reset, source mixture and full-tail conventions.

- NCM26 v1,
  `native_bounded_cone_matrix_risk_and_complete_kinetic_ledger.md`,
  `6f0089762906965e7e1f3752547c47d74484abe1`;
  its independent ledger audit is
  `../audits/fourier_audit_bounded_cone_matrix_native_ledger.md`,
  `5a2d826a0c37ac987fe01d456746d46a13a7fc51`.

- TCM26 v1,
  `native_translation_covariant_matrix_product_scores.md`,
  `692bc2ad4ff78ef45445ee8c54dc2b738383fdbf`;
  its independent audit is
  `../audits/fourier_audit_translation_covariant_product_matrix_energy.md`,
  `e4d52f0a60f40171f862022d7449781487a26ec3`.

The direct current-predictor split was proposed here and developed
in communication with root and native_information. Root proposed
the equal-intensity split used in MCP4, simplifying an initial
time-half decomposition. This is not a claim of independent
derivation from that communication.
