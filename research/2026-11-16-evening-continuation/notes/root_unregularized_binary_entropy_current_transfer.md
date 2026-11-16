# Unregularized binary entropy: full-tail flux and same-native current transfer

Date: 2026-11-16 UTC. Author: `/root`.
Identifier: **NET26**, version 1.
Status: complete candidate; independent audit requested.

JET permits fixed smooth entropies. This note treats the binary logarithmic
entropy itself, without a fixed endpoint floor. A conditional entropy
continuity lemma pays bounded weights; a separate original-mass argument
pays the unbounded physical velocity in its flux. The full native jump
entropy is paid by the same harmonic martingale and its original source
fidelity. Only the COMPLETE signed spatial entropy current is transferred.
No separated mixed-carrier estimate or target resolution is asserted.

## 1. Same law, fields and notation

Use BWT's one-dimensional existing original full-row process on a bounded
prereward time strip J after all external cohort births. The retained
cohort mass is finite and structurally bounded. Keep the original paths,
all receiving marks, the immutable birth bit I, and

    g(v)=G <v>^(-1-sigma),     0<sigma<2,    G>0,
    V_g=L_q g/g,             |V_g|<=C.

Let 0<=U<=1 be the SAME classical native harmonic field for the conservative
natural generator L^g, so (partial_t+v partial_x+L^g)U=0. Work with the
original endpoint-grounded measure mu_t=g M_t. For any fixed epsilon>0
observe Y=X_t+epsilon Z with the same independent Gaussian as BWT.
Write p(t,y) for its density. Every conditional expectation below uses
this single weighted observation.

For A=U or I, set

    u_A=E_mu[A|t,Y=y],
    J_A=p E_mu[V(A-u_A)|t,Y=y].

Let

    phi(a)=a log a+(1-a)log(1-a),       0log0=0,
    h(a)=-phi(a),
    d(a|u)=phi(a)-phi(u)-phi'(u)(a-u).

For u in (0,1), d is the Bernoulli relative entropy. If u=0 or 1 and
A has that conditional mean, A=u almost surely and its conditional
Bregman expectation is defined to be zero. In the two-color native
application the total U and 1-U masses are positive, so Gaussian
observation gives 0<u_A<1 locally on the relevant time strip.

Define the actual fidelity and full one-sided entropy work by

    delta=int_J E[g|U-I|]dt,
    E_ent=int_J E[g B_g phi(U)]dt,

    B_g phi(U)=int d(U_post|U_pre)
                   q(w)g(v+w)/g(v)|w|^(-1-sigma)dw.       (NET1)

The result assumes E_ent finite. Section 6 proves its native payment.
For 0<r<=1 put omega(r)=r log(e^2/r), omega(0)=0. Constants absorb the
fixed total mass and time length; statements for small delta may use
omega(delta), after a fixed structural normalization.

## 2. A bounded-weight conditional entropy continuity lemma

On any probability space let A,B belong to [0,1], let u=EA, v=EB,
and let e=E|A-B|. If |w|<=L, then

    |E[w d(A|u)]-E[w d(B|v)]|<=C L omega(e).             (NET2)

There is no lower bound on u or v. Here is a direct proof. Split w into
its positive and negative parts, so it suffices to take 0<=w<=L.
The function phi has modulus of continuity C omega, and concavity of
omega therefore pays E[w(phi(A)-phi(B))] by C L omega(e).

For the remaining cross entropy, write m=Ew and a=E(wA). Its value is

    -a log u-(m-a)log(1-u),
    0<=a<=Lu,       0<=m-a<=L(1-u).                    (NET3)

The corresponding primed quantities satisfy |u-v|<=e and
|a-a'|<=Le, with the SAME m. To compare a log u and a' log v, if
min(u,v)<=e then both arguments are at most 2e and
|a log u|+|a'log v|<=C L omega(e). For e bounded away from zero the
same bound follows from boundedness of r|log r|. If min(u,v)>e, split
the difference into (a-a')log u and a'[log u-log v]. The first costs
Le log(1/e), and the second costs at most 2Le because a'<=Lv and
max(u,v)/min(u,v)<=2. Apply the same argument to 1-u and 1-v.
Zero arguments are interpreted using the constraints in NET3.
This proves NET2, including e=0 by a limit.

For the observation posterior, e(t,y)=E_mu[|U-I||t,Y=y]. Jensen gives

    int p omega(e) dt dy <= C delta log(e^2/delta)        (NET4)

for small delta, with the structural mass included in C and the logarithm.
This proof is specific to the finite binary alphabet; it does not remove
the full latent information cost in LMS26 or BIP.

## 3. The physical entropy flux has a uniform full-tail bound

For ANY random A in [0,1], with its weighted conditional mean u, define

    F_A(t,y)=E[k_epsilon(y-X_t)g(V_t)V_t d(A|u)].

Unlike a quadratic defect, d(A|u) is not pointwise bounded. Nevertheless,
for R>=2,

    int_J int E[k_epsilon g |V|1_{|V|>R}d(A|u)]dy dt
                       <=C R^(-sigma)(1+log R).           (NET5)

The proof uses the ORIGINAL unweighted mass, not a velocity moment.
Enlarge the latent space by one independent uniform variable and let
B be Bernoulli with parameter A. Since phi(A)<=0,

    d(A|u)<=-A log u-(1-A)log(1-u).

At one output, denote the original unweighted color masses by p0_i,
their sum by p0, and their ground-weighted masses by p_i. Set

    t_i=p_i/(G p0_i)=E_0[<V>^(-1-sigma)|B=i,Y],
    a_i=E_0[k_epsilon g|V|1_{|V|>R}1_{B=i}].

Zero-mass colors contribute zero. The weighted total p is at most G p0,
so

    log(p/p_i)<=log(p0/p0_i)+log(1/t_i).                (NET6)

Put gamma=sigma/(1+sigma). The pointwise ground estimates and concavity
of z^gamma imply

    a_i<=C p0_i min(R^(-sigma),t_i^gamma).              (NET7)

Indeed |v|<v>^(-1-sigma)<=C(<v>^(-1-sigma))^gamma, and the tail
also has the bound C R^(-sigma). The first term in NET6 sums to at most
C R^(-sigma)p0 log2. For the second use the elementary scalar bound

    min(R^(-sigma),t^gamma)log(1/t)
                       <=C R^(-sigma)(1+log R), 0<t<=1. (NET8)

Split at t=R^(-1-sigma); on the smaller interval use the maximum of
t^gamma log(1/t), enlarging C for bounded R. Integrating p0 over the
output and time returns only the finite ORIGINAL cohort mass. This
proves NET5 uniformly in epsilon, the spatial prior and the field A.

Now compare U and I. On |V|<=R apply NET2 with
w=V1_{|V|<=R}; the signed bounded weight is legal. The two tails are
paid separately by NET5. Hence

    ||F_U-F_I||_1
       <=C[R delta log(e^2/delta)+R^(-sigma)(1+log R)].  (NET9)

Choosing R comparable to delta^(-1/(1+sigma)) for small positive delta
gives

    ||F_U-F_I||_1<=C delta^gamma log(e^2/delta).         (NET10)

At delta=0 the comparison follows by sending R to infinity. The proof
does not drop a receiving tail or assume E|V| finite.

## 4. Exact unregularized entropy-current identity

Set

    D_A=E[k_epsilon g phi(A)]-p phi(u_A)
       =E[k_epsilon g d(A|u_A)],

    T_A=J_A phi''(u_A) partial_y u_A
       =J_A partial_y log[u_A/(1-u_A)].                (NET11)

The scalar case of the full weighted perspective chain rule gives

    partial_t D_A+partial_y F_A+T_A
       =E[k_epsilon g B_g phi(A)]
           +E[k_epsilon g V_g d(A|u_A)].              (NET12)

For I the jump Bregman term is zero. For U it is the actual full
one-sided Bernoulli entropy production in NET1.

To justify NET12 at the endpoints, first replace phi by
phi_tau(a)=phi(tau+(1-2tau)a), 0<tau<1/2. The ordinary bounded-derivative
chain is valid at every fixed tau. Bernoulli data processing under the
same binary symmetric channel gives

    0<=d_phi_tau(a|u)<=d(a|u),

with convergence as tau decreases to zero. NET5 controls the complete
physical entropy flux; NET1 controls the jump production; bounded V_g
and the finite binary conditional entropy control the potential term.
Dominated convergence passes the tested identities. On compact output
sets where 0<u_A<1, the convolved moment equations give continuous means
bounded away from the endpoints, so the current converges to NET11.
Degenerate constant means can equivalently be handled by this tested
regularization convention. The observation scale stays fixed in physical
time throughout; moving-scale generator terms have not been omitted.

## 5. Uniform logarithmic-current transfer

Use BWT's exact negative norm: supremum against compactly supported C1
tests in J times R with the sum of the sup norms of the test and its
two first derivatives at most one.

NET2 with w=1 bounds ||D_U-D_I||_1 by C omega(delta). Its application
with the bounded actual latent coefficient w=V_g bounds the difference
of the potential terms in NET12 by the same quantity. The jump-source
difference has L1 norm exactly E_ent. Subtract NET12 and use NET10:

    BOX:
    ||T_U^epsilon-T_I^epsilon||_{-1,1;J}
       <=C[delta^gamma log(e^2/delta)+E_ent].          (NET13)

This is uniform for EVERY positive spatial blur epsilon. There is no
endpoint floor and no factor involving a derivative norm of the native
field, a posterior, or a logarithmic regularizer. The source entropy
work, rather than merely its quadratic work, is explicitly retained.

If the immutable bit is spatially readable in the whole ordinary
population, then T_I^epsilon tends to zero in this same negative norm.
Indeed D_I=p h(u_I) tends to zero; its potential term is bounded by C D_I.
Split its flux at R: the compact part is at most R integral p h(u_I),
while NET5 pays the tail uniformly. First remove the blur at fixed R,
then let R increase. This is a statement about the COMPLETE signed
entropy current, not its absolute variation or a separated carrier term.

## 6. The same native harmonic martingale pays E_ent

Under the genuine natural law Q^g, U before reward is a bounded martingale.
For each genuine cohort start S and pre-reward T, the regularized convex
chain and localization give

    E^g int_S^T B_g phi(U)dt <= E^g h(U_S).             (NET14)

For completeness apply the smooth phi_tau chain. Its expected increase
equals its nonnegative jump Bregman integral; its terminal value is at
most zero. Fatou as tau decreases to zero gives NET14. The canonical
natural drift is already in the harmonic equation; no continuous
velocity martingale is added.

Since I is a bit, h(U_S)=h(|U_S-I|). Therefore if the actual normalized
first-source fidelity is E^g|U_S-I|<=d, Jensen yields

    E^g int_S^T B_g phi(U)dt<=C d log(e^2/d).            (NET15)

NLA16--17 gives precisely such source fidelity with d<=C d_j for its
SAME fixed-future reward field and chosen first-source cohort. No newly
fitted reward is required. NLA7 gives

    dQ^g/dP|F_t = g(V_t)/a0 exp[-int_S^t V_g],

where a0 is the fixed transformed initial normalization. The bounded
potential makes original endpoint-weighted nonnegative work comparable
to its natural-law expectation. Integrating the retained birth fibers,
with their fixed total mass, transfers NET15 to

    E_ent<=C d_j log(e^2/d_j).                          (NET16)

The same interface gives delta<=C d_j on J. Consequently NET13 becomes

    ||T_U^epsilon-T_I^epsilon||_{-1,1;J}
                    <=C d_j^gamma log(e^2/d_j) ->0,    (NET17)

uniformly in epsilon. The harmonic binary entropy budget is a standard
convex martingale consequence, related to the inherited BPE full-pair
entropy method; the new step here is its unregularized spatial flux and
complete-current transfer with the actual full tails.

## 7. Remaining scope and exact dependencies

The theorem uses an after-birth strip. If literal external sources enter
the tested strip, their incoming relative entropies use the ORDINARY
posterior means. They are not bounded by NET2 unless the source-to-
ordinary density weight is bounded or separately paid. The source-trace
issue in BWT/JET therefore remains.

NET13 does not estimate a joint entropy involving beta, a separated
J_beta partial_x u, an absolute entropy current, or an arbitrary
posterior-dependent multiplier. It does not bound the native noisy
decoder debit or prove the original Holder estimate. BIP's full-latent
information obstruction and APC's mixed-current cancellation remain.

Exact arguments read and used:

- BWT v1, `3c8efae762f1364800c55472b0080414348be039`: original-law setup,
  ground, same-field fidelity, fixed negative norm and full-tail split.
- JET v1, `e589ce2c243e2e7949ea9ba8f6a1624530b08c91`: complete scalar
  perspective chain and the fixed-smooth-entropy limitation.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`, Sections 3 and 5:
  exact bounded-potential ground prefix, harmonic reward, NLA16--17
  and same-source native fidelity.
- BPE v1, `1ac81b413e41d63945a4085f73d8ab642060fa73`: inherited direct
  coordinate entropy budget and the distinction between physical
  receiver entropy and a different posterior refit.

All target quantifiers, true laws, and positive-parameter limiting orders
remain unchanged. Independent review is requested for NET2, the new
full-tail entropy bound NET5, and the unregularized chain passage.
