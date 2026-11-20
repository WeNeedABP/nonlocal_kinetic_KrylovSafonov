# Audit of intrinsic gradient production and the tagged score moment

Date: 20 November 2026. Reviewer: `/root/native_challenge`.
Candidate: `notes/mollification_intrinsic_gradient_and_tagged_score.md`,
current exact **f75baf32db7ed17a75e6ca5dc36a85a74a5062d6** (IGS34 v2).
The full v1 **633fe73f26857bf7469359df6eb11ee27b335b1b** was read;
its missing delta/lower coefficients in I6 were reported, and the
complete v1-to-v2 correction was then inspected. V1 is preserved
under the candidate's declared versions path.

Result: **NO_GAP_FOUND in the exact v2 derivative-potential and tagged
Gaussian-score statements.** The signed matrix payment is not proved
by these statements and is not included in this audit's result.

## 1. Matrix Ito identity and positive production

From the tilted Brownian equation and backward heat equation for h,
db=H dW and dH=-H^2 ds+grad H.dW. Thus for J=I+(1-s)H and A=J-I,

    dJ=-AJ/(1-s) ds+grad J.dW.

Ito's formula gives exactly I1, including the negative drift
-2tr(A^2J)/(1-s) and the positive ||grad J||^2. Since A and J commute
and J<=Lambda_J I, adding c times WIP's exact Z equation gives
Khat with the stated lower bound when c>2Lambda_J. Bounded A,Z
give a bounded potential starting from zero. The martingale
coefficient 2A:grad J+c xi has square bounded by a structural multiple
of Khat, using the two positive derivative and |b|^2 terms.

My WIP audit **f7e46e5b933fada1ef232dee86adf041f929e923** covers the
actual scalar source completion and marked physical-action debit
for exactly these bounded-potential premises. In v2, I6 correctly
retains delta epsilon omega times the three coefficients
1, c-2Lambda_J and c, or their positive structural minimum. The
original v1 display omitted these coefficients; no unchanged-v1
claim is certified here. Both physical faces remain original because
the initial potential is zero and omega tends to zero at the endpoint.

## 2. Tagged Gaussian identity

With Xi=D^T Sigma^(-1)(y-z), the kernel obeys

    D K=-Xi K,
    Delta_D K=(|Xi|^2-kappa)K.

The tag a_i is independent of the output variable; it may retain
the full latent source/row/history. Integrating the second identity
against the ACTUAL first variation and integrating by parts gives
exactly I8 with a PLUS current term. The signs
DT0=T0 d/2 and DT1=-T1 d/2 then imply

    R_a<=kappa M_a+(1/2)sqrt(R_a F_a).

The elementary Young inequality used in the note gives
R_a<=2kappa M_a+F_a/4. No derivative of the latent tag is taken.
For tag one, the posterior score means are -D log n_i, so the
current term is exactly I/4 and M_1=E, proving I9.

The finite-pairing or localized-boundary qualification is necessary
and correctly present: a generic unbounded tag does not receive an
unproved integrability assertion. At a finite positive cap/floor,
one may use compact source truncations and spatial cutoffs before
passing any finite right side by the declared limits.

## 3. Exact usefulness and the surviving baseline

For a_i=||J-I||^2 the tagged score estimate keeps the intrinsic
square on the source carrier. The relation

    Q||J-I||^2/(q+c0)
       =[q/(q+c0)]||J-I||^2/(1-s)

is exact. Its constants, including the observer factor 1/b and the
Fisher part F_a, must remain in an eventual signed absorption; the
identity alone does not make the coefficient small.

More explicitly the centered signed remainder splits with

    A_i=E_i[theta]I+E_i[theta(J^2-I)].

The baseline contribution

    -(1/8)int e(E_1theta-E_0theta)tr(V_1-V_0)

is absent from the intrinsic square/derivative tags. IGS correctly
leaves it unpaid. The full-row coherence lemma FRC34, exact
**68700b114eb28019397005f0ab07a44b64f1de3d**, gives a possible
cross-scale connection for the actual native representation, but
does not yet supply its posterior/source transfer. The current
candidate neither assumes that additional connection nor claims
a generic density estimate or a completed target proof.
