# A full-tail natural generator bound for bounded cone features

Date: 2026-11-16 UTC. Author: `/root/fourier_contrast`.
Identifier: **NCF26**, version 1.
Status: complete same-generator auxiliary lemma; independent audit required.

This supplies the feature-generator premise suggested alongside SMB26.
It uses the EXISTING marked product reset in NLA's natural law. No
new process, deleted physical mark, or conditional moment floor is
introduced. The proposed use in a full matrix-risk ledger is separate.

## 1. The original and natural generators

Use the exact NLA setting in dimension d and stable order 0<sigma<2.
Write m=d+sigma,

    r(v)=c_d,sigma <v>^(-m),    g(v)=epsilon_0 r(v),
    a_*=int r g>0,             eta(v)=r(v)g(v)/a_*.

The original increment-even row q satisfies its fixed stable bounds.
Its velocity generator, in the normalization of the full stable
measure nu, is

    L_q f(v)=(1/2)int [f(v+w)+f(v-w)-2f(v)]q(t,x,v,w)nu(dw).

NLA's actual natural generator is

    L^g f =g^(-1)L_q(gf)-f g^(-1)L_q g.                (NCF1)

This includes the canonical drift in NLA10. Its jump kernel is
q(t,x,v,w)g(v+w)/g(v)nu(dw). It is generally not even, and no
evenness of this transformed kernel is asserted.

The SAME natural process has NLA7's genuinely marked product-reset
component of constant rate a_* and receiver eta. Consequently its
carré du champ satisfies, for every bounded smooth scalar f,

    Gamma^g(f)(v)
       =int [f(v+w)-f(v)]^2 q(t,x,v,w)
                                  g(v+w)/g(v)nu(dw)
       >=a_* int [f(u)-f(v)]^2 eta(u)du.               (NCF2)

The product rule is

    L^g(f^2)=2f L^g f+Gamma^g(f).                      (NCF3)

The first-order natural drift contributes exactly 2f times its
action on f and therefore creates no extra square term.

## 2. Bounded coordinate and the full relative tail estimate

Set

    beta(v)=v/<v>.

For every component beta_j, the functions h=g and h=g beta_j obey

    |h(v)|<=C<v>^(-m),
    |D^k h(v)|<=C_k <v>^(-m-k),    k=1,2.             (NCF4)

The constants include the fixed harmless normalization of g. For
every bounded original even row,

    |L_q h(v)|<=C g(v),                               (NCF5)

where C depends only on the structural parameters and those fixed
normalizations, not on a derivative of q.

Here is the full-tail proof. Put R=<v>. On |w|<=R/2, every point on
the segments v+theta w has <v+theta w> comparable to R. Taylor's
symmetric second difference is at most C R^(-m-2)|w|^2.
Its stable integral is at most C R^(-m-sigma), hence at most Cg(v).

On |w|>R/2, the two copies of h(v) cost at most C R^(-m-sigma).
For h(v+w), change variable u=v+w. If |u|<=R/2, then
|u-v| is bounded below by a fixed multiple of R whenever R is
large (enlarging constants handles bounded R), and its contribution
is at most

    C R^(-d-sigma) int |h(u)|du <=C R^(-m).

On the remaining region |u|>R/2, |u-v|>R/2, use
|h(u)|<=C R^(-m) and integrate the stable tail to obtain
C R^(-m-sigma). The h(v-w) term is identical. This proves NCF5
and retains the receiving region u near zero, which is the
important far incoming tail when |v| is large.

From NCF1 and NCF5,

    |L^g beta_j(v)|<=C                                (NCF6)

uniformly in t,x,v and the classical index. Also L^g 1=0.

## 3. The retained product component pays every coordinate direction

The fixed eta is radial, positive and integrable. The oddness of beta
gives int beta eta=0, while rotation invariance gives

    int beta beta^T eta =c_eta I,    c_eta>0.           (NCF7)

Explicitly c_eta=d^(-1)int |v|^2/(1+|v|^2) eta(v)dv.
It is finite and strictly positive.

For any vector b in R^d, NCF2 and variance decomposition imply

    Gamma^g(b.beta)(v)
       >=a_* Var_eta(b.beta)
       =a_* c_eta |b|^2.                              (NCF8)

On the other hand NCF6 gives
|L^g(b.beta)|^2<=C|b|^2. Therefore

    |L^g(b.beta)|^2<=C_0 Gamma^g(b.beta),               (NCF9)

with a structural C_0. This estimate uses the actual finite receiver
channel already present in the full generator. It makes no claim
that an arbitrary scalar coefficient perturbation is independent
of that channel's future.

## 4. Matrix Loewner conclusion, including a retained positive term

Fix 0<a<1 and use SMB26's bounded cone features

    psi(v)=(1,a beta(v)),    G(v)=psi(v)psi(v)^T.

For any constant vector z=(z0,zv), let f_z=z.psi. Constants disappear
under L^g, and both sides of NCF9 acquire the same factor a^2.
Thus

    |L^g f_z|^2<=C_0 Gamma^g(f_z).

Young's inequality in NCF3 yields

    L^g(f_z^2)
        >=(1/2)Gamma^g(f_z)-2C_0 f_z^2
        >=(a_* c_eta a^2/2)|zv|^2-2C_0 f_z^2.        (NCF10)

Since the bound holds for every z, this is the exact Loewner estimate

    L^g G+2C_0 G
        >=(a_* c_eta a^2/2) diag(0,I_d).               (NCF11)

In particular L^g G>=-2C_0 G. The constant C_0 does not blow up
as a decreases to zero; the strictly positive velocity-block term
does carry a^2. Dividing psi by sqrt(1+a^2), if desired, scales
every displayed matrix by 1/(1+a^2).

For a CURRENT bounded symmetric predictor W, one can sum NCF10
over its fixed rows at the observation point, or over those of
I-W. This gives the corresponding feature-generator lower bound
for the square loss at that frozen predictor. If W also changes
with the physical output coordinate, its shift terms must still
be computed separately; NCF11 does not differentiate or transport W.

## 5. Legality and scope

The original even representation and NCF4--5 show absolute
integrability of its paired full-tail generator. For the natural
representation, beta has bounded derivatives, and near w=0 the
ratio g(v+w)/g(v) is locally uniformly bounded with its linear
difference bounded by C|w|. The compensated NLA10 integral and its
canonical drift are therefore legitimate for sigma<2. The large
receiving tails are covered by NCF5 and the ground identity NCF1.
The carré du champ is finite for the same reasons, or directly by
its bounded increment, local first derivative and Student tail.

This is an exact original/natural GENERATOR estimate. It gives
neither a physical matrix-posterior contraction by itself nor a
sign for the literal recent source. SMB26's source refitting gap
and its output-shift identity remain to be retained in any ledger.

Source binding: NLA v2,
`../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
Git blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`,
especially NLA1, NLA7 and NLA10. The fixed marked channel is an
inherited part of the SAME law. SMB26 v1 is
`fourier_symmetric_matrix_bayes_predictor_and_cone_risk.md`,
Git blob `d90b6f4e2c44ac36c162b1fb3c7a360c02d1bb42`.

The bounded-chart proposal and Loewner objective were communicated
by root and native_information. The full-tail proof above and
use of NLA's retained constant reset were reconstructed here.
The unrestricted target remains unresolved.
